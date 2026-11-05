#!/usr/bin/env python3
"""Program F1 training: pinball loss, group-5-fold by recording, early stopping on held-out recordings, conformal on a calibration fold.  Development only.

  python3 -I train.py --data DIR --arch gru|tcn|transformer|mlp --test-fold F [--epochs 12] [--out runs/TAG] [--max-examples N] [--threads T]
  python3 -I train.py --data DIR --arch gru --all-folds          # five test folds in turn
  python3 -I train.py --data DIR --arch gru --final              # deployable model: no test fold (see `splits`)

Splits for test fold f (a recording is in exactly one of them):
  test = fold f;  calibration (conformal) = fold (f+1) % 5;  early-stopping = ~10% of the remaining recordings (fcommon.es_holdout);  train = the rest.
  --final: calibration = ~10% of recordings (hash 'cal|'), early-stopping = ~10% (hash 'es|'), train = the rest; no test.
Loss: pinball over the 15x12 table, wrapped futures (valid = False) masked unless --no-mask.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dataset as D  # noqa: E402
import fcommon as F  # noqa: E402
import metrics as M  # noqa: E402
import models as MD  # noqa: E402

TAUS_T = torch.as_tensor(F.TAUS, dtype=torch.float32)[None, :, None]


def pinball_loss(pred: torch.Tensor, y: torch.Tensor, valid: torch.Tensor | None) -> torch.Tensor:
    e = y[:, None, :] - pred
    l = torch.maximum(TAUS_T * e, (TAUS_T - 1) * e)
    if valid is None:
        return l.mean()
    w = valid[:, None, :].float()
    return (l * w).sum() / w.sum().clamp(min=1.0) / F.NQ


def splits(data: D.Data, test_fold: int | None, n_folds: int = F.N_FOLDS) -> dict[str, np.ndarray]:
    """Example indices of train / es / cal / test.  Group split by recording."""
    rec = data.rec
    rid = data["rec_id"]
    fold = data["fold"].astype(int)
    es_rec = np.asarray([F.es_holdout(str(r)) for r in rec])[rid]
    if test_fold is None:
        cal_rec = np.asarray([F._h("cal|" + str(r)) % 10 == 0 for r in rec])[rid]
        cal = cal_rec & ~es_rec
        es = es_rec
        test = np.zeros(len(rid), bool)
    else:
        test = fold == test_fold
        cal = fold == (test_fold + 1) % n_folds
        es = es_rec & ~test & ~cal
    train = ~(test | cal | es)
    out = {k: np.flatnonzero(v) for k, v in dict(train=train, es=es, cal=cal, test=test).items()}
    for a in out:                                              # group integrity: no recording in two parts
        for b in out:
            if a < b:
                assert not (set(rid[out[a]].tolist()) & set(rid[out[b]].tolist())), (a, b)
    return out


def batch(data: D.Data, ix: np.ndarray, device: str = "cpu"):
    tok, nv = data.seq(ix)
    lvl = data["lvl"][ix].astype(np.float64)
    x, mask = F.seq_inputs(tok, nv, lvl)
    t = torch.as_tensor
    return (t(x), t(mask), t(data["feats"][ix]), t(data["scal"][ix]), t(data["y"][ix]), t(data["valid"][ix]))


def predict(net: MD.Net, data: D.Data, ix: np.ndarray, bs: int = 4096) -> np.ndarray:
    net.eval()
    out = []
    with torch.no_grad():
        for i in range(0, len(ix), bs):
            x, m, c, s, _, _ = batch(data, ix[i:i + bs])
            out.append(net(x, m, c, s).numpy())
    return np.concatenate(out) if out else np.zeros((0, F.NQ, F.NH), np.float32)


def eval_loss(net, data, ix, use_mask=True) -> float:
    if not len(ix):
        return float("nan")
    p = predict(net, data, ix)
    v = data["valid"][ix] if use_mask else None
    return float(M.pinball(p, data["y"][ix], v).mean())


def fit(data: D.Data, train_ix: np.ndarray, es_ix: np.ndarray, arch: str = "gru", epochs: int = 12, bs: int = 1024, lr: float = 2e-3, hidden: int = 96,
        layers: int = 2, patience: int = 3, use_mask: bool = True, seed: int = 0, log=print, max_minutes: float | None = None,
        ckpt: Path | None = None) -> tuple[MD.Net, dict]:
    """ckpt: per-epoch checkpoint (net, optimiser, scheduler, rng, early-stopping state); an existing one is resumed (container restarts)."""
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    f = data["feats"][train_ix]
    net = MD.Net(arch, hidden, ctx_mu=f.mean(0), ctx_sd=f.std(0) + 1e-3, layers=layers)
    opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=1e-4)
    steps = epochs * int(np.ceil(len(train_ix) / bs))
    warm = max(1, int(0.05 * steps))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda i: min(1.0, (i + 1) / warm) * (0.5 * (1 + np.cos(np.pi * min(i, steps) / max(steps, 1))) * 0.97 + 0.03))
    best, best_state, bad, hist = float("inf"), None, 0, []
    t_start, ep0, prior_s = time.time(), 0, 0.0
    if ckpt is not None and Path(ckpt).exists():
        ck = torch.load(ckpt, map_location="cpu", weights_only=False)
        net.load_state_dict(ck["net"]); opt.load_state_dict(ck["opt"]); sched.load_state_dict(ck["sched"])
        rng.bit_generator.state = ck["rng"]
        best, best_state, bad, hist, ep0, prior_s = ck["best"], ck["best_state"], ck["bad"], ck["hist"], ck["ep"], ck["elapsed"]
        log(f"[f1 train] resumed from {ckpt} after epoch {ep0}")
    t_start -= prior_s
    log(f"[f1 train] {arch} params {MD.n_params(net)} train {len(train_ix)} es {len(es_ix)}")
    stop = ep0 > 0 and (bad >= patience or (max_minutes and prior_s / 60 > max_minutes))
    for ep in range(ep0, 0 if stop else epochs):
        net.train()
        perm = rng.permutation(train_ix)
        t_ep, tot, nb = time.time(), 0.0, 0
        for i in range(0, len(perm), bs):
            x, m, c, s, y, v = batch(data, perm[i:i + bs])
            loss = pinball_loss(net(x, m, c, s), y, v if use_mask else None)
            opt.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0)
            opt.step()
            sched.step()
            tot += loss.item(); nb += 1
        vl = eval_loss(net, data, es_ix, use_mask) if len(es_ix) else tot / max(nb, 1)
        hist.append({"epoch": ep + 1, "train": tot / max(nb, 1), "es": vl, "sec": time.time() - t_ep})
        log(f"[f1 train] epoch {ep + 1}/{epochs} train {tot / max(nb, 1):.4f} es {vl:.4f} ({time.time() - t_ep:.0f}s, {len(perm) / (time.time() - t_ep):.0f} ex/s)")
        if vl < best - 1e-5:
            best, best_state, bad = vl, {k: v.clone() for k, v in net.state_dict().items()}, 0
        else:
            bad += 1
        if ckpt is not None:
            tmp = Path(str(ckpt) + ".tmp")
            torch.save({"net": net.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "rng": rng.bit_generator.state, "best": best,
                        "best_state": best_state, "bad": bad, "hist": hist, "ep": ep + 1, "elapsed": time.time() - t_start}, tmp)
            tmp.replace(ckpt)
        if bad >= patience:
            break
        if max_minutes and (time.time() - t_start) / 60 > max_minutes:
            log("[f1 train] time limit")
            break
    net.load_state_dict(best_state)
    return net.eval(), {"best_es": best, "history": hist, "seconds": time.time() - t_start, "params": MD.n_params(net)}


def evaluate(net: MD.Net, data: D.Data, sp: dict[str, np.ndarray], slow_key: str = "slow_on", use_mask: bool = True) -> tuple[dict, MD.F1Forecaster]:
    """Test-fold report of the raw net, pooled conformal and slow-conditioned conformal (both fitted on `cal` only); returns the pooled-conformal adapter."""
    out: dict = {}
    cal, test = sp["cal"], sp["test"]
    v = lambda ix: data["valid"][ix] if use_mask else None  # noqa: E731
    pc = predict(net, data, cal)
    cf_all = M.ConformalRecal(False).fit(pc, data["y"][cal], v(cal))
    cf_slow = M.ConformalRecal(True).fit(pc, data["y"][cal], v(cal), data[slow_key][cal] == 1)
    if len(test):
        pt = predict(net, data, test)
        y, vt, sl = data["y"][test], v(test), data[slow_key][test] == 1
        for name, tab in (("raw", pt), ("conformal", cf_all.apply(pt)), ("conformal_slow", cf_slow.apply(pt, sl))):
            out[name] = M.summarise(tab, y, vt, sl)
            caps = {int(p): data.win_cap_of(int(p)) for p in np.unique(data["pos"][test])}
            out[name]["dip"] = M.dip_lead(tab, data["lvl"][test], data["t0"][test], data["roll"][test], data["pos"][test], caps, slow=sl)
    return out, MD.F1Forecaster(net, cf_all)


def run(a) -> None:
    files = D.shard_files(Path(a.data))
    data = D.Data(files, max_examples=a.max_examples)
    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    folds = list(range(F.N_FOLDS)) if a.all_folds else ([None] if a.final else [a.test_fold])
    torch.set_num_threads(a.threads)
    for tf in folds:
        tag = "final" if tf is None else f"fold{tf}"
        done = out_dir / f"{tag}.json"
        if done.exists():
            print(f"[f1 train] {tag} done already")
            continue
        sp = splits(data, tf)
        net, info = fit(data, sp["train"], sp["es"], a.arch, a.epochs, a.bs, a.lr, a.hidden, a.layers, a.patience, not a.no_mask, a.seed, max_minutes=a.max_minutes,
                        ckpt=out_dir / f"{tag}.ckpt")
        rep, fc = evaluate(net, data, sp, use_mask=not a.no_mask)
        fc.save(out_dir / f"{tag}.pt")
        done.write_text(json.dumps({"arch": a.arch, "fold": tf, "args": vars(a), "n": {k: len(v) for k, v in sp.items()}, "fit": info, "eval": rep}, indent=1))
        if "raw" in rep:
            r = rep["raw"]["all"]
            print(f"[f1 train] {tag}: test pinball {r['pinball']:.4f}  slow {rep['raw'].get('slow', {}).get('pinball', float('nan')):.4f}")


def parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--arch", default="gru", choices=MD.ARCHS)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--test-fold", type=int)
    g.add_argument("--all-folds", action="store_true")
    g.add_argument("--final", action="store_true")
    ap.add_argument("--out", default=str(F.HERE / "runs" / "f1"))
    ap.add_argument("--epochs", type=int, default=12)
    ap.add_argument("--bs", type=int, default=1024)
    ap.add_argument("--lr", type=float, default=2e-3)
    ap.add_argument("--hidden", type=int, default=96)
    ap.add_argument("--layers", type=int, default=2)
    ap.add_argument("--patience", type=int, default=3)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--max-examples", type=int, default=None)
    ap.add_argument("--max-minutes", type=float, default=None)
    ap.add_argument("--no-mask", action="store_true", help="train/eval on wrapped futures too (default: masked out)")
    return ap


if __name__ == "__main__":
    run(parser().parse_args())
