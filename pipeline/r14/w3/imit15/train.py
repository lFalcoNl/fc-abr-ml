"""imit15 trainer: MLP (2 x 128) on the oracle rung, cross-entropy (+ optional soft KL to softmax(J / tau)); 2 folds by recording for the held-out numbers.
  python3 -I train.py --lam 40 --files 'data/oracle_b4_r0.s*' [--files ...] --out models/imit_lam40_r0.npz [--eval-only]
The input is a list of jsonl globs; the model is trained on ALL rows (final) after the cross-fit report.  Weights are exported float32 npz (mean, std, W0 b0 ...).
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import feat as FT  # noqa: E402
from label import unb64, DATA  # noqa: E402


def load(globs, lam=None):
    X, J, y, rec, st, src, a = [], [], [], [], [], [], []
    for g in globs:
        for f in sorted(glob.glob(str(DATA / g) if not Path(g).is_absolute() else g)):
            for l in open(f):
                r = json.loads(l)
                if lam is not None and r["lam"] != lam:
                    continue
                n = r["n"]
                X.append(unb64(r["X"], np.float16, (n, FT.D)).astype(np.float32))
                J.append(unb64(r["J"], np.float32, (n, 8)))
                y += r["y"]; a += r["a"]
                rec += [r["rec"]] * n
                st += [r["stratum"]] * n
                src += [f"{r['mode']}{r['round']}"] * n
    return (np.concatenate(X), np.concatenate(J), np.asarray(y), np.asarray(rec), np.asarray(st), np.asarray(src), np.asarray(a))


def fold_of(rec):
    return np.asarray([int(hashlib.md5(r.encode()).hexdigest(), 16) % 2 for r in rec])


def fit(X, J, y, epochs=40, hid=128, tau=0.0, beta=0.5, wd=1e-4, lr=2e-3, seed=0, Xv=None, yv=None):
    import torch
    torch.set_num_threads(1)
    torch.manual_seed(seed)
    mean, std = X.mean(0), X.std(0) + 1e-3
    Xn = torch.tensor((X - mean) / std)
    yt = torch.tensor(y)
    Jt = torch.tensor(J)
    net = torch.nn.Sequential(torch.nn.Linear(X.shape[1], hid), torch.nn.ReLU(), torch.nn.Linear(hid, hid), torch.nn.ReLU(), torch.nn.Linear(hid, 8))
    opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=wd)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, epochs)
    n = len(X)
    rng = np.random.default_rng(seed)
    for ep in range(epochs):
        perm = rng.permutation(n)
        net.train()
        for b in range(0, n, 512):
            ix = torch.tensor(perm[b:b + 512])
            lo = net(Xn[ix])
            loss = torch.nn.functional.cross_entropy(lo, yt[ix])
            if tau > 0:
                q = torch.softmax((Jt[ix] - Jt[ix].max(1, keepdim=True).values) / tau, 1)
                loss = loss + beta * torch.nn.functional.kl_div(torch.log_softmax(lo, 1), q, reduction="batchmean")
            opt.zero_grad(); loss.backward(); opt.step()
        sched.step()
    ws = {"mean": mean.astype(np.float32), "std": std.astype(np.float32), "D": np.asarray(X.shape[1])}
    for j, m in enumerate([net[0], net[2], net[4]]):
        ws[f"W{j}"] = m.weight.detach().numpy().T.astype(np.float32)
        ws[f"b{j}"] = m.bias.detach().numpy().astype(np.float32)
    return ws


def predict(ws, X):
    h = (X - ws["mean"]) / ws["std"]
    for j in range(3):
        h = h @ ws[f"W{j}"] + ws[f"b{j}"]
        if j < 2:
            h = np.maximum(h, 0)
    return h


def metrics(lo, J, y, mask=None):
    pr = lo.argmax(1)
    m = np.ones(len(y), bool) if mask is None else mask
    if m.sum() == 0:
        return {}
    reg = J[np.arange(len(y)), y] - J[np.arange(len(y)), pr]
    return {"n": int(m.sum()), "top1": float((pr == y)[m].mean()), "mean_abs_rung_diff": float(np.abs(pr - y)[m].mean()), "within1": float((np.abs(pr - y) <= 1)[m].mean()),
            "mean_regret_J": float(reg[m].mean())}


def crossfit(X, J, y, rec, st, src, **kw):
    f = fold_of(rec)
    lo = np.zeros((len(y), 8), np.float32)
    for k in (0, 1):
        tr, te = f != k, f == k
        ws = fit(X[tr], J[tr], y[tr], **kw)
        lo[te] = predict(ws, X[te])
    out = {"all": metrics(lo, J, y)}
    for s in ("slow", "normal"):
        out[s] = metrics(lo, J, y, st == s)
    for s in sorted(set(src)):
        out["src:" + s] = metrics(lo, J, y, src == s)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lam", type=float, required=True)
    ap.add_argument("--files", action="append", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tau", type=float, default=0.0)
    ap.add_argument("--epochs", type=int, default=40)
    ap.add_argument("--no-crossfit", action="store_true")
    a = ap.parse_args()
    X, J, y, rec, st, src, _ = load(a.files, a.lam)
    print("rows", len(y), "recordings", len(set(rec)), "sources", {s: int((src == s).sum()) for s in set(src)}, flush=True)
    kw = dict(epochs=a.epochs, tau=a.tau)
    res = {}
    if not a.no_crossfit:
        res = crossfit(X, J, y, rec, st, src, **kw)
        print(json.dumps(res, indent=1), flush=True)
    ws = fit(X, J, y, **kw)
    out = Path(a.out); out.parent.mkdir(exist_ok=True)
    np.savez(out, **ws)
    Path(str(out) + ".json").write_text(json.dumps({"lam": a.lam, "files": a.files, "tau": a.tau, "epochs": a.epochs, "rows": int(len(y)), "crossfit": res,
                                                      "sha256": hashlib.sha256(out.read_bytes()).hexdigest()}, indent=1))


if __name__ == "__main__":
    main()
