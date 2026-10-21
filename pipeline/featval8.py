#!/usr/bin/env python3
"""Value of extra causal inputs for the capacity forecaster (Part B screen, TRAIN only).

    cd abr_v2 && python ../pipeline/featval8.py [--n 3000] [--workers 2]

Builds a small bank on train6 positions 0..n-1 (behaviours: the audit-fixed TTP-MPC, BOLA and random rungs, rollouts
under rule A1) whose rows hold features6 with the session context, plus the RTT history of the last 8 downloads
(log RTT / session minimum RTT, zero-padded). Trains the capacity6 quantile MLP on positions with p % 5 != 0 for three
input sets: features6, + context, + context + RTT history; reports held-out pinball loss and the AUC of the 1%
quantile for collapses (mean capacity over 4/8 s below 0.3 x level) on positions p % 5 == 0.
"""
from __future__ import annotations

import argparse
import math
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))
FUTURE_S = 64
N_RTT = 8
BEHAVIOURS = {"ttp_mpc": {"kind": "ttp_mpc8", "net": "pipeline/p8_models/ttp8_fugu_s0.npz", "horizon": 5, "mu": 16.0},
              "bola": {"kind": "bola", "buffer_target_s": 6.0, "startup": "own"}, "random": {"kind": "random"}}


def rtt_history(rtts_ms: list[float]) -> list[float]:
    lo = max(min(rtts_ms), 1.0) if rtts_ms else 1.0
    h = [math.log(max(r, 1.0) / lo) for r in rtts_ms[-N_RTT:]]
    return [0.0] * (N_RTT - len(h)) + h


def _part(pos: list[int]) -> dict[str, np.ndarray]:
    import torch
    torch.set_num_threads(1)
    import puffer6
    from abr.config import REAL_TIME_PLAYBACK, Config
    from abr.policy.rcabr6 import History, features6
    from forecast8 import _behaviour, rollout_a1
    lad = Config().ladder
    xs, fs, gs = [], [], []
    for p, tr in zip(pos, puffer6.load("train6", pos), strict=True):
        bw = np.asarray([s.bandwidth_kbps for s in tr.samples], dtype=np.float32)
        n = len(bw)
        for label, spec in BEHAVIOURS.items():
            hist = History()

            def record(ps: Any, state: Any, hist: History = hist, bw: np.ndarray = bw, n: int = n, p: int = p) -> None:
                sizes, dls, rtts = hist.observe(state)
                f, lvl = features6(sizes, dls, rtts, context=True)
                idx = np.arange(int(ps.t_s), int(ps.t_s) + FUTURE_S)
                idx = idx % n if REAL_TIME_PLAYBACK else np.minimum(idx, n - 1)
                xs.append(np.concatenate([f, np.asarray(rtt_history(rtts), dtype=np.float32)]))
                fs.append(bw[idx] / lvl)
                gs.append(p)

            rollout_a1(_behaviour(label, spec, p), tr, lad, record)
    return {"x": np.stack(xs), "fut": np.stack(fs).astype(np.float32), "group": np.asarray(gs, dtype=np.int64)}


def auc(score: np.ndarray, y: np.ndarray) -> float:
    o = np.argsort(score)
    r = np.empty(len(o))
    r[o] = np.arange(1, len(o) + 1)
    p = y.sum()
    return float((r[y].sum() - p * (p + 1) / 2) / (p * (len(y) - p)))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=3000)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--bank", default="")
    a = ap.parse_args()
    import torch
    torch.set_num_threads(a.workers)
    from abr.policy.rcabr6 import N_CONTEXT, N_FEAT6, TAUS6
    from abr.training.capacity6 import log_mean_capacity, train
    if a.bank and Path(a.bank).exists():
        z = np.load(a.bank)
        x, fut, g = z["x"], z["fut"], z["group"]
    else:
        pos = list(range(a.n))
        parts = [pos[i::a.workers * 8] for i in range(a.workers * 8)]
        with ProcessPoolExecutor(a.workers) as ex:
            res = list(ex.map(_part, parts))
        x, fut, g = (np.concatenate([r[k] for r in res]) for k in ("x", "fut", "group"))
        if a.bank:
            np.savez(a.bank, x=x, fut=fut, group=g)
    grid = np.asarray([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48], dtype=np.float64)
    val = (g % 5) == 0
    sets = {"features6": N_FEAT6, "+context": N_FEAT6 + N_CONTEXT, "+context+rtt": N_FEAT6 + N_CONTEXT + N_RTT}
    print(f"{len(x)} rows, {int(val.sum())} held out", flush=True)
    for name, d in sets.items():
        # capacity6.train's own validation split is by group; held-out positions are never trained on
        net, meta = train(x[~val, :d], fut[~val], g[~val], seed=1000, hidden=256, epochs=16, log=lambda s: None, grid=grid)
        with torch.no_grad():
            q = net(torch.as_tensor(x[val, :d])).numpy().reshape(-1, len(TAUS6), len(grid))
        q = np.sort(q, axis=1)
        y = log_mean_capacity(fut[val], grid)
        e = y[:, None, :] - q
        taus = TAUS6[None, :, None]
        pin = float(np.mean(np.maximum(taus * e, (taus - 1) * e)))
        cover01 = float((e[:, 0, :] < 0).mean())
        aucs = []
        for h in (4, 8):
            j = list(grid).index(h)
            ev = fut[val, :h].mean(axis=1) < 0.3
            aucs.append(auc(-q[:, 0, j], ev))
        print(f"{name:14s} held-out pinball {pin:.5f}  coverage of q01 {cover01:.4f}  collapse AUC 4 s {aucs[0]:.3f}  8 s {aucs[1]:.3f}",
              flush=True)


if __name__ == "__main__":
    main()
