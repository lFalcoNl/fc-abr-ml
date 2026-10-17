#!/usr/bin/env python3
"""Train the TTP of TTP-MPC (simulator-faithful Fugu approximation) for PREREG4 (section 5).

As analysis_nistall/fugu_train.py (AMENDMENT_FUGU.md: PREREG4 TRAIN hash positions 0..1699 train, 1700..1999
validate; behaviours tuned MPC h5, BBA-0, uniformly random rung; one MLP per future step, cross-entropy, Adam,
early stopping on validation cross-entropy; seed 0), with physics v4 and real sizes:
* the simulator fetches the first chunk; examples start at the first consulted decision;
* the history features use the state's observed (goodput, real size) pairs and the last completed RTT;
* the example for step i at decision d is (features at d, REAL size of the chunk fetched at d+i-1) -> bin of
  that chunk's download time.
Writes pipeline/p4_models/ttp4_s0.npz and ttp4_s0_meta.json.

    cd abr_v2 && python ../pipeline/ttp4_train.py
"""
from __future__ import annotations

import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))
sys.path.insert(0, str(ROOT / "analysis_nistall"))
OUT = ROOT / "pipeline" / "p4_models"
N_WIN, N_TRAIN = 2000, 1700


class Recorder:
    """Wraps a behaviour policy; logs the TTP history features by decision index (segments downloaded)."""

    def __init__(self, inner: Any, n_rungs: int, rng: np.random.Generator) -> None:
        self.inner, self.n_rungs, self.rng, self.name = inner, n_rungs, rng, "rec"

    def reset(self) -> None:
        if self.inner is not None:
            self.inner.reset()
        # physics v4: the simulator fetched segment 0, so the first consulted decision is for segment 1
        self.min_rtt, self.feats, self.d = float("inf"), {}, 1

    def decide(self, state: Any) -> int:
        from abr.policy.ttp_mpc import history_features
        self.min_rtt = min(self.min_rtt, state.rtt_ms)
        self.feats[self.d] = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit),
                                              state.rtt_ms, self.min_rtt)
        self.d += 1
        if self.inner is None:
            return int(self.rng.integers(0, self.n_rungs))
        return int(self.inner.decide(state))


def _size(lad: Any, rung: int, j: int) -> float:
    row = lad.real_sizes[rung]
    return float(row[j % len(row)])


def _gen(idx: list[int]) -> dict[int, tuple[np.ndarray, np.ndarray]]:
    import torch
    torch.set_num_threads(1)
    import puffer4
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    from abr.policy.realworld import BBA0Policy
    from abr.policy.ttp_mpc import H_MAX, bin_of, with_size
    from common import mpc_policy
    cfg = Config()
    lad = cfg.ladder
    wins = puffer4.load("train", idx)
    xs: dict[int, list[np.ndarray]] = {i: [] for i in range(1, H_MAX + 1)}
    ys: dict[int, list[int]] = {i: [] for i in range(1, H_MAX + 1)}
    for k, w in zip(idx, wins, strict=True):
        for b, inner in enumerate((mpc_policy(lad, 5), BBA0Policy(lad), None)):
            rec = Recorder(inner, lad.n_rungs, np.random.default_rng(1000 * k + b))
            s = simulate(rec, w, lad, SimConfig(policy=cfg.policy, physics="v4"))
            n = len(s.rungs)
            for d, f in rec.feats.items():
                for i in range(1, H_MAX + 1):
                    j = d + i - 1
                    if j >= n:
                        break
                    xs[i].append(with_size(f, _size(lad, s.rungs[j], j)))
                    ys[i].append(bin_of(s.download_s[j]))
    return {i: (np.array(xs[i], np.float32), np.array(ys[i], np.int64)) for i in xs}


def gen(positions: list[int], workers: int) -> dict[int, tuple[np.ndarray, np.ndarray]]:
    from abr.policy.ttp_mpc import H_MAX
    parts = [positions[i::workers * 4] for i in range(workers * 4)]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_gen, parts))
    return {i: (np.concatenate([r[i][0] for r in res if len(r[i][0])]),
                np.concatenate([r[i][1] for r in res if len(r[i][1])])) for i in range(1, H_MAX + 1)}


def main() -> None:
    from fugu_train import train_step
    from abr.policy.ttp_mpc import H_MAX
    t0 = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    workers = int(os.environ.get("WORKERS", "4"))
    tr, va = gen(list(range(N_TRAIN)), workers), gen(list(range(N_TRAIN, N_WIN)), workers)
    print(f"[ttp4] examples step 1: {len(tr[1][1])} train / {len(va[1][1])} val ({time.time() - t0:.0f}s)", flush=True)
    allx = np.concatenate([tr[i][0] for i in tr])
    mu, sd = allx.mean(0), allx.std(0) + 1e-6
    save: dict[str, Any] = {"mu": mu.astype(np.float32), "sd": sd.astype(np.float32), "n_steps": H_MAX, "n_layers": 3}
    meta: dict[str, Any] = {}
    for i in range(1, H_MAX + 1):
        w, b, ce = train_step(tr[i][0], tr[i][1], va[i][0], va[i][1], mu, sd, i,
                              lambda s, i=i: print(f"[ttp4 step {i}] {s}", flush=True))
        for k in range(3):
            save[f"w{i - 1}_{k}"], save[f"b{i - 1}_{k}"] = w[k], b[k]
        share = np.bincount(va[i][1], minlength=21) / len(va[i][1])
        marginal_ce = float(-(share[share > 0] * np.log(share[share > 0])).sum())
        meta[f"step{i}"] = {"val_ce": round(ce, 4), "val_marginal_entropy": round(marginal_ce, 4),
                            "train_n": int(len(tr[i][1])), "val_n": int(len(va[i][1]))}
    np.savez(OUT / "ttp4_s0.npz", **save)
    (OUT / "ttp4_s0_meta.json").write_text(json.dumps({
        "windows": f"PREREG4 TRAIN hash positions 0..{N_TRAIN - 1} train, {N_TRAIN}..{N_WIN - 1} validate",
        "physics": "v4", "seconds": round(time.time() - t0), **meta}, indent=1))
    print(f"[ttp4] saved {OUT / 'ttp4_s0.npz'} in {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
