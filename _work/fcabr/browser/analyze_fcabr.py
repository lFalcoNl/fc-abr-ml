#!/usr/bin/env python3
"""DECISIVE FC-ABR vs Pensieve paired analysis + honest gate.

Headline controllers, ALL from the ONE paired image (no cross-image variance):
    fcabr             (proposed: feasibility certificate + precursor conformal LCB)
    pensieve_trained  (trained A2C SOTA baseline, Mao'17)
    advanced_full     (the paper's proposed LSTM controller, run FRESH here)
The 3 classics (ewma_throughput, robust_mpc, bola_enhanced) are schema-agnostic
and same-testbed -> merged from the frozen campaign dir at scoring time.

The QoE metric is NOT redefined: linear_qoe, MU_PRIMARY (=R_max=16), MU_SENS (=4.3)
are imported from the committed scorer scripts/score_linear_qoe.py.

HEADLINE TEST (honest, held-out {13,37,71,91}): does FC-ABR PARETO-DOMINATE
Pensieve at mu=R_max -- aggregate QoE >= Pensieve AND total rebuffer <= Pensieve?
Sign convention: delta = fcabr - pensieve_trained (positive => FC-ABR beats Pensieve).

Usage:
    .venv-ml/bin/python3 analyze_fcabr.py <paired_results_dir> \
        --campaign-dir <campaign_results_dir> [--delta 0.20] [--json out.json] [--md out.md]
"""
import json, glob, os, sys, argparse, statistics
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from score_linear_qoe import linear_qoe, MU_PRIMARY, MU_SENS  # committed metric

import numpy as np
from scipy import stats

CLASSICS = ["ewma_throughput", "robust_mpc", "bola_enhanced"]
PROP, PEN = "fcabr", "pensieve_trained"
ADV = "advanced_full"
ROSTER = CLASSICS + ["pensieve_trained", "advanced_full", "fcabr"]
LABEL = {"ewma_throughput": "EWMA", "robust_mpc": "RobustMPC",
         "bola_enhanced": "BOLA+tel", "pensieve_trained": "Pensieve",
         "advanced_full": "AdvFull", "fcabr": "FC-ABR"}

# The reserved held-out seeds for the headline Pareto test (never tuned on).
HELDOUT_SEEDS = {13, 37, 71, 91}
DEV_SEEDS = {8, 29, 47, 61}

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


def score_doc(d):
    m, s, res = d.get("metadata", {}), d.get("summary", {}), d.get("results")
    stall = s.get("stall_seconds", 0) or 0
    return {
        "qoe_primary": linear_qoe(res, stall, MU_PRIMARY),
        "qoe_sens": linear_qoe(res, stall, MU_SENS),
        "stall_s": stall,
        "stall_events": s.get("total_stalls", 0) or 0,
        "bitrate_mbps": (s.get("mean_bitrate", 0) or 0) / 1000.0,
        "switches": s.get("switches", 0) or 0,
        "trace_hash": m.get("trace_hash"),
    }


def load(folder, keep_algos=None):
    """-> {(profile, seed, algo): session dict}. keep_algos filters by algo."""
    out = {}
    for f in sorted(glob.glob(os.path.join(folder, "*.json"))):
        if f.endswith(".browser-log.json"):
            continue
        try:
            d = json.load(open(f))
        except Exception:
            continue
        m, res = d.get("metadata", {}), d.get("results")
        algo = m.get("algo") or m.get("algorithm")
        prof, seed = m.get("profile"), m.get("seed")
        if not (algo and prof and res) or seed is None:
            continue
        if keep_algos is not None and algo not in keep_algos:
            continue
        out[(prof, int(seed), algo)] = score_doc(d)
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


def boot_ci(d, iters=10000, seed=12345):
    d = np.asarray(d, float)
    if len(d) == 0:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    means = rng.choice(d, size=(iters, len(d)), replace=True).mean(axis=1)
    return (float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5)))


def mean(rows, k):
    return statistics.mean(x[k] for x in rows) if rows else float("nan")


def pareto_block(pairs):
    """pairs = [(fcabr_sess, pen_sess)]. Aggregate FC-ABR vs Pensieve.

    Pareto dominance @ mu=R_max: aggregate QoE >= Pensieve AND total rebuffer
    <= Pensieve. Returns the numbers behind that boolean."""
    if not pairs:
        return {}
    F = [x[0] for x in pairs]; P = [x[1] for x in pairs]
    fq = mean(F, "qoe_primary"); pq = mean(P, "qoe_primary")
    fqs = mean(F, "qoe_sens"); pqs = mean(P, "qoe_sens")
    fstall = sum(x["stall_s"] for x in F); pstall = sum(x["stall_s"] for x in P)
    # paired stats @ both mu
    _, p_prim, _ = wilcoxon([x["qoe_primary"] for x in F], [x["qoe_primary"] for x in P])
    _, p_sens, _ = wilcoxon([x["qoe_sens"] for x in F], [x["qoe_sens"] for x in P])
    dprim = [a["qoe_primary"] - b["qoe_primary"] for a, b in pairs]
    dsens = [a["qoe_sens"] - b["qoe_sens"] for a, b in pairs]
    lo_p, hi_p = boot_ci(dprim); lo_s, hi_s = boot_ci(dsens)
    qoe_dom = fq >= pq
    stall_dom = fstall <= pstall + 1e-9
    return {
        "n_pairs": len(pairs),
        "fcabr_qoe_primary": round(fq, 3), "pensieve_qoe_primary": round(pq, 3),
        "fcabr_qoe_sens": round(fqs, 3), "pensieve_qoe_sens": round(pqs, 3),
        "fcabr_total_stall_s": round(fstall, 3), "pensieve_total_stall_s": round(pstall, 3),
        "delta_qoe_primary_mean": round(fq - pq, 3), "delta_qoe_sens_mean": round(fqs - pqs, 3),
        "wilcoxon_p_primary": p_prim, "wilcoxon_p_sens": p_sens,
        "boot_ci95_delta_primary": [round(lo_p, 4), round(hi_p, 4)],
        "boot_ci95_delta_sens": [round(lo_s, 4), round(hi_s, 4)],
        "qoe_dominates_primary": bool(qoe_dom),
        "stall_dominates": bool(stall_dom),
        "PARETO_DOMINATES_primary": bool(qoe_dom and stall_dom),
        # per-pair win/tie/loss at mu=R_max (tol 1e-6)
        "fcabr_wins_primary": int(sum(1 for a, b in pairs if a["qoe_primary"] - b["qoe_primary"] > 1e-6)),
        "ties_primary": int(sum(1 for a, b in pairs if abs(a["qoe_primary"] - b["qoe_primary"]) <= 1e-6)),
        "pensieve_wins_primary": int(sum(1 for a, b in pairs if b["qoe_primary"] - a["qoe_primary"] > 1e-6)),
        "fcabr_wins_sens": int(sum(1 for a, b in pairs if a["qoe_sens"] - b["qoe_sens"] > 1e-6)),
        "ties_sens": int(sum(1 for a, b in pairs if abs(a["qoe_sens"] - b["qoe_sens"]) <= 1e-6)),
        "pensieve_wins_sens": int(sum(1 for a, b in pairs if b["qoe_sens"] - a["qoe_sens"] > 1e-6)),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results_dir", help="paired image results (fcabr, pensieve_trained, advanced_full)")
    ap.add_argument("--campaign-dir", default="", help="frozen campaign dir for the 3 classics")
    ap.add_argument("--delta", type=float, default=0.20, help="FC-ABR certificate miscoverage budget")
    ap.add_argument("--json", default="")
    ap.add_argument("--md", default="")
    a = ap.parse_args()

    data = load(a.results_dir)   # fcabr, pensieve_trained, advanced_full (+ any ewma if present)
    if not data:
        print("no paired results found", file=sys.stderr); sys.exit(1)

    # Merge classics from the frozen campaign dir, ONLY for (profile,seed) cells
    # that exist in the paired data (same seeds), ONLY the 3 classic algos.
    paired_cells = {(p, s) for (p, s, alg) in data}
    trace_mismatch = []
    if a.campaign_dir:
        camp = load(a.campaign_dir, keep_algos=set(CLASSICS))
        for (p, s, alg), v in camp.items():
            if (p, s) in paired_cells:
                data[(p, s, alg)] = v
        # integrity: campaign classic trace_hash == paired headline trace_hash per cell
        for (p, s) in paired_cells:
            ph = next((data[(p, s, x)]["trace_hash"] for x in (PROP, PEN, ADV)
                       if (p, s, x) in data and data[(p, s, x)]["trace_hash"]), None)
            for c in CLASSICS:
                if (p, s, c) in data and data[(p, s, c)]["trace_hash"] and ph:
                    if data[(p, s, c)]["trace_hash"] != ph:
                        trace_mismatch.append((p, s, c))

    profiles = [p for p in PROFILE_ORDER if any(k[0] == p for k in data)]
    profiles += sorted({k[0] for k in data} - set(profiles))
    seeds = sorted({k[1] for k in data if (k[0], k[1], PROP) in data})
    seeds_present = sorted({k[1] for k in data})

    # trace pairing: within paired image, do fcabr/pensieve/advanced share a trace per cell?
    same_trace = 0; multi = 0
    for (p, s) in paired_cells:
        hs = [data[(p, s, x)]["trace_hash"] for x in (PROP, PEN, ADV) if (p, s, x) in data]
        hs = [h for h in hs if h]
        if len(hs) >= 2:
            multi += 1
            if len(set(hs)) == 1:
                same_trace += 1

    # ---- per-scenario table (6 controllers) + FC-ABR vs Pensieve pairing ----
    def scen_table(seed_filter):
        rows = []
        for p in profiles:
            row = {"profile": p, "tier": TIER.get(p, "?"), "algos": {}}
            for alg in ROSTER:
                rs = [data[(p, s, alg)] for s in seeds_present
                      if (p, s, alg) in data and s in seed_filter]
                if rs:
                    row["algos"][alg] = {
                        "n": len(rs),
                        "qoe_primary": round(mean(rs, "qoe_primary"), 3),
                        "qoe_sens": round(mean(rs, "qoe_sens"), 3),
                        "stall_s": round(mean(rs, "stall_s"), 3),
                        "stall_events": round(mean(rs, "stall_events"), 2),
                        "bitrate_mbps": round(mean(rs, "bitrate_mbps"), 2),
                        "switches": round(mean(rs, "switches"), 2),
                        "total_stall_s": round(sum(x["stall_s"] for x in rs), 3),
                    }
            both = [(data[(p, s, PROP)], data[(p, s, PEN)]) for s in seeds_present
                    if (p, s, PROP) in data and (p, s, PEN) in data and s in seed_filter]
            if both:
                pb = pareto_block(both)
                row["fcabr_vs_pensieve"] = pb
                # per-scenario winner @ mu=R_max
                dp = pb["delta_qoe_primary_mean"]
                row["winner_primary"] = ("fcabr" if dp > 1e-6 else "pensieve" if dp < -1e-6 else "tie")
            rows.append(row)
        return rows

    scen_all = scen_table(seeds_present)
    scen_dev = scen_table(DEV_SEEDS)
    scen_held = scen_table(HELDOUT_SEEDS)

    # ---- aggregate FC-ABR vs Pensieve over ALL / DEV / HELD-OUT paired sessions ----
    def all_pairs(seed_filter):
        return [(data[(p, s, PROP)], data[(p, s, PEN)]) for p in profiles for s in seeds_present
                if (p, s, PROP) in data and (p, s, PEN) in data and s in seed_filter]

    agg_all = pareto_block(all_pairs(seeds_present))
    agg_dev = pareto_block(all_pairs(DEV_SEEDS))
    agg_held = pareto_block(all_pairs(HELDOUT_SEEDS))

    # per-scenario win/tie/loss FC-ABR vs Pensieve (held-out)
    def scen_wtl(scen_rows):
        w = t = l = 0
        for r in scen_rows:
            if "winner_primary" in r:
                if r["winner_primary"] == "fcabr": w += 1
                elif r["winner_primary"] == "tie": t += 1
                else: l += 1
        return {"fcabr_win": w, "tie": t, "pensieve_win": l}

    # ---- CERTIFICATE SOUNDNESS: FC-ABR stall-freedom empirically ----
    fcabr_sessions = [(p, s, data[(p, s, PROP)]) for p in profiles for s in seeds_present
                      if (p, s, PROP) in data]
    n_sess = len(fcabr_sessions)
    fcabr_total_stall = sum(v["stall_s"] for _, _, v in fcabr_sessions)
    cells_with_stall = [(p, s, round(v["stall_s"], 3)) for p, s, v in fcabr_sessions if v["stall_s"] > 1e-6]
    n_violations = len(cells_with_stall)
    cert = {
        "delta_budget": a.delta,
        "n_fcabr_sessions": n_sess,
        "fcabr_total_stall_s": round(fcabr_total_stall, 4),
        "fcabr_mean_stall_s": round(fcabr_total_stall / n_sess, 4) if n_sess else None,
        "n_cells_with_any_stall": n_violations,
        "empirical_violation_rate": round(n_violations / n_sess, 4) if n_sess else None,
        "certificate_upheld": bool(n_sess and (n_violations / n_sess) <= a.delta),
        "cells_with_stall": cells_with_stall,
    }
    # pensieve stall for comparison
    pen_total_stall = sum(data[(p, s, PEN)]["stall_s"] for p in profiles for s in seeds_present
                          if (p, s, PEN) in data)
    pen_stall_cells = [(p, s, round(data[(p, s, PEN)]["stall_s"], 3)) for p in profiles for s in seeds_present
                       if (p, s, PEN) in data and data[(p, s, PEN)]["stall_s"] > 1e-6]

    # per-controller overall means (all seeds)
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
        "campaign_dir": os.path.abspath(a.campaign_dir) if a.campaign_dir else None,
        "metric": "linear_qoe (Yin'15 / Mao'17), imported from scripts/score_linear_qoe.py",
        "mu_primary": MU_PRIMARY, "mu_sens": MU_SENS,
        "sign_convention": "delta = fcabr - pensieve_trained (positive => FC-ABR beats Pensieve)",
        "roster": ROSTER, "seeds_with_fcabr": seeds, "seeds_present": seeds_present,
        "heldout_seeds": sorted(HELDOUT_SEEDS), "dev_seeds": sorted(DEV_SEEDS),
        "trace_verification": {
            "paired_multi_controller_cells": multi, "cells_all_same_trace": same_trace,
            "classic_vs_paired_trace_mismatches": trace_mismatch,
        },
        "controller_means": controller_means,
        "scenarios_all": scen_all, "scenarios_dev": scen_dev, "scenarios_heldout": scen_held,
        "aggregate_all": agg_all, "aggregate_dev": agg_dev, "aggregate_heldout": agg_held,
        "scen_wtl_all": scen_wtl(scen_all), "scen_wtl_dev": scen_wtl(scen_dev),
        "scen_wtl_heldout": scen_wtl(scen_held),
        "certificate_soundness": cert,
        "pensieve_stall": {"total_stall_s": round(pen_total_stall, 4), "cells_with_stall": pen_stall_cells},
    }

    # ---- print ----
    print(f"\nFC-ABR vs PENSIEVE — {n_sess} FC-ABR sessions, {len(profiles)} scenarios")
    print(f"seeds with fcabr: {seeds}  (dev={sorted(s for s in seeds if s in DEV_SEEDS)}, "
          f"held-out={sorted(s for s in seeds if s in HELDOUT_SEEDS)})")
    print(f"metric: linear QoE (committed) mu_primary={MU_PRIMARY} mu_sens={MU_SENS}")
    tv = rep["trace_verification"]
    print(f"trace pairing (paired image): all-same-trace {tv['cells_all_same_trace']}/{tv['paired_multi_controller_cells']} cells | "
          f"classic-vs-paired trace mismatches: {len(tv['classic_vs_paired_trace_mismatches'])}")

    def print_scen(title, rows):
        print(f"\n{title} — per-scenario QoE @ mu=R_max:")
        hdr = f"{'scenario':<30}{'tier':<7}" + "".join(f"{LABEL[c]:>10}" for c in ROSTER) + f"{'F-P Δ':>8}{'winner':>9}"
        print(hdr); print("-" * len(hdr))
        for r in rows:
            line = f"{r['profile']:<30}{r['tier']:<7}"
            for c in ROSTER:
                v = r["algos"].get(c, {}).get("qoe_primary")
                line += f"{v:>10.2f}" if v is not None else f"{'--':>10}"
            fp = r.get("fcabr_vs_pensieve")
            if fp:
                line += f"{fp['delta_qoe_primary_mean']:>+8.2f}{r.get('winner_primary',''):>9}"
            print(line)

    print_scen("ALL SEEDS", scen_all)
    if any(s in HELDOUT_SEEDS for s in seeds):
        print_scen("HELD-OUT {13,37,71,91}", scen_held)

    print(f"\nPer-controller OVERALL means (all seeds):")
    print(f"  {'controller':<12}{'n':>4}{'QoE@Rmax':>10}{'QoE@4.3':>10}{'stall_s':>9}{'totStall':>10}{'Mb/s':>8}{'sw':>7}")
    for alg in ROSTER:
        v = controller_means.get(alg)
        if v:
            print(f"  {LABEL[alg]:<12}{v['n']:>4}{v['qoe_primary']:>10.2f}{v['qoe_sens']:>10.2f}"
                  f"{v['stall_s']:>9.2f}{v['total_stall_s']:>10.1f}{v['bitrate_mbps']:>8.2f}{v['switches']:>7.1f}")

    def print_agg(title, g, wtl):
        if not g:
            print(f"\n{title}: (no paired sessions)"); return
        print(f"\n=== {title}: FC-ABR vs Pensieve (delta = FC-ABR - Pensieve) ===")
        print(f"  paired sessions: {g['n_pairs']}")
        print(f"  aggregate QoE @Rmax : FC-ABR {g['fcabr_qoe_primary']:+.3f} vs Pensieve {g['pensieve_qoe_primary']:+.3f}  "
              f"(Δ {g['delta_qoe_primary_mean']:+.3f}, p={g['wilcoxon_p_primary']}, "
              f"CI95[{g['boot_ci95_delta_primary'][0]:+.3f},{g['boot_ci95_delta_primary'][1]:+.3f}])")
        print(f"  aggregate QoE @4.3  : FC-ABR {g['fcabr_qoe_sens']:+.3f} vs Pensieve {g['pensieve_qoe_sens']:+.3f}  "
              f"(Δ {g['delta_qoe_sens_mean']:+.3f}, p={g['wilcoxon_p_sens']}, "
              f"CI95[{g['boot_ci95_delta_sens'][0]:+.3f},{g['boot_ci95_delta_sens'][1]:+.3f}])")
        print(f"  total rebuffer      : FC-ABR {g['fcabr_total_stall_s']:.3f}s vs Pensieve {g['pensieve_total_stall_s']:.3f}s")
        print(f"  session win/tie/loss @Rmax: FC-ABR {g['fcabr_wins_primary']} / {g['ties_primary']} / {g['pensieve_wins_primary']}")
        print(f"  session win/tie/loss @4.3 : FC-ABR {g['fcabr_wins_sens']} / {g['ties_sens']} / {g['pensieve_wins_sens']}")
        print(f"  scenario win/tie/loss @Rmax: FC-ABR {wtl['fcabr_win']} / {wtl['tie']} / {wtl['pensieve_win']}")
        print(f"  >>> PARETO @Rmax (QoE>= AND stall<=): QoE_dom={g['qoe_dominates_primary']} "
              f"stall_dom={g['stall_dominates']} ==> DOMINATES={g['PARETO_DOMINATES_primary']}")

    print_agg("ALL SEEDS", agg_all, rep["scen_wtl_all"])
    print_agg("DEV {8,29,47,61}", agg_dev, rep["scen_wtl_dev"])
    print_agg("HELD-OUT {13,37,71,91}", agg_held, rep["scen_wtl_heldout"])

    c = cert
    print(f"\n=== CERTIFICATE SOUNDNESS (FC-ABR stall-freedom, delta={c['delta_budget']}) ===")
    print(f"  FC-ABR sessions: {c['n_fcabr_sessions']}  total stall {c['fcabr_total_stall_s']}s  "
          f"mean {c['fcabr_mean_stall_s']}s")
    print(f"  cells with ANY stall: {c['n_cells_with_any_stall']}/{c['n_fcabr_sessions']}  "
          f"empirical violation rate {c['empirical_violation_rate']} vs budget {c['delta_budget']}  "
          f"=> UPHELD={c['certificate_upheld']}")
    if c["cells_with_stall"]:
        print(f"  stall cells: {c['cells_with_stall']}")
    print(f"  (Pensieve total stall {rep['pensieve_stall']['total_stall_s']}s across "
          f"{len(rep['pensieve_stall']['cells_with_stall'])} stalling cells)")

    if a.json:
        json.dump(rep, open(a.json, "w"), indent=2)
        print(f"\nwritten {a.json}")
    if a.md:
        with open(a.md, "w") as fh:
            fh.write(f"# FC-ABR vs Pensieve — per-scenario (mu=R_max={MU_PRIMARY})\n\n")
            fh.write("| scenario | tier | " + " | ".join(LABEL[c] for c in ROSTER) +
                     " | F-P Δ | winner |\n")
            fh.write("|---|---|" + "---:|" * len(ROSTER) + "---:|---|\n")
            for r in scen_all:
                cells_txt = " | ".join(
                    (f"{r['algos'][c]['qoe_primary']:.2f}" if c in r["algos"] else "--") for c in ROSTER)
                fp = r.get("fcabr_vs_pensieve", {})
                fh.write(f"| {r['profile']} | {r['tier']} | {cells_txt} | "
                         f"{fp.get('delta_qoe_primary_mean', float('nan')):+.2f} | {r.get('winner_primary','--')} |\n")
        print(f"written {a.md}")


if __name__ == "__main__":
    main()
