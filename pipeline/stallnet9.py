#!/usr/bin/env python3
"""The stall classifier of RC-ABR 9, trained on every TRAIN window outside TRAIN-select.

    cd abr_v2 && python ../pipeline/stallnet9.py bank [--workers 4]       # p8_models/stallbank9/*.npz (resumable)
    cd abr_v2 && python ../pipeline/stallnet9.py train [--seeds 0,1,2,3,4] # p8_models/stall9_s{k}.pt
    cd abr_v2 && python ../pipeline/stallnet9.py eval                      # stall8, stall8b, stall9 on one held-out set

Windows: train6 positions 0..7999 and 10000..29999 (28000; 8000..9999 are TRAIN-select and never banked), the
windows the ML's forecasters were trained on. Positions 0..7999 are converted from stallnet8's bank
(stallbank8b.npz); 10000..29999 are banked here with stallnet8's code. Behaviours, counterfactual labels, inputs and
the network are stallnet8's; only the data grow (3000 -> 8000 -> 28000 windows).

The bank is stored per decision instead of per (decision, rung) row: the inputs of one decision's eight rows differ
only in the rung's size term and the rung index, so a part keeps
- ``shared`` (decisions, 30): the 28 features, the start buffer and the RTT term;
- ``size`` (decisions, rungs): the rung's log size relative to the level;
- ``y`` (decisions, rungs): would fetching that rung next stall; ``group`` (decisions,): the train6 position;
and ``rows`` rebuilds stallnet8's (decision x rung, 32) inputs exactly. 28000 windows take ~1 GB this way instead of
~6 GB.
"""
from __future__ import annotations

import argparse
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))
MODELS = PIPE / "p8_models"
BANK = MODELS / "stallbank9"
NEW = range(10000, 30000)
PART = 250                    # windows per bank part
N_RUNGS = 8
SIZE_COL, RUNG_COL, RTT_COL = 29, 30, 31


def compact(x: np.ndarray, y: np.ndarray, group: np.ndarray) -> dict[str, np.ndarray]:
    """stallnet8's per-row bank -> the per-decision form (checked to rebuild exactly)."""
    xd = x.reshape(-1, N_RUNGS, x.shape[1])
    out = {"shared": np.concatenate([xd[:, 0, :SIZE_COL], xd[:, 0, RTT_COL:]], axis=1), "size": xd[:, :, SIZE_COL],
           "y": y.reshape(-1, N_RUNGS), "group": group.reshape(-1, N_RUNGS)[:, 0].astype(np.int32)}
    same_group = (group.reshape(-1, N_RUNGS) == out["group"][:, None]).all()
    if not (same_group and np.array_equal(rows(out["shared"], out["size"]), x)):
        raise ValueError("bank rows are not grouped per decision")
    return out


def rows(shared: np.ndarray, size: np.ndarray) -> np.ndarray:
    """(decisions x rungs, 32) classifier inputs, as stallnet8.inputs builds them."""
    n = len(shared)
    x = np.empty((n, N_RUNGS, RTT_COL + 1), dtype=np.float32)
    x[:, :, :SIZE_COL] = shared[:, None, :SIZE_COL]
    x[:, :, SIZE_COL] = size
    x[:, :, RUNG_COL] = (np.arange(N_RUNGS) / (N_RUNGS - 1)).astype(np.float32)
    x[:, :, RTT_COL] = shared[:, None, SIZE_COL]
    return x.reshape(n * N_RUNGS, -1)


def _bank(lo: int) -> str:
    import stallnet8
    path = BANK / f"part_{lo:05d}.npz"
    r = stallnet8._bank_part(list(range(lo, min(lo + PART, NEW.stop))))
    tmp = path.with_suffix(".tmp.npz")
    np.savez(tmp, **compact(r["x"], r["y"], r["group"]))
    tmp.rename(path)
    return path.name


def load_bank() -> dict[str, np.ndarray]:
    parts = sorted(BANK.glob("part_*.npz"))
    expected = 1 + len(range(NEW.start, NEW.stop, PART))
    if len(parts) != expected:
        raise SystemExit(f"{len(parts)} of {expected} bank parts; run the bank command")
    zs = [np.load(p) for p in parts]
    return {k: np.concatenate([z[k] for z in zs]) for k in ("shared", "size", "y", "group")}


def held_out(group: np.ndarray) -> np.ndarray:
    """stallnet8's split: positions p % 10 == 0 are held out (whole windows, so whole recordings' windows)."""
    return group % 10 == 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["bank", "train", "eval"])
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seeds", default="0,1,2,3,4")
    ap.add_argument("--epochs", type=int, default=8)
    ap.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    if a.cmd == "bank":
        BANK.mkdir(parents=True, exist_ok=True)
        first = BANK / "part_00000.npz"
        if not first.exists():                                   # positions 0..7999: stallnet8's bank, converted
            z = np.load(MODELS / "stallbank8b.npz")
            if set(np.unique(z["group"])) != set(range(8000)):
                raise SystemExit("stallbank8b.npz does not hold positions 0..7999")
            np.savez(first, **compact(z["x"], z["y"], z["group"]))
        todo = [lo for lo in range(NEW.start, NEW.stop, PART) if not (BANK / f"part_{lo:05d}.npz").exists()]
        with ProcessPoolExecutor(a.workers) as ex:
            for name in ex.map(_bank, todo):
                print(f"[stallnet9] {name}", flush=True)
        return
    import torch
    from stallnet8 import auc

    from abr.policy.stallnet import StallNet
    b = load_bank()
    val = held_out(b["group"])
    if a.cmd == "train":
        x = rows(b["shared"][~val], b["size"][~val])             # float32 (rows, 32); standardised in place
        y = torch.as_tensor(b["y"][~val].reshape(-1).astype(np.float32))
        del b
        mom = np.zeros((2, x.shape[1]))
        for i in range(0, len(x), 1 << 20):
            c = x[i:i + (1 << 20)].astype(np.float64)
            mom += [c.sum(0), (c * c).sum(0)]
        mu = (mom[0] / len(x)).astype(np.float32)
        sd = (np.sqrt(np.maximum(mom[1] / len(x) - (mom[0] / len(x)) ** 2, 0.0)) + 1e-3).astype(np.float32)
        x -= mu
        x /= sd
        xt = torch.from_numpy(x)
        torch.set_num_threads(a.threads)
        for k in (int(s) for s in a.seeds.split(",")):
            torch.manual_seed(2000 + k)
            net = torch.nn.Sequential(torch.nn.Linear(x.shape[1], 128), torch.nn.ReLU(), torch.nn.Linear(128, 128),
                                      torch.nn.ReLU(), torch.nn.Linear(128, 1))
            opt = torch.optim.Adam(net.parameters(), 1e-3)
            for ep in range(a.epochs):
                perm = torch.randperm(len(xt))
                for i in range(0, len(xt), 4096):
                    idx = perm[i:i + 4096]
                    loss = torch.nn.functional.binary_cross_entropy_with_logits(net(xt[idx])[:, 0], y[idx])
                    opt.zero_grad()
                    loss.backward()
                    opt.step()
                print(f"[stallnet9] seed {k} epoch {ep + 1} of {a.epochs}", flush=True)
            torch.save({"state": net.state_dict(), "mu": mu, "sd": sd, "seed": 2000 + k}, MODELS / f"stall9_s{k}.pt")
            print(f"[stallnet9] seed {k} trained", flush=True)
        return
    x, yv, gv = rows(b["shared"][val], b["size"][val]), b["y"][val].reshape(-1), np.repeat(b["group"][val], N_RUNGS)
    rung = np.tile(np.arange(N_RUNGS), int(val.sum()))
    m = rung > 0
    for name, sub in (("all held-out windows", np.ones(len(x), bool)), ("positions 0..7999 (stall8b's)", gv < 8000)):
        print(f"{name}: {int(sub.sum() // N_RUNGS)} decisions, stall base rate (rungs > 0) {yv[m & sub].mean():.4f}")
        for prefix in ("stall8", "stall8b", "stall9"):
            for k in (int(s) for s in a.seeds.split(",")):
                p = StallNet(str(MODELS / f"{prefix}_s{k}.pt")).prob(x[sub])
                ys, ms = yv[sub], m[sub]
                neg = np.sort(p[ms & ~ys])[::-1]
                rec = [float((p[ms & ys] > neg[int(f * len(neg))]).mean()) for f in (0.001, 0.005, 0.02)]
                print(f"  {prefix:8s} s{k}: AUC rungs > 0 {auc(p[ms], ys[ms]):.4f}; recall at false-positive rate "
                      f"0.1% / 0.5% / 2%: {rec[0]:.3f} / {rec[1]:.3f} / {rec[2]:.3f}", flush=True)


if __name__ == "__main__":
    main()
