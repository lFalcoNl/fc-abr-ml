#!/usr/bin/env python3
"""Pensieve-Puffer for PREREG8: 5 independent seeds of the locked A2C recipe with the audit's fixes (abr.training.pensieve8).

    cd abr_v2 && python ../pipeline/pensieve8_train.py [--seeds 0,1,2,3,4]

Data parity with the ML (finding A5): training windows are the ML forecaster's train6 bank positions 0..7999 and
10000..29999; each seed keeps its best validation checkpoint on TRAIN-select positions 9000..9499 (as PREREG4's
Pensieve). Every seed is kept, none is selected over the others: the evaluation pairs ML seed k with Pensieve seed k.
Writes pipeline/p8_models/pensieve8_s<k>.pt and pensieve8.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))
OUT = PIPE / "p8_models"
TRAIN = [p for lo, hi in ((0, 8000), (10000, 30000)) for p in range(lo, hi)]
VAL = list(range(9000, 9500))


class LazyTraces:
    """train6 windows built on demand: the A2C loop samples about 20000 of 28000 windows, and holding them all as
    Trace objects would take several GB per training process."""

    def __init__(self, positions: list[int]) -> None:
        import numpy as np
        from puffer4 import CACHE
        z = np.load(CACHE / "windows6_train6.npz")
        self.pos, self.names, self.cap, self.rtt = positions, z["names"], z["cap"], z["rtt"]

    def __len__(self) -> int:
        return len(self.pos)

    def __getitem__(self, i: int) -> Any:
        from abr.data.traces import Trace, TraceSample
        p = self.pos[i]
        return Trace(name=str(self.names[p]), seed=0, samples=tuple(
            TraceSample(float(b), float(r), 0.0, 0.0, 0.0, 0.0) for b, r in zip(self.cap[p], self.rtt[p])))


def _train(k: int) -> dict[str, Any]:
    import torch
    torch.set_num_threads(1)
    import puffer6
    from abr.config import Config
    from abr.training.pensieve8 import train
    from abr.training.pensieve_rl import save_pensieve
    lad = Config().ladder
    state, meta = train(LazyTraces(TRAIN), puffer6.load("train6", VAL), lad, seed=1000 + k)  # type: ignore[arg-type]
    out = OUT / f"pensieve8_s{k}.pt"
    save_pensieve(str(out), state, lad.n_rungs, meta)
    return {"seed": k, "torch_seed": 1000 + k, "file": str(out.relative_to(REPO)),
            "sha256": hashlib.sha256(out.read_bytes()).hexdigest(), "best_val_qoe": meta["best_val_qoe"],
            "best_update": meta["best_update"]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="0,1,2,3,4")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    seeds = [int(s) for s in a.seeds.split(",")]
    with ProcessPoolExecutor(a.workers) as ex:
        res = list(ex.map(_train, seeds))
    path = OUT / "pensieve8.json"
    old = json.loads(path.read_text())["seeds"] if path.exists() else []
    keep = [s for s in old if s["seed"] not in seeds]
    path.write_text(json.dumps({"recipe": "pensieve_rl A2C, physics v4 + A1, delivered-rung reward",
                                "train": "train6 0..7999, 10000..29999", "val": "train6 9000..9499",
                                "seeds": sorted(keep + res, key=lambda s: s["seed"])}, indent=1))
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()
