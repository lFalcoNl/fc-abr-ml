#!/usr/bin/env python3
"""Offline conformal risk control for the risk-controlled ABR's starting level z0, on TRAINING traces.

Runs the controller with a fixed level (no online update) at every quantile index on hard-type training
variants [V0, V1) (disjoint from the bank the forecaster was fitted on, and from dev/confirm seeds),
records each session's stall share L_i(z), makes it monotone in z (running max), and picks the largest z
with (n * mean_i L_i(z) + 1) / (n + 1) <= alpha (Angelopoulos et al., conformal risk control, loss in [0,1]).

Usage: PYTHONPATH=src python scripts_riskctl_calibrate.py <net.pt> '<RiskConfig overrides>' <alpha> <out.json>
Env: V0 (300), V1 (360), WORKERS (4)
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace

import numpy as np

from abr.config import Config
from abr.data.scenarios import build_training_suite
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import CONFIRM_SEEDS, DEV_SEEDS, HARD_TYPES
from abr.policy.riskctl import TAUS

_G: dict = {}


def _init(net, ov):
    import torch

    from abr.policy.riskctl import NetPredictor, RiskConfig, RiskControlledMPC
    from abr.training.capacity import load_capacity
    torch.set_num_threads(1)
    _G["mk"] = lambda z: RiskControlledMPC(NetPredictor(load_capacity(net)[0]), Config().ladder,
                                           replace(RiskConfig(), **ov, z0=float(z), online=False))
    _G["pols"] = {}


def _run(args):
    tr, z = args
    pol = _G["pols"].setdefault(z, _G["mk"](z))
    cfg = Config()
    simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
    return float(np.mean(pol.losses)) if pol.losses else 0.0


def main() -> None:
    """Calibrate and write the chosen z0 with the loss curve."""
    net, ov, alpha, out = sys.argv[1], json.loads(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
    v0, v1 = int(os.environ.get("V0", "300")), int(os.environ.get("V1", "360"))
    cfg = Config()
    forbidden = cfg.seeds.all_forbidden_for_training | frozenset(DEV_SEEDS) | frozenset(CONFIRM_SEEDS)
    suite = [t for t in build_training_suite(cfg.seeds.train, variants=v1, duration_s=240, forbidden_seeds=forbidden)
             if t.name.split("~")[0] in HARD_TYPES and "~v" in t.name and int(t.name.split("~v")[1]) >= v0]
    zs = list(range(len(TAUS)))
    jobs = [(t, z) for z in zs for t in suite]
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_init, initargs=(net, ov)) as ex:
        losses = np.asarray(list(ex.map(_run, jobs, chunksize=8))).reshape(len(zs), len(suite))
    n = len(suite)
    mean = np.maximum.accumulate(losses.mean(axis=1))          # monotone non-decreasing in z
    bound = (n * mean + 1.0) / (n + 1.0)
    ok = [z for z in zs if bound[z] <= alpha]
    z0 = max(ok) if ok else 0
    res = {"alpha": alpha, "n_sessions": n, "variants": [v0, v1], "net": net, "cfg": ov,
           "mean_stall_share": losses.mean(axis=1).tolist(), "crc_bound": bound.tolist(), "z0": z0,
           "feasible": bool(ok)}
    with open(out, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: res[k] for k in ("alpha", "n_sessions", "z0", "feasible")}),
          [round(x, 4) for x in res["mean_stall_share"]], flush=True)


if __name__ == "__main__":
    main()
