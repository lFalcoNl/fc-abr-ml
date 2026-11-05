"""Offline kill gate (pre-registered, LEDGER_X2.md): on every train6 decision of rounds 0..r, the student of the OTHER fold (cross-fit), one-step clairvoyant
regret c[r_variant] - c[r_pick] (c = max Jt - Jt, J units = VMAF-sum - lam * stall-s), pooled 0.5 slow + 0.5 normal (decision means within stratum),
recording-clustered bootstrap (B = 2000, resample recordings within stratum, seed 14).  Kill if the upper 95% bound >= 0.
Also: agreement with the teacher's label and with the pick.   python3 -I gate.py ROUND [model_round]"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import student as ST  # noqa: E402
from fit import load  # noqa: E402


def pooled_boot(diff, slow, rec, B=2000, seed=14):
    rng = np.random.default_rng(seed)
    est, bs = 0.0, np.zeros(B)
    for st in (True, False):
        m = slow == st
        recs, inv = np.unique(rec[m], return_inverse=True)
        sums = np.bincount(inv, weights=diff[m]); cnt = np.bincount(inv).astype(float)
        est += 0.5 * sums.sum() / cnt.sum()
        idx = rng.integers(0, len(recs), size=(B, len(recs)))
        bs += 0.5 * sums[idx].sum(1) / cnt[idx].sum(1)
    return est, float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


def main():
    rnd = int(sys.argv[1]); mr = int(sys.argv[2]) if len(sys.argv) > 2 else rnd
    d = load(range(rnd + 1))
    c = d["Jt"].max(1, keepdims=True) - d["Jt"]
    Z = np.zeros((len(c), ST.N))
    s = {}
    for fo in (0, 1):
        net = ST.Net(HERE / "models" / f"r{mr}_f{1 - fo}.npz")
        m = d["fold"] == fo
        Z[m] = net.logits(d["X"][m].astype(np.float64)); s[fo] = net.s
    ix = np.arange(len(c))
    cp = c[ix, d["r_pick"].astype(int)]
    out = {"round": rnd, "model_round": mr, "n": int(len(c)), "pick_regret": pooled_boot(cp, d["slow"], d["rec"])[0]}
    y = np.array([ST.first_max(j) for j in d["Jt"]])
    for mode in ("a", "top3", "prior"):
        r = np.array([ST.act(mode, Z[i], d["comb"][i].astype(float), s[int(d["fold"][i])]) for i in ix])
        diff = c[ix, r] - cp
        est, lo, hi = pooled_boot(diff, d["slow"], d["rec"])
        out[mode] = {"d_regret": est, "ci": [lo, hi], "kill": bool(hi >= 0), "agree_teacher": float((r == y).mean()), "agree_pick": float((r == d["r_pick"]).mean()),
                     "by_round": {int(q): float(np.mean(diff[d["round"] == q])) for q in np.unique(d["round"])}}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
