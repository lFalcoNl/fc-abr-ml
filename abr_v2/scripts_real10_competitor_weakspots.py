#!/usr/bin/env python3
"""How many weak spots does each of the 7 classical competitors have against the other 6?

Context for the v4 goal "no weak spots": on a development rows.json, for every competitor and every
metric, a paired Wilcoxon test against each other competitor (Bonferroni over the 6 rivals). A weak
spot = significantly worse in the metric's direction. If every classical algorithm has many, metrics
trade off against each other (bitrate vs stalls vs switches), and "better than all 7 on every metric"
is a bar no algorithm meets. Development data only; no test set is read.

Usage: PYTHONPATH=src python scripts_real10_competitor_weakspots.py evidence/real10/v4/dev/v4_d5/rows.json OUT.md
"""
import json
import sys

import numpy as np
from scipy.stats import wilcoxon

C = ["dashjs_throughput", "bola", "dashjs_dynamic", "bba0", "hlsjs", "festive", "robustmpc"]
M = {"qoe": 1, "bitrate_mbps": 1, "rebuffer_s": -1, "stall_events": -1, "any_stall": -1,
     "longest_stall_s": -1, "switches": -1, "smoothness": -1, "oscillations": -1, "startup_s": -1}


def main() -> None:
    rows = json.load(open(sys.argv[1]))["rows"]
    lines = [f"# Weak spots of each classical competitor against the other six ({len(rows)} development sessions)\n",
             f"Source: {sys.argv[1]}. Paired Wilcoxon, Bonferroni over the 6 rivals (p < 0.05/6); "
             "weak spot = significantly worse in the metric's direction.\n",
             "| competitor | weak spots | metrics where it is worse than some rival |", "|---|---|---|"]
    for c in C:
        worse: dict[str, list[str]] = {}
        for m, sgn in M.items():
            for o in C:
                if o == c:
                    continue
                d = sgn * (np.array([r["m"][c][m] for r in rows]) - np.array([r["m"][o][m] for r in rows]))
                if np.all(d == 0):
                    continue
                if wilcoxon(d).pvalue < 0.05 / (len(C) - 1) and d.mean() < 0:
                    worse.setdefault(m, []).append(o)
        n = sum(len(v) for v in worse.values())
        lines.append(f"| {c} | {n} | " + "; ".join(f"{m} (vs {', '.join(v)})" for m, v in worse.items()) + " |")
    open(sys.argv[2], "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
