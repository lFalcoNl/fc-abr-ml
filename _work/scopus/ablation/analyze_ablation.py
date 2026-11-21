#!/usr/bin/env python3
"""Scopus Ф4 — architecture-ablation analysis.

advanced_full (model + hand-tuned causal safety-and-capture layer)
    vs
advanced_model_only (SAME baked model, safety layer bypassed)

The QoE definition is NOT redefined here: `linear_qoe`, MU_PRIMARY (=R_max=16)
and MU_SENS (=4.3) are imported from the committed scorer
`scripts/score_linear_qoe.py`, so the metric is byte-identical to the one that
produced the paper's numbers. (The scorer's *CLI* cannot do this comparison:
it classifies advanced_model_only as an ML variant and excludes it from the
baseline set, so it would report "no classic baselines found". Only the metric
is reused.)

Sign convention throughout: delta = full - model_only, i.e. the contribution
attributed to the causal safety layer. Positive => the layer helps.

Usage:
    .venv-ml/bin/python3 _work/scopus/ablation/analyze_ablation.py \
        _work/scopus/ablation/results --json out.json --md out.md
"""
import json, glob, os, sys, argparse, statistics
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from score_linear_qoe import linear_qoe, MU_PRIMARY, MU_SENS  # committed metric

import numpy as np
from scipy import stats

FULL, ONLY = "advanced_full", "advanced_model_only"
PROFILE_ORDER = [
    "stable_wifi_easy", "office_wifi_easy", "home_evening_mild_congestion",
    "fake_recovery_mobile", "lte_5g_handover", "wifi_roam_congested_ap",
    "dsl_crosstalk_retrain", "stadium_congestion_collapse",
    "starlink_obstruction_cluster", "train_tunnel_fades",
]

# Difficulty tiers as declared by the suite's own trace metadata
# (benchmark_design "2_easy_4_medium_4_hard_predictive_advantage").
TIER = {
    "stable_wifi_easy": "easy", "office_wifi_easy": "easy",
    "home_evening_mild_congestion": "medium", "fake_recovery_mobile": "medium",
    "lte_5g_handover": "medium", "wifi_roam_congested_ap": "medium",
    "dsl_crosstalk_retrain": "hard", "stadium_congestion_collapse": "hard",
    "starlink_obstruction_cluster": "hard", "train_tunnel_fades": "hard",
}


def load(folder):
    """-> {(profile, seed, algo): session dict}"""
    out = {}
    for f in sorted(glob.glob(os.path.join(folder, "*.json"))):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        m, s, res = d.get("metadata", {}), d.get("summary", {}), d.get("results")
        algo = m.get("algo") or m.get("algorithm")
        prof, seed = m.get("profile"), m.get("seed")
        if not (algo and prof and res) or seed is None:
            continue
        stall = s.get("stall_seconds", 0) or 0
        out[(prof, int(seed), algo)] = {
            "qoe_primary": linear_qoe(res, stall, MU_PRIMARY),
            "qoe_sens": linear_qoe(res, stall, MU_SENS),
            "stall_s": stall,
            "stall_events": s.get("total_stalls", 0) or 0,
            "bitrate_mbps": (s.get("mean_bitrate", 0) or 0) / 1000.0,
            "switches": s.get("switches", 0) or 0,
            "v9": s.get("qoe_0_100_v9_survival"),
            "trace_hash": m.get("trace_hash"),
            "file": os.path.basename(f),
        }
    return out


def check_traces(pairs, frozen_dirs):
    """Both arms of a cell must replay the SAME trace, and (where the frozen
    paper evidence covers the cell) the SAME trace the publication run used.
    The generator is seeded and deterministic, so any mismatch would mean the
    comparison is not paired and must invalidate the run."""
    same_arm = sum(1 for (_, _, f, o) in pairs if f["trace_hash"] == o["trace_hash"])
    mismatched = [(p, s) for (p, s, f, o) in pairs if f["trace_hash"] != o["trace_hash"]]
    frozen_hash = {}
    for folder in frozen_dirs:
        for fp in glob.glob(os.path.join(folder, "R1_advanced_full_*.json")):
            try:
                m = json.load(open(fp)).get("metadata", {})
            except Exception:
                continue
            if m.get("profile") and m.get("seed") is not None:
                frozen_hash[(m["profile"], int(m["seed"]))] = m.get("trace_hash")
    checked = [(p, s) for (p, s, f, o) in pairs if (p, s) in frozen_hash]
    vs_frozen_ok = sum(1 for (p, s, f, o) in pairs
                       if (p, s) in frozen_hash and f["trace_hash"] == frozen_hash[(p, s)])
    return {
        "cells": len(pairs),
        "both_arms_same_trace": same_arm,
        "arm_mismatches": mismatched,
        "cells_comparable_to_frozen": len(checked),
        "trace_matches_frozen_run": vs_frozen_ok,
    }


def wilcoxon(a, b):
    """Paired Wilcoxon signed-rank, a vs b. Returns (stat, p, n_nonzero)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = a - b
    nz = int(np.count_nonzero(d))
    if nz == 0:
        return None, 1.0, 0
    try:
        st, p = stats.wilcoxon(a, b, zero_method="wilcox", alternative="two-sided")
        return float(st), float(p), nz
    except Exception:
        return None, float("nan"), nz


def bh_fdr(pvals):
    """Benjamini-Hochberg adjusted p-values, order preserved."""
    p = np.asarray(pvals, float)
    n = len(p)
    if n == 0:
        return []
    order = np.argsort(p)
    adj = np.empty(n, float)
    prev = 1.0
    for rank, idx in enumerate(reversed(order), start=1):
        i = n - rank + 1                      # descending rank
        prev = min(prev, p[idx] * n / i)
        adj[idx] = prev
    return [float(x) for x in adj]


def boot_ci(d, iters=10000, seed=12345):
    """Percentile bootstrap CI of the mean of paired differences."""
    d = np.asarray(d, float)
    if len(d) == 0:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    means = rng.choice(d, size=(iters, len(d)), replace=True).mean(axis=1)
    return (float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results_dir")
    ap.add_argument("--json", default="")
    ap.add_argument("--md", default="")
    a = ap.parse_args()

    data = load(a.results_dir)
    profiles = [p for p in PROFILE_ORDER if any(k[0] == p for k in data)]
    profiles += sorted({k[0] for k in data} - set(profiles))
    seeds = sorted({k[1] for k in data})

    # ---- paired sessions (a cell counts only if BOTH arms ran) ----
    pairs = []
    for p in profiles:
        for s in seeds:
            f, o = data.get((p, s, FULL)), data.get((p, s, ONLY))
            if f and o:
                pairs.append((p, s, f, o))
    if not pairs:
        print("no paired sessions found", file=sys.stderr)
        sys.exit(1)

    tv = check_traces(pairs, [os.path.join(ROOT, "backend", "heldout_isolated"),
                              os.path.join(ROOT, "backend", "heldout_isolated_ext")])

    rep = {
        "source": os.path.abspath(a.results_dir),
        "trace_verification": tv,
        "metric": "linear_qoe (Yin'15 / Mao'17), imported from scripts/score_linear_qoe.py",
        "mu_primary": MU_PRIMARY, "mu_sens": MU_SENS,
        "sign_convention": "delta = advanced_full - advanced_model_only (contribution of the causal safety layer)",
        "n_paired_sessions": len(pairs),
        "seeds": seeds, "profiles": profiles,
        "scenarios": [], "aggregate": {}, "statistics": {},
    }

    # ---- per-scenario ----
    per_scen_p_prim, per_scen_p_sens, scen_names = [], [], []
    for p in profiles:
        rows = [(f, o) for (pp, s, f, o) in pairs if pp == p]
        if not rows:
            continue
        F = [r[0] for r in rows]
        O = [r[1] for r in rows]

        def m(rs, k):
            return statistics.mean(x[k] for x in rs)

        _, pp_prim, _ = wilcoxon([x["qoe_primary"] for x in F], [x["qoe_primary"] for x in O])
        _, pp_sens, _ = wilcoxon([x["qoe_sens"] for x in F], [x["qoe_sens"] for x in O])
        per_scen_p_prim.append(pp_prim)
        per_scen_p_sens.append(pp_sens)
        scen_names.append(p)

        rep["scenarios"].append({
            "profile": p, "n_seeds": len(rows),
            "full": {k: round(m(F, k), 3) for k in
                     ("qoe_primary", "qoe_sens", "stall_s", "stall_events", "bitrate_mbps", "switches")},
            "model_only": {k: round(m(O, k), 3) for k in
                           ("qoe_primary", "qoe_sens", "stall_s", "stall_events", "bitrate_mbps", "switches")},
            "delta_primary": round(m(F, "qoe_primary") - m(O, "qoe_primary"), 3),
            "delta_sens": round(m(F, "qoe_sens") - m(O, "qoe_sens"), 3),
            "delta_stall_s": round(m(F, "stall_s") - m(O, "stall_s"), 3),
            "delta_stall_events": round(m(F, "stall_events") - m(O, "stall_events"), 3),
            "p_primary": pp_prim, "p_sens": pp_sens,
        })

    for key, plist in (("q_primary", per_scen_p_prim), ("q_sens", per_scen_p_sens)):
        for row, q in zip(rep["scenarios"], bh_fdr(plist)):
            row[key] = q

    # ---- aggregate over all paired sessions ----
    Fs = [f for (_, _, f, _) in pairs]
    Os = [o for (_, _, _, o) in pairs]
    agg = {}
    for k in ("qoe_primary", "qoe_sens", "stall_s", "stall_events", "bitrate_mbps", "switches"):
        agg[f"full_{k}"] = round(statistics.mean(x[k] for x in Fs), 4)
        agg[f"model_only_{k}"] = round(statistics.mean(x[k] for x in Os), 4)
        agg[f"delta_{k}"] = round(agg[f"full_{k}"] - agg[f"model_only_{k}"], 4)
    agg["full_total_stall_s"] = round(sum(x["stall_s"] for x in Fs), 2)
    agg["model_only_total_stall_s"] = round(sum(x["stall_s"] for x in Os), 2)
    agg["full_total_stall_events"] = int(sum(x["stall_events"] for x in Fs))
    agg["model_only_total_stall_events"] = int(sum(x["stall_events"] for x in Os))
    agg["sessions_with_stall_full"] = int(sum(1 for x in Fs if x["stall_s"] > 0))
    agg["sessions_with_stall_model_only"] = int(sum(1 for x in Os if x["stall_s"] > 0))
    agg["scenario_wins_full_primary"] = int(sum(1 for r in rep["scenarios"] if r["delta_primary"] > 0))
    agg["scenario_wins_full_sens"] = int(sum(1 for r in rep["scenarios"] if r["delta_sens"] > 0))
    agg["session_wins_full_primary"] = int(sum(1 for f, o in zip(Fs, Os) if f["qoe_primary"] > o["qoe_primary"]))
    agg["session_wins_full_sens"] = int(sum(1 for f, o in zip(Fs, Os) if f["qoe_sens"] > o["qoe_sens"]))
    rep["aggregate"] = agg

    # ---- statistics ----
    st = {}
    for k, lab in (("qoe_primary", "mu=R_max"), ("qoe_sens", "mu=4.3"),
                   ("stall_s", "stall seconds"), ("stall_events", "stall events"),
                   ("bitrate_mbps", "mean bitrate")):
        x = [f[k] for f in Fs]
        y = [o[k] for o in Os]
        s_, p_, nz = wilcoxon(x, y)
        d = [xi - yi for xi, yi in zip(x, y)]
        lo, hi = boot_ci(d)
        st[f"session_level_{k}"] = {
            "label": lab, "n": len(d), "n_nonzero": nz,
            "mean_delta": round(float(np.mean(d)), 4),
            "median_delta": round(float(np.median(d)), 4),
            "ci95_mean_delta": [round(lo, 4), round(hi, 4)],
            "wilcoxon_p": p_,
        }
    # cluster-robust: one observation per scenario (guards the within-scenario
    # clustering that the audit flagged as p-value inflation)
    for k in ("qoe_primary", "qoe_sens", "stall_s"):
        xs = [r["full"][k] for r in rep["scenarios"]]
        ys = [r["model_only"][k] for r in rep["scenarios"]]
        s_, p_, nz = wilcoxon(xs, ys)
        d = [xi - yi for xi, yi in zip(xs, ys)]
        st[f"cluster_robust_{k}"] = {
            "n_scenarios": len(d), "n_nonzero": nz,
            "mean_delta": round(float(np.mean(d)), 4),
            "wilcoxon_p": p_,
        }
    rep["statistics"] = st

    # ---- per-difficulty-tier breakdown ----
    # The suite is designed 2 easy / 4 medium / 4 hard. The safety layer's
    # cost (quality it forgoes) and its benefit (stalls it prevents) are
    # expected to load on DIFFERENT tiers, so a pooled mean can hide both.
    tiers = {}
    for t in ("easy", "medium", "hard"):
        sel = [(f, o) for (p, s, f, o) in pairs if TIER.get(p) == t]
        if not sel:
            continue
        F_, O_ = [x[0] for x in sel], [x[1] for x in sel]
        _, p_prim, _ = wilcoxon([x["qoe_primary"] for x in F_], [x["qoe_primary"] for x in O_])
        _, p_stall, _ = wilcoxon([x["stall_s"] for x in F_], [x["stall_s"] for x in O_])
        tiers[t] = {
            "n_sessions": len(sel),
            "full_qoe_primary": round(statistics.mean(x["qoe_primary"] for x in F_), 3),
            "model_only_qoe_primary": round(statistics.mean(x["qoe_primary"] for x in O_), 3),
            "delta_qoe_primary": round(statistics.mean(x["qoe_primary"] for x in F_)
                                       - statistics.mean(x["qoe_primary"] for x in O_), 3),
            "full_qoe_sens": round(statistics.mean(x["qoe_sens"] for x in F_), 3),
            "model_only_qoe_sens": round(statistics.mean(x["qoe_sens"] for x in O_), 3),
            "delta_qoe_sens": round(statistics.mean(x["qoe_sens"] for x in F_)
                                    - statistics.mean(x["qoe_sens"] for x in O_), 3),
            "full_total_stall_s": round(sum(x["stall_s"] for x in F_), 2),
            "model_only_total_stall_s": round(sum(x["stall_s"] for x in O_), 2),
            "full_total_stall_events": int(sum(x["stall_events"] for x in F_)),
            "model_only_total_stall_events": int(sum(x["stall_events"] for x in O_)),
            "wilcoxon_p_qoe_primary": p_prim,
            "wilcoxon_p_stall": p_stall,
        }
    rep["tiers"] = tiers

    # ---- print ----
    print(f"\nARCHITECTURE ABLATION — {len(pairs)} paired sessions "
          f"({len(rep['scenarios'])} scenarios x {len(seeds)} seeds: {seeds})")
    print(f"metric: linear QoE (committed scorer), mu_primary={MU_PRIMARY}, mu_sens={MU_SENS}")
    print(f"delta = full - model_only  (positive => causal safety layer helps)")
    print(f"trace check: both arms same trace {tv['both_arms_same_trace']}/{tv['cells']} | "
          f"identical to frozen publication trace {tv['trace_matches_frozen_run']}/{tv['cells_comparable_to_frozen']}"
          + (f"  !! MISMATCHES: {tv['arm_mismatches']}" if tv["arm_mismatches"] else "") + "\n")
    hdr = (f"{'scenario':<32}{'full@Rmax':>10}{'only@Rmax':>10}{'Δ':>8}"
           f"{'full@4.3':>10}{'only@4.3':>10}{'Δ':>8}{'fullStall':>10}{'onlyStall':>10}")
    print(hdr); print("-" * len(hdr))
    for r in rep["scenarios"]:
        print(f"{r['profile']:<32}{r['full']['qoe_primary']:>10.2f}{r['model_only']['qoe_primary']:>10.2f}"
              f"{r['delta_primary']:>+8.2f}{r['full']['qoe_sens']:>10.2f}{r['model_only']['qoe_sens']:>10.2f}"
              f"{r['delta_sens']:>+8.2f}{r['full']['stall_s']:>10.2f}{r['model_only']['stall_s']:>10.2f}")
    print("-" * len(hdr))
    print(f"{'MEAN':<32}{agg['full_qoe_primary']:>10.2f}{agg['model_only_qoe_primary']:>10.2f}"
          f"{agg['delta_qoe_primary']:>+8.2f}{agg['full_qoe_sens']:>10.2f}{agg['model_only_qoe_sens']:>10.2f}"
          f"{agg['delta_qoe_sens']:>+8.2f}{agg['full_stall_s']:>10.2f}{agg['model_only_stall_s']:>10.2f}")
    if tiers:
        print("\nper-difficulty tier (delta = full - model_only):")
        print(f"  {'tier':<8}{'n':>5}{'full@Rmax':>11}{'only@Rmax':>11}{'Δ':>9}"
              f"{'fullStall':>11}{'onlyStall':>11}{'p(QoE)':>10}{'p(stall)':>10}")
        for t, v in tiers.items():
            print(f"  {t:<8}{v['n_sessions']:>5}{v['full_qoe_primary']:>11.2f}"
                  f"{v['model_only_qoe_primary']:>11.2f}{v['delta_qoe_primary']:>+9.2f}"
                  f"{v['full_total_stall_s']:>11.2f}{v['model_only_total_stall_s']:>11.2f}"
                  f"{v['wilcoxon_p_qoe_primary']:>10.3g}{v['wilcoxon_p_stall']:>10.3g}")

    print(f"\ntotal stall seconds : full {agg['full_total_stall_s']}  vs  model_only {agg['model_only_total_stall_s']}")
    print(f"total stall events  : full {agg['full_total_stall_events']}  vs  model_only {agg['model_only_total_stall_events']}")
    print(f"sessions with >=1 stall: full {agg['sessions_with_stall_full']}/{len(pairs)}  "
          f"model_only {agg['sessions_with_stall_model_only']}/{len(pairs)}")
    print(f"mean bitrate (Mb/s) : full {agg['full_bitrate_mbps']}  vs  model_only {agg['model_only_bitrate_mbps']}")
    print("\nsession-level paired Wilcoxon:")
    for k, v in st.items():
        if k.startswith("session_level_"):
            print(f"  {k[14:]:<14} mean Δ {v['mean_delta']:+.3f} "
                  f"CI95 [{v['ci95_mean_delta'][0]:+.3f}, {v['ci95_mean_delta'][1]:+.3f}]  p={v['wilcoxon_p']:.3g}  (n={v['n']})")
    print("cluster-robust (per-scenario means, n=%d):" % len(rep["scenarios"]))
    for k, v in st.items():
        if k.startswith("cluster_robust_"):
            print(f"  {k[15:]:<14} mean Δ {v['mean_delta']:+.3f}  p={v['wilcoxon_p']:.3g}")

    if a.json:
        json.dump(rep, open(a.json, "w"), indent=2)
        print(f"\nwritten {a.json}")
    if a.md:
        with open(a.md, "w") as fh:
            fh.write("| scenario | full @Rmax | only @Rmax | Δ | full @4.3 | only @4.3 | Δ | full stall s | only stall s | full ev | only ev | p(Rmax) | q(BH) |\n")
            fh.write("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|\n")
            for r in rep["scenarios"]:
                fh.write(f"| {r['profile']} | {r['full']['qoe_primary']:.2f} | {r['model_only']['qoe_primary']:.2f} | "
                         f"{r['delta_primary']:+.2f} | {r['full']['qoe_sens']:.2f} | {r['model_only']['qoe_sens']:.2f} | "
                         f"{r['delta_sens']:+.2f} | {r['full']['stall_s']:.2f} | {r['model_only']['stall_s']:.2f} | "
                         f"{r['full']['stall_events']:.2f} | {r['model_only']['stall_events']:.2f} | "
                         f"{r['p_primary']:.3g} | {r.get('q_primary', float('nan')):.3g} |\n")
            fh.write(f"| **MEAN** | **{agg['full_qoe_primary']:.2f}** | **{agg['model_only_qoe_primary']:.2f}** | "
                     f"**{agg['delta_qoe_primary']:+.2f}** | **{agg['full_qoe_sens']:.2f}** | **{agg['model_only_qoe_sens']:.2f}** | "
                     f"**{agg['delta_qoe_sens']:+.2f}** | **{agg['full_stall_s']:.2f}** | **{agg['model_only_stall_s']:.2f}** | "
                     f"**{agg['full_stall_events']:.2f}** | **{agg['model_only_stall_events']:.2f}** | | |\n")
        print(f"written {a.md}")


if __name__ == "__main__":
    main()
