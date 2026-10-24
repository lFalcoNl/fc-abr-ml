#!/usr/bin/env python3
"""The stall classifier of R10: stallnet9's, with labels from the real link's physics and the ML's own rule.

    cd abr_v2 && python ../pipeline/stallnet10.py bank [--workers 4]       # p10_models/stallbank10/*.npz (resumable)
    cd abr_v2 && python ../pipeline/stallnet10.py train [--seeds 0,1,2,3,4] # p10_models/stall10_s{k}.pt
    cd abr_v2 && python ../pipeline/stallnet10.py eval

stall9 (stallnet9.py) learned "would fetching this rung next stall" with every download fetched under rule A1 in
physics v4, where an abandonment's refetch starts at once. The ML downloads with its own rule, and on a real link an
abandonment costs the aborted transfer's queued bytes (physics v5, abr.eval.physics5; the real-player pilot fitted
fill 0.5). Under v5, r9i's stalls on confirm8 (dev use) came almost all after its own abandonments, which stall9
does not foresee.

stall10 keeps stallnet9's windows (train6 positions 0..7999 and 10000..29999, never TRAIN-select), behaviours
(stallnet8.BEHAVIOURS), inputs and network; only the physics of the bank changes:
- every download, the behaviours' own and the labels', is charged v5's abandonment cost (``physics5.penalized``);
- the label of rung r is whether fetching r next stalls when that download runs the ML's drain-aware rule
  (``abandon10.fetch_learned10`` with seed 0's trigger network abandon9c_s0 and its threshold 0.24, fill 0.5),
  reading the session history the bank keeps; the behaviours' own downloads keep rule A1.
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

import stallnet9  # noqa: E402

MODELS = PIPE / "p10_models"
BANK = MODELS / "stallbank10"
RANGES = (range(0, 8000), range(10000, 30000))
PART = 250
TRIGGER, THRESHOLD, FILL = PIPE / "p9_models" / "abandon9c_s0.pt", 0.24, 0.5


class _Session:
    """What the ML's rule reads of the session: its download history (``_hist``)."""

    def __init__(self, hist: object) -> None:
        self._hist = hist


def _bank(lo: int) -> str:
    import torch
    torch.set_num_threads(1)
    import puffer6
    from forecast8 import _behaviour
    from stallnet8 import BEHAVIOURS, inputs

    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.abandon10 import fetch_learned10
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import PlayerState, _sample_at, build_state, n_segments_for, player_step
    from abr.policy.lcb import ConformalLCB
    from abr.policy.rcabr6 import History
    from abr.policy.stallnet import StallNet
    path = BANK / f"part_{lo:05d}.npz"
    hi = next(r.stop for r in RANGES if lo in r)
    pos = list(range(lo, min(lo + PART, hi)))
    lad = Config().ladder
    net = StallNet(str(TRIGGER))
    a1 = penalized(abandon.fetch_a1, FILL)
    xs, ys, gs = [], [], []
    for p, tr in zip(pos, puffer6.load("train6", pos), strict=True):
        for label, spec in BEHAVIOURS.items():
            pol = _behaviour(label, spec, p)
            pol.reset()
            ps = PlayerState(lcb=ConformalLCB(Config().policy.step_delta))
            hist = History()
            own = penalized(fetch_learned10(_Session(hist), net, THRESHOLD, 0.0, FILL), FILL)
            for k in range(n_segments_for(tr, lad)):
                rung = 0
                if k:
                    state = build_state(ps, _sample_at(tr, ps.t_s), 10, None, "v4", lad)
                    sizes, dls, rtts = hist.observe(state)
                    if state.playing:
                        xs.append(inputs(sizes, dls, rtts, state.buffer_s, state.sizes_ahead_kbit, lad))
                        with use(own):
                            ys.append(np.asarray([player_step(ps.clone(), tr, lad, r, abandon=True).rebuffer_s > 1e-6
                                                  for r in range(lad.n_rungs)]))
                        gs.append(np.full(lad.n_rungs, p))
                    rung = max(0, min(lad.n_rungs - 1, int(pol.decide(state))))
                with use(a1):
                    player_step(ps, tr, lad, rung, abandon=True)
    out = stallnet9.compact(np.concatenate(xs), np.concatenate(ys), np.concatenate(gs))
    tmp = path.with_suffix(".tmp.npz")
    np.savez(tmp, **out)
    tmp.rename(path)
    return path.name


def load_bank() -> dict[str, np.ndarray]:
    parts = sorted(BANK.glob("part_*.npz"))
    if not parts:
        raise SystemExit("no bank parts; run the bank command")
    zs = [np.load(p) for p in parts]
    return {k: np.concatenate([z[k] for z in zs]) for k in ("shared", "size", "y", "group")}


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
        todo = [lo for r in RANGES for lo in range(r.start, r.stop, PART) if not (BANK / f"part_{lo:05d}.npz").exists()]
        with ProcessPoolExecutor(a.workers) as ex:
            for name in ex.map(_bank, todo):
                print(f"[stallnet10] {name}", flush=True)
        return
    import torch
    from stallnet8 import auc

    from abr.policy.stallnet import StallNet
    b = load_bank()
    val = stallnet9.held_out(b["group"])
    if a.cmd == "train":
        x = stallnet9.rows(b["shared"][~val], b["size"][~val])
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
        MODELS.mkdir(parents=True, exist_ok=True)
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
                print(f"[stallnet10] seed {k} epoch {ep + 1} of {a.epochs}", flush=True)
            torch.save({"state": net.state_dict(), "mu": mu, "sd": sd, "seed": 2000 + k}, MODELS / f"stall10_s{k}.pt")
            print(f"[stallnet10] seed {k} trained", flush=True)
        return
    x, yv = stallnet9.rows(b["shared"][val], b["size"][val]), b["y"][val].reshape(-1)
    rung = np.tile(np.arange(stallnet9.N_RUNGS), int(val.sum()))
    m = rung > 0
    print(f"held-out: {int(val.sum())} decisions, v5 stall base rate (rungs > 0) {yv[m].mean():.4f}")
    for prefix, d in (("stall9", PIPE / "p8_models"), ("stall10", MODELS)):
        for k in (int(s) for s in a.seeds.split(",")):
            p = StallNet(str(d / f"{prefix}_s{k}.pt")).prob(x)
            print(f"  {prefix:8s} s{k}: AUC on v5 labels, rungs > 0 {auc(p[m], yv[m]):.4f}; mean predicted "
                  f"{p[m].mean():.4f}", flush=True)


if __name__ == "__main__":
    main()
