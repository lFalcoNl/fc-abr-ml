#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retrain both learned baselines to convergence rather than to a fixed small budget.

Both were stopped mid-climb, which makes them strawmen: Pensieve's best
validation QoE was 3.827 at update 5000 of 5000, and Comyco's was -1.917 at
round 6 of 6 after moving -8.16 -> -4.25 -> -1.92 across the preceding rounds.
Each now gets a budget several times larger, three seeds, and the best
validation checkpoint; the curve is printed so a reviewer can see it flatten.

Usage: PYTHONPATH=src python scripts_retrain_baselines.py {pensieve|comyco}
"""
from __future__ import annotations

import json
import os
import sys
import time
from dataclasses import replace

import torch

from abr.config import Config
from abr.data.scenarios import build_suite, build_training_suite
from abr.training.comyco_il import ComycoTrainConfig, train_comyco
from abr.training.pensieve_rl import PensieveTrainConfig, train_pensieve

ART = "artifacts/v3_baselines"
SEEDS = (7, 42, 123)


def main() -> None:
    which = sys.argv[1]
    cfg = Config()
    os.makedirs(ART, exist_ok=True)
    forbidden = frozenset(cfg.seeds.val) | frozenset(cfg.seeds.eval)
    train_traces = build_training_suite(cfg.seeds.train, variants=4, duration_s=240,
                                        forbidden_seeds=forbidden)
    val_traces = build_suite(cfg.seeds.val, duration_s=240)
    print(f"[{which}] train={len(train_traces)} val={len(val_traces)}", flush=True)

    t0 = time.time()
    best: tuple[dict, dict, int] | None = None
    for seed in SEEDS:
        if which == "pensieve":
            tc = replace(PensieveTrainConfig(), updates=20000)
            state, meta = train_pensieve(train_traces, val_traces, cfg.ladder, tc, seed=seed)
        else:
            tc = replace(ComycoTrainConfig(), rounds=20)
            state, meta = train_comyco(train_traces, val_traces, cfg.ladder, tc, seed=seed)
        print(f"[{which} seed{seed}] best_val={meta['best_val_qoe']:.3f}  "
              f"elapsed={time.time() - t0:.0f}s", flush=True)
        if best is None or meta["best_val_qoe"] > best[1]["best_val_qoe"]:
            best = (state, meta, seed)

    assert best is not None
    torch.save({"state_dict": best[0], "meta": best[1]}, f"{ART}/{which}.pt")
    with open(f"{ART}/{which}_meta.json", "w", encoding="utf-8") as fh:
        json.dump({"selected_seed": best[2], "seeds_tried": list(SEEDS), **best[1]},
                  fh, indent=2, default=str)
    print(f"[{which}] SELECTED seed={best[2]} val={best[1]['best_val_qoe']:.3f} "
          f"total={time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
