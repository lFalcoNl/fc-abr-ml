#!/usr/bin/env python3
"""VALIDATION sweep of forecast-then-plan (Scenario MPC driven by the learned forecaster).

Scenario sources (abr.training.forecast): "quantile" = the forecaster's quantiles of the
horizon's effective throughput, scaled by ``scale``; "hazard" = recent-history scenarios plus
a collapse scenario whose probability is the learned hazard (x ``gain``). Planner knobs: CVaR
risk weight and terminal buffer value. Every number here is validation; no test data is read.

Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_val_fcmpc.py <forecast_dir> out.json
"""
from __future__ import annotations

import itertools
import json
import os
import statistics as st
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import torch

from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.policy.scenario_mpc import ScenarioMPCPolicy
from abr.training import forecast as F

if os.environ.get("ABR_REAL_SPLIT") != "expanded_norway":
    sys.exit("set ABR_REAL_SPLIT=expanded_norway")

SOURCES = ([("quantile", s) for s in (0.7, 0.85, 1.0)]
           + [("hazard", (f, g)) for f in (0.35, 0.5) for g in (1.0, 2.0)])
PLANNER = [dict(risk_weight=rw, terminal_buffer_value=tb) for rw, tb in itertools.product((0.0, 0.5), (0.0, 0.1))]
GRID = [(s, p) for s in SOURCES for p in PLANNER]
_G: dict = {}


def _val():
    cfg = Config()
    _, va = selected_train_val_suites(Path(".").resolve().parent)
    return ([("synthetic", t) for t in build_suite(cfg.seeds.val, duration_s=240)]
            + [("real", t) for t in va])


def _policy(cfg, src, knobs):
    kind, arg = src
    if kind == "quantile":
        source = F.learned_scenarios(_G["fc"], cfg.ladder, scale=arg)
    else:
        frac, gain = arg
        source = F.hazard_scenarios(_G["hz"][frac], cfg.ladder, gain=gain)
    return ScenarioMPCPolicy(cfg.ladder, source, horizon=cfg.policy.horizon, mu=cfg.eval.mu_primary, **knobs)


def _init(d):
    torch.set_num_threads(1)
    _G["fc"] = F.Forecaster.load(str(Path(d) / "forecaster.pt"))
    _G["hz"] = {f: F.Hazard.load(str(Path(d) / f"hazard_{f}.pt")) for f in (0.35, 0.5)}
    _G["val"] = _val()


def _ep(i):
    cfg = Config()
    sub, t = _G["val"][i]
    simc = SimConfig(policy=cfg.policy)
    out = []
    for src, knobs in GRID:
        q = linear_qoe(simulate(_policy(cfg, src, knobs), t, cfg.ladder, simc), cfg.eval.mu_primary)
        out.append((q.qoe, q.mean_bitrate_mbps, q.total_rebuffer_s))
    return sub, out


def main() -> None:
    d, out = sys.argv[1], Path(sys.argv[2])
    n = len(_val())
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "3")), initializer=_init, initargs=(d,)) as ex:
        rows = list(ex.map(_ep, range(n)))
    res = []
    for gi, (src, knobs) in enumerate(GRID):
        r = {"source": src[0], "arg": src[1], **knobs}
        for sub in ("synthetic", "real"):
            R = [o[gi] for s, o in rows if s == sub]
            r[sub] = st.mean(x[0] for x in R)
            r[f"{sub}_rebuf"] = st.mean(x[2] for x in R)
            r[f"{sub}_br"] = st.mean(x[1] for x in R)
        r["all"] = st.mean(o[gi][0] for _, o in rows)
        res.append(r)
    res.sort(key=lambda r: -r["all"])
    out.write_text(json.dumps(res, indent=1))
    for r in res[:10]:
        print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}))


if __name__ == "__main__":
    main()
