#!/usr/bin/env python3
"""QoE of each variant against every competitor by link-rate band (session median of the trace).

The Malaysian test windows run at about 2.2 to 2.5 Mb/s, so the 1.5 to 5 Mb/s band of the development
pool is the regime that decides the test. Development data only.
Usage: PYTHONPATH=src python scripts_real10_v4_rateband.py evidence/real10/v4/dev/<run>/rows.json [OUT.md]
"""
import json
import sys

import numpy as np
from scipy.stats import ttest_rel, wilcoxon

import scripts_real10_v4 as v

BANDS = ((0.0, 1.5), (1.5, 3.0), (2.0, 5.0), (5.0, 16.0), (16.0, 1e9))


def main() -> None:
    d = json.load(open(sys.argv[1]))
    suite, _, _ = v.dev_pool()
    tr = {w.name: w for _, w in suite}
    med = {r["name"]: float(np.median([s.bandwidth_kbps for s in tr[r["name"]].samples])) / 1000 for r in d["rows"]}
    comps = [n for n in d["rows"][0]["m"] if n not in d["specs"]]
    lines = [f"# QoE by link-rate band ({sys.argv[1]})\n",
             "Cells: mean difference / median difference vs the competitor; * = p < 0.05 (paired t / Wilcoxon).\n"]
    for lo, hi in BANDS:
        rk = [r for r in d["rows"] if lo <= med[r["name"]] < hi]
        if len(rk) < 10:
            continue
        lines += [f"\n## {lo}-{hi if hi < 1e8 else 'inf'} Mb/s (n={len(rk)})\n",
                  "| variant | QoE | stalled | " + " | ".join(comps) + " |", "|---|---|---|" + "---|" * len(comps)]
        for tag in d["specs"]:
            a = np.array([r["m"][tag]["qoe"] for r in rk])
            cells = []
            for c in comps:
                dd = a - np.array([r["m"][c]["qoe"] for r in rk])
                pt = ttest_rel(a, a - dd).pvalue if np.any(dd) else 1.0
                pw = wilcoxon(dd).pvalue if np.any(dd) else 1.0
                cells.append(f"{dd.mean():+.2f}{'*' if pt < 0.05 else ''} / {np.median(dd):+.2f}{'*' if pw < 0.05 else ''}")
            stalled = np.mean([r["m"][tag]["any_stall"] for r in rk])
            lines.append(f"| {tag} | {a.mean():.2f} | {stalled:.2f} | " + " | ".join(cells) + " |")
    text = "\n".join(lines) + "\n"
    if len(sys.argv) > 2:
        open(sys.argv[2], "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
