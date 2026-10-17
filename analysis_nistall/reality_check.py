#!/usr/bin/env python3
"""Reality check for the claim "QoE non-inferior, significantly fewer stalls" on COMMITTED dev rows only.

Puffer dev (PREREG3, P1..P8, 5 seeds each) and the real10 / GPS dev pool (PREREG, c1..c14). Candidate =
mean over its 5 seeds per window; competitors: the best baseline by pooled linear QoE on that split, BOLA,
Pensieve v12 / ctrl13. Recording-clustered paired bootstrap (10,000), 95% CI of the mean difference in the
metric's GOOD direction (positive = candidate better). No new simulation; no test data.
"""
EXPLORATORY_BANNER = '> **EXPLORATORY, NOT EVIDENCE.** PREREG3-era Puffer dev numbers: about 20 candidates were scored on these same 1500 dev windows (selection-biased), under physics v3 with the defects of AUDIT_2026-10-16.md (RTT counted twice, oracle first decision, near-future RTT, unequal size information). Superseded by PREREG4.'
import json, sys
from pathlib import Path
import numpy as np

B = 10000
def boot(d, cl, seed=0):
    from abr.eval.clustered import replicate_means
    m = replicate_means(d, cl, B, seed)
    return float(d.mean()), float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))

def table(rows, mkey, metrics, comps, label):
    seeds = [k for k in rows[0][mkey] if k.startswith("ml_s")]
    cl = [r["name"].split("#")[0] for r in rows]
    out = []
    for c in comps:
        cells = []
        for key, sign in metrics:
            ml = np.array([np.mean([r[mkey][s][key] for s in seeds]) for r in rows])
            bv = np.array([r[mkey][c][key] for r in rows])
            m, lo, hi = boot(sign * (ml - bv), cl)
            star = "*" if lo > 0 else ("(-)" if hi < 0 else "")
            cells.append(f"{m:+.3f} [{lo:+.3f}, {hi:+.3f}]{star}")
        out.append(f"| {label} | {c} | " + " | ".join(cells) + " |")
    return out

def main():
    out = [EXPLORATORY_BANNER + "\n\n" + "# Reality check: QoE and stalls vs fair baselines (committed dev rows)\n",
           "Cells: mean difference in the GOOD direction (positive = candidate better), 95% clustered-bootstrap CI; "
           "* = CI above 0 (better), (-) = CI below 0 (worse). Candidate = 5-seed mean.\n"]
    P3 = [("qoe_lin", 1), ("rebuffer_s", -1), ("rebuffer_ratio", -1), ("stall_count", -1), ("longest_stall_s", -1), ("stalled", -1)]
    out += ["## Puffer dev (PREREG3; 1500 windows). NOTE: P1..P8 planned with REAL segment sizes (parity audit), "
            "an information advantage over the baselines.\n",
            "| candidate | vs | QoE lin | rebuffer s | rebuffer ratio | stall count | longest stall s | stalled share |",
            "|---|---|---|---|---|---|---|---|"]
    for p in sorted(Path("pipeline/dev_runs/p3").glob("P[0-9]*/rows.json")):
        rows = json.loads(p.read_text())["rows"]
        out += table(rows, "m", P3, ["mpc", "bola", "pensieve_v12", "pensieve_ctrl13"], p.parent.name)
    R10 = [("qoe", 1), ("rebuffer_s", -1), ("longest_stall_s", -1), ("any_stall", -1)]
    out += ["\n## real10 + GPS dev pool (PREREG; 1014 windows). rebuffer includes startup; no stall count stored. "
            "c1..c14 also planned with real sizes.\n",
            "| candidate | vs | QoE | rebuffer s (incl. startup) | longest stall s | stalled share |", "|---|---|---|---|---|---|"]
    for name in ("c1", "c9", "c14"):
        p = Path(f"pipeline/dev_runs/{name}/rows.json")
        if p.exists():
            rows = json.loads(p.read_text())["rows"]
            out += table(rows, "m", R10, ["bola", "robustmpc", "pensieve_v12"], name)
    text = "\n".join(out) + "\n"
    Path("analysis_nistall/reality_check.md").write_text(text)
    print(text)

main()
