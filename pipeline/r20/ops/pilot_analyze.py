#!/usr/bin/env python3
"""R20 browser smoke (plan 5.2) and pilot (plan 5.3) analysis: R20b (arm r20b) against R19n (arm ml) on already-used R19 windows.
Development data; the pass conditions are the plan's, unchanged (pipeline/r20/R20_CANDIDATE_PLAN.md section 5, registered DECISIONS 2026-11-12 10:00 / 13:45).

Reads the rows written by pipeline/realdash14/r20p_run.sh from the row branches (claude/r20s-S for the smoke, claude/r20p-S for the pilot, S = 0..19)
or from local files (--dir), scores every session from its event log with realdash14/score_rows.score_window (the R19 browser scorer), and computes
paired differences r20b minus ml per window (mean over the window's replays; a replay counts only when both arms played it), mean per stratum,
recording-clustered bootstrap (resample recordings with replacement, ratio of sums), B = 10,000, seed 20052, two-sided 95% percentile interval.

Smoke pass (5.2), all of:
  S1 0 harness errors, and every planned (window, replay, arm) session present without an arm error;
  S2 identity: (a) the offline replay of logged R19 browser histories (--identity, from replay_identity.py) has 0 mismatches for arm ml; (b) every ml
     session ran tree 4c6f982e (R19n) and every r20b session the table's r20b tree;
  S3 lever activity: the share of r20b decisions with a > 0 is within a factor 1.5 of the simulator's share on the same windows (--sim-activity,
     from sim_activity.py); the low-capacity gate is not part of R20b (reported as not applicable);
  S4 in r20b sessions in which the R20 rule was never in force, the decisions equal R19n's: the session's logged /decide inputs are replayed
     through R19n (fcabr r19n, same seed) and must give the same rung at every decision (reported also: decisions before the first in-force one,
     all sessions);
  S5 decision latency p99 <= 50 ms (decider compute time of the r20b /decide calls; the browser round trip is reported beside it);
  S6 normal windows: no r20b session with a stall where the ml session of the same window had none, and mean VMAF difference >= 0.
Pilot pass (5.3), all of (slow stratum unless stated):
  P1 mean VMAF difference > 0;
  P2 Yin QoE gain >= half the simulator's half-B gain: (r20b - ml) / ml mean >= 0.5 x 7.79 % = 3.895 % (R20_DEV_RESULT.md, half B slow, R20b
     +197.5 = +7.79 %); the absolute reading (>= +98.75) is reported beside it;
  P3 stalls per session: interval upper bound <= +0.10;
  P4 share of sessions with a stall: difference <= +2.0 points (point estimate);
  P5 share of sessions over 5 s of stall: difference <= +1.0 point (point estimate);
  P6 start-up time difference <= +0.03 s (point estimate);
  P7 normal stratum, every do-no-harm margin of plan 4.2 at the point estimate: mean VMAF >= -0.02, P.1203 >= -0.005, share with a stall
     <= +0.1 point, stalls per session <= +0.002, start-up <= +0.01 s, switches <= +0.1, Yin QoE >= -5.
  (The R20c-only line of 5.3 does not apply to R20b.)

    python3 pipeline/r20/ops/pilot_analyze.py --kind smoke|pilot|both [--remote origin] [--dir DIR] [--identity ID.json] [--sim-activity SIM.json] [--json OUT]
"""
from __future__ import annotations

import argparse
import gzip
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

KIT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(KIT / "realdash14"))
B_DEFAULT, SEED = 10000, 20052
SIM_HALF_B_GAIN_PCT, SIM_HALF_B_GAIN_ABS = 7.79, 197.5
R19N_TREE = "4c6f982ecdcc8a99330939899b80acb277128995a89a6f8f9666ae1e4b026a93"
METRICS = ["any_stall", "stall_count", "stall_s", "over5", "startup_s", "vmaf_mean", "vmaf_p5", "p1203", "switches", "yin_qoe"]


def git(*a: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *a], cwd=KIT, capture_output=True)


def load_branch(remote: str, branch: str, rel: str) -> tuple[list[dict], bytes | None]:
    if git("fetch", "-q", remote, f"refs/heads/{branch}").returncode != 0:
        return [], None
    rows = git("show", f"FETCH_HEAD:{rel}")
    logs = git("show", f"FETCH_HEAD:{rel}.logs.jsonl.gz")
    if rows.returncode != 0:
        return [], None
    return [json.loads(x) for x in rows.stdout.decode().splitlines() if x.strip()], (logs.stdout if logs.returncode == 0 else None)


def iter_logs(data: bytes):
    import score_rows
    with tempfile.NamedTemporaryFile(suffix=".gz") as fh:
        fh.write(data)
        fh.flush()
        yield from score_rows.iter_windows(Path(fh.name))


def session_metrics(sc: dict) -> dict:
    return {"any_stall": float(sc["stall_count"] > 0), "stall_count": float(sc["stall_count"]), "stall_s": float(sc["stall_duration_s"]),
            "over5": float(sc["stall_duration_s"] > 5.0), "startup_s": float(sc["startup_time_s"]), "vmaf_mean": float(sc["vmaf_mean"]),
            "vmaf_p5": float(sc["vmaf_p5"]), "p1203": float(sc["p1203_o46"]), "switches": float(sc["switch_count"]), "yin_qoe": float(sc["yin_qoe_bitrate"])}


def collect(kind: str, a: argparse.Namespace) -> dict:
    """-> {"jobs": planned jobs, "rows": {(w, rep): row}, "scores": {(w, rep, arm): metrics}, "unscored": [...]}"""
    import score_rows
    br = "r20s" if kind == "smoke" else "r20p"
    vmaf = json.loads((KIT / "pipeline" / "r14" / "media" / "vmaf_table.json").read_text())
    ssim = json.loads((KIT / "pipeline" / "r14" / "media" / "ssim_table.json").read_text())
    jobs, rows, scores, unscored, sources = [], {}, {}, [], {}
    for s in range(20):
        sl = json.loads((KIT / "pipeline" / "r20" / "pilot" / kind / "slices" / f"{s}.json").read_text())
        jobs += [{**j, "slice": s} for j in sl["jobs"]]
        tag = f"{br}-{s}"
        if a.dir:
            p = Path(a.dir) / f"{tag}.jsonl"
            rr = [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []
            lg = Path(str(p) + ".logs.jsonl.gz").read_bytes() if Path(str(p) + ".logs.jsonl.gz").exists() else None
        else:
            rr, lg = load_branch(a.remote, f"claude/{tag}", f"realdash14/runs/{br}/{tag}.jsonl")
        sources[tag] = len(rr)
        for r in rr:
            rows[(r["i"], r["rep"])] = r
        if lg:
            for w in iter_logs(lg):
                arms, _ = score_rows.score_window(w, vmaf, ssim)
                for slot in w["logs"]:
                    if slot in arms:
                        scores[(w["i"], w["rep"], slot)] = session_metrics(arms[slot])
                    else:
                        unscored.append([w["i"], w["rep"], slot])
    return {"jobs": jobs, "rows": rows, "scores": scores, "unscored": unscored, "sources": sources}


def paired(data: dict, strata: tuple[str, ...]) -> dict:
    """-> per stratum: window ids, recordings, per-window mean-over-replays diffs and arm means for every metric."""
    meta = {}
    for j in data["jobs"]:
        meta[j["w"]] = j
    out = {}
    for st in strata:
        wins, recs, diff, ml, rb, nrep = [], [], [], [], [], []
        for w in sorted({j["w"] for j in data["jobs"] if j["stratum"] == st}):
            reps = sorted({j["rep"] for j in data["jobs"] if j["w"] == w})
            ok = [r for r in reps if (w, r, "ml") in data["scores"] and (w, r, "r20b") in data["scores"]]
            if not ok:
                continue
            m = {k: np.mean([data["scores"][(w, r, "ml")][k] for r in ok]) for k in METRICS}
            c = {k: np.mean([data["scores"][(w, r, "r20b")][k] for r in ok]) for k in METRICS}
            wins.append(w); recs.append(meta[w]["recording"]); nrep.append(len(ok))
            ml.append([m[k] for k in METRICS]); rb.append([c[k] for k in METRICS]); diff.append([c[k] - m[k] for k in METRICS])
        out[st] = {"windows": wins, "recordings": recs, "n_rep": nrep, "ml": np.array(ml).reshape(-1, len(METRICS)),
                   "r20b": np.array(rb).reshape(-1, len(METRICS)), "diff": np.array(diff).reshape(-1, len(METRICS))}
    return out


def boot(diff: np.ndarray, recs: list[str], b: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Recording-clustered bootstrap of the mean difference (ratio of sums over resampled recordings) -> (lo, hi) per metric."""
    if len(diff) == 0:
        return np.full(len(METRICS), np.nan), np.full(len(METRICS), np.nan)
    keys = sorted(set(recs))
    idx = {k: i for i, k in enumerate(keys)}
    cl = np.array([idx[r] for r in recs])
    sums = np.zeros((len(keys), diff.shape[1]))
    cnt = np.zeros(len(keys))
    np.add.at(sums, cl, diff)
    np.add.at(cnt, cl, 1)
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, len(keys), size=(b, len(keys)))
    w = np.zeros((b, len(keys)))
    for j in range(len(keys)):
        w[:, j] = (draws == j).sum(1)
    est = (w @ sums) / (w @ cnt)[:, None]
    return np.percentile(est, 2.5, axis=0), np.percentile(est, 97.5, axis=0)


def table(p: dict, b: int, seed: int) -> dict:
    res = {}
    for st, d in p.items():
        if len(d["diff"]) == 0:
            res[st] = {"n_windows": 0}
            continue
        lo, hi = boot(d["diff"], d["recordings"], b, seed)
        res[st] = {"n_windows": len(d["windows"]), "n_recordings": len(set(d["recordings"])), "replays_used": int(sum(d["n_rep"])),
                   "metrics": {k: {"ml": float(d["ml"][:, i].mean()), "r20b": float(d["r20b"][:, i].mean()), "diff": float(d["diff"][:, i].mean()),
                                   "lo": float(lo[i]), "hi": float(hi[i])} for i, k in enumerate(METRICS)}}
    return res


def completeness(data: dict) -> dict:
    missing, arm_err, harness_err, trees = [], [], [], {"ml": {}, "r20b": {}}
    for j in data["jobs"]:
        r = data["rows"].get((j["w"], j["rep"]))
        for arm in j["order"]:
            a = (r or {}).get("arms", {}).get(arm)
            if a is None:
                missing.append([j["w"], j["rep"], arm])
            elif "error" in a:
                (harness_err if a.get("harness_error") else arm_err).append([j["w"], j["rep"], arm, a["error"][:160]])
            else:
                t = a.get("tree_sha256")
                trees[arm][t] = trees[arm].get(t, 0) + 1
    kits = sorted({r.get("kit_sha") for r in data["rows"].values()})
    return {"planned_sessions": sum(len(j["order"]) for j in data["jobs"]), "missing": missing, "arm_errors": arm_err, "harness_errors": harness_err,
            "unscored": data["unscored"], "trees": trees, "kit_shas": kits, "row_sources": data["sources"]}


def decisions(data: dict) -> dict:
    """Lever activity, latency and the R19n counterfactual of every r20b session (S3, S4, S5)."""
    sys.path.insert(0, str(KIT / "pipeline" / "r14" / "fcabr"))
    import torch
    torch.set_num_threads(1)
    from fcabr.adapters import DeciderSession
    from fcabr.variants import named
    ds = {s: DeciderSession(named.build_named(s, "r19n")) for s in range(5)}
    n = n_force = n_apos = 0
    ms_r20b, ms_ml, rt_r20b, rt_r20b_k2 = [], [], [], []
    never = never_eq = 0
    pre_n = pre_eq = all_n = all_eq = 0
    per_window: dict[int, dict] = {}
    logs_rt = data.get("rt", {})
    for (w, rep), r in sorted(data["rows"].items()):
        for arm, a in r["arms"].items():
            dec = a.get("dec") or []
            if arm == "ml":
                ms_ml += [x[5] for x in dec]
                continue
            if arm != "r20b" or "error" in a:
                continue
            cols = a.get("dec_cols") or []
            if len(cols) < 11:
                raise SystemExit("rows without the full per-decision log (kit before the R20 pilot kit?)")
            ms_r20b += [x[5] for x in dec]
            rt = logs_rt.get((w, rep, "r20b"), [])
            rt_r20b += [x[1] for x in rt]
            rt_r20b_k2 += [x[1] for x in rt if x[0] >= 2]
            force = [x[4] is not None and x[4] != "absent" for x in dec]
            apos = [isinstance(x[4], (int, float)) and not isinstance(x[4], bool) and x[4] > 0 for x in dec]
            n += len(dec); n_force += sum(force); n_apos += sum(apos)
            pw = per_window.setdefault(w, {"n": 0, "force": 0, "apos": 0})
            pw["n"] += len(dec); pw["force"] += sum(force); pw["apos"] += sum(apos)
            seed = int(a.get("seed") if a.get("seed") is not None else w % 5)
            s = ds[seed]
            s.session.reset()
            eq = []
            for x in dec:
                if x[6] is not None:
                    s.session.record(int(x[6]), x[7] * 8 / 1000.0, float(x[8]), float(x[9]), float(x[10]))
                eq.append(int(s.session.decide(float(x[1]), bool(x[2]))) == int(x[3]))
            first = next((i for i, f in enumerate(force) if f), len(dec))
            pre_n += first; pre_eq += sum(eq[:first]); all_n += len(eq); all_eq += sum(eq)
            if not any(force):
                never += 1; never_eq += all(eq)
    q = lambda v, p: float(np.percentile(v, p)) if v else None  # noqa: E731
    return {"r20b_decisions": n, "in_force": n_force, "a_pos": n_apos, "share_in_force": n_force / n if n else None, "share_a_pos": n_apos / n if n else None,
            "per_window": per_window,
            "latency_ms": {"r20b_decider_p50": q(ms_r20b, 50), "r20b_decider_p99": q(ms_r20b, 99), "ml_decider_p99": q(ms_ml, 99),
                           "r20b_roundtrip_p99": q(rt_r20b, 99), "r20b_roundtrip_p99_k_ge_2": q(rt_r20b_k2, 99), "n": len(ms_r20b)},
            "r19n_counterfactual": {"sessions_never_in_force": never, "of_which_identical": never_eq, "decisions_before_first_in_force": pre_n,
                                    "identical_before_first_in_force": pre_eq, "all_decisions": all_n, "identical_all": all_eq}}


def roundtrips(kind: str, a: argparse.Namespace, data: dict) -> None:
    """Browser-side /decide round trips (extra.decisions ms) of every session, from the logs."""
    br = "r20s" if kind == "smoke" else "r20p"
    rt = {}
    for s in range(20):
        tag = f"{br}-{s}"
        if a.dir:
            p = Path(a.dir) / f"{tag}.jsonl.logs.jsonl.gz"
            lg = p.read_bytes() if p.exists() else None
        else:
            _, lg = load_branch(a.remote, f"claude/{tag}", f"realdash14/runs/{br}/{tag}.jsonl")
        if not lg:
            continue
        for w in iter_logs(lg):
            for slot, L in w["logs"].items():
                rt[(w["i"], w["rep"], slot)] = [[d.get("k"), d.get("ms")] for d in ((L.get("extra") or {}).get("decisions") or []) if d.get("ms") is not None]
    data["rt"] = rt


def smoke(a: argparse.Namespace) -> dict:
    data = collect("smoke", a)
    roundtrips("smoke", a, data)
    comp = completeness(data)
    p = paired(data, ("slow", "normal"))
    tab = table(p, a.b, SEED)
    dec = decisions(data)
    ident = json.loads(Path(a.identity).read_text()) if a.identity else None
    sim = json.loads(Path(a.sim_activity).read_text()) if a.sim_activity else None
    lines = {}
    lines["S1 harness errors 0, all sessions present"] = (not comp["harness_errors"] and not comp["missing"] and not comp["arm_errors"] and not comp["unscored"],
                                                         f"harness {len(comp['harness_errors'])}, arm errors {len(comp['arm_errors'])}, missing {len(comp['missing'])}, unscored {len(comp['unscored'])} of {comp['planned_sessions']}")
    tr_ok = set(comp["trees"]["ml"]) <= {R19N_TREE} and len(comp["trees"]["r20b"]) == 1
    if ident is None:
        lines["S2 identity"] = (None, f"no --identity file; trees ml {list(comp['trees']['ml'])} r20b {list(comp['trees']['r20b'])}")
    else:
        mm = ident.get("ml_vs_logged", {}).get("mismatches")
        lines["S2 identity"] = (mm == 0 and tr_ok, f"offline ml vs logged R19n mismatches {mm} of {ident.get('ml_vs_logged', {}).get('decisions')}; trees ml {sorted(comp['trees']['ml'])} r20b {sorted(comp['trees']['r20b'])}")
    if sim is None:
        lines["S3 lever activity within x1.5 of the simulator"] = (None, "no --sim-activity file")
    else:
        wins = {str(w) for w in dec["per_window"]}
        sw = [v for k, v in sim["windows"].items() if k in wins]
        sn, sa = sum(v["n_dec"] for v in sw), sum(v["n_apos"] for v in sw)
        s_share = sa / sn if sn else None
        b_share = dec["share_a_pos"]
        ratio = (b_share / s_share) if (s_share and b_share is not None) else None
        lines["S3 lever activity within x1.5 of the simulator"] = (ratio is not None and 1 / 1.5 <= ratio <= 1.5,
                                                                   f"share a>0: browser {b_share}, simulator {s_share} (same {len(sw)} windows), ratio {ratio}; low-capacity gate: not part of R20b (n/a)")
    cf = dec["r19n_counterfactual"]
    lines["S4 no lever active -> decisions equal R19n"] = (cf["sessions_never_in_force"] == cf["of_which_identical"] and cf["decisions_before_first_in_force"] == cf["identical_before_first_in_force"],
                                                         f"sessions never in force {cf['sessions_never_in_force']}, identical {cf['of_which_identical']}; decisions before the first in-force one {cf['decisions_before_first_in_force']}, identical {cf['identical_before_first_in_force']}")
    lat = dec["latency_ms"]
    lines["S5 decision latency p99 <= 50 ms"] = (lat["r20b_decider_p99"] is not None and lat["r20b_decider_p99"] <= 50.0, json.dumps(lat))
    nn = tab.get("normal", {})
    new_stall = 0
    for w in p["normal"]["windows"]:
        for rep in (0, 1):
            m, c = data["scores"].get((w, rep, "ml")), data["scores"].get((w, rep, "r20b"))
            if m and c and c["any_stall"] > 0 and m["any_stall"] == 0:
                new_stall += 1
    vd = nn.get("metrics", {}).get("vmaf_mean", {})
    lines["S6 normal: no new stall, VMAF not lower"] = (new_stall == 0 and vd.get("diff", -1) >= 0, f"new stalls {new_stall}; VMAF diff {vd.get('diff')} [{vd.get('lo')}, {vd.get('hi')}]")
    verdict = all(v[0] is True for v in lines.values())
    return {"kind": "smoke", "verdict_pass": verdict, "lines": {k: {"pass": v[0], "value": v[1]} for k, v in lines.items()},
            "completeness": comp, "decisions": {k: v for k, v in dec.items() if k != "per_window"}, "table": tab}


def pilot(a: argparse.Namespace) -> dict:
    data = collect("pilot", a)
    comp = completeness(data)
    p = paired(data, ("slow", "normal"))
    tab = table(p, a.b, SEED)
    sl, nm = tab["slow"].get("metrics", {}), tab["normal"].get("metrics", {})
    g = lambda t, k, f="diff": (t.get(k) or {}).get(f, float("nan"))  # noqa: E731
    lines = {}
    lines["P1 slow VMAF diff > 0"] = (g(sl, "vmaf_mean") > 0, g(sl, "vmaf_mean"))
    gain_pct = 100 * g(sl, "yin_qoe") / g(sl, "yin_qoe", "ml") if sl else float("nan")
    lines["P2 slow Yin QoE gain >= half the simulator's (3.895 %)"] = (gain_pct >= SIM_HALF_B_GAIN_PCT / 2, f"{g(sl, 'yin_qoe'):.1f} = {gain_pct:.2f} % (absolute reading >= {SIM_HALF_B_GAIN_ABS / 2}: {g(sl, 'yin_qoe') >= SIM_HALF_B_GAIN_ABS / 2})")
    lines["P3 slow stalls/session CI high <= +0.10"] = (g(sl, "stall_count", "hi") <= 0.10, f"{g(sl, 'stall_count'):.3f} [{g(sl, 'stall_count', 'lo'):.3f}, {g(sl, 'stall_count', 'hi'):.3f}]")
    lines["P4 slow share with a stall <= +2.0 pt"] = (g(sl, "any_stall") <= 0.02, g(sl, "any_stall"))
    lines["P5 slow share over 5 s of stall <= +1.0 pt"] = (g(sl, "over5") <= 0.01, g(sl, "over5"))
    lines["P6 slow start-up diff <= +0.03 s"] = (g(sl, "startup_s") <= 0.03, g(sl, "startup_s"))
    nlines = {"vmaf_mean": g(nm, "vmaf_mean") >= -0.02, "p1203": g(nm, "p1203") >= -0.005, "any_stall": g(nm, "any_stall") <= 0.001,
              "stall_count": g(nm, "stall_count") <= 0.002, "startup_s": g(nm, "startup_s") <= 0.01, "switches": g(nm, "switches") <= 0.1, "yin_qoe": g(nm, "yin_qoe") >= -5}
    lines["P7 normal 4.2 margins at the point estimate"] = (all(nlines.values()) and bool(nm), {k: [g(nm, k), ok] for k, ok in nlines.items()})
    complete = not comp["missing"] and not comp["harness_errors"]
    verdict = all(bool(v[0]) for v in lines.values())
    return {"kind": "pilot", "verdict_pass": verdict, "complete": complete, "lines": {k: {"pass": bool(v[0]), "value": v[1]} for k, v in lines.items()},
            "completeness": comp, "table": tab}


def show(res: dict) -> None:
    print(f"== {res['kind']}: {'PASS' if res['verdict_pass'] else 'NOT PASSED'}" + ("" if res.get("complete", True) else " (INCOMPLETE: missing sessions or harness errors)"))
    for k, v in res["lines"].items():
        print(f"  {'PASS' if v['pass'] else ('n/a ' if v['pass'] is None else 'FAIL')}  {k}: {v['value']}")
    for st, t in res["table"].items():
        if not t.get("n_windows"):
            print(f"  {st}: no complete window")
            continue
        print(f"  {st}: {t['n_windows']} windows, {t['n_recordings']} recordings, {t['replays_used']} replay pairs; r20b - ml [95% CI]")
        for k, m in t["metrics"].items():
            print(f"    {k:12s} ml {m['ml']:10.4f}  r20b {m['r20b']:10.4f}  diff {m['diff']:+.4f} [{m['lo']:+.4f}, {m['hi']:+.4f}]")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", choices=("smoke", "pilot", "both"), default="both")
    ap.add_argument("--remote", default="origin")
    ap.add_argument("--dir", default="", help="read <dir>/r20s-S.jsonl (+ .logs.jsonl.gz) / r20p-S.jsonl instead of the branches")
    ap.add_argument("--identity", default=str(KIT / "pipeline" / "r20" / "pilot" / "IDENTITY_REPLAY.json"))
    ap.add_argument("--sim-activity", default=str(KIT / "pipeline" / "r20" / "pilot" / "sim_activity_r20b_5.json"))
    ap.add_argument("--b", type=int, default=B_DEFAULT)
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    for f in ("identity", "sim_activity"):
        if getattr(a, f) and not Path(getattr(a, f)).exists():
            setattr(a, f, "")
    out = {}
    if a.kind in ("smoke", "both"):
        out["smoke"] = smoke(a); show(out["smoke"])
    if a.kind in ("pilot", "both"):
        out["pilot"] = pilot(a); show(out["pilot"])
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
