#!/usr/bin/env python3
"""Report for scripts_score_gps_scenarios.py: the ten scenarios easy to hard, then the pool.

Pool statistics are paired and clustered by RECORDING (windows of one trip, and the idle-split pieces of one 5G session, are not independent):
per recording, the mean QoE difference (ours - baseline); one-sample t-test over recordings;
BH-FDR over the baselines. Ours = the committed fallback fcabr_v8 unless OURS is set.
Usage: PYTHONPATH=src python scripts_report_gps.py evidence/gps_scenarios
"""
from __future__ import annotations

import json
import re
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

SHOW = ["ewma", "bola", "robustmpc", "pensieve", "pensieve_v11", "comyco",
        "fcabr_v8", "fcabr_v10", "fcabr_v11", "ceiling"]
BASE = ["ewma", "bola", "robustmpc", "fcabr_safe", "pensieve", "pensieve_v11", "comyco"]


def bh(p):
    p = np.asarray(p)
    o = np.argsort(p)
    adj = np.empty_like(p)
    run = 1.0
    for i in range(len(p) - 1, -1, -1):
        run = min(run, p[o[i]] * len(p) / (i + 1))
        adj[o[i]] = run
    return adj


def main() -> None:
    d = Path(sys.argv[1])
    rows = json.loads((d / "scores.json").read_text())["rows"]
    ours = os.environ.get("OURS", "fcabr_v8")
    lines = []
    w = lambda s="": lines.append(s)
    w(f"# GPS scenarios, easy to hard (faithful linear QoE, mu = 16; higher is better)\n")
    w("| L | network | env | " + " | ".join(SHOW) + " | best non-ceiling |")
    w("|---|---|---|" + "---|" * len(SHOW) + "---|")
    for r in sorted((r for r in rows if r["level"]), key=lambda r: r["level"]):
        best = max((k for k in r["q"] if k != "ceiling"), key=lambda k: r["q"][k])
        w(f"| {r['level']} | {r['network']} | {r['mode']} | "
          + " | ".join(f"{r['q'][k]:.2f}" for k in SHOW) + f" | {best} |")
    w("\nRebuffering (s) per scenario:\n")
    w("| L | " + " | ".join(SHOW) + " |")
    w("|---|" + "---|" * len(SHOW))
    for r in sorted((r for r in rows if r["level"]), key=lambda r: r["level"]):
        w(f"| {r['level']} | " + " | ".join(f"{r['rebuffer_s'][k]:.1f}" for k in SHOW) + " |")

    by_rec = defaultdict(list)
    for r in rows:
        by_rec[re.sub(r"_p\d+$", "", r["recording"])].append(r)   # one 5G session = one cluster
    w(f"\n# Whole GPS pool: {len(rows)} windows, {len(by_rec)} recordings\n")
    w("| controller | mean QoE | bitrate Mb/s | rebuffer s | windows won (best of roster) |")
    w("|---|---|---|---|---|")
    names = [k for k in rows[0]["q"]]
    for k in names:
        won = sum(1 for r in rows if k != "ceiling" and
                  r["q"][k] >= max(v for kk, v in r["q"].items() if kk != "ceiling") - 1e-9)
        w(f"| {k} | {np.mean([r['q'][k] for r in rows]):.3f} | {np.mean([r['bitrate'][k] for r in rows]):.2f}"
          f" | {np.mean([r['rebuffer_s'][k] for r in rows]):.2f} | {won if k != 'ceiling' else '-'} |")

    for o in ("fcabr_v8", "fcabr_v10", "fcabr_v11") if ours == "all" else (ours,):
        w(f"\n## {o} vs each baseline, clustered by recording (n = {len(by_rec)})\n")
        w("| baseline | mean diff (QoE) | % of baseline | recordings won | p | p_adj (BH) |")
        w("|---|---|---|---|---|---|")
        ps, res = [], []
        for b in BASE:
            diffs = np.array([np.mean([r["q"][o] - r["q"][b] for r in v]) for v in by_rec.values()])
            t = stats.ttest_1samp(diffs, 0.0)
            base_mean = np.mean([r["q"][b] for r in rows])
            res.append((b, diffs.mean(), 100 * diffs.mean() / abs(base_mean) if base_mean else float("nan"),
                        int((diffs > 0).sum())))
            ps.append(float(t.pvalue))
        for (b, m, pct, won), p, pa in zip(res, ps, bh(ps)):
            w(f"| {b} | {m:+.3f} | {pct:+.1f}% | {won}/{len(by_rec)} | {p:.3g} | {pa:.3g} |")

        w(f"\n## {o} by network (pool)\n")
        w("| network | windows | " + " | ".join(["bola", "robustmpc", "pensieve", "pensieve_v11", o, "ceiling"]) + " |")
        w("|---|---|" + "---|" * 6)
        for net in sorted({r["network"] for r in rows}):
            R = [r for r in rows if r["network"] == net]
            w(f"| {net} | {len(R)} | " + " | ".join(
                f"{np.mean([r['q'][k] for r in R]):.2f}" for k in ["bola", "robustmpc", "pensieve", "pensieve_v11", o, "ceiling"]) + " |")
    txt = "\n".join(lines)
    (d / "report.md").write_text(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
