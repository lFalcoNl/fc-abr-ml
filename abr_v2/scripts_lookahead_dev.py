#!/usr/bin/env python3
"""Build the lookahead controller's channel bank (TRAINING traces only) and score configurations on the
hard DEVELOPMENT sessions (HARD_SCENARIO_RULE.md). Never touches the confirmation seeds.

Usage:
  PYTHONPATH=src python scripts_lookahead_dev.py bank <out.npz> [rtt|nortt] [variants]   (HARD_ONLY=1 default)
  PYTHONPATH=src python scripts_lookahead_dev.py dev <bank.npz> '<json LookaheadConfig overrides>' [seeds a:b]
"""
from __future__ import annotations

import json
import os
import sys
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace

import numpy as np

from abr.cli import BOLA_TARGET_S
from abr.config import Config
from abr.data.scenarios import build_training_suite
from abr.eval.metrics import faithful_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import CONFIRM_SEEDS, DEV_SEEDS, HARD_TYPES, hard_suite
from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
from abr.policy.lookahead import LookaheadConfig, LookaheadPolicy, WorldBank, build_bank

_G: dict = {}


def _bank_part(args):
    traces, use_rtt = args
    cfg = Config()
    beh = [RobustMPCPolicy(cfg.ladder, horizon=cfg.policy.horizon, mu=16.0),
           BOLAPolicy(cfg.ladder, buffer_target_s=BOLA_TARGET_S), EWMAPolicy(cfg.ladder)]
    b = build_bank(traces, cfg.ladder, beh, use_rtt)
    return b.x, b.fut, b.rfut


def cmd_bank(out: str, use_rtt: bool, variants: int) -> None:
    cfg = Config()
    forbidden = cfg.seeds.all_forbidden_for_training | frozenset(DEV_SEEDS) | frozenset(CONFIRM_SEEDS)
    train = build_training_suite(cfg.seeds.train, variants=variants, duration_s=240, forbidden_seeds=forbidden)
    if os.environ.get("HARD_ONLY", "1") == "1":
        # the same training traces the hard Pensieve baselines train on
        train = [t for t in train if t.name.split("~")[0] in HARD_TYPES]
    jobs = int(os.environ.get("WORKERS", "4"))
    chunks = [train[i::jobs] for i in range(jobs)]
    with ProcessPoolExecutor(jobs) as ex:
        parts = list(ex.map(_bank_part, [(c, use_rtt) for c in chunks]))
    bank = WorldBank(np.concatenate([p[0] for p in parts]), np.concatenate([p[1] for p in parts]), use_rtt,
                     np.concatenate([p[2] for p in parts]))
    bank.save(out)
    print(f"bank: {len(train)} training traces -> {bank.x.shape[0]} situations, d={bank.x.shape[1]} -> {out}")


def _init(bank_path, overrides):
    import torch
    torch.set_num_threads(1)
    _G["bank"] = WorldBank.load(bank_path)
    ov = dict(overrides)
    base = ov.pop("base_net", None)
    _G["lc"] = replace(LookaheadConfig(), **{k: tuple(v) if isinstance(v, list) else v for k, v in ov.items()})
    _G["net"] = None
    if base:
        from abr.training.pensieve_rl import load_pensieve
        _G["net"] = ([load_pensieve(b)[0] for b in base] if isinstance(base, list) else load_pensieve(base)[0])


def _ep(item):
    group, tr = item
    cfg = Config()
    pol = LookaheadPolicy(_G["bank"], cfg.ladder, _G["lc"], base_net=_G["net"])
    s = simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
    q = faithful_qoe(s, 16.0)
    return group, tr.seed, q.qoe, q.total_rebuffer_s, q.mean_bitrate_mbps


def cmd_dev(bank_path: str, overrides: dict, seeds: tuple[int, ...], jobs: int) -> dict:
    suite = hard_suite(seeds)
    t0 = time.time()
    with ProcessPoolExecutor(jobs, initializer=_init, initargs=(bank_path, overrides)) as ex:
        rows = list(ex.map(_ep, suite, chunksize=4))
    by = defaultdict(list)
    for g, _, q, reb, br in rows:
        by[g].append((q, reb, br))
    res = {g: float(np.mean([v[0] for v in vs])) for g, vs in by.items()}
    res["mean"] = float(np.mean(list(res.values())))
    res["rebuf"] = float(np.mean([r[3] for r in rows]))
    res["bitrate"] = float(np.mean([r[4] for r in rows]))
    print(json.dumps({"cfg": overrides, **{k: round(v, 3) for k, v in res.items()},
                      "secs": round(time.time() - t0)}), flush=True)
    return res


if __name__ == "__main__":
    if sys.argv[1] == "bank":
        cmd_bank(sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else "rtt") == "rtt",
                 int(sys.argv[4]) if len(sys.argv) > 4 else 8)
    else:
        a, b = (sys.argv[4] if len(sys.argv) > 4 else "300:340").split(":")
        seeds = tuple(range(int(a), int(b)))
        assert not set(seeds) & set(CONFIRM_SEEDS), "confirmation seeds are not for development"
        cmd_dev(sys.argv[2], json.loads(sys.argv[3]), seeds, int(sys.argv[5]) if len(sys.argv) > 5 else 1)
