#!/usr/bin/env python3
"""VALIDATION-ONLY sweep of ScenarioMPC configurations (design exploration; no held-out data).
Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_val_scenario_mpc.py out.json
"""
from __future__ import annotations
import itertools, json, statistics as st, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.training.forecast import Forecaster, learned_scenarios
from abr.policy.scenario_mpc import ScenarioMPCPolicy, empirical_scenarios, with_outage

FC = __import__("os").environ.get("V12_FC", "")
GRID = [dict(src="learned", scale=sc, terminal_buffer_value=tv, p_out=po, out_frac=0.2, risk_weight=rw, cvar_frac=0.3)
        for sc, tv, po, rw in itertools.product((0.8, 0.9, 1.0), (0.0, 0.3), (0.0, 0.05, 0.1), (0.0, 0.5))]

_F = None
def _fc():
    global _F
    if _F is None:
        _F = Forecaster.load(FC)
    return _F

def _suite():
    cfg = Config()
    return ([("synthetic", t) for t in build_suite(cfg.seeds.val, duration_s=240)]
            + [("real", t) for t in selected_train_val_suites(Path(".").resolve().parent)[1]])

def _ep(i):
    cfg = Config(); sub, tr = _suite()[i]
    out = []
    for g in GRID:
        src = learned_scenarios(_fc(), cfg.ladder, g["scale"])
        if g["p_out"] > 0:
            src = with_outage(src, g["p_out"], g["out_frac"])
        p = ScenarioMPCPolicy(cfg.ladder, src, horizon=cfg.policy.horizon,
                              mu=cfg.eval.mu_primary, cvar_frac=g["cvar_frac"],
                              risk_weight=g["risk_weight"], terminal_buffer_value=g["terminal_buffer_value"])
        q = linear_qoe(simulate(p, tr, cfg.ladder, SimConfig(policy=cfg.policy)), cfg.eval.mu_primary)
        out.append((q.qoe, q.mean_bitrate_mbps, q.total_rebuffer_s))
    return sub, out

def main():
    n = len(_suite())
    with ProcessPoolExecutor(6) as ex:
        rows = list(ex.map(_ep, range(n)))
    res = []
    for gi, g in enumerate(GRID):
        r = {k: st.mean(o[gi][0] for s, o in rows if s == k) for k in ("synthetic", "real")}
        r["all"] = st.mean(o[gi][0] for s, o in rows)
        r["real_br"] = st.mean(o[gi][1] for s, o in rows if s == "real")
        r["real_rebuf"] = st.mean(o[gi][2] for s, o in rows if s == "real")
        res.append(dict(g, **r))
    res.sort(key=lambda r: -r["all"])
    for r in res[:12]:
        print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}))
    Path(sys.argv[1]).write_text(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
