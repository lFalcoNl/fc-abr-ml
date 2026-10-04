#!/usr/bin/env python3
"""Per-environment analysis for REGIME_STUDY_RULE.md: in which environment types is the ML
significantly better, and than whom? All 10 types and all 7 baselines are reported.

Per type: paired difference ML - baseline over the 40 independent sessions, one-sample t-test,
BH-FDR over all type x baseline tests. A type is "ML significantly better than every baseline"
only if all 7 adjusted p < 0.05 with positive differences.
Usage: python scripts_regime_report.py evidence/v12/regime_study.json
"""
import json, sys
import numpy as np
from scipy import stats

d = json.load(open(sys.argv[1]))
rows = d["rows"]
ours = "arbiter"
names = [k for k in rows[0]["q"] if k != ours]
types = sorted({r["group"] for r in rows}, key=lambda g: -np.mean([r["q"][ours] for r in rows if r["group"] == g]))
tests = []
for g in types:
    R = [r for r in rows if r["group"] == g]
    for b in names:
        diff = np.array([r["q"][ours] - r["q"][b] for r in R])
        tests.append((g, b, diff.mean(), float(stats.ttest_1samp(diff, 0.0).pvalue), int((diff > 0).sum()), len(diff)))
p = np.array([t[3] for t in tests])
o = np.argsort(p); adj = np.empty(len(p)); run = 1.0
for i in range(len(p) - 1, -1, -1):
    run = min(run, p[o[i]] * len(p) / (i + 1)); adj[o[i]] = run
lines = ["# Regime study: where is the ML significantly better? (fresh synthetic, 40 sessions per type)\n",
         "Mean QoE per type (faithful, mu = 16). Bold = best controller in that type.\n",
         "| type | " + " | ".join(names + [ours]) + " | verdict |", "|---|" + "---|" * (len(names) + 2)]
verdicts = {}
for g in types:
    R = [r for r in rows if r["group"] == g]
    m = {k: np.mean([r["q"][k] for r in R]) for k in names + [ours]}
    best = max(m, key=m.get)
    sig = {b: (dm, pa) for (gg, b, dm, _, _, _), pa in zip(tests, adj) if gg == g}
    better = [b for b, (dm, pa) in sig.items() if dm > 0 and pa < 0.05]
    worse = [b for b, (dm, pa) in sig.items() if dm < 0 and pa < 0.05]
    if len(better) == len(names):
        v = "ML SIGNIFICANTLY BETTER THAN ALL"
    elif worse:
        v = f"ML significantly WORSE than {', '.join(worse)}"
    else:
        v = f"better than {len(better)}/{len(names)}; ties the rest"
    verdicts[g] = v
    lines.append(f"| {g} | " + " | ".join((f"**{m[k]:.2f}**" if k == best else f"{m[k]:.2f}") for k in names + [ours]) + f" | {v} |")
lines += ["\nML minus each baseline per type (sessions won of 40, BH-adjusted p over all 70 tests):\n",
          "| type | " + " | ".join(names) + " |", "|---|" + "---|" * len(names)]
for g in types:
    cells = []
    for (gg, b, dm, _, won, n), pa in zip(tests, adj):
        if gg == g:
            star = "*" if pa < 0.05 else ""
            cells.append(f"{dm:+.2f} ({won}/{n}, p {pa:.3f}){star}")
    lines.append(f"| {g} | " + " | ".join(cells) + " |")
lines.append("\n`*` = significant after BH correction.")
txt = "\n".join(lines)
open(sys.argv[1].replace(".json", "_report.md"), "w").write(txt + "\n")
print(txt)
