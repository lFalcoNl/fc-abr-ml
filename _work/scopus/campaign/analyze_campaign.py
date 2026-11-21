#!/usr/bin/env python3
"""Scopus Ф3 — 5-controller held-out campaign analysis.

Roster (all run in the SAME pinned image adaptivemlstreaming-pensieve-runner):
    ewma_throughput, robust_mpc, bola_enhanced   (paper classic baselines)
    pensieve_trained                             (trained A2C Pensieve baseline)
    advanced_full                                (the proposed controller)

The QoE metric is NOT redefined here: `linear_qoe`, MU_PRIMARY (=R_max=16) and
MU_SENS (=4.3) are imported from the committed scorer scripts/score_linear_qoe.py,
byte-identical to the metric that produced the paper's numbers.

HEADLINE, reported exactly as the data says: advanced_full vs pensieve_trained.
Sign convention: delta = advanced_full - pensieve_trained. Positive => our
controller beats the trained Pensieve. If Pensieve wins anywhere or overall the
delta is negative there and it is printed plainly.

Usage:
    .venv-ml/bin/python3 _work/scopus/campaign/analyze_campaign.py \
        _work/scopus/campaign/results --json out.json --md out.md
"""
import json, glob, os, sys, argparse, statistics
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from score_linear_qoe import linear_qoe, MU_PRIMARY, MU_SENS  # committed metric

import numpy as np
from scipy import stats

ROSTER = ["ewma_throughput", "robust_mpc", "bola_enhanced", "pensieve_trained", "advanced_full"]
CLASSICS = ["ewma_throughput", "robust_mpc", "bola_enhanced"]
PROP, PEN = "advanced_full", "pensieve_trained"
LABEL = {"ewma_throughput": "EWMA", "robust_mpc": "RobustMPC",
         "bola_enhanced": "BOLA+tel", "pensieve_trained": "Pensieve",
         "advanced_full": "Proposed"}

PROFILE_ORDER = [
    "stable_wifi_easy", "office_wifi_easy", "home_evening_mild_congestion",
    "fake_recovery_mobile", "lte_5g_handover", "wifi_roam_congested_ap",
    "dsl_crosstalk_retrain", "stadium_congestion_collapse",
    "starlink_obstruction_cluster", "train_tunnel_fades",
]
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
        if f.endswith(".browser-log.json"):
            continue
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
            "trace_hash": m.get("trace_hash"),
            "file": os.path.basename(f),
        }
    return out


def wilcoxon(a, b):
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
    p = np.asarray(pvals, float)
    n = len(p)
    if n == 0:
        return []
    order = np.argsort(p)
    adj = np.empty(n, float)
    prev = 1.0
    for rank, idx in enumerate(reversed(order), start=1):
        i = n - rank + 1
        prev = min(prev, p[idx] * n / i)
        adj[idx] = prev
    return [float(x) for x in adj]


def boot_ci(d, iters=10000, seed=12345):
    d = np.asarray(d, float)
    if len(d) == 0:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    means = rng.choice(d, size=(iters, len(d)), replace=True).mean(axis=1)
    return (float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5)))


def frozen_trace_hashes(dirs):
    fh = {}
    for folder in dirs:
        for fp in glob.glob(os.path.join(folder, "R1_advanced_full_*.json")):
            try:
                m = json.load(open(fp)).get("metadata", {})
            except Exception:
                continue
            if m.get("profile") and m.get("seed") is not None:
                fh[(m["profile"], int(m["seed"]))] = m.get("trace_hash")
    return fh


def frozen_advanced_qoe(dirs):
    """Frozen advanced_full per-(profile,seed) QoE for the reproduction spot-check."""
    out = {}
    for folder in dirs:
        for fp in glob.glob(os.path.join(folder, "R1_advanced_full_*.json")):
            try:
                d = json.load(open(fp))
            except Exception:
                continue
            m, s, res = d.get("metadata", {}), d.get("summary", {}), d.get("results")
            if not (m.get("profile") and res) or m.get("seed") is None:
                continue
            stall = s.get("stall_seconds", 0) or 0
            out[(m["profile"], int(m["seed"]))] = {
                "qoe_primary": linear_qoe(res, stall, MU_PRIMARY),
                "stall_s": stall, "trace_hash": m.get("trace_hash"),
            }
    return out


def mean(rows, k):
    return statistics.mean(x[k] for x in rows) if rows else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results_dir")
    ap.add_argument("--json", default="")
    ap.add_argument("--md", default="")
    a = ap.parse_args()

    data = load(a.results_dir)
    if not data:
        print("no results found", file=sys.stderr); sys.exit(1)
    profiles = [p for p in PROFILE_ORDER if any(k[0] == p for k in data)]
    profiles += sorted({k[0] for k in data} - set(profiles))
    seeds = sorted({k[1] for k in data})
    algos_present = sorted({k[2] for k in data})

    frozen_dirs = [os.path.join(ROOT, "backend", "heldout_isolated"),
                   os.path.join(ROOT, "backend", "heldout_isolated_ext")]
    fhash = frozen_trace_hashes(frozen_dirs)
    fadv = frozen_advanced_qoe(frozen_dirs)

    # ---- 5-way trace pairing check + frozen-trace + advanced reproduction ----
    cells = defaultdict(dict)   # (profile,seed) -> {algo: sess}
    for (p, s, alg), v in data.items():
        cells[(p, s)][alg] = v
    same_trace_cells = 0; multi_cells = 0
    frozen_match = 0; frozen_checked = 0
    repro = []   # (profile, seed, new_adv_qoe, frozen_adv_qoe, trace_ok)
    for (p, s), am in cells.items():
        hs = {a: am[a]["trace_hash"] for a in am}
        if len(am) >= 2:
            multi_cells += 1
            if len(set(hs.values())) == 1:
                same_trace_cells += 1
        # vs frozen publication trace
        if (p, s) in fhash and any(am[a]["trace_hash"] for a in am):
            frozen_checked += 1
            if all(hs[a] == fhash[(p, s)] for a in am if hs[a]):
                frozen_match += 1
        # advanced_full reproduction spot-check
        if PROP in am and (p, s) in fadv:
            repro.append((p, s, am[PROP]["qoe_primary"], fadv[(p, s)]["qoe_primary"],
                          am[PROP]["trace_hash"] == fadv[(p, s)]["trace_hash"]))

    # ---- per-scenario 5-controller table + advanced-vs-pensieve pairing ----
    scen_rows = []
    pair_p_prim, pair_p_sens, pair_scen = [], [], []
    for p in profiles:
        row = {"profile": p, "tier": TIER.get(p, "?"), "algos": {}}
        for alg in ROSTER:
            rs = [data[(p, s, alg)] for s in seeds if (p, s, alg) in data]
            if rs:
                row["algos"][alg] = {
                    "n": len(rs),
                    "qoe_primary": round(mean(rs, "qoe_primary"), 3),
                    "qoe_sens": round(mean(rs, "qoe_sens"), 3),
                    "stall_s": round(mean(rs, "stall_s"), 3),
                    "stall_events": round(mean(rs, "stall_events"), 2),
                    "bitrate_mbps": round(mean(rs, "bitrate_mbps"), 2),
                    "switches": round(mean(rs, "switches"), 2),
                }
        # advanced vs pensieve paired over seeds where BOTH ran
        both = [(data[(p, s, PROP)], data[(p, s, PEN)]) for s in seeds
                if (p, s, PROP) in data and (p, s, PEN) in data]
        if both:
            A = [x[0] for x in both]; P = [x[1] for x in both]
            _, pp, _ = wilcoxon([x["qoe_primary"] for x in A], [x["qoe_primary"] for x in P])
            _, ps, _ = wilcoxon([x["qoe_sens"] for x in A], [x["qoe_sens"] for x in P])
            dprim = mean(A, "qoe_primary") - mean(P, "qoe_primary")
            dsens = mean(A, "qoe_sens") - mean(P, "qoe_sens")
            sess_adv_win = sum(1 for x, y in both if x["qoe_primary"] > y["qoe_primary"])
            row["adv_vs_pen"] = {
                "n_paired": len(both),
                "delta_primary": round(dprim, 3), "delta_sens": round(dsens, 3),
                "p_primary": pp, "p_sens": ps,
                "verdict_primary": ("advanced" if dprim > 0 else "pensieve" if dprim < 0 else "tie"),
                "adv_session_wins_primary": sess_adv_win, "n_sessions": len(both),
            }
            pair_p_prim.append(pp); pair_p_sens.append(ps); pair_scen.append(p)
        scen_rows.append(row)

    # BH-FDR across scenarios for the advanced-vs-pensieve pairing
    q_prim = dict(zip(pair_scen, bh_fdr(pair_p_prim)))
    q_sens = dict(zip(pair_scen, bh_fdr(pair_p_sens)))
    for row in scen_rows:
        if "adv_vs_pen" in row:
            row["adv_vs_pen"]["q_primary"] = q_prim.get(row["profile"])
            row["adv_vs_pen"]["q_sens"] = q_sens.get(row["profile"])

    # ---- aggregate paired advanced vs pensieve over ALL paired sessions ----
    allpair = [(data[(p, s, PROP)], data[(p, s, PEN)]) for p in profiles for s in seeds
               if (p, s, PROP) in data and (p, s, PEN) in data]
    stats_block = {}
    agg_adv_vs_pen = {}
    if allpair:
        A = [x[0] for x in allpair]; P = [x[1] for x in allpair]
        for k, lab in (("qoe_primary", "mu=R_max"), ("qoe_sens", "mu=4.3"),
                       ("stall_s", "stall seconds"), ("stall_events", "stall events"),
                       ("bitrate_mbps", "mean bitrate")):
            x = [f[k] for f in A]; y = [o[k] for o in P]
            _, p_, nz = wilcoxon(x, y)
            d = [xi - yi for xi, yi in zip(x, y)]
            lo, hi = boot_ci(d)
            stats_block[k] = {"label": lab, "n": len(d), "n_nonzero": nz,
                              "mean_delta": round(float(np.mean(d)), 4),
                              "median_delta": round(float(np.median(d)), 4),
                              "ci95_mean_delta": [round(lo, 4), round(hi, 4)],
                              "wilcoxon_p": p_}
        # cluster-robust over scenarios
        for k in ("qoe_primary", "qoe_sens"):
            xs = [r["algos"][PROP][k] for r in scen_rows if PROP in r["algos"] and PEN in r["algos"]]
            ys = [r["algos"][PEN][k] for r in scen_rows if PROP in r["algos"] and PEN in r["algos"]]
            _, p_, nz = wilcoxon(xs, ys)
            d = [xi - yi for xi, yi in zip(xs, ys)]
            stats_block[f"cluster_{k}"] = {"n_scenarios": len(d), "n_nonzero": nz,
                                           "mean_delta": round(float(np.mean(d)), 4), "wilcoxon_p": p_}
        agg_adv_vs_pen = {
            "n_paired_sessions": len(allpair),
            "adv_session_wins_primary": int(sum(1 for x, y in allpair if x["qoe_primary"] > y["qoe_primary"])),
            "pen_session_wins_primary": int(sum(1 for x, y in allpair if y["qoe_primary"] > x["qoe_primary"])),
            "adv_session_wins_sens": int(sum(1 for x, y in allpair if x["qoe_sens"] > y["qoe_sens"])),
            "pen_session_wins_sens": int(sum(1 for x, y in allpair if y["qoe_sens"] > x["qoe_sens"])),
            "adv_scenario_wins_primary": int(sum(1 for r in scen_rows
                                                 if r.get("adv_vs_pen", {}).get("verdict_primary") == "advanced")),
            "pen_scenario_wins_primary": int(sum(1 for r in scen_rows
                                                 if r.get("adv_vs_pen", {}).get("verdict_primary") == "pensieve")),
        }

    # ---- per-controller overall means ----
    controller_means = {}
    for alg in ROSTER:
        rs = [data[k] for k in data if k[2] == alg]
        if rs:
            controller_means[alg] = {
                "n": len(rs),
                "qoe_primary": round(mean(rs, "qoe_primary"), 3),
                "qoe_sens": round(mean(rs, "qoe_sens"), 3),
                "stall_s": round(mean(rs, "stall_s"), 3),
                "total_stall_s": round(sum(x["stall_s"] for x in rs), 2),
                "stall_events": round(mean(rs, "stall_events"), 2),
                "bitrate_mbps": round(mean(rs, "bitrate_mbps"), 2),
                "switches": round(mean(rs, "switches"), 2),
            }

    rep = {
        "source": os.path.abspath(a.results_dir),
        "metric": "linear_qoe (Yin'15 / Mao'17), imported from scripts/score_linear_qoe.py",
        "mu_primary": MU_PRIMARY, "mu_sens": MU_SENS,
        "roster": ROSTER, "seeds": seeds, "profiles": profiles, "algos_present": algos_present,
        "sign_convention": "delta = advanced_full - pensieve_trained (positive => proposed beats Pensieve)",
        "trace_verification": {
            "multi_controller_cells": multi_cells,
            "cells_all_same_trace": same_trace_cells,
            "cells_comparable_to_frozen": frozen_checked,
            "trace_matches_frozen_run": frozen_match,
        },
        "advanced_full_reproduction_vs_frozen": {
            "n": len(repro),
            "mean_abs_delta_qoe_primary": round(statistics.mean(abs(x[2] - x[3]) for x in repro), 4) if repro else None,
            "max_abs_delta_qoe_primary": round(max((abs(x[2] - x[3]) for x in repro), default=float("nan")), 4) if repro else None,
            "trace_identical_cells": int(sum(1 for x in repro if x[4])),
            "detail": [{"profile": x[0], "seed": x[1], "new": round(x[2], 3),
                        "frozen": round(x[3], 3), "trace_ok": x[4]} for x in repro],
        },
        "controller_means": controller_means,
        "scenarios": scen_rows,
        "advanced_vs_pensieve_aggregate": agg_adv_vs_pen,
        "advanced_vs_pensieve_statistics": stats_block,
    }

    # ---- print ----
    print(f"\n5-CONTROLLER CAMPAIGN — {len(data)} sessions, {len(profiles)} scenarios x {len(seeds)} seeds {seeds}")
    print(f"metric: linear QoE (committed scorer) mu_primary={MU_PRIMARY} mu_sens={MU_SENS}")
    tv = rep["trace_verification"]
    print(f"trace pairing: all controllers same trace {tv['cells_all_same_trace']}/{tv['multi_controller_cells']} cells | "
          f"identical to frozen trace {tv['trace_matches_frozen_run']}/{tv['cells_comparable_to_frozen']}")
    rr = rep["advanced_full_reproduction_vs_frozen"]
    if rr["n"]:
        print(f"advanced_full reproduction vs frozen: mean|ΔQoE|={rr['mean_abs_delta_qoe_primary']} "
              f"max|Δ|={rr['max_abs_delta_qoe_primary']} Mb/s over {rr['n']} cells, "
              f"trace identical {rr['trace_identical_cells']}/{rr['n']}")

    print(f"\nPer-scenario QoE @ mu=R_max (n seeds shown per cell):")
    hdr = f"{'scenario':<30}{'tier':<7}" + "".join(f"{LABEL[c]:>10}" for c in ROSTER) + f"{'A-P Δ':>8}{'winner':>9}"
    print(hdr); print("-" * len(hdr))
    for r in scen_rows:
        line = f"{r['profile']:<30}{r['tier']:<7}"
        for c in ROSTER:
            v = r["algos"].get(c, {}).get("qoe_primary")
            line += f"{v:>10.2f}" if v is not None else f"{'--':>10}"
        avp = r.get("adv_vs_pen")
        if avp:
            line += f"{avp['delta_primary']:>+8.2f}{avp['verdict_primary']:>9}"
        print(line)

    print(f"\nPer-controller OVERALL means:")
    print(f"  {'controller':<16}{'n':>4}{'QoE@Rmax':>10}{'QoE@4.3':>10}{'stall_s':>9}{'totStall':>10}{'Mb/s':>8}{'sw':>7}")
    for alg in ROSTER:
        v = controller_means.get(alg)
        if v:
            print(f"  {LABEL[alg]:<16}{v['n']:>4}{v['qoe_primary']:>10.2f}{v['qoe_sens']:>10.2f}"
                  f"{v['stall_s']:>9.2f}{v['total_stall_s']:>10.1f}{v['bitrate_mbps']:>8.2f}{v['switches']:>7.1f}")

    if agg_adv_vs_pen:
        print(f"\n=== HEADLINE: advanced_full vs pensieve_trained (delta = adv - pen) ===")
        g = agg_adv_vs_pen
        print(f"  paired sessions: {g['n_paired_sessions']}")
        print(f"  scenario wins @Rmax: advanced {g['adv_scenario_wins_primary']} | pensieve {g['pen_scenario_wins_primary']}")
        print(f"  session  wins @Rmax: advanced {g['adv_session_wins_primary']} | pensieve {g['pen_session_wins_primary']}")
        print(f"  session  wins @4.3 : advanced {g['adv_session_wins_sens']} | pensieve {g['pen_session_wins_sens']}")
        for k in ("qoe_primary", "qoe_sens", "stall_s", "stall_events", "bitrate_mbps"):
            v = stats_block[k]
            print(f"  {v['label']:<14} meanΔ {v['mean_delta']:+.3f} CI95[{v['ci95_mean_delta'][0]:+.3f},{v['ci95_mean_delta'][1]:+.3f}] "
                  f"p={v['wilcoxon_p']:.3g} (n={v['n']})")
        for k in ("qoe_primary", "qoe_sens"):
            v = stats_block[f"cluster_{k}"]
            print(f"  cluster-robust {k:<12} meanΔ {v['mean_delta']:+.3f} p={v['wilcoxon_p']:.3g} (n_scen={v['n_scenarios']})")

    if a.json:
        json.dump(rep, open(a.json, "w"), indent=2)
        print(f"\nwritten {a.json}")
    if a.md:
        with open(a.md, "w") as fh:
            fh.write("| scenario | tier | " + " | ".join(LABEL[c] for c in ROSTER) +
                     " | A-P Δ@Rmax | p | q(BH) | winner |\n")
            fh.write("|---|---|" + "---:|" * len(ROSTER) + "---:|---:|---:|---|\n")
            for r in scen_rows:
                cells_txt = " | ".join(
                    (f"{r['algos'][c]['qoe_primary']:.2f}" if c in r["algos"] else "--") for c in ROSTER)
                avp = r.get("adv_vs_pen", {})
                fh.write(f"| {r['profile']} | {r['tier']} | {cells_txt} | "
                         f"{avp.get('delta_primary', float('nan')):+.2f} | "
                         f"{avp.get('p_primary', float('nan')):.3g} | {avp.get('q_primary', float('nan')):.3g} | "
                         f"{avp.get('verdict_primary','--')} |\n")
        print(f"written {a.md}")


if __name__ == "__main__":
    main()
