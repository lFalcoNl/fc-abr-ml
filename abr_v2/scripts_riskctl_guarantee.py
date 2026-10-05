#!/usr/bin/env python3
"""Does the stall budget hold when the forecaster is wrong? One client's stream of DEVELOPMENT sessions.

The 200 development sessions (5 hard types x seeds 300..339) are played in a fixed order as one client's
stream, the risk level carried across sessions. The forecast is deliberately mis-scaled (PRED_SCALE > 1 =
an over-optimistic model, the case a fade-blind forecaster creates). For each alpha the realised share of
played segments that stalled is printed with online risk control and with the level frozen at z0.

Usage: PYTHONPATH=src python scripts_riskctl_guarantee.py <net.pt> '<RiskConfig overrides>' <alphas,comma> [dev|confirm out.json]
Env: PRED_SCALES (1,1.5,2). "confirm" plays the confirmation seeds 400..439 instead, once (refuses to
overwrite its output).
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
from abr.hard_suite import CONFIRM_SEEDS, DEV_SEEDS, hard_suite


def _stream(args):
    net, ov, seeds = args
    import torch

    from abr.policy.riskctl import NetPredictor, RiskConfig, RiskControlledMPC
    from abr.training.capacity import load_capacity
    torch.set_num_threads(1)
    cfg = Config()
    pol = RiskControlledMPC(NetPredictor(load_capacity(net)[0]), cfg.ladder, replace(RiskConfig(), **ov, carry_z=True))
    losses, qoe = [], []
    from abr.eval.metrics import faithful_qoe
    for _, tr in hard_suite(seeds):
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
    which = sys.argv[4] if len(sys.argv) > 4 else "dev"
    seeds = CONFIRM_SEEDS if which == "confirm" else DEV_SEEDS
    out = sys.argv[5] if len(sys.argv) > 5 else None
    if which == "confirm" and (out is None or os.path.exists(out)):
        sys.exit("confirm needs a fresh output path: the confirmation set is scored once")
    jobs = [(net, {**ov, "alpha": a, "pred_scale": s, "online": o}, seeds) for s in scales for a in alphas
            for o in (True, False)]
    rows = []
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4"))) as ex:
        for r in ex.map(_stream, jobs):
            print(json.dumps(r), flush=True)
            rows.append(r)
    if out:
        with open(out, "w") as f:
            json.dump({"which": which, "seeds": list(seeds), "net": net, "rows": rows}, f, indent=1)


if __name__ == "__main__":
    main()
