#!/usr/bin/env python3
"""Train the transmission-time predictor (TTP) of the Fugu-style competitor on Puffer TRAIN windows only.

    cd abr_v2 && python ../pipeline/train_fugu.py [--windows 2500] [--offset 0] [--epochs 8]

Fugu trains its TTP on logged sessions of the algorithms that were running on the platform. Here the logs are
made by simulating four behaviours on TRAIN windows (PREREG3 hash positions offset .. offset+windows): the
tuned MPC, BOLA, the dash.js throughput rule, and a random walk over the rungs, so that chunk sizes vary
independently of the link. For every decision k and planning step h the sample is (the last chunks' sizes and
times before k, the round trip at k, the nominal size of the rung fetched at k + h, h) -> the transmission time
that chunk actually took. Cross-entropy over the log-spaced time bins. No dev or test window is read.

Output: pipeline/baselines/fugu_ttp.json (weights) and pipeline/baselines/fugu_ttp.meta.json (data and fit).
"""
from __future__ import annotations

import argparse
import json
import os
from concurrent.futures import ProcessPoolExecutor
from typing import Any

import numpy as np

from common import PIPE, baseline_roster, load_json

OUT = PIPE / "baselines"
_W: dict[str, Any] = {}


class _RandomWalk:
    """Rung random walk: keep, or move by one or two rungs, so sizes decouple from the link."""

    name = "random_walk"

    def __init__(self, seed: int) -> None:
        self.rng = np.random.default_rng(seed)
        self.reset()

    def reset(self) -> None:
        self.r = int(self.rng.integers(0, 8))

    def decide(self, state: Any) -> int:
        u = self.rng.random()
        if u < 0.35:
            self.r = int(self.rng.integers(0, 8))
        elif u < 0.75:
            self.r = int(min(7, max(0, self.r + self.rng.integers(-2, 3))))
        return self.r


def _init(wins: list[Any], params: dict[str, Any]) -> None:
    import torch
    torch.set_num_threads(1)
    _W["wins"], _W["params"] = wins, params


def _collect(job: tuple[int, int]) -> tuple[np.ndarray, np.ndarray]:
    """Samples of one window under one behaviour: (inputs (n, N_IN), target bins (n,))."""
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    from abr.policy.fugu import HISTORY, HORIZON, N_IN, features, time_bin
    i, b = job
    cfg, lad = Config(), Config().ladder
    roster = baseline_roster(_W["params"])
    pol = [roster["mpc"], roster["bola"], roster["dashjs_throughput"], _RandomWalk(7919 * i + 13)][b]
    rtts: list[float] = []

    class _Tap:
        name = "tap"

        def reset(self) -> None:
            pol.reset()
            rtts.clear()

        def decide(self, state: Any) -> int:
            rtts.append(state.rtt_ms)
            return pol.decide(state)

    s = simulate(_Tap(), _W["wins"][i], lad, SimConfig(policy=cfg.policy))
    rungs, dl = list(s.rungs), list(s.download_s)
    rows = [np.asarray(r, dtype=np.float64) for r in lad.real_sizes]
    nominal = np.asarray(lad.bitrates_kbps, dtype=np.float64) * lad.segment_duration_s
    size = [float(rows[r][k % len(rows[r])]) for k, r in enumerate(rungs)]
    n = len(rungs)
    xs, ys = [], []
    for k in range(1, n):
        past = [(size[j], dl[j]) for j in range(max(0, k - HISTORY), k)]
        for h in range(HORIZON):
            if k + h < n:
                xs.append(features(past, rtts[k], float(nominal[rungs[k + h]]), h))
                ys.append(time_bin(dl[k + h]))
    return np.asarray(xs, dtype=np.float32).reshape(-1, N_IN), np.asarray(ys, dtype=np.int64)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--windows", type=int, default=2500)
    ap.add_argument("--offset", type=int, default=0)
    ap.add_argument("--epochs", type=int, default=8)
    ap.add_argument("--hidden", type=int, default=128)
    a = ap.parse_args()
    import torch
    from abr.policy.fugu import N_BINS, N_IN, TTP
    from puffer_train import load_sample
    params = load_json(PIPE / "dev_runs" / "p3" / "tune" / "baseline_params.json")["baseline_params"]
    wins = load_sample(a.offset + a.windows)[a.offset:]
    OUT.mkdir(exist_ok=True)
    cache = OUT / f"fugu_data_{a.offset}_{a.windows}.npz"
    if cache.exists():
        z = np.load(cache)
        x, y = z["x"], z["y"]
    else:
        workers = int(os.environ.get("WORKERS", str(os.cpu_count() or 2)))
        jobs = [(i, b) for i in range(len(wins)) for b in range(4)]
        with ProcessPoolExecutor(workers, initializer=_init, initargs=(wins, params)) as ex:
            parts = list(ex.map(_collect, jobs, chunksize=8))
        x = np.concatenate([p[0] for p in parts])
        y = np.concatenate([p[1] for p in parts])
        np.savez_compressed(cache, x=x, y=y)
    print(f"[fugu] {len(y)} samples from {len(wins)} windows x 4 behaviours", flush=True)
    rng = np.random.default_rng(0)
    order = rng.permutation(len(y))
    n_val = min(200_000, len(y) // 10)
    va, tr = order[:n_val], order[n_val:]
    torch.manual_seed(0)
    net = torch.nn.Sequential(torch.nn.Linear(N_IN, a.hidden), torch.nn.Tanh(), torch.nn.Linear(a.hidden, a.hidden),
                              torch.nn.Tanh(), torch.nn.Linear(a.hidden, N_BINS))
    opt = torch.optim.Adam(net.parameters(), lr=2e-3)
    xt, yt = torch.from_numpy(x), torch.from_numpy(y)
    for ep in range(a.epochs):
        perm = torch.from_numpy(rng.permutation(tr))
        for g in opt.param_groups:
            g["lr"] = 2e-3 * (0.5 ** (ep // 3))
        tot = 0.0
        for k in range(0, len(perm), 4096):
            idx = perm[k:k + 4096]
            loss = torch.nn.functional.cross_entropy(net(xt[idx]), yt[idx])
            opt.zero_grad()
            loss.backward()
            opt.step()
            tot += float(loss) * len(idx)
        with torch.no_grad():
            lv = torch.nn.functional.cross_entropy(net(xt[va]), yt[va])
            acc = (net(xt[va]).argmax(1) == yt[va]).float().mean()
        print(f"[fugu] epoch {ep + 1}/{a.epochs}: train {tot / len(perm):.4f} val {float(lv):.4f} "
              f"top-bin accuracy {float(acc):.3f}", flush=True)
    lin = [m for m in net if isinstance(m, torch.nn.Linear)]
    ttp = TTP([(m.weight.detach().numpy().T.astype(np.float64), m.bias.detach().numpy().astype(np.float64)) for m in lin])
    (OUT / "fugu_ttp.json").write_text(json.dumps(ttp.to_json()))
    # calibration: the share of held-out transmission times below the predicted median bin
    p = ttp.probs(x[va].astype(np.float64))
    cdf = np.cumsum(p, axis=1)
    pit = cdf[np.arange(len(va)), y[va]] - 0.5 * p[np.arange(len(va)), y[va]]
    meta = {"windows": a.windows, "offset": a.offset, "samples": int(len(y)), "val_ce": float(lv), "val_top_bin_accuracy": float(acc),
            "calibration_pit_mean": float(pit.mean()), "epochs": a.epochs, "hidden": a.hidden,
            "behaviours": ["mpc", "bola", "dashjs_throughput", "random_walk"]}
    (OUT / "fugu_ttp.meta.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta, indent=1))


if __name__ == "__main__":
    main()
