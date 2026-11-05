"""R14 X1 N4 pre-filter (LEDGER_X1 "N4"): X0 = features6 vs X1 = features6 + the 8 N4 inputs, same quantile MLP / folds / seeds as b0_gate.py.
PASS iff slow pinball (h <= 8 s) >= 2% lower with X1 (mean over 3 seeds x 2 folds), lower in both folds, and slow mean |coverage - tau| at P05/P20/P50
(h <= 8 s) not worse by more than 0.005.   python3 -I n4_gate.py CAL.npz OUT.json"""
import hashlib
import json
import sys

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import b0_gate as B  # noqa: E402

IDX = [list(B.TAUS).index(t) for t in (0.05, 0.2, 0.5)]


def main():
    cal, out = sys.argv[1:3]
    d = dict(np.load(cal))
    ok = np.isfinite(d["R"]).all(1) & (d["R"] > 0).all(1)
    d = {k: v[ok] for k, v in d.items()}
    Y = np.log(d["R"] / d["lvl"][:, None])
    X0 = d["feats"].astype(np.float64)
    X1 = np.column_stack([X0, d["n4"].astype(np.float64)])
    fold = np.array([int(hashlib.sha1(str(r).encode()).hexdigest()[:8], 16) % 2 for r in d["rec"]])
    slow = d["stratum"] == 1
    res = {"n": int(len(Y)), "n_slow": int(slow.sum()), "n4_valid_share_slow": float((d["n4"][slow, 2] > 0).mean()), "per": []}
    for seed in range(3):
        for f in (0, 1):
            tr, te = fold != f, fold == f
            row = {"seed": seed, "fold": f}
            for nm, X in (("X0", X0), ("X1", X1)):
                q = B.fit_predict(X[tr], Y[tr], X[te], 100 * seed + f)
                pb = B.pinball(q, Y[te])
                s = slow[te]
                cov = [(Y[te][s][:, B.HMASK] <= q[s][:, i, :][:, B.HMASK]).mean() for i in IDX]
                row[nm] = {"pin_slow_h8": float(pb[s][:, :, B.HMASK].mean()), "pin_normal_h8": float(pb[~s][:, :, B.HMASK].mean()),
                           "cov_slow_h8": [float(c) for c in cov], "covdev_slow": float(np.mean([abs(c - t) for c, t in zip(cov, (0.05, 0.2, 0.5))]))}
            res["per"].append(row)
            print(json.dumps(row), flush=True)
    P = res["per"]
    red = [1 - r["X1"]["pin_slow_h8"] / r["X0"]["pin_slow_h8"] for r in P]
    by_fold = {f: float(np.mean([1 - r["X1"]["pin_slow_h8"] / r["X0"]["pin_slow_h8"] for r in P if r["fold"] == f])) for f in (0, 1)}
    dcov = float(np.mean([r["X1"]["covdev_slow"] - r["X0"]["covdev_slow"] for r in P]))
    res.update(pinball_reduction_slow_h8_mean=float(np.mean(red)), pinball_reduction_by_fold=by_fold,
               pinball_reduction_normal_h8=float(np.mean([1 - r["X1"]["pin_normal_h8"] / r["X0"]["pin_normal_h8"] for r in P])),
               covdev_change_slow=dcov)
    res["PASS"] = bool(res["pinball_reduction_slow_h8_mean"] >= 0.02 and all(v > 0 for v in by_fold.values()) and dcov <= 0.005)
    open(out, "w").write(json.dumps(res, indent=1))
    print({k: v for k, v in res.items() if k != "per"})


if __name__ == "__main__":
    main()
