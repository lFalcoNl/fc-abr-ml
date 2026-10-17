#!/usr/bin/env python3
"""QoE vs stall operating points on Puffer dev (committed PREREG3 rows): every baseline and the 5-seed mean
of each riskctl candidate P1..P8. Descriptive only (P1..P8 planned with real segment sizes)."""
EXPLORATORY_BANNER = '> **EXPLORATORY, NOT EVIDENCE.** PREREG3-era Puffer dev numbers: about 20 candidates were scored on these same 1500 dev windows (selection-biased), under physics v3 with the defects of AUDIT_2026-10-16.md (RTT counted twice, oracle first decision, near-future RTT, unequal size information). Superseded by PREREG4.'
import json
from pathlib import Path
import numpy as np

def main():
    pts = {}
    for p in sorted(Path("pipeline/dev_runs/p3").glob("P[0-9]*/rows.json")):
        rows = json.loads(p.read_text())["rows"]
        seeds = [k for k in rows[0]["m"] if k.startswith("ml_s")]
        if not pts:
            for b in [k for k in rows[0]["m"] if not k.startswith("ml_s")]:
                pts[b] = {k: float(np.mean([r["m"][b][k] for r in rows])) for k in rows[0]["m"][b]}
        pts[p.parent.name] = {k: float(np.mean([np.mean([r["m"][s][k] for s in seeds]) for r in rows]))
                              for k in rows[0]["m"]["ml_s0"]}
    keys = ["qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "bitrate_mbps"]
    lines = [EXPLORATORY_BANNER + "\n\n" + "# QoE vs stalls, Puffer dev (1500 windows), committed rows\n",
             "| controller | " + " | ".join(keys) + " |", "|---|" + "---|" * len(keys)]
    for n, v in sorted(pts.items(), key=lambda kv: -kv[1]["qoe_lin"]):
        lines.append(f"| {n} | " + " | ".join(f"{v[k]:.4f}" for k in keys) + " |")
    text = "\n".join(lines) + "\n"
    Path("analysis_nistall/operating_curve.md").write_text(text)
    print(text)

main()
