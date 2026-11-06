"""R15 N3c kappa (coordinator 19:57Z), offline on the N3 Stage-1 rows (runs/d300_v2imod_s1f100k76, f100 D300 imod K76): price of one dB of on-screen
switch magnitude in J units (VMAF points summed over segments) at which N3's extra switching breaks even with what it bought:
  kappa1 = (pooled mean per-session VMAF-sum gain of N3 vs pick) / (pooled mean per-session switch-part-sum increase, dB),
per-session sums = per-segment mean x 50 (V4 scores k = 50), switch part (= sum over the 49 transitions)/49 x 49; pooled 0.5 slow + 0.5 normal.
First-order (average, not marginal): the cost is charged per decision on the candidate's own switch only.  kappa2 = 2 kappa1.
  python3 -I n3c_kappa.py [ROWS_DIR]"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parent / (sys.argv[1] if len(sys.argv) > 1 else "runs/d300_v2imod_s1f100k76")   # rows dir (00:00Z redo: runs/m/d300_s1fix_f100k76)
P = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2"


def ld(k):
    return {json.loads(x)["i"]: json.loads(x) for f in glob.glob(str(D / f"{k}.s*of4.jsonl")) for x in open(f)}


a, b = ld(P), ld(P + "_fs")
ids = sorted(a)
assert sorted(b) == ids and len(ids) == 300
slow = np.array([a[i]["stratum"] == "slow" for i in ids])


def pool(x):
    return 0.5 * x[slow].mean() + 0.5 * x[~slow].mean()


dv = pool(np.array([b[i]["m"]["vmaf_mean"] - a[i]["m"]["vmaf_mean"] for i in ids])) * 50
ds = pool(np.array([b[i]["m"]["ssim_db_switch_part"] - a[i]["m"]["ssim_db_switch_part"] for i in ids])) * 49
k1 = round(dv / ds, 2)
print(json.dumps({"vmaf_sum_gain": round(dv, 3), "switch_db_sum_increase": round(ds, 3), "kappa1": k1, "kappa2": round(2 * k1, 2)}))
