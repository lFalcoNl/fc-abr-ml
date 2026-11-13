#!/usr/bin/env python3
"""R20 pilot 2 analysis (plan sections 5.2 / 5.3, unchanged pass conditions) for the R20 candidate (slot r20 = r20b_5) against R19n (slot ml), on the
rows of pipeline/realdash14/r20p2_run.sh (branches claude/r20p2-S, S = 0..18; slices pipeline/r20/pilot2/slices). Port of pipeline/r20/ops/pilot_analyze.py
(the R20 pilot kit's analyzer): the same scorer (realdash14/score_rows.score_window), the same paired estimator (per window mean over replays, a
replay counts when both arms played it), recording-clustered bootstrap B = 10,000, seed 20052, and the same lines S1-S6 (smoke jobs) and P1-P7 (pilot
jobs); see pipeline/r20/ops/pilot_analyze.py for their wording. Changes: slot r20 instead of r20b; one branch family for smoke and pilot (job "kind"
in the slice files); S1 is counted as the plan words it ("0 harness errors"; coordinator 2026-11-13) and arm errors, missing and unscored
sessions of all 8 arms are reported on their own line S1b (not a pass condition); S5 latency also reported for every decision-service arm.
Added, descriptive (no pass/fail registered): PENSIEVE browser check of the port.
  E1 health: Pensieve sessions planned/played/errors, decision latency p50/p99, warm-up timings;
  E2 browser vs simulator agreement on the same windows (pilot rep 0 + smoke): per metric the browser mean, the simulator mean (--sim-pensieve rows),
     the ratio, the mean paired difference with its recording-clustered interval and the Spearman rank correlation across windows; the same for R19n
     (browser ml vs --sim-ml rows) as the reference for the usual browser/simulator gap (R16: ML stall ratio 1.49).
  Simulator rows format (either): {"i": <R19 list id>, "metrics": {name: value}} or conf rows {"i", "m": {...}} with --sim-map NAME=FIELD,... to map
  fields onto the scorer's names (any_stall, stall_count, stall_s, over5, startup_s, vmaf_mean, vmaf_p5, p1203, switches, yin_qoe).
    python3 pipeline/r20/ops/pilot2_analyze.py [--kind smoke|pilot|both] [--remote origin | --dir DIR] [--identity ID.json] [--sim-activity SIM.json]
                                               [--sim-pensieve ROWS.jsonl] [--sim-ml ROWS.jsonl] [--sim-map a=b,..] [--json OUT]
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


N_SLICES = 19
CAND = "r20"
_CACHE: dict = {}


def collect(kind: str, a: argparse.Namespace) -> dict:
    """-> {"jobs": planned jobs of this kind, "rows": {(w, rep): row}, "scores": {(w, rep, arm): metrics}, "unscored": [...]}; rows and scores of
    both kinds are read once (one branch family) and filtered by the job kind."""
    if "all" not in _CACHE:
        _CACHE["all"] = _collect_all(a)
    d = _CACHE["all"]
    jobs = [j for j in d["jobs"] if j["kind"] == kind]
    keys = {(j["w"], j["rep"]) for j in jobs}
    return {"jobs": jobs, "rows": {k: v for k, v in d["rows"].items() if k in keys}, "scores": {k: v for k, v in d["scores"].items() if k[:2] in keys},
            "unscored": [u for u in d["unscored"] if (u[0], u[1]) in keys], "sources": d["sources"], "rt": {k: v for k, v in d["rt"].items() if k[:2] in keys}}


def _collect_all(a: argparse.Namespace) -> dict:
    import score_rows
    br = "r20p3" if getattr(a, "round", "p2") == "p3" else "r20p2"
    pdir = "pilot3" if br == "r20p3" else "pilot2"
    vmaf = json.loads((KIT / "pipeline" / "r14" / "media" / "vmaf_table.json").read_text())
    ssim = json.loads((KIT / "pipeline" / "r14" / "media" / "ssim_table.json").read_text())
    jobs, rows, scores, unscored, sources = [], {}, {}, [], {}
    rt = {}
    for s in range(N_SLICES):
        sl = json.loads((KIT / "pipeline" / "r20" / pdir / "slices" / f"{s}.json").read_text())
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
                for slot, L in w["logs"].items():
                    if slot in arms:
                        scores[(w["i"], w["rep"], slot)] = session_metrics(arms[slot])
                    else:
                        unscored.append([w["i"], w["rep"], slot])
                    rt[(w["i"], w["rep"], slot)] = [[x.get("k"), x.get("ms")] for x in ((L.get("extra") or {}).get("decisions") or []) if x.get("ms") is not None]
    return {"jobs": jobs, "rows": rows, "scores": scores, "unscored": unscored, "sources": sources, "rt": rt}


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
            ok = [r for r in reps if (w, r, "ml") in data["scores"] and (w, r, CAND) in data["scores"]]
            if not ok:
                continue
            m = {k: np.mean([data["scores"][(w, r, "ml")][k] for r in ok]) for k in METRICS}
            c = {k: np.mean([data["scores"][(w, r, CAND)][k] for r in ok]) for k in METRICS}
            wins.append(w); recs.append(meta[w]["recording"]); nrep.append(len(ok))
            ml.append([m[k] for k in METRICS]); rb.append([c[k] for k in METRICS]); diff.append([c[k] - m[k] for k in METRICS])
        out[st] = {"windows": wins, "recordings": recs, "n_rep": nrep, "ml": np.array(ml).reshape(-1, len(METRICS)),
                   CAND: np.array(rb).reshape(-1, len(METRICS)), "diff": np.array(diff).reshape(-1, len(METRICS))}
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
                   "metrics": {k: {"ml": float(d["ml"][:, i].mean()), CAND: float(d[CAND][:, i].mean()), "diff": float(d["diff"][:, i].mean()),
                                   "lo": float(lo[i]), "hi": float(hi[i])} for i, k in enumerate(METRICS)}}
    return res


def completeness(data: dict) -> dict:
    missing, arm_err, harness_err, trees = [], [], [], {}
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
                trees.setdefault(arm, {})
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
    ms_other: dict[str, list] = {}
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
            if arm != CAND or "error" in a:
                ms_other.setdefault(arm, []).extend(x[5] for x in dec if len(x) > 5)
                continue
            cols = a.get("dec_cols") or []
            if len(cols) < 11:
                raise SystemExit("rows without the full per-decision log (kit before the R20 pilot kit?)")
            ms_r20b += [x[5] for x in dec]
            rt = logs_rt.get((w, rep, CAND), [])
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
                           "r20b_roundtrip_p99": q(rt_r20b, 99), "r20b_roundtrip_p99_k_ge_2": q(rt_r20b_k2, 99), "n": len(ms_r20b),
                           "other_arms_decider_p99": {k: q(v, 99) for k, v in sorted(ms_other.items()) if v}},
            "r19n_counterfactual": {"sessions_never_in_force": never, "of_which_identical": never_eq, "decisions_before_first_in_force": pre_n,
                                    "identical_before_first_in_force": pre_eq, "all_decisions": all_n, "identical_all": all_eq}}


def roundtrips(kind: str, a: argparse.Namespace, data: dict) -> None:
    """Browser-side /decide round trips are collected with the rows (collect)."""
    return None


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
    lines["S1 0 harness errors"] = (not comp["harness_errors"], f"harness errors {len(comp['harness_errors'])} of {comp['planned_sessions']} planned sessions")   # plan 5.2 wording: "0 harness errors"
    lines["S1b arm errors, missing and unscored sessions (reported, not a pass condition)"] = (None, f"arm errors {len(comp['arm_errors'])} "
        f"({sorted({e[2] for e in comp['arm_errors']})}), missing {len(comp['missing'])}, unscored {len(comp['unscored'])} of {comp['planned_sessions']}")
    comp["trees"].setdefault("ml", {}); comp["trees"].setdefault(CAND, {})
    tr_ok = set(comp["trees"]["ml"]) <= {R19N_TREE} and len(comp["trees"][CAND]) == 1
    if ident is None:
        lines["S2 identity"] = (None, f"no --identity file; trees ml {list(comp['trees']['ml'])} r20b {list(comp['trees'][CAND])}")
    else:
        mm = ident.get("ml_vs_logged", {}).get("mismatches")
        lines["S2 identity"] = (mm == 0 and tr_ok, f"offline ml vs logged R19n mismatches {mm} of {ident.get('ml_vs_logged', {}).get('decisions')}; trees ml {sorted(comp['trees']['ml'])} r20b {sorted(comp['trees'][CAND])}")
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
    lines["S5 decision latency p99 <= 50 ms (candidate; other arms reported)"] = (lat["r20b_decider_p99"] is not None and lat["r20b_decider_p99"] <= 50.0, json.dumps(lat))
    nn = tab.get("normal", {})
    new_stall = 0
    for w in p["normal"]["windows"]:
        for rep in (0, 1):
            m, c = data["scores"].get((w, rep, "ml")), data["scores"].get((w, rep, CAND))
            if m and c and c["any_stall"] > 0 and m["any_stall"] == 0:
                new_stall += 1
    vd = nn.get("metrics", {}).get("vmaf_mean", {})
    lines["S6 normal: no new stall, VMAF not lower"] = (new_stall == 0 and vd.get("diff", -1) >= 0, f"new stalls {new_stall}; VMAF diff {vd.get('diff')} [{vd.get('lo')}, {vd.get('hi')}]")
    verdict = all(v[0] is True for k, v in lines.items() if not k.startswith("S1b"))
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
    lines[f"P2 slow Yin QoE gain >= half the simulator's ({SIM_HALF_B_GAIN_PCT / 2:.3f} %)"] = (gain_pct >= SIM_HALF_B_GAIN_PCT / 2, f"{g(sl, 'yin_qoe'):.1f} = {gain_pct:.2f} % (absolute reading >= {SIM_HALF_B_GAIN_ABS / 2}: {g(sl, 'yin_qoe') >= SIM_HALF_B_GAIN_ABS / 2})")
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
        print(f"  {st}: {t['n_windows']} windows, {t['n_recordings']} recordings, {t['replays_used']} replay pairs; r20 - ml [95% CI]")
        for k, m in t["metrics"].items():
            print(f"    {k:12s} ml {m['ml']:10.4f}  r20 {m[CAND]:10.4f}  diff {m['diff']:+.4f} [{m['lo']:+.4f}, {m['hi']:+.4f}]")


def _sim_rows(path: str, mapping: dict) -> dict:
    out = {}
    if not path:
        return out
    op = gzip.open if path.endswith(".gz") else open
    with op(path, "rt") as fh:
        for x in fh:
            if not x.strip():
                continue
            r = json.loads(x)
            m = r.get("metrics") or {}
            if not m and "m" in r:
                src = r["m"] if isinstance(r["m"], dict) else {}
                m = {k: src[v] for k, v in mapping.items() if v in src}
            out[int(r["i"])] = {k: float(v) for k, v in m.items() if k in METRICS and v is not None}
    return out


def _spearman(x: list, y: list) -> float | None:
    if len(x) < 3:
        return None
    rx, ry = np.argsort(np.argsort(x)), np.argsort(np.argsort(y))
    c = np.corrcoef(rx, ry)[0, 1]
    return None if np.isnan(c) else float(c)


def pensieve(a: argparse.Namespace) -> dict:
    """E1 health + E2 browser vs simulator agreement (descriptive)."""
    res = {}
    allj = []
    for kind in ("smoke", "pilot"):
        d = collect(kind, a)
        allj.append(d)
    planned = played = err = 0
    lat, warm = [], []
    bro: dict[str, dict[int, dict]] = {"pensieve": {}, "ml": {}}
    recs = {}
    for d in allj:
        for j in d["jobs"]:
            recs[j["w"]] = j["recording"]
            if "pensieve" not in j["order"]:
                continue
            planned += 1
            r = d["rows"].get((j["w"], j["rep"]))
            pa = (r or {}).get("arms", {}).get("pensieve")
            if pa is None:
                continue
            if "error" in pa:
                err += 1
                continue
            played += 1
            lat += [x[5] for x in pa.get("dec") or [] if len(x) > 5]
            if pa.get("warmup"):
                warm.append(pa["warmup"].get("total_ms"))
            for arm in ("pensieve", "ml"):
                sc = d["scores"].get((j["w"], j["rep"], arm))
                if sc and j["w"] not in bro[arm]:
                    bro[arm][j["w"]] = sc
    q = lambda v, p: float(np.percentile(v, p)) if v else None  # noqa: E731
    res["E1 health"] = {"planned": planned, "played": played, "errors": err, "decider_ms_p50": q(lat, 50), "decider_ms_p99": q(lat, 99),
                        "warmup_ms_median": q([w for w in warm if w is not None], 50)}
    mapping = dict(x.split("=", 1) for x in a.sim_map.split(",") if "=" in x)
    for arm, path in (("pensieve", a.sim_pensieve), ("ml", a.sim_ml)):
        sim = _sim_rows(path, mapping)
        if not sim:
            res[f"E2 {arm} browser vs simulator"] = "no simulator rows given" if not path else "no usable simulator rows"
            continue
        ids = sorted(set(sim) & set(bro[arm]))
        tab = {}
        for k in METRICS:
            pairs = [(bro[arm][i][k], sim[i][k]) for i in ids if k in sim[i]]
            if not pairs:
                continue
            b_, s_ = [p[0] for p in pairs], [p[1] for p in pairs]
            ii = [i for i in ids if k in sim[i]]
            diff = np.array([[x - y] for x, y in pairs])
            lo, hi = boot(np.repeat(diff, len(METRICS), axis=1), [recs[i] for i in ii], a.b, SEED)
            tab[k] = {"n": len(pairs), "browser": float(np.mean(b_)), "sim": float(np.mean(s_)),
                      "ratio": float(np.mean(b_) / np.mean(s_)) if np.mean(s_) else None, "diff": float(diff.mean()), "lo": float(lo[0]), "hi": float(hi[0]),
                      "spearman": _spearman(b_, s_)}
        res[f"E2 {arm} browser vs simulator"] = {"windows": len(ids), "metrics": tab}
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", choices=("smoke", "pilot", "both"), default="both")
    ap.add_argument("--remote", default="origin")
    ap.add_argument("--dir", default="", help="read <dir>/r20p2-S.jsonl or r20p3-S.jsonl (+ .logs.jsonl.gz) instead of the branches")
    ap.add_argument("--sim-gain-pct", type=float, default=None, help="P2 reference: the candidate's simulator half-B slow Yin QoE gain in %% (default R20b 7.79)")
    ap.add_argument("--round", choices=("p2", "p3"), default="p2", help="p2: pilot 2 (claude/r20p2-S, pipeline/r20/pilot2); p3: pilot 3 (claude/r20p3-S, pipeline/r20/pilot3)")
    ap.add_argument("--sim-pensieve", default="")
    ap.add_argument("--sim-ml", default="")
    ap.add_argument("--sim-map", default="")
    ap.add_argument("--identity", default=str(KIT / "pipeline" / "r20" / "pilot" / "IDENTITY_REPLAY.json"))
    ap.add_argument("--sim-activity", default=str(KIT / "pipeline" / "r20" / "pilot" / "sim_activity_r20b_5.json"))
    ap.add_argument("--b", type=int, default=B_DEFAULT)
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    global SIM_HALF_B_GAIN_PCT
    if a.sim_gain_pct is not None:
        SIM_HALF_B_GAIN_PCT = a.sim_gain_pct
    for f in ("identity", "sim_activity"):
        if getattr(a, f) and not Path(getattr(a, f)).exists():
            setattr(a, f, "")
    out = {}
    if a.kind in ("smoke", "both"):
        out["smoke"] = smoke(a); show(out["smoke"])
    if a.kind in ("pilot", "both"):
        out["pilot"] = pilot(a); show(out["pilot"])
    out["pensieve"] = pensieve(a)
    print("== Pensieve browser check (descriptive):", json.dumps(out["pensieve"], default=float)[:3000])
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
