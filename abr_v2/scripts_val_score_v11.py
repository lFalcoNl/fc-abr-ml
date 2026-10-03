#!/usr/bin/env python3
"""Validation QoE of controller checkpoints through the DEPLOYED path, for the v11 rule.

Each checkpoint is run as the report runs it (cli._roster's fcabr_full, its validation-selected
knobs from the checkpoint meta) on the v11 validation suite: the synthetic validation seeds
plus the real validation windows of ABR_REAL_SPLIT (the 16 original ones plus the Norway
expansion's). Faithful linear QoE, mu = 16, aggregated over every episode. No held-out data.

Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_val_score_v11.py out.json ckpt...
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from abr.cli import _roster
from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate


def main() -> None:
    out, ckpts = Path(sys.argv[1]), [Path(p) for p in sys.argv[2:]]
    cfg = Config()
    _, real_val = selected_train_val_suites(Path(".").resolve().parent)
    synth = build_suite(cfg.seeds.val, duration_s=240)
    res = {"split": os.environ.get("ABR_REAL_SPLIT", "original"),
           "n_synthetic": len(synth), "n_real": len(real_val), "checkpoints": {}}
    for ck in ckpts:
        pol = _roster(cfg, ck)["fcabr_full"]
        q = {}
        for name, suite in (("synthetic", synth), ("real", real_val)):
            q[name] = [linear_qoe(simulate(pol, t, cfg.ladder, SimConfig(policy=cfg.policy)),
                                  cfg.eval.mu_primary).qoe for t in suite]
        allq = q["synthetic"] + q["real"]
        res["checkpoints"][str(ck)] = {"val_qoe": sum(allq) / len(allq),
                                       "val_qoe_synthetic": sum(q["synthetic"]) / len(q["synthetic"]),
                                       "val_qoe_real": sum(q["real"]) / len(q["real"])}
        print(ck, json.dumps(res["checkpoints"][str(ck)]), flush=True)
    out.write_text(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
