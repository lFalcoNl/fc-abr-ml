"""N5 pre-filter (b): held-out one-step clairvoyant regret of M_r vs M_{r-1} on the same H windows (n5_collect.py outputs on lists/held.json).
Per window mean regret per decision; Δ = M_r − M_{r-1} paired by window (one window per recording, so window = cluster); pooled 0.5 slow + 0.5 normal;
bootstrap B = 2000 (rng 15600) within strata.  IMPROVES iff the upper 95% bound < 0.
  python3 -I n5_heldout.py DIR_PREV DIR_NEW"""
import json
import sys
from pathlib import Path

import numpy as np


def per_window(dd):
    parts = [dict(np.load(f)) for f in sorted(Path(dd).glob("s*of*.npz")) if ".tmp" not in f.name]
    d = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
    c = d["Jt"].max(1) - d["Jt"][np.arange(len(d["r"])), d["r"].astype(int)]
    out = {}
    for w in np.unique(d["win"]):
        m = d["win"] == w
        out[int(w)] = (float(c[m].mean()), bool(d["slow"][m][0]))
    return out


def main():
    a, b = per_window(sys.argv[1]), per_window(sys.argv[2])
    ws = sorted(set(a) & set(b))
    assert len(ws) == len(a) == len(b), (len(a), len(b), len(ws))
    da = np.array([a[w][0] for w in ws]); db = np.array([b[w][0] for w in ws]); sl = np.array([a[w][1] for w in ws])
    diff = db - da
    rng = np.random.default_rng(15600)
    bs = np.zeros(2000)
    for st in (True, False):
        v = diff[sl == st]
        bs += 0.5 * v[rng.integers(0, len(v), (2000, len(v)))].mean(1)
    est = 0.5 * diff[sl].mean() + 0.5 * diff[~sl].mean()
    lo, hi = np.percentile(bs, [2.5, 97.5])
    out = {"n_windows": len(ws), "regret_prev": {"slow": float(da[sl].mean()), "normal": float(da[~sl].mean())},
           "regret_new": {"slow": float(db[sl].mean()), "normal": float(db[~sl].mean())},
           "delta_pooled": float(est), "ci95": [float(lo), float(hi)], "delta_slow": float(diff[sl].mean()), "delta_normal": float(diff[~sl].mean()),
           "IMPROVES": bool(hi < 0)}
    print(json.dumps(out, indent=1))


main()
