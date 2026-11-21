#!/usr/bin/env python3
"""DEVELOPMENT evaluation (V13_PHASE_DECLARATION.md) of the shadow-player follow-the-leader switch
on seeds 300..339 of the ten environment types, against the per-type best baseline taken from the
regime study scores (evidence/v12/regime_study.json, same sessions).

Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src:. python scripts_dev_hedge.py out.json
Env: SEEDS_PER_TYPE (10), ALPHAS (0,1,2,3 = alpha 0.05,0.1,0.2,0.4), MARGINS (0,0.3,1.0), WORKERS (6)
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import torch

from abr.config import Config
from abr.data.scenarios import build_suite
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.policy.shadow import HedgeSwitch

EXPERTS = ("ewma", "bola", "robustmpc", "fcabr_safe", "pensieve_v12", "pensieve_v11", "comyco_v12", "fcabr_v11")
N = int(os.environ.get("SEEDS_PER_TYPE", "10"))
ALPHAS = [int(x) for x in os.environ.get("ALPHAS", "0,1,2,3").split(",")]
MARGINS = [float(x) for x in os.environ.get("MARGINS", "0,0.3,1.0").split(",")]
GRID = [(a, m) for a in ALPHAS for m in MARGINS]


def experts(cfg):
    import scripts_eval_arbiter as E
    from abr.cli import _roster
    b = E._baselines(cfg)
    b["fcabr_v11"] = _roster(cfg, Path("artifacts/v11/seed7/model.pt"))["fcabr_full"]
    return [b[k] for k in EXPERTS]


def _ep(t):
    torch.set_num_threads(1)
    cfg = Config()
    out = {}
    for a, m in GRID:
        pol = HedgeSwitch(experts(cfg), experts(cfg), cfg.ladder, alpha_index=a, margin=m,
                          default=EXPERTS.index("pensieve_v12"))
        out[f"a{a}_m{m}"] = linear_qoe(simulate(pol, t, cfg.ladder, SimConfig(policy=cfg.policy)),
                                       cfg.eval.mu_primary).qoe
    return t.name, t.seed, out


def main() -> None:
    out = Path(sys.argv[1])
    suite = build_suite(tuple(range(300, 300 + N)), duration_s=240)
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "6"))) as ex:
        res = list(ex.map(_ep, suite))
    ref = {(r["group"], int(r["cluster"].rsplit("_s", 1)[1])): r["q"]
           for r in json.loads(Path("evidence/v12/regime_study.json").read_text())["rows"]}
    types = sorted({n for n, _, _ in res})
    keys = list(res[0][2])
    table = {}
    for ty in types:
        R = [(s, o) for n, s, o in res if n == ty]
        base = {b: np.mean([ref[(ty, s)][b] for s, _ in R]) for b in EXPERTS if b != "fcabr_v11"}
        base["arbiter_v12"] = np.mean([ref[(ty, s)]["arbiter"] for s, _ in R])
        best_b = max((b for b in base if b != "arbiter_v12"), key=base.get)
        table[ty] = {"best_baseline": best_b, "best_baseline_q": base[best_b], "arbiter_v12": base["arbiter_v12"],
                     **{k: float(np.mean([o[k] for _, o in R])) for k in keys}}
    out.write_text(json.dumps({"n_per_type": N, "experts": EXPERTS, "table": table}, indent=1))
    print("type | best baseline | " + " | ".join(keys))
    wins = {k: 0 for k in keys}
    for ty, row in table.items():
        cells = []
        for k in keys:
            d = row[k] - row["best_baseline_q"]
            wins[k] += d > 0
            cells.append(f"{d:+.2f}")
        print(f"{ty:16s} | {row['best_baseline']:12s} {row['best_baseline_q']:6.2f} | " + " | ".join(cells))
    print("types ahead of the best baseline: " + " ".join(f"{k}={v}" for k, v in wins.items()))


if __name__ == "__main__":
    main()
