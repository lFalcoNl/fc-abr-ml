"""R15 N3c-B price (coordinator 2026-11-06T00:31Z), offline on the D300 rows of the pick and N3c kappa 5.59 (fixed code; runs/m/d300_s1fix_f100k76):
  v1 = (pooled per-session VMAF-sum gain of N3c over the pick) / (pooled per-session extra TOTAL kbit of N3c over the pick)   [VMAF points per kbit]
the break-even price of N3c's extra bytes, charged in J only on re-downloaded (replacement) kbit along the search path (lever srch_rdk); v2 = 2 v1.
First-order (average, not a solved bytes-return level): disclosed in the LEDGER.  python3 -I n3cb_price.py [ROWS_DIR]"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parent / (sys.argv[1] if len(sys.argv) > 1 else "runs/m/d300_s1fix_f100k76")
P = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2"


def ld(k):
    return {json.loads(x)["i"]: json.loads(x) for f in glob.glob(str(D / f"{k}.s*of4.jsonl")) for x in open(f)}


a, b = ld(P), ld(P + "_fs_swk5.59")
ids = sorted(a)
assert sorted(b) == ids and len(ids) == 300
slow = np.array([a[i]["stratum"] == "slow" for i in ids])


def pool(x):
    return 0.5 * x[slow].mean() + 0.5 * x[~slow].mean()


dv = pool(np.array([b[i]["m"]["vmaf_mean"] - a[i]["m"]["vmaf_mean"] for i in ids])) * 50
db = pool(np.array([b[i]["m"]["total_bytes"] - a[i]["m"]["total_bytes"] for i in ids])) * 8 / 1000
dr = pool(np.array([b[i]["m"]["redownload_bytes"] - a[i]["m"]["redownload_bytes"] for i in ids])) * 8 / 1000
v1 = dv / db
print(json.dumps({"vmaf_sum_gain": round(dv, 3), "extra_total_kbit": round(db, 1), "extra_redownload_kbit": round(dr, 1), "v1": float(f"{v1:.3g}"),
                  "v2": float(f"{2 * v1:.3g}")}))
