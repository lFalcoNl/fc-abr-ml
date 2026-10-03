#!/usr/bin/env python3
"""The pre-registered v9 knob sweep (V9_SELECTION_RULE.md), on VALIDATION only."""
from __future__ import annotations

import itertools
import json
import os
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, "src")

GRID = {"delta": (0.05, 0.10, 0.15, 0.20, 0.25), "horizon_budget": (False, True),
        "stall_veto_threshold": (0.30, 0.50, 0.70, 0.95), "resid_window": (20, 50),
        "max_up": (3, 5)}
_W: dict = {}


def _init(model_path: str) -> None:
    import torch
    torch.set_num_threads(1)
    from abr.config import Config, policy_from_meta
    from abr.data.real_traces import train_val_suites
    from abr.data.scenarios import build_suite
    from abr.model.persistence import load_meta, load_network
    cfg = Config()
    _, rv = train_val_suites(Path(".").resolve().parent)
    _W.update(cfg=cfg, net=load_network(model_path),
              base=policy_from_meta(cfg.policy, load_meta(model_path)),
              suites={"synthetic": build_suite(cfg.seeds.val, duration_s=240), "real": rv})


def _score(knobs: dict) -> dict:
    from abr.eval.metrics import linear_qoe
    from abr.eval.simulator import SimConfig, simulate
    from abr.policy.neural import NeuralPolicy
    cfg, pol = _W["cfg"], replace(_W["base"], **knobs)
    out = {"knobs": knobs}
    allq = []
    for sname, suite in _W["suites"].items():
        q, st = [], 0.0
        for t in suite:
            s = simulate(NeuralPolicy(_W["net"], cfg.ladder, pol, "v9"), t, cfg.ladder, SimConfig(policy=cfg.policy))
            q.append(linear_qoe(s, cfg.eval.mu_primary).qoe); st += sum(s.rebuffer_s)
        out[sname] = {"qoe": statistics.fmean(q), "stall_s": st}
        allq += q
    out["agg_qoe"] = statistics.fmean(allq)
    out["stall_s"] = out["synthetic"]["stall_s"] + out["real"]["stall_s"]
    return out


def main() -> None:
    model = sys.argv[1] if len(sys.argv) > 1 else "artifacts/v8/model.pt"
    from abr.config import Config, policy_from_meta
    from abr.model.persistence import load_meta
    from abr.policy.conformal import min_calibration
    base = policy_from_meta(Config().policy, load_meta(model))
    configs, skipped = [], 0
    for combo in itertools.product(*GRID.values()):
        k = dict(zip(GRID, combo))
        if min_calibration(replace(base, **k).bound_delta) > min(k["resid_window"], 50):
            skipped += 1
            continue
        configs.append(k)
    v8k = {n: getattr(base, n) for n in GRID}
    if v8k not in configs:
        configs.append(v8k)             # v8's own configuration is always scored, as the bar
    print(f"{len(configs)} configurations ({skipped} infeasible skipped); v8 = {v8k}", flush=True)
    with ProcessPoolExecutor(max_workers=int(os.environ.get("SWEEP_WORKERS", "6")),
                             initializer=_init, initargs=(model,)) as ex:
        res = list(ex.map(_score, configs, chunksize=2))
    Path("artifacts/v9_sweep.json").write_text(json.dumps({"v8_knobs": v8k, "results": res}, indent=2))
    print("written artifacts/v9_sweep.json")


if __name__ == "__main__":
    main()
