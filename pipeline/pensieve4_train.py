#!/usr/bin/env python3
"""Retrain Pensieve on Puffer TRAIN under physics v4 (PREREG4 section 5).

The published network and the project's A2C recipe (abr.training.pensieve_rl, canonical entropy schedule,
5000 updates of 4 episodes, mu 16, startup priced) with physics v4 rollouts and real sizes:
* training windows: PREREG4 TRAIN hash positions 0..8999;
* selection: greedy mean linear QoE on TRAIN positions 9000..9499 (never dev), every 250 updates, and across
  the 3 seeds (42, 123, 7);
* outputs: pipeline/p4_models/pensieve_puffer_s<seed>.pt, pensieve_puffer.json (the released seed).

    cd abr_v2 && python ../pipeline/pensieve4_train.py            # 3 seeds in parallel processes
"""
from __future__ import annotations

import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))
OUT = ROOT / "pipeline" / "p4_models"
SEEDS = (42, 123, 7)
TRAIN, VAL = range(0, 9000), range(9000, 9500)


def _train(seed: int) -> dict[str, Any]:
    import torch
    torch.set_num_threads(1)
    import puffer4
    from abr.config import Config
    from abr.training.pensieve_rl import PensieveTrainConfig, save_pensieve, train_pensieve
    cfg = Config()
    tr, va = puffer4.load("train", TRAIN), puffer4.load("train", VAL)
    state, meta = train_pensieve(tr, va, cfg.ladder, PensieveTrainConfig(physics="v4"), seed=seed)
    f = f"pensieve_puffer_s{seed}.pt"
    save_pensieve(str(OUT / f), state, cfg.ladder.n_rungs, meta)
    return {"seed": seed, "file": f, "best_val_qoe": meta["best_val_qoe"], "best_update": meta["best_update"],
            "history": meta["history"]}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(len(SEEDS)) as ex:
        res = list(ex.map(_train, SEEDS))
    best = max(res, key=lambda r: r["best_val_qoe"])
    (OUT / "pensieve_puffer.json").write_text(json.dumps({
        "file": best["file"], "seed": best["seed"], "selected_by": "greedy linear QoE on TRAIN positions 9000..9499",
        "physics": "v4", "train_positions": "0..8999", "seeds": res}, indent=1))
    print(f"[pensieve4] released seed {best['seed']} (val QoE {best['best_val_qoe']:.4f})", flush=True)


if __name__ == "__main__":
    main()
