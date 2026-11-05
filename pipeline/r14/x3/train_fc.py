"""Train one X3 forecaster variant seed on the X3 training rows (V1 banks minus held-out / SEL / CONF recordings).
    python3 -I train_fc.py VARIANT SEED [--epochs E] [--limit-rows N]     -> $X3_OUT/models/VARIANT/fc_s{SEED}.pt (+ .json)
Recipe = rc8_g8c / V1 (capacity6.train): best-of-epochs on a 10%-of-windows validation split, Adam 1e-3, cosine, batch 1024, 4M row cap (rng 1000+seed)."""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import x3common as X  # noqa: E402


def load_rows(v):
    pool = set(X.pool_positions())
    if v.get("banks") == "v1":                                  # G14: V1 ladder14 banks, rows of clean-pool positions only
        xs, fs, gs = [], [], []
        for stage in ("forecaster_r1", "forecaster_dag"):
            for p in sorted((X.BANK / stage).glob("part_*.npz")):
                z = np.load(p)
                g = z["group"].astype(np.int64)
                keep = np.isin(g, list(pool))
                xs.append(z["x"][keep])
                fs.append(z["fut"][keep].astype(np.float32))
                gs.append(g[keep])
        x, f, g = np.concatenate(xs), np.concatenate(fs), np.concatenate(gs)
    else:                                                       # f100 banks in lc_train's row order (r1 then dag), as lc_train.train_seed concatenates them
        import x3bank as XB
        conf = json.loads((XB.FABLE / "pipeline" / "p8_cycles" / "g8c.json").read_text())
        zs = [XB.load_stage(s, conf) for s in ("r1", "dag")]
        x, f, g = (np.concatenate([z[k] for z in zs]) for k in ("x", "fut", "group"))
    assert set(np.unique(g).tolist()) <= pool
    return x, f, g


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("variant")
    ap.add_argument("seed", type=int)
    ap.add_argument("--epochs", type=int, default=None)
    ap.add_argument("--limit-rows", type=int, default=None)
    ap.add_argument("--threads", type=int, default=1)
    a = ap.parse_args()
    import torch
    torch.set_num_threads(a.threads)
    v = X.VARIANTS[a.variant]
    out = X.model_path(a.variant, a.seed)
    if out.exists():
        print("exists", out)
        return
    out.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    seed = 1000 + a.seed
    if v.get("r15"):                                            # N6: R15-0's exact (already subsampled) training rows and targets
        z = np.load(X.OUT / "r15" / f"sub_s{a.seed}.npz")
        x, y, grp = z["x"], z["y"], z["group"]
        n_all = len(x)
        torch.manual_seed(seed)
        rng = np.random.default_rng(seed)
    else:
        x, fut, grp = load_rows(v)
        n_all = len(x)
        cap = a.limit_rows or X.RECIPE["bank_max"]
        if len(x) > cap:                                        # forecast8._train_seed: its own rng(1000 + k) for the cap
            keep = np.sort(np.random.default_rng(seed).choice(len(x), size=cap, replace=False))
            x, fut, grp = x[keep], fut[keep], grp[keep]
        torch.manual_seed(seed)                                 # capacity6.train order: manual_seed, rng(seed), y, split, net
        rng = np.random.default_rng(seed)
        y = X.log_mean_capacity(fut)
        del fut
    x = X.transform(x, v)
    gid = np.unique(grp, return_inverse=True)[1]
    held = rng.choice(gid.max() + 1, size=max(1, int((gid.max() + 1) * X.RECIPE["val_frac"])), replace=False)
    is_val = np.isin(gid, held)
    xt, yt = x[~is_val], y[~is_val]
    # row weights (covariate-only: the decision's own level, a causal input; never the realised future)
    lvl = xt[:, 16]
    w = np.ones(len(xt), np.float32)
    if "w_lvl_q" in v:
        q, f = v["w_lvl_q"]
        w[lvl <= np.quantile(lvl, q)] = f
    if "w_lvl_inv" in v:
        h, e = np.histogram(lvl, 50)
        d = h[np.clip(np.searchsorted(e, lvl, "right") - 1, 0, 49)].astype(np.float64)
        w = np.clip((d / d.mean()) ** -v["w_lvl_inv"], 0.5, 4.0).astype(np.float32)
    w /= w.mean()
    tw = np.ones(len(X.TAUS), np.float32)
    for tmax, f in v.get("tau_w", []):
        tw[X.TAUS <= tmax + 1e-9] = f
    tw /= tw.mean()
    net = X.make_net(x.shape[1], v, xt.mean(0), xt.std(0) + 1e-3)
    taus = torch.as_tensor(X.TAUS, dtype=torch.float32)[None, :, None]
    twt = torch.as_tensor(tw)[None, :, None]

    def loss_fn(pred, yy, ww=None, tauw=True):
        e = yy[:, None, :] - pred
        l = torch.maximum(taus * e, (taus - 1) * e)
        if tauw:
            l = l * twt
        l = l.mean(dim=(1, 2))
        return (l * ww).mean() if ww is not None else l.mean()
    opt = torch.optim.Adam(net.parameters(), lr=X.RECIPE["lr"])
    E = a.epochs or X.RECIPE["epochs"]
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=E)
    Xt, Yt, Wt = torch.as_tensor(xt), torch.as_tensor(yt), torch.as_tensor(w)
    Xv, Yv = torch.as_tensor(x[is_val]), torch.as_tensor(y[is_val])
    best, best_state, hist = float("inf"), None, []
    B = X.RECIPE["batch"]
    for ep in range(E):
        net.train()
        perm = torch.randperm(len(Xt))
        for i in range(0, len(Xt), B):
            b = perm[i:i + B]
            loss = loss_fn(net(Xt[b]), Yt[b], Wt[b])
            opt.zero_grad()
            loss.backward()
            opt.step()
        sched.step()
        net.eval()
        with torch.no_grad():
            vl = float(sum(loss_fn(net(Xv[i:i + 200000]), Yv[i:i + 200000], tauw=True) * len(Yv[i:i + 200000]) for i in range(0, len(Xv), 200000)) / len(Yv))
        hist.append(vl)
        print(f"[{a.variant} s{a.seed}] epoch {ep + 1} val {vl:.5f} ({time.time() - t0:.0f}s)", flush=True)
        if vl < best:
            best, best_state = vl, {k: t.clone() for k, t in net.state_dict().items()}
    net.load_state_dict(best_state)
    tmp = out.with_suffix(".tmp")
    torch.save({"state": net.state_dict(), "d_in": x.shape[1], "variant": a.variant, "vdef": v, "seed": seed}, tmp)
    tmp.rename(out)
    rec = {"variant": a.variant, "vhash": X.vhash(a.variant), "seed": a.seed, "val_loss": best, "history": hist, "rows_all": n_all, "rows_used": len(x),
           "n_train": int((~is_val).sum()), "n_val": int(is_val.sum()), "seconds": round(time.time() - t0),
           "sha256": hashlib.sha256(out.read_bytes()).hexdigest()}
    out.with_suffix(".json").write_text(json.dumps(rec, indent=1))
    print("done", json.dumps({k: rec[k] for k in ("variant", "seed", "val_loss", "seconds")}))


if __name__ == "__main__":
    main()
