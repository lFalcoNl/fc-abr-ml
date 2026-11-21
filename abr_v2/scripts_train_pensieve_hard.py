#!/usr/bin/env python3
"""Pensieve baselines for the hard-scenario study (HARD_SCENARIO_RULE.md).

Canonical A2C recipe of training/pensieve_rl.py (entropy 0.5 -> 0.05 over 20,000 updates, then a
floor-entropy tail), trained on synthetic TRAIN seeds only, checkpoint selected on the same hard
DEVELOPMENT sessions (5 hard types x seeds 300..339) the ML controller is tuned on, so both sides get
the same selection advantage. Confirmation seeds 400..439 are never touched here.

Usage: PYTHONPATH=src python scripts_train_pensieve_hard.py <all|hard> <seed> <out.pt>
Env: UPDATES (20000), TAIL (10000), VARIANTS (8 for all, 16 for hard), EVAL_EVERY (500),
     RTT_INPUTS=1 adds the RTT now and at the previous decision (the matched-information control)
"""
from __future__ import annotations

import json
import os
import sys
import time
from dataclasses import replace

import torch

from abr.config import Config
from abr.data.scenarios import SCENARIOS, build_training_suite
from abr.hard_suite import DEV_SEEDS, HARD_TYPES, CONFIRM_SEEDS, hard_suite
from abr.policy.pensieve import RttInputs
from abr.training.pensieve_rl import PensieveTrainConfig, save_pensieve, train_pensieve


def main() -> None:
    which, seed, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    torch.set_num_threads(1)
    cfg = Config()
    forbidden = cfg.seeds.all_forbidden_for_training | frozenset(DEV_SEEDS) | frozenset(CONFIRM_SEEDS)
    variants = int(os.environ.get("VARIANTS", "8" if which == "all" else "16"))
    train = build_training_suite(cfg.seeds.train, variants=variants, duration_s=240, forbidden_seeds=forbidden)
    if which == "hard":
        train = [t for t in train if t.name.split("~")[0] in HARD_TYPES]
    dev = [t for _, t in hard_suite(DEV_SEEDS)]
    print(f"[pensieve-{which} s{seed}] train={len(train)} dev={len(dev)} "
          f"types={sorted({t.name.split('~')[0] for t in train})}", flush=True)
    tc = replace(PensieveTrainConfig(), updates=int(os.environ.get("UPDATES", "20000")),
                 tail_updates=int(os.environ.get("TAIL", "10000")),
                 eval_every=int(os.environ.get("EVAL_EVERY", "500")))
    t0 = time.time()
    extra = RttInputs if os.environ.get("RTT_INPUTS") == "1" else None
    state, meta = train_pensieve(train, dev, cfg.ladder, tc, seed=seed, extra_factory=extra)
    meta.update(rtt_inputs=extra is not None, which=which, variants=variants, n_train=len(train), elapsed_s=time.time() - t0)
    save_pensieve(out, state, cfg.ladder.n_rungs, meta)
    with open(out.replace(".pt", "_meta.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=1, default=str)
    print(f"[pensieve-{which} s{seed}] best dev={meta['best_val_qoe']:.3f} at update "
          f"{int(meta['best_update'])} ({time.time() - t0:.0f}s) -> {out}", flush=True)
    _ = SCENARIOS


if __name__ == "__main__":
    main()
