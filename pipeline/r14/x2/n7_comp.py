"""N7 (LEDGER_X2.md N7): descriptive comparison of each cell and N3c vs the 4 comparators on d300 (pooled 0.5 slow + 0.5 normal, recording-clustered
bootstrap B 2000 seed 14): total_bytes and redownload_bytes (ML − comparator; + = ML uses more), rebuffer ratio vs ThroughputRule (comparator − ML; + = ML better).
  python3 -I n7_comp.py ROWS_DIR KEY[,KEY...]   (keys looked up in ROWS_DIR, the N3c base in runs/m/d300_r15c_r150k76)"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

CAND = Path(__file__).resolve().parents[1] / "w3" / "cand15"
N3C = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk5.59"
COMP = {"dashjs_throughput": "sel_v2k76imod/dashjs_throughput", "dashjs_bola": "sel_v2k76imod/dashjs_bola",
        "robustmpc": "sel_v2k76imod/released_robustmpc", "fugu": "sel_v2_x1ck76/released_fugu"}


def rows(p):
    out = {}
    for f in glob.glob(str(CAND / "runs" / f"{p}.s*of*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); out[r["i"]] = r
    return out


def stat(d, st, rec, B=2000):
    rng = np.random.default_rng(14)
    tot, est = np.zeros(B), 0.0
    for s in (True, False):
        m = st == s
        u, inv = np.unique(rec[m], return_inverse=True)
        sums, cnt = np.bincount(inv, weights=d[m]), np.bincount(inv).astype(float)
        idx = rng.integers(0, len(u), (B, len(u)))
        tot += 0.5 * sums[idx].sum(1) / cnt[idx].sum(1); est += 0.5 * d[m].mean()
    return est, np.percentile(tot, 2.5), np.percentile(tot, 97.5)


def main():
    d, keys = sys.argv[1], sys.argv[2].split(",")
    wins = json.loads((CAND / "lists" / "d300.json").read_text())["windows"]
    I = [w["i"] for w in wins]; st = np.array([w["stratum"] == "slow" for w in wins]); rec = np.array([w["name"].split("#")[0] for w in wins])
    cells = {"N3c": rows(f"m/d300_r15c_r150k76/{N3C}")} | {k.split("abrnever_j2")[-1] or k: rows(f"m/{d}/{k}") for k in keys}
    comps = {c: rows(p) for c, p in COMP.items()}
    print("| cell | " + " | ".join(f"bytes vs {c} (MB)" for c in COMP) + " | " + " | ".join(f"redownload vs {c} (MB)" for c in COMP) + " | rebuffer vs Thr (+ = ML better) |")
    print("|" + "---|" * (2 * len(COMP) + 2))
    for cn, R in cells.items():
        assert all(i in R for i in I), (cn, len(R))
        cs = []
        for f in ("total_bytes", "redownload_bytes"):
            for c, C in comps.items():
                e, lo, hi = stat(np.array([(R[i]["m"][f] - C[i]["m"][f]) / 1e6 for i in I]), st, rec)
                cs.append(f"{e:+.2f} [{lo:+.2f}, {hi:+.2f}]")
        e, lo, hi = stat(np.array([comps["dashjs_throughput"][i]["m"]["rebuffer_ratio"] - R[i]["m"]["rebuffer_ratio"] for i in I]), st, rec)
        cs.append(f"{e:+.5f} [{lo:+.5f}, {hi:+.5f}]")
        print(f"| {cn} | " + " | ".join(cs) + " |")


main()
