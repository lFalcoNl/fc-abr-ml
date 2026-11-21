#!/usr/bin/env python3
"""Significance statistics for PAPER v2, computed ONLY on the merged frozen
8-seed evidence (_work/eval_ext5_merged = backend/heldout_isolated seeds
{8,29,47,61} + pre-registered extension backend/heldout_isolated_ext seeds
{13,37,71,91}) under the paper's own committed linear-QoE scorer logic
(scripts/score_linear_qoe.py):

    QoE = mean_n q(R_n) - mu * stall_s / N - mean_n |q(R_{n+1}) - q(R_n)|,
    q(R) = target bitrate in Mb/s;  mu = R_max (primary) and 4.3 (sensitivity).

Adapted from _work/scripts/isolated_paper_stats.py (4-seed, n=40) to n=80:
paired two-sided Wilcoxon signed-rank per baseline over the 80 (scenario,
seed) sessions, Benjamini-Hochberg FDR across the 3 QoE tests per mu,
10k-resample bootstrap 95% CI of the mean paired difference, ML>baseline
counts, stall-seconds tests, a per-scenario 8-seed means table for all four
algorithms at BOTH mu values with win counts, and a home_evening seed-
sensitivity annex (original 4 seeds vs extension 4 seeds).
Deterministic; no data outside the merged frozen folder. Full precision
throughout; rounding only at display.
"""
import json, glob, os, statistics
from collections import defaultdict

import numpy as np
from scipy.stats import wilcoxon

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
FOLDER = "_work/eval_ext5_merged"
SEEDS_ORIG = [8, 29, 47, 61]      # frozen backend/heldout_isolated
SEEDS_EXT = [13, 37, 71, 91]      # pre-registered backend/heldout_isolated_ext
LADDER = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
R_MAX = LADDER[-1] / 1000.0
MU_PRIMARY, MU_SENS = R_MAX, 4.3
ML = "advanced_full"
LABEL = {"ewma_throughput": "EWMA", "robust_mpc": "RobustMPC",
         "bola_enhanced": "BOLA+tel", "advanced_full": "Proposed ML"}


def linear_qoe(results, stall_seconds, mu):
    q = [(s.get("target_bitrate") or s.get("bitrate") or 0) / 1000.0 for s in results]
    n = len(q)
    if n == 0:
        return 0.0
    smooth = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    return sum(q) / n - mu * stall_seconds / n - smooth


def load():
    """{(profile, seed): {algo: {'q16':, 'q43':, 'stall':, 'events':}}}"""
    out = defaultdict(dict)
    for f in sorted(glob.glob(os.path.join(FOLDER, "*.json"))):
        d = json.load(open(f))
        m = d.get("metadata", {})
        algo = m.get("algo") or m.get("algorithm")
        prof, seed = m.get("profile"), m.get("seed")
        res = d.get("results", [])
        if not algo or not prof or not res:
            continue
        s = d.get("summary", {})
        stall = float(s.get("stall_seconds") or 0)
        out[(prof, seed)][algo] = {
            "q16": linear_qoe(res, stall, MU_PRIMARY),
            "q43": linear_qoe(res, stall, MU_SENS),
            "stall": stall,
            "events": float(s.get("total_stalls") or 0),
        }
    return out


def bootstrap_ci(diffs, iters=10000, alpha=0.05, seed=12345):
    rng = np.random.default_rng(seed)
    arr = np.asarray(diffs, float)
    boot = rng.choice(arr, size=(iters, len(arr)), replace=True).mean(axis=1)
    return (float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5)))


def bh_fdr(pvals):
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    adj, prev = {}, 1.0
    for i in range(m - 1, -1, -1):
        k, p = items[i]
        prev = min(prev, p * m / (i + 1))
        adj[k] = prev
    return adj


def paired_tests(sessions, classics, key, better_high=True):
    rows = {}
    for c in classics:
        ml, cl = [], []
        for sk in sorted(sessions):
            a = sessions[sk]
            if ML in a and c in a:
                ml.append(a[ML][key]); cl.append(a[c][key])
        diffs = [x - y for x, y in zip(ml, cl)]
        p = float(wilcoxon(ml, cl, zero_method="wilcox",
                           alternative="two-sided").pvalue)
        rows[c] = {"n": len(diffs), "mean": statistics.mean(diffs),
                   "ci": bootstrap_ci(diffs), "p": p,
                   "better": sum(1 for d in diffs
                                 if (d > 0) == better_high and d != 0)}
    return rows


def per_scenario_means(sessions, algos, key):
    """{profile: {algo: mean over seeds}} at full precision."""
    per = defaultdict(lambda: defaultdict(list))
    for (prof, seed), a in sessions.items():
        for algo, v in a.items():
            per[prof][algo].append(v[key])
    return {prof: {algo: statistics.mean(vals) for algo, vals in per[prof].items()}
            for prof in per}


def scenario_table(sessions, classics, key, n_seeds):
    """Full per-scenario table (all 4 algos) + wins vs best classic."""
    means = per_scenario_means(sessions, classics + [ML], key)
    wins, rows = 0, []
    for prof in sorted(means):
        mlm = means[prof][ML]
        present = [c for c in classics if c in means[prof]]
        best_c = max(present, key=lambda c: means[prof][c])
        best = means[prof][best_c]
        w = mlm > best
        wins += int(w)
        delta = (mlm - best) / abs(best) * 100 if abs(best) > 0.05 else None
        rows.append((prof, means[prof], best_c, best, delta, w))
    return wins, rows


def main():
    sessions = load()
    classics = sorted({a for s in sessions.values() for a in s} - {ML})
    n_sessions = len(sessions)
    seeds = sorted({sd for (_, sd) in sessions})
    n_seeds = len(seeds)
    print(f"Merged frozen 8-seed dataset: {n_sessions} (scenario,seed) sessions x "
          f"{1+len(classics)} algos  [{FOLDER}]")
    print(f"seeds: {SEEDS_ORIG} (frozen backend/heldout_isolated) + "
          f"{SEEDS_EXT} (pre-registered extension backend/heldout_isolated_ext)")
    assert seeds == sorted(SEEDS_ORIG + SEEDS_EXT), f"unexpected seed set {seeds}"
    assert n_sessions == 80, f"expected 80 sessions, got {n_sessions}"

    for mu_name, key in (("mu = R_max = 16 (primary)", "q16"),
                         ("mu = 4.3 (sensitivity)", "q43")):
        print(f"\n=== LINEAR QoE, {mu_name} ===")
        rows = paired_tests(sessions, classics, key, better_high=True)
        adj = bh_fdr({c: rows[c]["p"] for c in classics})
        print("%-16s %3s %10s %22s %10s %10s %7s" % (
            "vs baseline", "n", "mean dQoE", "95% CI", "p(Wilcox)",
            "p(BH-FDR)", "ML>base"))
        for c in classics:
            r = rows[c]
            print("%-16s %3d %+10.3f   [%+7.3f, %+7.3f] %10.2g %10.2g %4d/%d" % (
                LABEL.get(c, c), r["n"], r["mean"], r["ci"][0], r["ci"][1],
                r["p"], adj[c], r["better"], r["n"]))
        wins, srows = scenario_table(sessions, classics, key, n_seeds)
        print(f"  per-scenario wins vs best classic ({n_seeds}-seed means): {wins}/10")
        hdr = "    %-30s" % "scenario"
        for c in classics:
            hdr += "%10s" % LABEL.get(c, c)
        hdr += "%10s %8s  %s" % ("ML", "delta%", "verdict")
        print(hdr)
        for prof, m, best_c, best, delta, w in srows:
            line = "    %-30s" % prof
            for c in classics:
                line += "%10.3f" % m[c]
            ds = ("%+8.1f" % delta) if delta is not None else "   cl~0 "
            line += "%10.3f %s  %s" % (m[ML], ds, "WIN" if w else "loss")
            print(line)

    print("\n=== STALL SECONDS (lower better) ===")
    rows = paired_tests(sessions, classics, "stall", better_high=False)
    print("%-16s %3s %11s %24s %10s" % ("vs baseline", "n", "mean dStall", "95% CI", "p(Wilcox)"))
    for c in classics:
        r = rows[c]
        print("%-16s %3d %+11.3f   [%+8.3f, %+8.3f] %10.2g" % (
            LABEL.get(c, c), r["n"], r["mean"], r["ci"][0], r["ci"][1], r["p"]))

    # Suite stall / event aggregates under the committed scorer's convention:
    # totals = sum over the 10 scenarios of the per-scenario 8-seed mean;
    # reduction vs the MEAN of the three classics' totals (full precision).
    print("\n=== SUITE STALL AGGREGATES (sum of per-scenario 8-seed means) ===")
    for key, name in (("stall", "stall seconds"), ("events", "stall events")):
        means = per_scenario_means(sessions, classics, key)
        tot = {a: sum(means[p][a] for p in means) for a in classics + [ML]}
        cl_mean = statistics.mean(tot[c] for c in classics)
        red = (1 - tot[ML] / cl_mean) * 100
        line = "  %-14s" % name
        for c in classics:
            line += " %s %.4f " % (LABEL.get(c, c), tot[c])
        line += "| classic-mean %.4f | ML %.4f | reduction %.1f%%" % (cl_mean, tot[ML], red)
        print(line)

    # home_evening seed-sensitivity annex (for the honest v2 paragraph)
    print("\n=== ANNEX: home_evening_mild_congestion seed sensitivity (mu = R_max) ===")
    prof = "home_evening_mild_congestion"
    print("    %-6s" % "seed" + "".join("%10s" % LABEL.get(c, c) for c in classics)
          + "%10s %10s" % ("ML", "ML-bestCL"))
    for sd in sorted(SEEDS_ORIG) + sorted(SEEDS_EXT):
        a = sessions[(prof, sd)]
        best = max(a[c]["q16"] for c in classics)
        tag = "orig" if sd in SEEDS_ORIG else "ext"
        line = "    %-6s" % f"{sd}"
        for c in classics:
            line += "%10.3f" % a[c]["q16"]
        line += "%10.3f %+10.3f  (%s)" % (a[ML]["q16"], a[ML]["q16"] - best, tag)
        print(line)
    for name, group in (("original seeds 8/29/47/61", SEEDS_ORIG),
                        ("extension seeds 13/37/71/91", SEEDS_EXT),
                        ("all 8 seeds", SEEDS_ORIG + SEEDS_EXT)):
        mlm = statistics.mean(sessions[(prof, sd)][ML]["q16"] for sd in group)
        clm = {c: statistics.mean(sessions[(prof, sd)][c]["q16"] for sd in group)
               for c in classics}
        best_c = max(clm, key=clm.get)
        best = clm[best_c]
        print("    %-28s ML %7.3f  best-classic %7.3f (%s)  delta %+6.1f%%" % (
            name, mlm, best, LABEL.get(best_c, best_c), (mlm - best) / abs(best) * 100))

    print(f"\nProtocol: paired two-sided Wilcoxon signed-rank over the {n_sessions}")
    print("(scenario,seed) sessions; BH-FDR across the 3 QoE tests per mu;")
    print("95% CI = 10k-resample bootstrap of the mean paired difference.")
    print("Evidence: _work/eval_ext5_merged (frozen 4-seed isolated run + "
          "pre-registered 4-seed extension); scorer formula identical to "
          "scripts/score_linear_qoe.py.")


if __name__ == "__main__":
    os.chdir(ROOT)
    main()
