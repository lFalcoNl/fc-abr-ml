#!/usr/bin/env python3
"""Development runs of the risk-controlled ABR on hard-suite DEVELOPMENT seeds (300..339) only.

Usage: PYTHONPATH=src python scripts_riskctl_dev.py '<RiskConfig overrides json>' <net.pt|emp> [lo:hi] [workers]
Prints mean QoE per hard type, played-segment stall share and mean rebuffer, as one JSON line.
"""
from __future__ import annotations

import json
import sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace

import numpy as np

from abr.config import Config
from abr.eval.extra_metrics import session_metrics
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import DEV_SEEDS, HARD_TYPES, hard_suite

_G: dict = {}


def make(ov: dict, pred: str):
    """Build the controller."""
    import torch

    from abr.policy.riskctl import EmpiricalPredictor, NetPredictor, RiskConfig, RiskControlledMPC
    from abr.training.capacity import load_capacity
    torch.set_num_threads(1)
    p = EmpiricalPredictor() if pred == "emp" else NetPredictor(load_capacity(pred)[0])
    return RiskControlledMPC(p, Config().ladder, replace(RiskConfig(), **ov))


def _init(ov, pred, seeds):
    _G["pol"] = make(ov, pred)
    _G["suite"] = hard_suite(seeds)


def _ep(i):
    cfg = Config()
    g, tr = _G["suite"][i]
    pol = _G["pol"]
    s = simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
    m = session_metrics(s, tr, with_p1203=False)
    return g, m["qoe"], m["rebuffer_s"], float(np.mean(pol.losses)) if pol.losses else 0.0, m["bitrate_mbps"]


def main() -> None:
    """Run and print."""
    ov, pred = json.loads(sys.argv[1]), sys.argv[2]
    lo, hi = (int(v) for v in (sys.argv[3] if len(sys.argv) > 3 else "300:340").split(":"))
    seeds = tuple(s for s in DEV_SEEDS if lo <= s < hi)
    n = len(hard_suite(seeds))
    with ProcessPoolExecutor(int(sys.argv[4]) if len(sys.argv) > 4 else 4, initializer=_init,
                             initargs=(ov, pred, seeds)) as ex:
        rows = list(ex.map(_ep, range(n), chunksize=2))
    per = {g: float(np.mean([r[1] for r in rows if r[0] == g])) for g in HARD_TYPES}
    print(json.dumps({"cfg": ov, "pred": pred, "mean": round(float(np.mean(list(per.values()))), 4),
                      "per": {k: round(v, 3) for k, v in per.items()},
                      "stall_share": round(float(np.mean([r[3] for r in rows])), 4),
                      "rebuf": round(float(np.mean([r[2] for r in rows])), 2),
                      "mbps": round(float(np.mean([r[4] for r in rows])), 2)}), flush=True)


if __name__ == "__main__":
    main()
