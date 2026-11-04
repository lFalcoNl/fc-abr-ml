"""strat16 value-function trainer: cross-fitted by RECORDING (K folds), then a final model on all data.
  python3 -I train_vf.py --data /home/user/vf15_data/pilot --out /home/user/vf15_data/pilot/vf_lam40.npz --lam 40 [--folds 5] [--epochs 40] [--hidden 64]
Inputs: the chunk npz of gen_vf.py.  Target y_k = discounted average per-segment reward-to-go (vf.targets) with r_j = vmaf_j - lam * stall_j, k = 1..49.
Input row = state columns of decision k + context columns of decision k - lag (lag drawn U{1..MAXLAG} per row per epoch, 0 when k = 1): the covariate shift of a rollout leaf.
Reports out-of-fold R^2, Pearson, Spearman (lag 0 and lag 8), the same after removing the per-k mean (within-k rank correlation = what matters for choosing between
leaves of equal k), and the baselines (k-mean, ridge on the same input).  Writes the model (mean/std/W/b: vf.VFNet), <out>.json with the metrics.  torch is used for
fitting only; serving is numpy."""
from __future__ import annotations

import argparse
import glob
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import vf as VF  # noqa: E402


def load(data: str, lam: float):
    X, sess, kk, rec, yy, Sid, Yid = [], [], [], [], [], 0, 0
    Xl, Sl, Kl, Y, REC = [], [], [], [], []
    base = 0
    for f in sorted(glob.glob(f"{data}/c[0-9]*.npz")):
        if f.endswith(".tmp.npz"):
            continue
        z = np.load(f)
        r = z["vmaf"].astype(np.float64) - lam * z["stall"].astype(np.float64)
        ys = np.stack([VF.targets(x) for x in r])                      # (S, 50)
        Xl.append(z["X"]); Sl.append(z["sess"] + base); Kl.append(z["k"].astype(int))
        Y.append(ys[z["sess"], z["k"].astype(int)])
        REC.append(z["rec"][z["sess"]])
        base += len(z["vmaf"])
    return (np.concatenate(Xl).astype(np.float32), np.concatenate(Sl), np.concatenate(Kl), np.concatenate(Y), np.concatenate(REC))


def pairs(X, sess, kk, idx, lag):
    """For rows idx: index of the context row (same session, k - lag; lag 0 when k - lag < 1).  Rows are sorted by (session, k) with k = 1..49 contiguous."""
    kk_i = kk[idx]
    lg = np.where(kk_i - lag >= 1, lag, 0)
    return idx - lg


def mlp(din, hid, torch):
    nn = torch.nn
    return nn.Sequential(nn.Linear(din, hid), nn.ReLU(), nn.Linear(hid, hid), nn.ReLU(), nn.Linear(hid, 1))


def fit(Xtr, ytr, hid, epochs, seed, torch, make_batch):
    """make_batch(rng) -> (inputs for ALL training rows with freshly drawn lags); features standardised with stats of one such draw."""
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    M0 = make_batch(rng)
    mean, std = M0.mean(0), np.maximum(M0.std(0), 1e-3)
    ym, ys = float(ytr.mean()), float(ytr.std())
    net = mlp(M0.shape[1], hid, torch)
    opt = torch.optim.AdamW(net.parameters(), 2e-3, weight_decay=1e-3)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, epochs)
    yt = torch.tensor((ytr - ym) / ys, dtype=torch.float32)
    for ep in range(epochs):
        M = torch.tensor((make_batch(rng) - mean) / std, dtype=torch.float32)
        perm = torch.randperm(len(M))
        for i in range(0, len(M), 512):
            b = perm[i:i + 512]
            opt.zero_grad()
            loss = torch.mean((net(M[b])[:, 0] - yt[b]) ** 2)
            loss.backward()
            opt.step()
        sched.step()
    W = [(l.weight.detach().numpy().T.copy(), l.bias.detach().numpy().copy()) for l in net if isinstance(l, torch.nn.Linear)]
    W[-1] = (W[-1][0] * ys, W[-1][1] * ys + ym)                       # fold the target scaling into the last layer: the model outputs raw y
    return mean.astype(np.float32), std.astype(np.float32), W


def predict(mean, std, W, M):
    h = (M - mean) / std
    for j, (A, b) in enumerate(W):
        h = h @ A + b
        if j < len(W) - 1:
            h = np.maximum(h, 0)
    return h[:, 0]


def metrics(y, p, kk):
    from scipy.stats import spearmanr
    r2 = 1 - np.sum((y - p) ** 2) / np.sum((y - y.mean()) ** 2)
    ym = np.array([y[kk == k].mean() for k in range(kk.max() + 1)])
    pm = np.array([p[kk == k].mean() if (kk == k).any() else 0 for k in range(kk.max() + 1)])
    yr, pr = y - ym[kk], p - pm[kk]
    return {"r2": float(r2), "pearson": float(np.corrcoef(y, p)[0, 1]), "spearman": float(spearmanr(y, p)[0]), "r2_k_mean_baseline": float(1 - np.sum(yr ** 2) / np.sum((y - y.mean()) ** 2)),
            "within_k_spearman": float(spearmanr(yr, pr)[0]), "within_k_r2": float(1 - np.sum((yr - pr) ** 2) / np.sum(yr ** 2))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lam", type=float, default=40.0)
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--epochs", type=int, default=40)
    ap.add_argument("--hidden", type=int, default=64)
    a = ap.parse_args()
    import torch
    torch.set_num_threads(1)
    X, sess, kk, y, rec = load(a.data, a.lam)
    n = len(X)
    # rows must be (session, k) contiguous for the lag lookup
    assert np.all((sess[1:] != sess[:-1]) | (kk[1:] == kk[:-1] + 1)), "rows not contiguous in k"
    print("rows", n, "sessions", len(set(sess)), "recordings", len(set(rec)), "y mean/std", y.mean(), y.std(), flush=True)
    urec = sorted(set(rec))
    rng0 = np.random.default_rng(0)
    perm = rng0.permutation(len(urec))
    fold_of = {urec[i]: j % a.folds for j, i in enumerate(perm)}
    fold = np.array([fold_of[r] for r in rec])
    oof = {0: np.zeros(n), 8: np.zeros(n)}
    base_ridge = np.zeros(n)
    t0 = time.time()
    for f in range(a.folds):
        tr, te = np.flatnonzero(fold != f), np.flatnonzero(fold == f)
        mk = lambda rng, idx=tr: VF.pair_matrix(X, idx, pairs(X, sess, kk, idx, rng.integers(1, VF.MAXLAG + 1, len(idx))))
        mean, std, W = fit(X[tr], y[tr], a.hidden, a.epochs, f, torch, mk)
        for lag in (0, 8):
            oof[lag][te] = predict(mean, std, W, VF.pair_matrix(X, te, pairs(X, sess, kk, te, np.full(len(te), lag))))
        M = VF.pair_matrix(X, tr, pairs(X, sess, kk, tr, np.full(len(tr), 8)))
        mu, sd = M.mean(0), np.maximum(M.std(0), 1e-3)
        A = np.c_[(M - mu) / sd, np.ones(len(M))]
        coef = np.linalg.solve(A.T @ A + 10 * np.eye(A.shape[1]), A.T @ y[tr])
        Mt = VF.pair_matrix(X, te, pairs(X, sess, kk, te, np.full(len(te), 8)))
        base_ridge[te] = np.c_[(Mt - mu) / sd, np.ones(len(Mt))] @ coef
        print(f"fold {f}: train {len(tr)} test {len(te)} {time.time() - t0:.0f}s", flush=True)
    res = {"rows": int(n), "sessions": int(len(set(sess))), "recordings": len(urec), "folds": a.folds, "lam": a.lam, "gamma": VF.GAMMA,
           "oof_lag0": metrics(y, oof[0], kk), "oof_lag8": metrics(y, oof[8], kk), "ridge_lag8": metrics(y, base_ridge, kk)}
    print(json.dumps(res, indent=1), flush=True)
    mk = lambda rng: VF.pair_matrix(X, np.arange(n), pairs(X, sess, kk, np.arange(n), rng.integers(1, VF.MAXLAG + 1, n)))
    mean, std, W = fit(X, y, a.hidden, a.epochs, 99, torch, mk)
    d = {"mean": mean, "std": std, "D_in": np.int32(len(VF.USE_IDX)), "lam": np.float64(a.lam), "gamma": np.float64(VF.GAMMA)}
    for j, (A, b) in enumerate(W):
        d[f"W{j}"], d[f"b{j}"] = A.astype(np.float32), b.astype(np.float32)
    np.savez(a.out, **d)
    Path(str(a.out) + ".json").write_text(json.dumps(res, indent=1))
    print("wrote", a.out, Path(a.out).stat().st_size, "bytes")


if __name__ == "__main__":
    main()
