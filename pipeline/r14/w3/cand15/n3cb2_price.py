"""R15 N3c-B2 total-kbit price (owner decision via coordinator 2026-11-06T01:09Z), fixed offline from the SEL Stage 2-B rows (R15-0 cell) before any run.
First attempt (average VMAF-sum gap / total-kbit gap of N3c-B v1 vs BOLA) gave 0.0135 VMAF/kbit: rejected before any run because, charged on ALL kbit, it exceeds
the VMAF of a whole segment (a 6,000-kbit top-rung segment would cost ~81 points) - an average ratio, not the marginal trade-off a per-kbit price acts on.
Registered calibration (marginal, first-order, no re-planning): for every played segment of every SEL window (V4 primary rungs, stage0.v4_rungs), the VMAF lost per
kbit saved by stepping it down one rung, m = (VMAF[r][i] - VMAF[r-1][i]) / (kbit[r][i] - kbit[r-1][i]); bytes saved at price p = sum over segments with m < p of
the step's kbit; v1 = the smallest p whose pooled (50/50) per-session saving >= N3c-B v1's pooled excess total bytes over BOLA; v2 = 1.5 v1.
  python3 -I n3cb2_price.py"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

C = Path(__file__).resolve().parent
sys.path[:0] = [str(C.parent / "sim15"), str(C)]
import score_main as SM  # noqa: E402
import stage0  # noqa: E402

med = SM.load()
V, Z = med["vmaf"], med["sizes"]
VM = {int(r): v for r, v in V["per_segment"].items()}          # vmaf_table.json per_segment[rung][index] (the gate's VMAF)
ml = {json.loads(x)["i"]: json.loads(x) for f in glob.glob(str(C / "runs/m/sel_s2b_r150k76/*_rdk0.000529.s*of4.jsonl")) for x in open(f)}
bo = {json.loads(x)["i"]: json.loads(x) for f in glob.glob(str(C / "runs/sel_v2k76imod/dashjs_bola.s*")) for x in open(f)}
ids = sorted(ml)
assert len(ids) == 1200 and sorted(bo) == ids
slow = np.array([ml[i]["stratum"] == "slow" for i in ids])


def pool(x):
    return 0.5 * x[slow].mean() + 0.5 * x[~slow].mean()


def vm(r, i):
    return float(VM[r][i])


excess = pool(np.array([ml[i]["m"]["total_bytes"] - bo[i]["m"]["total_bytes"] for i in ids], float)) * 8 / 1000     # kbit per session
steps = []                                                                                                            # (window index, m, kbit saved)
for j, i in enumerate(ids):
    for idx, r in enumerate(stage0.v4_rungs(ml[i])):
        if r > 0:
            dk = (float(Z[str(r)][idx]) - float(Z[str(r - 1)][idx])) * 8 / 1000
            if dk > 0:
                steps.append((j, (vm(r, idx) - vm(r - 1, idx)) / dk, dk))
w = np.array([s[0] for s in steps])
m = np.array([s[1] for s in steps])
k = np.array([s[2] for s in steps])
grid = np.unique(np.quantile(m, np.linspace(0, 1, 2001)))
saved = []
for p in grid:
    per = np.bincount(w[m < p], weights=k[m < p], minlength=len(ids))
    saved.append(pool(per))
saved = np.array(saved)
v1 = float(grid[np.flatnonzero(saved >= excess)[0]])
print(json.dumps({"excess_total_kbit_vs_bola": round(excess, 1), "v1": float(f"{v1:.3g}"), "v2": float(f"{1.5 * v1:.3g}"),
                  "segments": len(steps), "share_of_steps_below_v1": round(float((m < v1).mean()), 3)}))
