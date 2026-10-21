#!/usr/bin/env python3
"""A dedicated next-download stall classifier for RC-ABR 8 (Part B lever), trained on TRAIN only.

    cd abr_v2 && python ../pipeline/stallnet8.py bank  [--n 6000] [--workers 2]   # p8_models/stallbank8.npz
    cd abr_v2 && python ../pipeline/stallnet8.py bank --lo 3000 --n 8000 --tag b # p8_models/stallbank8b.npz (adds)
    cd abr_v2 && python ../pipeline/stallnet8.py train [--seeds 0,1,2,3,4]        # p8_models/stall8_s{k}.pt
    cd abr_v2 && python ../pipeline/stallnet8.py eval                             # held-out discrimination

Bank: behaviour rollouts (audit-fixed MPC, BOLA, random rungs; physics v4 with rule A1) on train6 positions
0..n-1 (n <= 8000, never TRAIN-select). At every playing decision, for EVERY rung, the label is whether fetching that
rung next would stall, computed by replaying the next download on the training trace from an exact copy of the
player state (rule A1 included): a counterfactual label for each action, available because this is training data.
Input: features6 with the session context, the start buffer (after the full-buffer wait), the rung's real size
relative to the reference level (log), the rung index / 7 and the last RTT. Every input is causal.

The classifier is a 128-128 MLP with a logistic output, trained per seed on positions p % 10 != 0 and evaluated on
p % 10 == 0 (held-out recordings positions).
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
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))
MODELS = PIPE / "p8_models"
BANK = MODELS / "stallbank8.npz"
BEHAVIOURS = {"mpc": {"kind": "mpc8", "horizon": 3, "mu": 16.0}, "bola": {"kind": "bola", "buffer_target_s": 6.0},
              "ttp_mpc": {"kind": "ttp_mpc8", "net": "pipeline/p4_models/ttp4_s0.npz", "horizon": 5, "mu": 16.0},
              "random": {"kind": "random"}}


def inputs(sizes: list[float], dls: list[float], rtts: list[float], buffer_s: float, ahead: Any, ladder: Any
           ) -> np.ndarray:
    """(rungs, d) classifier inputs of one decision (features shared, then the rung-specific part)."""
    from abr.config import REAL_TIME_PLAYBACK
    from abr.policy.rcabr6 import features6
    f, lvl = features6(sizes, dls, rtts, context=True)
    start = min(buffer_s, ladder.buffer_cap_s - ladder.segment_duration_s) if REAL_TIME_PLAYBACK else buffer_s
    rows = []
    for r in range(ladder.n_rungs):
        sz = float(ahead[0][r])
        rows.append(np.concatenate([f, [start / 10.0, math.log(max(sz, 1.0) / (lvl * ladder.segment_duration_s)),
                                         r / (ladder.n_rungs - 1), (rtts[-1] if rtts else 50.0) / 100.0]]))
    return np.asarray(rows, dtype=np.float32)


def _bank_part(pos: list[int]) -> dict[str, np.ndarray]:
    import torch
    torch.set_num_threads(1)
    import puffer6
    from abr.config import Config
    from abr.eval.simulator import PlayerState, _sample_at, build_state, n_segments_for, player_step
    from abr.policy.lcb import ConformalLCB
    from abr.policy.rcabr6 import History
    from forecast8 import _behaviour
    lad = Config().ladder
    xs, ys, gs = [], [], []
    for p, tr in zip(pos, puffer6.load("train6", pos), strict=True):
        for label, spec in BEHAVIOURS.items():
            pol = _behaviour(label, spec, p)
            pol.reset()
            ps = PlayerState(lcb=ConformalLCB(Config().policy.step_delta))
            hist = History()
            for k in range(n_segments_for(tr, lad)):
                rung = 0
                if k:
                    state = build_state(ps, _sample_at(tr, ps.t_s), 10, None, "v4", lad)
                    sizes, dls, rtts = hist.observe(state)
                    if state.playing:
                        x = inputs(sizes, dls, rtts, state.buffer_s, state.sizes_ahead_kbit, lad)
                        y = [player_step(ps.clone(), tr, lad, r, abandon=True).rebuffer_s > 1e-6 for r in range(lad.n_rungs)]
                        xs.append(x)
                        ys.append(np.asarray(y))
                        gs.append(np.full(lad.n_rungs, p))
                    rung = max(0, min(lad.n_rungs - 1, int(pol.decide(state))))
                player_step(ps, tr, lad, rung, abandon=True)
    return {"x": np.concatenate(xs), "y": np.concatenate(ys), "group": np.concatenate(gs)}


class StallNet:
    """Numpy forward of the trained classifier (standardised inputs -> 2 ReLU layers -> logit)."""

    def __init__(self, path: str) -> None:
        import torch
        d = torch.load(path, map_location="cpu", weights_only=False)        # our own checkpoint (numpy mu/sd)
        self.mu, self.sd = d["mu"], d["sd"]
        self.w = [d["state"][f"{i}.weight"].numpy() for i in (0, 2, 4)]
        self.b = [d["state"][f"{i}.bias"].numpy() for i in (0, 2, 4)]

    def prob(self, x: np.ndarray) -> np.ndarray:
        h = (x - self.mu) / self.sd
        for i in range(3):
            h = h @ self.w[i].T + self.b[i]
            if i < 2:
                h = np.maximum(h, 0.0)
        return 1.0 / (1.0 + np.exp(-h[:, 0]))


def auc(s: np.ndarray, y: np.ndarray) -> float:
    o = np.argsort(s, kind="stable")
    rk = np.empty(len(o))
    rk[o] = np.arange(1, len(o) + 1)
    p = y.sum()
    return float((rk[y].sum() - p * (p + 1) / 2) / (p * (len(y) - p)))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["bank", "train", "eval"])
    ap.add_argument("--n", type=int, default=6000)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--seeds", default="0,1,2,3,4")
    ap.add_argument("--lo", type=int, default=0)
    ap.add_argument("--tag", default="", help="'b': the 8000-window bank (positions 0..7999), models stall8b_s<k>")
    ap.add_argument("--epochs", type=int, default=6)
    a = ap.parse_args()
    bank = MODELS / f"stallbank8{a.tag}.npz"
    prefix = f"stall8{a.tag}"
    if a.cmd == "bank":
        if a.n > 8000:
            raise SystemExit("positions 8000..9999 are TRAIN-select")
        pos = list(range(a.lo, a.n))
        parts = [pos[i::a.workers * 8] for i in range(a.workers * 8)]
        with ProcessPoolExecutor(a.workers) as ex:
            res = list(ex.map(_bank_part, parts))
        new = {k: np.concatenate([r[k] for r in res]) for k in ("x", "y", "group")}
        if a.lo > 0:                                    # extend the first bank (positions 0..lo-1)
            old = np.load(BANK)
            new = {k: np.concatenate([old[k], new[k]]) for k in ("x", "y", "group")}
        np.savez(bank, **new)
        return
    import torch
    z = np.load(bank)
    x, y, g = z["x"], z["y"].astype(bool), z["group"]
    val = g % 10 == 0
    if a.cmd == "train":
        for k in (int(s) for s in a.seeds.split(",")):
            torch.manual_seed(2000 + k)
            torch.set_num_threads(2)
            mu, sd = x[~val].mean(0), x[~val].std(0) + 1e-3
            net = torch.nn.Sequential(torch.nn.Linear(x.shape[1], 128), torch.nn.ReLU(), torch.nn.Linear(128, 128),
                                      torch.nn.ReLU(), torch.nn.Linear(128, 1))
            opt = torch.optim.Adam(net.parameters(), 1e-3)
            xt = torch.as_tensor((x[~val] - mu) / sd)
            yt = torch.as_tensor(y[~val].astype(np.float32))
            for _ in range(a.epochs):
                perm = torch.randperm(len(xt))
                for i in range(0, len(xt), 4096):
                    b = perm[i:i + 4096]
                    loss = torch.nn.functional.binary_cross_entropy_with_logits(net(xt[b])[:, 0], yt[b])
                    opt.zero_grad()
                    loss.backward()
                    opt.step()
            torch.save({"state": net.state_dict(), "mu": mu, "sd": sd, "seed": 2000 + k}, MODELS / f"{prefix}_s{k}.pt")
            print(f"[stallnet8] seed {k} trained", flush=True)
        return
    rung = np.rint(x[:, -2] * 7).astype(int)
    for k in (int(s) for s in a.seeds.split(",")):
        p = StallNet(str(MODELS / f"{prefix}_s{k}.pt")).prob(x[val])
        yv, rv = y[val], rung[val]
        m = rv > 0
        neg = np.sort(p[m & ~yv])[::-1]
        recs = {f: float((p[m & yv] > neg[int(f * len(neg))]).mean()) for f in (0.001, 0.005, 0.02)}
        print(f"seed {k}: held-out AUC all {auc(p, yv):.3f}, rungs > 0 {auc(p[m], yv[m]):.3f} (base {yv[m].mean():.4f}); "
              f"recall at false-positive rate 0.1% / 0.5% / 2%: {recs[0.001]:.3f} / {recs[0.005]:.3f} / {recs[0.02]:.3f}",
              flush=True)


if __name__ == "__main__":
    main()
