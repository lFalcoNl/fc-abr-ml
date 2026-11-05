"""N5 round r training (LEDGER_X2.md N5 steps 2-3): covariate-only regret model -> state weights -> warm-started weighted-pinball fine-tune of the
5 forecaster instances.
  python3 -I n5_train.py ROUND PREV_FC_DIR OUT_DIR      (banks: $N5_DATA/r1 .. r<ROUND>/s*of*.npz from n5_collect.py)
Regret model g: MLP 64-64 (MSE on c / s, s = mean positive regret), input z = features6 (28) + buffer/12 + last-rung one-hot + k/76; 2 folds by recording,
out-of-fold predictions -> w = clip(g / mean g, 0.25, 4), renormalised to mean 1.  Realised regret is never used as a weight.
Fine-tune per instance k: capacity6 net loaded from PREV_FC_DIR/rc8_lc_s<k>.pt (mu/sd buffers kept), Adam 3e-4, cosine over 4 epochs, batch 1024,
seed 1550 + 10 r + k, validation = 10% of recordings (grouped), best epoch by weighted validation pinball; saved with capacity6.save as OUT_DIR/rc8_lc_s<k>.pt."""
from __future__ import annotations

import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = Path(os.environ.get("N5_DATA", "/home/user/x2_data/n5"))
FABLE = Path(os.environ.get("R15_FABLE", "/home/user/fc-abr-fable"))
sys.path[:0] = [str(FABLE / "abr_v2" / "src")]


def load(rounds):
    parts = []
    for r in rounds:
        for f in sorted((DATA / f"r{r}").glob("s*of*.npz")):
            if ".tmp" not in f.name:
                parts.append(dict(np.load(f)))
    return {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}


def covariates(d):
    return np.column_stack([d["x"].astype(np.float64), d["buf"] / 12.0, np.eye(8)[d["last"].astype(int)], d["k"] / 76.0])


def regret_weights(d, seed):
    import torch
    c = d["Jt"].max(1) - d["Jt"][np.arange(len(d["r"])), d["r"].astype(int)]
    s = float(c[c > 1e-9].mean())
    Z = covariates(d)
    fold = d["rec"] % 2
    g = np.zeros(len(c))
    for fo in (0, 1):
        tr, te = fold != fo, fold == fo
        torch.manual_seed(seed + fo)
        mu, sd = Z[tr].mean(0), Z[tr].std(0) + 1e-6
        Xt = torch.tensor((Z[tr] - mu) / sd, dtype=torch.float32); yt = torch.tensor(c[tr] / s, dtype=torch.float32)
        net = torch.nn.Sequential(torch.nn.Linear(Z.shape[1], 64), torch.nn.ReLU(), torch.nn.Linear(64, 64), torch.nn.ReLU(), torch.nn.Linear(64, 1))
        opt = torch.optim.Adam(net.parameters(), lr=1e-3, weight_decay=1e-4)
        gen = torch.Generator().manual_seed(seed + fo)
        for _ in range(10):
            perm = torch.randperm(len(yt), generator=gen)
            for i in range(0, len(yt), 1024):
                b = perm[i:i + 1024]
                loss = torch.mean((net(Xt[b])[:, 0] - yt[b]) ** 2)
                opt.zero_grad(); loss.backward(); opt.step()
        with torch.no_grad():
            g[te] = np.maximum(net(torch.tensor((Z[te] - mu) / sd, dtype=torch.float32))[:, 0].numpy(), 1e-3)
    w = np.clip(g / g.mean(), 0.25, 4.0)
    w = w / w.mean()
    # how well the covariates rank regret (out of fold): Spearman, top-decile share of regret
    from scipy.stats import spearmanr
    top = g >= np.quantile(g, 0.9)
    info = {"n": int(len(c)), "mean_regret": float(c.mean()), "spearman_g_c": float(spearmanr(g, c).correlation),
            "top_decile_regret_share": float(c[top].sum() / c.sum()), "w_quantiles": np.quantile(w, [0.01, 0.1, 0.5, 0.9, 0.99]).round(3).tolist(),
            "w_mean_slow": float(w[d["slow"]].mean()), "w_mean_normal": float(w[~d["slow"]].mean())}
    return w.astype(np.float32), info


def finetune(job):
    import torch
    torch.set_num_threads(1)
    from abr.training.capacity6 import load as cload, save as csave, log_mean_capacity
    from abr.policy.rcabr6 import TAUS6
    k, rnd, prev, out, path = job
    z = np.load(path)
    x, fut, grp, w = z["x"], z["fut"], z["group"], z["w"]
    net, meta = cload(str(Path(prev) / f"rc8_lc_s{k}.pt"))
    grid = net.grid
    y = log_mean_capacity(fut, grid)
    seed = 1550 + 10 * rnd + k
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    ug = np.unique(grp)
    held = rng.choice(ug, size=max(1, int(len(ug) * 0.1)), replace=False)
    isv = np.isin(grp, held)
    xt, yt, wt = (torch.as_tensor(a[~isv]) for a in (x, y, w))
    xv, yv, wv = (torch.as_tensor(a[isv]) for a in (x, y, w))
    taus = torch.as_tensor(TAUS6, dtype=torch.float32)[None, :, None]

    def wpin(pred, yy, ww):
        e = yy[:, None, :] - pred.view(-1, len(TAUS6), yy.shape[1])
        per = torch.maximum(taus * e, (taus - 1) * e).mean(dim=(1, 2))
        return (per * ww).sum() / ww.sum()
    opt = torch.optim.Adam(net.parameters(), lr=3e-4)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=4)
    net.eval()
    with torch.no_grad():
        v0 = float(wpin(net(xv), yv, wv))
    best, best_state, hist = v0, {kk: v.clone() for kk, v in net.state_dict().items()}, [v0]
    for ep in range(4):
        net.train()
        perm = torch.randperm(len(xt))
        for i in range(0, len(xt), 1024):
            b = perm[i:i + 1024]
            loss = wpin(net(xt[b]), yt[b], wt[b])
            opt.zero_grad(); loss.backward(); opt.step()
        sched.step()
        net.eval()
        with torch.no_grad():
            vl = float(wpin(net(xv), yv, wv))
        hist.append(vl)
        if vl < best:
            best, best_state = vl, {kk: v.clone() for kk, v in net.state_dict().items()}
    net.load_state_dict(best_state)
    dst = Path(out) / f"rc8_lc_s{k}.pt"
    csave(str(dst), net.eval(), {**{kk: v for kk, v in meta.items() if kk in ("taus", "grid")}, "n5_round": rnd, "warm_start": str(Path(prev) / f"rc8_lc_s{k}.pt"),
                                  "val_wpinball_history": hist, "seed": seed, "n_train": int((~isv).sum()), "n_val": int(isv.sum())})
    import hashlib
    return {"k": k, "val_wpinball_start": v0, "val_wpinball_best": best, "history": hist, "sha256": hashlib.sha256(dst.read_bytes()).hexdigest()}


def main():
    rnd, prev, out = int(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    d = load(range(1, rnd + 1))
    w, info = regret_weights(d, seed=15700 + rnd)
    path = DATA / f"_train_r{rnd}.npz"
    np.savez(path, x=d["x"], fut=d["fut"], group=d["group"], w=w)
    with ProcessPoolExecutor(int(os.environ.get("TRAIN_WORKERS", "4"))) as ex:
        res = list(ex.map(finetune, [(k, rnd, prev, str(out), str(path)) for k in range(5)]))
    path.unlink()
    rep = {"round": rnd, "prev": prev, "regret_model": info, "seeds": res, "seconds": round(time.time() - t0)}
    (out / "n5_train.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep["regret_model"]), [round(r["val_wpinball_start"], 5) for r in res], [round(r["val_wpinball_best"], 5) for r in res])


if __name__ == "__main__":
    main()
