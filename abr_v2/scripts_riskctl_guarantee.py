#!/usr/bin/env python3
"""Does the stall budget hold when the forecaster is wrong? One client's stream of DEVELOPMENT sessions.

The 200 development sessions (5 hard types x seeds 300..339) are played in a fixed order as one client's
stream, the risk level carried across sessions. The forecast is deliberately mis-scaled (PRED_SCALE > 1 =
an over-optimistic model, the case a fade-blind forecaster creates). For each alpha the realised share of
played segments that stalled is printed with online risk control and with the level frozen at z0.

Usage: PYTHONPATH=src python scripts_riskctl_guarantee.py <net.pt> '<RiskConfig overrides>' <alphas,comma>
Env: PRED_SCALES (1,1.5,2)
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace

import numpy as np

from abr.config import Config
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import DEV_SEEDS, hard_suite


def _stream(args):
    net, ov = args
    import torch

    from abr.policy.riskctl import NetPredictor, RiskConfig, RiskControlledMPC
    from abr.training.capacity import load_capacity
    torch.set_num_threads(1)
    cfg = Config()
    pol = RiskControlledMPC(NetPredictor(load_capacity(net)[0]), cfg.ladder, replace(RiskConfig(), **ov, carry_z=True))
    losses, qoe = [], []
    from abr.eval.metrics import faithful_qoe
    for _, tr in hard_suite(DEV_SEEDS):
        s = simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
        losses += pol.losses
        qoe.append(faithful_qoe(s, 16.0).qoe)
    return {**ov, "stall_share": round(float(np.mean(losses)), 4), "segments": len(losses),
            "qoe": round(float(np.mean(qoe)), 3), "z_end": round(pol.z, 2)}


def main() -> None:
    """Grid over alpha x scale x online."""
    net, ov = sys.argv[1], json.loads(sys.argv[2])
    alphas = [float(a) for a in sys.argv[3].split(",")]
    scales = [float(s) for s in os.environ.get("PRED_SCALES", "1,1.5,2").split(",")]
    jobs = [(net, {**ov, "alpha": a, "pred_scale": s, "online": o}) for s in scales for a in alphas
            for o in (True, False)]
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4"))) as ex:
        for r in ex.map(_stream, jobs):
            print(json.dumps(r), flush=True)


if __name__ == "__main__":
    main()
