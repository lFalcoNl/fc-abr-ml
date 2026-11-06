"""N8 kappa: W3's cand15/n3c_kappa.py formula, unchanged, with the two row keys as arguments (the script hard-codes pick / pick_fs):
  kappa1 = pooled per-session VMAF-sum gain of A (the combined planner at kappa 0) vs the pick / pooled per-session switch-part-sum increase (dB); kappa2 = 2 kappa1.
  python3 -I n8_kappa.py ROWS_DIR PICK_KEY A_KEY"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

D = Path(sys.argv[1])
P, A = sys.argv[2], sys.argv[3]


def ld(k):
    return {json.loads(x)["i"]: json.loads(x) for f in glob.glob(str(D / f"{k}.s*of4.jsonl")) for x in open(f)}


a, b = ld(P), ld(A)
ids = sorted(a)
assert sorted(b) == ids and len(ids) == 300
slow = np.array([a[i]["stratum"] == "slow" for i in ids])


def pool(x):
    return 0.5 * x[slow].mean() + 0.5 * x[~slow].mean()


dv = pool(np.array([b[i]["m"]["vmaf_mean"] - a[i]["m"]["vmaf_mean"] for i in ids])) * 50
ds = pool(np.array([b[i]["m"]["ssim_db_switch_part"] - a[i]["m"]["ssim_db_switch_part"] for i in ids])) * 49
k1 = round(dv / ds, 2)
print(json.dumps({"vmaf_sum_gain": round(dv, 3), "switch_db_sum_increase": round(ds, 3), "kappa1": k1, "kappa2": round(2 * k1, 2)}))
