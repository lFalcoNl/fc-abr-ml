#!/usr/bin/env python3
"""Transmission-time predictors (the Fugu approximation's TTP) for PREREG8: PREREG4's recipe, with the audit's fixes.

    cd abr_v2 && python ../pipeline/ttp8_train.py <recipe> --sets 0,1,2,3,4

Unchanged from ttp4_train.py: the behaviours (tuned MPC h5, BBA-0, uniformly random rung), the history features,
one network per future step (fugu_train.train_step: 64-64 MLP, cross-entropy, Adam, early stopping on validation).
Changed (audit 2026-10-20):
- A4: the rollouts run under abandonment rule A1, like every evaluation (PREREG4-7 trained without it);
- A4: an example's label is the REQUESTED rung's real size and the whole fetch time, abandoned time included: what
  the planner prices when it requests that rung (under A1 the delivered rung can differ);
- A2: ``tail_s``, the mean download time of the training examples in the open last bin (>= 10 s), is saved for the
  planner (``comparators8.TTPMPC8``); the PREREG4-7 planner priced that bin at 11 s;
- A5: several independent sets: set k, step i trains with seed 100 k + i.
Recipes (train6 positions; TRAIN-select 8000..9999 is never used):
- "fugu": PREREG4's data size, positions 0..1699 train and 1700..1999 validate (TTP-MPC);
- "parity": the ML forecaster's 28000 bank positions 0..7999 and 10000..29999, last 10% validate (TTP-MPC6 and,
  with their own sets, the ML's hybrid predictor);
- "fugu_noa1", "parity_noa1": the same without rule A1 in the rollouts (PREREG4-7's labels), to check that the
  A1 labels do not weaken the comparators: each comparator uses the variant with the higher tuned dev QoE.
The "train_n"/"val_n" of files written before 2026-10-21 03:30 UTC are sums of example indices (a reporting bug),
not counts; the networks are unaffected.
Writes pipeline/p8_models/ttp8_<recipe>_s<k>.npz and ttp8_<recipe>.json. The examples are generated once per recipe
and cached (ttp8_<recipe>_examples.npz).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))
sys.path.insert(0, str(REPO / "analysis_nistall"))

OUT = PIPE / "p8_models"
TAIL_FROM_S = 10.0                       # the open last bin starts at (N_BINS - 1) x BIN_S
RECIPES = {"fugu": ([(0, 1700)], [(1700, 2000)]),
           "parity": ([(0, 8000), (10000, 27200)], [(27200, 30000)]),
           "fugu_noa1": ([(0, 1700)], [(1700, 2000)]),
           "parity_noa1": ([(0, 8000), (10000, 27200)], [(27200, 30000)])}
NO_A1 = ("fugu_noa1", "parity_noa1")     # rollouts without rule A1, as PREREG4-7 trained (comparator-strength check)


class Recorder:
    """A behaviour policy that logs the TTP history features and the requested rung of every consulted decision."""

    def __init__(self, inner: Any, n_rungs: int, rng: np.random.Generator) -> None:
        self.inner, self.n_rungs, self.rng, self.name = inner, n_rungs, rng, "rec"

    def reset(self) -> None:
        if self.inner is not None:
            self.inner.reset()
        self.min_rtt, self.feats, self.req, self.d = float("inf"), {}, {}, 1    # the simulator fetches segment 0

    def decide(self, state: Any) -> int:
        from abr.policy.ttp_mpc import history_features
        self.min_rtt = min(self.min_rtt, state.rtt_ms)
        self.feats[self.d] = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit),
                                              state.rtt_ms, self.min_rtt)
        r = int(self.rng.integers(0, self.n_rungs)) if self.inner is None else int(self.inner.decide(state))
        self.req[self.d] = r
        self.d += 1
        return r


def _gen(job: tuple[list[int], bool]) -> dict[str, np.ndarray]:
    import torch
    torch.set_num_threads(1)
    import puffer6
    from abr.config import Config
    from abr.eval.simulator import simulate
    from abr.policy.realworld import BBA0Policy
    from abr.policy.ttp_mpc import H_MAX, bin_of, with_size
    from common import mpc_policy
    from p4 import sim_config
    pos, a1 = job
    lad, sc = Config().ladder, sim_config(a1)                                    # physics v4, with rule A1 unless noa1
    xs, ys, ts, steps = [], [], [], []
    for p, w in zip(pos, puffer6.load("train6", pos), strict=True):
        for b, inner in enumerate((mpc_policy(lad, 5), BBA0Policy(lad), None)):
            rec = Recorder(inner, lad.n_rungs, np.random.default_rng(1000 * p + b))
            s = simulate(rec, w, lad, sc)
            n = len(s.rungs)
            for d, f in rec.feats.items():
                for i in range(1, H_MAX + 1):
                    j = d + i - 1
                    if j >= n:
                        break
                    row = lad.real_sizes[rec.req[j]]
                    xs.append(with_size(f, float(row[j % len(row)])))
                    ys.append(bin_of(s.download_s[j]))
                    ts.append(s.download_s[j])
                    steps.append(i)
    return {"x": np.asarray(xs, np.float32), "y": np.asarray(ys, np.int64), "t": np.asarray(ts, np.float32),
            "step": np.asarray(steps, np.int8)}


def examples(recipe: str, part: int, workers: int) -> dict[str, np.ndarray]:
    """The recipe's train (part 0) or validation (part 1) examples, generated once and cached as memory-mapped .npy
    files (the parity recipe has ~29M examples: training workers read one step's slice, never all of it)."""
    d = OUT / f"ttp8_{recipe}_examples{part}"
    if not (d / "done").exists():
        pos = [q for lo, hi in RECIPES[recipe][part] for q in range(lo, hi)]
        if set(pos) & set(range(8000, 10000)):
            raise SystemExit("TRAIN-select positions 8000..9999 may not be trained on")
        parts = [pos[i::workers * 8] for i in range(workers * 8)]
        with ProcessPoolExecutor(workers) as ex:
            res = list(ex.map(_gen, [(q, recipe not in NO_A1) for q in parts]))
        d.mkdir(parents=True, exist_ok=True)
        for k in ("x", "y", "t", "step"):
            np.save(d / f"{k}.npy", np.concatenate([r[k] for r in res]))
            for r in res:
                r[k] = None
        (d / "done").write_text("")
    return {k: np.load(d / f"{k}.npy", mmap_mode="r") for k in ("x", "y", "t", "step")}


def _train_set(job: tuple[str, int, dict[str, Any]]) -> dict[str, Any]:
    import torch
    torch.set_num_threads(int(os.environ.get("TORCH_THREADS", "1")))
    from fugu_train import train_step
    from abr.policy.ttp_mpc import H_MAX
    recipe, k, norm = job
    tr, va = examples(recipe, 0, 1), examples(recipe, 1, 1)
    save: dict[str, Any] = {"mu": norm["mu"], "sd": norm["sd"], "n_steps": H_MAX, "n_layers": 3, "tail_s": norm["tail_s"]}
    meta: dict[str, Any] = {}
    for i in range(1, H_MAX + 1):
        a, b = np.flatnonzero(tr["step"] == i), np.flatnonzero(va["step"] == i)
        w, bias, ce = train_step(np.asarray(tr["x"][a]), np.asarray(tr["y"][a]), np.asarray(va["x"][b]),
                                 np.asarray(va["y"][b]), norm["mu"], norm["sd"], 100 * k + i, lambda s: None)
        for layer in range(3):
            save[f"w{i - 1}_{layer}"], save[f"b{i - 1}_{layer}"] = w[layer], bias[layer]
        meta[f"step{i}"] = {"val_ce": round(ce, 4), "train_n": len(a), "val_n": len(b)}
    out = OUT / f"ttp8_{recipe}_s{k}.npz"
    np.savez(out, **save)
    return {"set": k, "file": str(out.relative_to(REPO)), "sha256": hashlib.sha256(out.read_bytes()).hexdigest(), **meta}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("recipe", choices=sorted(RECIPES))
    ap.add_argument("--sets", default="0,1,2,3,4")
    ap.add_argument("--train-workers", type=int, default=2)
    a = ap.parse_args()
    t0 = time.time()
    workers = int(os.environ.get("WORKERS", "4"))
    tr = examples(a.recipe, 0, workers)
    examples(a.recipe, 1, workers)
    print(f"[ttp8 {a.recipe}] {len(tr['y'])} training examples ({time.time() - t0:.0f} s)", flush=True)
    t = np.asarray(tr["t"])
    tail = t[t >= TAIL_FROM_S]
    mu = np.zeros(tr["x"].shape[1]); sq = np.zeros(tr["x"].shape[1])
    for lo in range(0, len(t), 1 << 20):                       # streaming moments: never the whole matrix in memory
        blk = np.asarray(tr["x"][lo:lo + (1 << 20)], dtype=np.float64)
        mu += blk.sum(0); sq += (blk ** 2).sum(0)
    mu /= len(t)
    sd = np.sqrt(np.maximum(sq / len(t) - mu ** 2, 0.0)) + 1e-6
    norm = {"mu": mu.astype(np.float32), "sd": sd.astype(np.float32),
            "tail_s": np.float32(tail.mean() if len(tail) else 11.0)}
    sets = [int(s) for s in a.sets.split(",")]
    with ProcessPoolExecutor(a.train_workers) as ex:
        res = list(ex.map(_train_set, [(a.recipe, k, norm) for k in sets]))
    meta_path = OUT / f"ttp8_{a.recipe}.json"
    old = json.loads(meta_path.read_text())["sets"] if meta_path.exists() else []
    keep = [s for s in old if s["set"] not in sets]
    meta_path.write_text(json.dumps({"recipe": a.recipe, "positions": RECIPES[a.recipe],
                                     "physics": "v4" if a.recipe in NO_A1 else "v4 + A1",
                                     "tail_s": float(norm["tail_s"]), "tail_share": float(len(tail) / len(t)),
                                     "sets": sorted(keep + res, key=lambda s: s["set"])}, indent=1))
    print(f"[ttp8 {a.recipe}] sets {sets} done, tail_s {float(norm['tail_s']):.2f} ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    main()
