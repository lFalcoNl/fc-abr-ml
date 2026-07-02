#!/usr/bin/env python3
"""Significance statistics for the PAPER, computed ONLY on the isolated
reproducible dataset (backend/heldout_isolated) under the paper's own
committed linear-QoE scorer logic (scripts/score_linear_qoe.py):

    QoE = mean_n q(R_n) - mu * stall_s / N - mean_n |q(R_{n+1}) - q(R_n)|,
    q(R) = target bitrate in Mb/s;  mu = R_max (primary) and 4.3 (sensitivity).

Adds what Section 6.5 lacks: paired Wilcoxon signed-rank per baseline over the
40 (scenario, seed) sessions, Benjamini-Hochberg FDR across the 3 QoE tests,
10k-resample bootstrap 95% CI of the mean paired difference, and the
per-scenario win count vs the best classic at BOTH mu values (the promised
sensitivity check). Deterministic; no data outside the isolated folder.
"""
import json, glob, math, os, statistics, sys
from collections import defaultdict

import numpy as np
from scipy.stats import wilcoxon

FOLDER = "backend/heldout_isolated"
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
    """{(profile, seed): {algo: {'q16':, 'q43':, 'stall':}}}"""
    out = defaultdict(dict)
    for f in sorted(glob.glob(os.path.join(FOLDER, "*.json"))):
        d = json.load(open(f))
        m = d.get("metadata", {})
        algo = m.get("algo") or m.get("algorithm")
        prof, seed = m.get("profile"), m.get("seed")
        res = d.get("results", [])
        if not algo or not prof or not res:
            continue
        stall = float(d.get("summary", {}).get("stall_seconds") or 0)
        out[(prof, seed)][algo] = {
            "q16": linear_qoe(res, stall, MU_PRIMARY),
            "q43": linear_qoe(res, stall, MU_SENS),
            "stall": stall,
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


def scenario_wins(sessions, classics, key):
    """Paper-style: per scenario, mean over seeds; win = ML mean > best classic mean."""
    per = defaultdict(lambda: defaultdict(list))
    for (prof, seed), a in sessions.items():
        for algo, v in a.items():
            per[prof][algo].append(v[key])
    wins, rows = 0, []
    for prof in sorted(per):
        mlm = statistics.mean(per[prof][ML])
        best = max((statistics.mean(per[prof][c]) for c in classics
                    if c in per[prof]), default=float("-inf"))
        w = mlm > best
        wins += int(w)
        rows.append((prof, mlm, best, "WIN" if w else "loss"))
    return wins, rows


def main():
    sessions = load()
    classics = sorted({a for s in sessions.values() for a in s} - {ML})
    n_sessions = len(sessions)
    print(f"Isolated dataset: {n_sessions} (scenario,seed) sessions x "
          f"{1+len(classics)} algos  [{FOLDER}]")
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
        wins, rows_s = scenario_wins(sessions, classics, key)
        print(f"  per-scenario wins vs best classic: {wins}/10")
        for prof, mlm, best, verdict in rows_s:
            print("    %-34s ML %7.3f  best-classic %7.3f  %s" % (prof, mlm, best, verdict))
    print("\n=== STALL SECONDS (lower better) ===")
    rows = paired_tests(sessions, classics, "stall", better_high=False)
    print("%-16s %3s %11s %24s %10s" % ("vs baseline", "n", "mean dStall", "95% CI", "p(Wilcox)"))
    for c in classics:
        r = rows[c]
        print("%-16s %3d %+11.3f   [%+8.3f, %+8.3f] %10.2g" % (
            LABEL.get(c, c), r["n"], r["mean"], r["ci"][0], r["ci"][1], r["p"]))
    print("\nProtocol: paired two-sided Wilcoxon signed-rank over the 40")
    print("(scenario,seed) sessions; BH-FDR across the 3 QoE tests per mu;")
    print("95% CI = 10k-resample bootstrap of the mean paired difference.")


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    main()
