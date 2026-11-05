"""Score the screen: every ML variant against the 4 comparators with analysis14's default_tests (12 primaries, Holm), pooled 50/50 slow/normal
(equal counts), cluster bootstrap by recording, B=2000.  analysis14 is taken from git (origin/main) and its sha256 must equal HASHES14.json
(gate14/score_gate14.load_analysis).  Secondary rule (as score_gate14, extended to regimes and tails, startup excluded): a comparator is
significantly better iff the 95% cluster-bootstrap CI of the ML advantage lies entirely below 0, in a pooled secondary metric, in a regime
(slow / normal) x metric cell (primary + secondary metrics), or in the stall-duration p90/p99/max tails.  analysis14.gate() (Holm over the whole
family, one-sided) is reported next to it as the informational cross-check.
  python3 -I score_screen.py [--b 2000] [--only KEY,...] [--list screen|sel|conf|PATH] [--calibrated off|on|both]
      -> results/SCREEN.json (+ rows gzipped: results/rows_screen.jsonl.gz), SCREEN.md   (default list "screen"; rows in runs/*.jsonl + results/rows)
      -> results/<list>/SCREEN[_cal].json                                               (list sel/conf; rows in runs/<list>/*.jsonl)

--calibrated (browser-calibrated COMPARATOR levels; the ML rows are never touched).  sim15 under-reads the native dash.js arms' slow-window stalls
(VALIDATION.md: BOLA browser slow rebuffer .0114 vs sim15 4.7.4 port +qc .0063).  For each comparator and stratum the ratio r = browser / sim15 of the
mean rebuffer_ratio (and of mean stall_count) is taken from sim15/results/VALIDATION.json in the configuration we screen with (replacement on, 4.7.4 port
for dashjs_*, qc 0.36: key dj14_sim15_qc for dashjs, sim15_qc for robustmpc/fugu), 466 browser windows (slow n=127, normal n=339).  Every per-window
rebuffer_ratio, stall_duration_s, stall_s and worst_stall_s of that comparator in that stratum is multiplied by r_rebuffer, stall_count by r_stall_count,
and the Yin QoE terms are re-charged for the extra stall seconds (yin_qoe_bitrate/yin_qoe: -3000 kbps per s, yin_qoe_vmaf: -100 per s, divided by
n_segments, as sim14/metrics_pinned/yin_qoe.py).  NORMAL stratum: browser/sim ratios are not estimable (sim15 mean is ~0; e.g. throughput 0.00025 vs 0.0000)
-> r = 1 (no change).  VMAF, bitrate, switches are NOT recalibrated (VALIDATION.json holds no browser value of them).  The scaling is a MEAN ratio applied
per window: it keeps zero-stall windows at zero and so changes the level, not the share of stalled windows.
Selection statistic (always written): per variant the one-sided z of each of the 12 primaries = (advantage [+ margin for the 2 NI tests]) / se, se =
(ci95_hi - ci95_lo) / (2 x 1.96) of the cluster bootstrap CI (analysis14 does not return the bootstrap sd); min_z = min over the 12.  Gates (sim15 gates table
of PANEL_ML_WIN_PLAN): slow rebuffer <= 0.5 x ThroughputRule slow rebuffer (same mode); slow up-switches <= 3.0; normal VMAF >= sw15 - 0.05; slow VMAF >= sw15 - 0.3
(sw15 = c0_gnone_q0, same list); per-burst P(stall) <= 0.06 is NOT computable from the rows (no stall-to-burst attribution in 'st'): the proxy column
slow_stalls_per_episode = mean stall_count / mean replacement episodes is reported, ungated.
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(W3 / "gate14"), str(HERE)]
import score_gate14 as SG  # noqa: E402

ARM_MAP = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
COMPS = list(ARM_MAP)
SEC_EXCLUDED = ("startup_time_s",)
OUT = HERE / "results"


TAGS: set = set()
ROWS_V2 = None      # set by --v2: rows from runs/<list>_v2 (v2 rows: m = onscreen_tw, alt = deltas of the two sensitivities)
SCORING = "onscreen_tw"


def load_rows(list_name="screen"):
    by = defaultdict(dict)
    if ROWS_V2:
        import screen as S_
        files = sorted((HERE / "runs" / ROWS_V2).glob("*.jsonl"))
        for f in files:
            for l in f.read_text().splitlines():
                if l.strip():
                    r = S_.mode_rows(json.loads(l), SCORING)
                    TAGS.add(r.get("metrics", "sim14-pins(52751f7e)"))
                    by[r["i"]][r["key"]] = r
        return by
    files = (sorted((OUT / "rows").glob("shard*.jsonl")) + sorted((HERE / "runs").glob("*.jsonl")) if list_name == "screen"
             else sorted((HERE / "runs" / list_name).glob("*.jsonl")))
    for f in files:
        for l in f.read_text().splitlines():
            if l.strip():
                r = json.loads(l)
                by[r["i"]][r["key"]] = r
    return by


def mean_of(rows, f):
    v = [f(r) for r in rows]
    return float(np.mean(v)) if v else None


def summarize(rows_by_key):
    out = {}
    for key, rs in rows_by_key.items():
        d = {}
        for strat in ("slow", "normal", "all"):
            sub = [r for r in rs if strat == "all" or r["stratum"] == strat]
            d[strat] = {"n": len(sub), "rebuffer_ratio": mean_of(sub, lambda r: r["m"]["rebuffer_ratio"]),
                        "stall_duration_s": mean_of(sub, lambda r: r["m"]["stall_duration_s"]),
                        "vmaf_mean": mean_of(sub, lambda r: r["m"]["vmaf_mean"]), "yin_qoe_bitrate": mean_of(sub, lambda r: r["m"]["yin_qoe_bitrate"]),
                        "bitrate_kbps": mean_of(sub, lambda r: r["m"]["delivered_bitrate_kbps"]),
                        "redownloads_per_session": mean_of(sub, lambda r: r["st"]["redo_requests"]),
                        "redo_mb_per_session": mean_of(sub, lambda r: r["st"]["redo_bytes"] / 1e6),
                        "upswitches_per_session": mean_of(sub, lambda r: r["st"]["upswitches"]),
                        "switch_count": mean_of(sub, lambda r: r["m"]["switch_count"]),
                        "abandons_per_session": mean_of(sub, lambda r: r["st"]["abandons"]),
                        "stall_count": mean_of(sub, lambda r: r["m"]["stall_count"]), "episodes_per_session": mean_of(sub, lambda r: r["st"].get("episodes", 0)),
                        "stall_count_per_episode": (mean_of(sub, lambda r: r["m"]["stall_count"]) / mean_of(sub, lambda r: r["st"].get("episodes", 0))
                                                    if sub and mean_of(sub, lambda r: r["st"].get("episodes", 0)) else None)}
        out[key] = d
    return out


VALIDATION = W3 / "sim15" / "results" / "VALIDATION.json"
CAL_KEY = {"dashjs_throughput": "dj14_sim15_qc", "dashjs_bola": "dj14_sim15_qc", "released_robustmpc": "sim15_qc", "released_fugu": "sim15_qc"}


def browser_ratios():
    """{comparator: {stratum: {"rebuffer": r, "stall_count": r, "browser": {...}, "sim": {...}, "n": n}}}; normal stratum r = 1 (not estimable)."""
    d = json.loads(VALIDATION.read_text())
    out = {}
    for c, k in CAL_KEY.items():
        out[c] = {}
        for g in ("slow", "normal"):
            a = d["groups"][g]["arms"][c]
            b, sm = a["browser"], a[k]["value"]
            rr = b["rebuffer_ratio"] / sm["rebuffer_ratio"] if g == "slow" else 1.0
            rc = b["stall_count"] / sm["stall_count"] if g == "slow" else 1.0
            out[c][g] = {"rebuffer": rr, "stall_count": rc, "n": a["n"], "browser_rebuffer": b["rebuffer_ratio"], "sim_rebuffer": sm["rebuffer_ratio"],
                         "browser_stall_count": b["stall_count"], "sim_stall_count": sm["stall_count"], "applied": g == "slow",
                         "raw_ratio_rebuffer": b["rebuffer_ratio"] / sm["rebuffer_ratio"] if sm["rebuffer_ratio"] > 0 else None}
    return out


def calibrate_row(r, rat):
    """Copy of a comparator row with stall metrics scaled by the stratum ratio and Yin QoE re-charged; see module docstring."""
    x = rat[r["stratum"]]
    rr, rc = x["rebuffer"], x["stall_count"]
    if rr == 1.0 and rc == 1.0:
        return r
    m = json.loads(json.dumps(r["m"]))
    extra = (m["stall_duration_s"] or 0.0) * (rr - 1.0)
    n = m.get("n_segments") or 1.0
    for k in ("rebuffer_ratio", "stall_duration_s", "stall_s", "worst_stall_s"):
        if m.get(k) is not None:
            m[k] *= rr
    if m.get("stall_count") is not None:
        m["stall_count"] *= rc
    for k, mu in (("yin_qoe_bitrate", 3000.0), ("yin_qoe", 3000.0), ("yin_qoe_vmaf", 100.0)):
        if m.get(k) is not None:
            m[k] -= mu * extra / n
    p = m.get("primary")
    if isinstance(p, dict):
        if p.get("rebuffer_ratio") is not None:
            p["rebuffer_ratio"] *= rr
        if p.get("yin_qoe_bitrate") is not None:
            p["yin_qoe_bitrate"] -= 3000.0 * extra / n
    return {**r, "m": m}


def z_stats(prim):
    """One-sided z per primary = (advantage + margin) / se, se from the 95% bootstrap CI width.  Returns ({comp:metric: z}, min_z)."""
    z = {}
    for t in prim:
        se = (t["ci95"][1] - t["ci95"][0]) / (2 * 1.959964)
        mg = float(t.get("margin", 0.001 if t["type"] == "ni" else 0.0))   # the family's own NI margin (VMAF vs fugu: 1.0)
        z[f"{t['comparator']}:{t['metric']}"] = (t["advantage"] + mg) / se if se > 0 else float("inf")
    return z, min(z.values())


def gates_of(key, summ, base):
    s, n = summ[key]["slow"], summ[key]["normal"]
    thr = summ["dashjs_throughput"]["slow"]["rebuffer_ratio"]
    ep = None
    return {"slow_rebuffer": s["rebuffer_ratio"], "thr_slow_rebuffer": thr, "slow_rebuffer_le_half_thr": bool(s["rebuffer_ratio"] <= 0.5 * thr),
            "slow_upswitches": s["upswitches_per_session"], "slow_upswitches_le_3": bool(s["upswitches_per_session"] <= 3.0),
            "normal_vmaf_delta_vs_sw15": n["vmaf_mean"] - summ[base]["normal"]["vmaf_mean"],
            "normal_vmaf_ok": bool(n["vmaf_mean"] >= summ[base]["normal"]["vmaf_mean"] - 0.05),
            "slow_vmaf_delta_vs_sw15": s["vmaf_mean"] - summ[base]["slow"]["vmaf_mean"],
            "slow_vmaf_ok": bool(s["vmaf_mean"] >= summ[base]["slow"]["vmaf_mean"] - 0.3),
            "p_stall_per_burst": None, "slow_stalls_per_episode_proxy": s.get("stall_count_per_episode"), "_ep": ep}


def losses_of(A, res):
    """Cells where a comparator is significantly better (95% CI of the ML advantage entirely < 0), startup excluded."""
    sec = res["secondary"]
    pooled, regime, tail = [], [], []
    for m in A.SECONDARY:
        if m in SEC_EXCLUDED or sec["metrics"][m].get("missing"):
            continue
        for c, adv in sec["metrics"][m]["ml_advantage"].items():
            if adv is not None and adv["ci95"][1] < 0:
                pooled.append({"metric": m, "comparator": c, "adv": adv["mean"], "ci95": adv["ci95"]})
    for g, e in sec["regimes"].items():
        for m in (*A.PRIMARY, *A.SECONDARY):
            if m in SEC_EXCLUDED or e["metrics"][m].get("missing"):
                continue
            for c, adv in e["metrics"][m]["ml_advantage"].items():
                if adv is not None and adv["ci95"][1] < 0:
                    regime.append({"regime": g, "metric": m, "comparator": c, "adv": adv["mean"], "ci95": adv["ci95"]})
    for m, q in A.TAILS:
        if m in SEC_EXCLUDED:
            continue
        k = A._tail_key(m, q)
        for c, adv in sec["tails"][k]["ml_advantage"].items():
            if adv is not None and adv["ci95"][1] < 0:
                tail.append({"tail": k, "comparator": c, "adv": adv["value"], "ci95": adv["ci95"]})
    return pooled, regime, tail


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--b", type=int, default=2000)
    ap.add_argument("--only", default=None)
    ap.add_argument("--seed", type=int, default=14050)
    ap.add_argument("--list", default="screen")
    ap.add_argument("--rows", default=None, help="v2 rows dir under runs/ (e.g. sel_v2); outputs go to results/<rows>/")
    ap.add_argument("--scoring", default="onscreen_primary", choices=("onscreen_primary", "onscreen_tw", "last_download", "strict_in_time"),
                    help="onscreen_primary = audit-1 V4 rule (rows rescored by rescore_v4.py); the others are sensitivities")
    ap.add_argument("--calibrated", default="off", choices=("off", "on", "both", "sym", "rawsym"),
                    help="sym (audit-1 V2): every arm incl. the ML scaled by its own browser/sim slow ratio (v1bola/results/SYM_CAL.json; BOLA = fixed port); rawsym = off + sym")
    a = ap.parse_args()
    import screen as S
    S.set_list(a.list)
    lname = S.LIST_NAME
    global ROWS_V2, SCORING
    ROWS_V2, SCORING = a.rows, a.scoring
    odir = OUT if lname == "screen" else OUT / lname
    if a.rows:
        odir = OUT / a.rows
    tag = "" if a.scoring == "onscreen_primary" else "_" + a.scoring
    odir.mkdir(parents=True, exist_ok=True)
    A, a_sha = SG.load_analysis("origin/main", OUT)
    by = load_rows(lname)
    S.VARIANTS.update({v["name"]: v["levers"] for v in json.loads((HERE / "variants15.json").read_text())["variants"]})
    present = defaultdict(int)
    for d_ in by.values():
        for k_ in d_:
            present[k_] += 1
    nwin = max(present[c] for c in S.COMPARATORS)
    S.VARIANTS = {k: v for k, v in S.VARIANTS.items() if present[k] == nwin}          # only variants finished on every window
    keys = list(S.VARIANTS) + S.COMPARATORS
    full = {i: d for i, d in by.items() if all(k in d for k in keys)}
    print(f"{len(full)} complete windows of {len(by)} seen", flush=True)
    wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
    nslow = sum(1 for i in full if wins[i]["stratum"] == "slow")
    rat = browser_ratios()
    modes = {"both": ("off", "on"), "rawsym": ("off", "sym")}.get(a.calibrated, (a.calibrated,))
    for mode in modes:
        cal = mode in ("on", "sym")
        if mode == "sym":
            sc = json.loads((W3 / "v1bola" / "results" / "SYM_CAL.json").read_text())
            rat = {k: {"slow": {"rebuffer": v["slow"], "stall_count": v["slow"]}, "normal": {"rebuffer": 1.0, "stall_count": 1.0}} for k, v in sc.items()}
            rat_ml = rat.pop("ml")
            row_of = lambda i, k: calibrate_row(full[i][k], rat[k] if k in rat else rat_ml)  # noqa: E731
        else:
            rat = browser_ratios()
            row_of = lambda i, k: calibrate_row(full[i][k], rat[k]) if (cal and k in rat) else full[i][k]  # noqa: E731
        rows_by_key = {k: [row_of(i, k) for i in sorted(full)] for k in keys}
        summ = summarize(rows_by_key)
        comp_rows = []
        for i in sorted(full):
            for c in COMPS:
                r = row_of(i, c)
                comp_rows.append({"i": i, "name": r["name"], "arm": ARM_MAP[c], "score": r["m"], "stratum": r["stratum"], "regime": r["stratum"]})
        res_all, t0 = {}, time.time()
        for key in (a.only.split(",") if a.only else list(S.VARIANTS)):
            mlr = (lambda i: row_of(i, key)) if mode == "sym" else (lambda i: full[i][key])  # noqa: E731
            ml_rows = [{"i": i, "name": full[i][key]["name"], "arm": "ml", "score": mlr(i)["m"], "stratum": full[i][key]["stratum"],
                        "regime": full[i][key]["stratum"]} for i in sorted(full)]
            res = A.analyse(ml_rows + comp_rows, seed=a.seed, b=a.b, tests=A.default_tests())
            pooled, regime, tail = losses_of(A, res)
            prim = [{"comparator": t["comparator"], "metric": t["metric"], "type": t["type"], "reject": bool(t["reject"]),
                     **{k: t[k] for k in ("p_holm", "estimate", "ci95", "mean", "advantage", "margin") if k in t}} for t in res["primary"]]
            zs, min_z = z_stats(prim)
            gt = gates_of(key, summ, "c0_gnone_q0") if "c0_gnone_q0" in summ else None
            res_all[key] = {"levers": S.VARIANTS[key], "primary_passed": res["passed"], "primary_of": res["of"], "primary": prim,
                            "z": zs, "min_z": min_z, "gates": gt,
                            "secondary_pooled_losses": pooled, "secondary_regime_losses": regime, "secondary_tail_losses": tail,
                            "n_secondary_violations": len(pooled) + len(regime) + len(tail),
                            "holm_gate_crosscheck": {"pass": res["gate"]["pass"], "n_violations": res["gate"]["n_violations"],
                                                     "family_size": res["gate"]["family_size"], "violations": res["gate"]["violations"]},
                            "n_windows": res["n_windows"], "n_recordings": res["n_recordings"], "means": summ[key]}
            print(f"[{mode}] {key}: {res['passed']}/{res['of']} primaries, min_z {min_z:.2f}, secondary violations {res_all[key]['n_secondary_violations']} "
                  f"({len(pooled)}p/{len(regime)}r/{len(tail)}t)  [{time.time() - t0:.0f}s]", flush=True)
        doc = {"analysis14_sha256": a_sha, "analysis14_ref": "origin/main", "B": a.b, "seed": a.seed, "list": lname, "rows": a.rows, "scoring": a.scoring, "metrics": sorted(TAGS), "calibrated": cal,
               "calibration_mode": mode, "calibration_ratios": ({**rat, "ml": rat_ml} if mode == "sym" else rat) if cal else None, "n_windows": len(full), "n_slow": nslow, "n_normal": len(full) - nslow,
               "sim": "sim15 replacement ON, abandon block ON, dash.js 4.7.4 port, qc_delay_s 0.36 for all arms",
               "variants": res_all, "comparators": {c: summ[c] for c in COMPS}}
        sfx = tag + {"on": "_cal", "sym": "_sym"}.get(mode, "")
        (odir / f"SCREEN{sfx}.json").write_text(json.dumps(doc, indent=1))
        with gzip.open(odir / f"rows_screen{sfx}.jsonl.gz", "wt") as g:
            for k in keys:
                for r in rows_by_key[k]:
                    g.write(json.dumps(r) + "\n")
        print("wrote", odir / f"SCREEN{sfx}.json")


if __name__ == "__main__":
    main()
