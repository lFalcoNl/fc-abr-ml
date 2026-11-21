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
from pathlib import Path
from dataclasses import replace

import torch

from abr.config import Config
from abr.data.real_traces import train_suite as real_train_suite
from abr.data.real_traces import selected_train_val_suites as train_val_suites
from abr.data.scenarios import build_suite, build_training_suite
from abr.training.comyco_il import ComycoTrainConfig, train_comyco
from abr.training.pensieve_rl import PensieveTrainConfig, train_pensieve

# output directory; v4 kept as the default so the committed run is reproducible
ART = os.environ.get("BASELINE_ART", "artifacts/v4")
SEEDS = tuple(int(x) for x in os.environ.get("BASELINE_SEEDS", "7,42,123").split(","))
# BASELINE_TAG suffixes the output files, so several single-seed runs can go in parallel and be
# merged afterwards by scripts_merge_baseline_seeds.py; PENSIEVE_TAIL adds updates at the floor
# entropy weight after the canonical anneal (see PensieveTrainConfig.tail_updates).
TAG = os.environ.get("BASELINE_TAG", "")
PENSIEVE_TAIL = int(os.environ.get("PENSIEVE_TAIL", "0"))


def main() -> None:
    which = sys.argv[1]
    cfg = Config()
    os.makedirs(ART, exist_ok=True)
    forbidden = frozenset(cfg.seeds.val) | frozenset(cfg.seeds.eval)
    # The learned baselines must see the SAME training distribution the controller
    # sees, or the real-trace comparison is rigged: a model trained only on the
    # synthetic generator is off-distribution on real traces by construction, and
    # that is a handicap we imposed, not a property of the algorithm.
    repo = Path(__file__).resolve().parent.parent
    synth = build_training_suite(cfg.seeds.train, variants=4, duration_s=240,
                                 forbidden_seeds=forbidden)
    if os.environ.get("BASELINE_CONTROLLER_SPLIT") == "1":
        # the controller's exact split: train on the 90 real TRAINING windows, select on
        # synthetic validation plus the 16 real validation windows carved from training
        # recordings, so neither side selects on data the other cannot see
        real, real_val = train_val_suites(repo)
        val_traces = build_suite(cfg.seeds.val, duration_s=240) + real_val
    else:
        if os.environ.get("ABR_REAL_SPLIT", "original") != "original":
            raise SystemExit("ABR_REAL_SPLIT=expanded requires BASELINE_CONTROLLER_SPLIT=1, "
                             "so the baselines train on exactly the controller's split")
        real = real_train_suite(repo)
        val_traces = build_suite(cfg.seeds.val, duration_s=240)
    train_traces = synth + real
    print(f"[{which}] train={len(synth)} synthetic + {len(real)} real, "
          f"val={len(val_traces)}", flush=True)

    t0 = time.time()
    best: tuple[dict, dict, int] | None = None
    for seed in SEEDS:
        if which == "pensieve":
            tc = replace(PensieveTrainConfig(), updates=20000, tail_updates=PENSIEVE_TAIL)
            state, meta = train_pensieve(train_traces, val_traces, cfg.ladder, tc, seed=seed)
        else:
            tc = replace(ComycoTrainConfig(), rounds=20)
            state, meta = train_comyco(train_traces, val_traces, cfg.ladder, tc, seed=seed)
        print(f"[{which} seed{seed}] best_val={meta['best_val_qoe']:.3f}  "
              f"elapsed={time.time() - t0:.0f}s", flush=True)
        if best is None or meta["best_val_qoe"] > best[1]["best_val_qoe"]:
            best = (state, meta, seed)

    assert best is not None
    torch.save({"state_dict": best[0], "n_rungs": cfg.ladder.n_rungs, "meta": best[1]},
               f"{ART}/{which}{TAG}.pt")
    with open(f"{ART}/{which}{TAG}_meta.json", "w", encoding="utf-8") as fh:
        json.dump({"selected_seed": best[2], "seeds_tried": list(SEEDS), **best[1]},
                  fh, indent=2, default=str)
    print(f"[{which}] SELECTED seed={best[2]} val={best[1]['best_val_qoe']:.3f} "
          f"total={time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
