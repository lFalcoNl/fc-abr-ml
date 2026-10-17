#!/usr/bin/env python3
"""How much better would the forecaster have to be? (TRAIN only; physics v4 + A1; bound, never a candidate)

    cd abr_v2 && python ../pipeline/bound_forecast_gap.py [--offset 8000] [--windows 400] [--lambdas 0,0.1,0.2,0.35,0.5,1]

The controller (c2 settings, RCABR5, forecaster seed 0) is run with the forecast
    log-capacity(lambda) = (1 - lambda) x learned forecast + lambda x TRUE future mean capacity (in log space)
at every quantile, lambda = 0 being the learned forecaster and 1 the oracle (reads the future: a bound). For each lambda
the ML is compared with the Fugu approximation (TTP-MPC with the startup rule) on the same windows: mean QoE, stalled
share, and the cluster-robust t of QoE superiority and of the stalled-share superiority. The lambda at which both
exceed 1.645 is the fraction of the oracle's information a better forecaster would have to deliver.
"""
from __future__ import annotations

import argparse
import json

import numpy as np

from bound_dominance import OracleForecast, _NOW, _core
from ml5 import cluster_t, comparator_policy
from p4 import OUT, metrics4, sim_config
from common import REPO, recording_of

_S: dict = {}


class Blend:
    use_rtt = False

    def __init__(self, learned, trace, lam: float) -> None:       # noqa: ANN001
        self.learned, self.oracle, self.lam = learned, OracleForecast(trace), lam

    def __call__(self, feats, hist, lvl):                          # noqa: ANN001
        a, o = self.learned(feats, hist, lvl), self.oracle(feats, hist, lvl)
        return (1.0 - self.lam) * a + self.lam * o


def _init(wins, lams, params, spec) -> None:                       # noqa: ANN001
    import torch
    import abr.eval.simulator as sim
    torch.set_num_threads(1)
    orig = sim.build_state

    def build_state(ps, *a, **k):                                  # noqa: ANN002, ANN003
        _NOW["t"] = float(ps.t_s)
        return orig(ps, *a, **k)
    sim.build_state = build_state
    _S.update(wins=wins, lams=lams, params=params, spec=spec)


def _one(i: int) -> dict:
    from abr.config import Config
    from abr.eval.simulator import simulate
    from ml5 import ml_policy
    cfg, sc, w = Config(), sim_config(True), _S["wins"][i]
    out = {"ttp_mpc": metrics4(simulate(comparator_policy("ttp_mpc", _S["params"]), w, cfg.ladder, sc))}
    for lam in _S["lams"]:
        pol = ml_policy(_S["spec"])
        pol._pred = Blend(pol._pred, w, lam)
        out[str(lam)] = metrics4(simulate(pol, w, cfg.ladder, sc))
    return {"name": w.name, "m": out}


def main() -> None:
    from concurrent.futures import ProcessPoolExecutor
    import puffer4
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offset", type=int, default=8000)
    ap.add_argument("--windows", type=int, default=400)
    ap.add_argument("--lambdas", default="0,0.1,0.2,0.35,0.5,1")
    ap.add_argument("--z0", type=float, default=7.0)
    ap.add_argument("--horizon", type=int, default=5)
    a = ap.parse_args()
    cand = json.loads((REPO / "pipeline/candidates4/c2.json").read_text())
    params = json.loads((OUT / "tune_ab" / "baseline_params.json").read_text())["baseline_params"]
    spec = {"settings": {**cand["settings"], "horizon": a.horizon}, "net": cand["seeds"][0]["net"], "z0": a.z0}
    lams = [float(x) for x in a.lambdas.split(",")]
    wins = puffer4.load("train", range(a.offset, a.offset + a.windows))
    with ProcessPoolExecutor(4, initializer=_init, initargs=(wins, lams, params, spec)) as ex:
        rows = list(ex.map(_one, range(len(wins)), chunksize=2))
    cl = [recording_of(r["name"]) for r in rows]
    b = [r["m"]["ttp_mpc"] for r in rows]
    print(f"TRAIN {a.offset}..{a.offset + a.windows - 1}, z0 {a.z0}, horizon {a.horizon}; Fugu approx + startup rule: "
          f"QoE {np.mean([x['qoe_lin'] for x in b]):.3f} stalled {np.mean([x['stalled'] for x in b]):.3f}")
    for lam in lams:
        m = [r["m"][str(lam)] for r in rows]
        tq = cluster_t(np.array([x["qoe_lin"] for x in m]) - np.array([x["qoe_lin"] for x in b]), cl)
        ts = cluster_t(np.array([x["stalled"] for x in b]) - np.array([x["stalled"] for x in m]), cl)
        print(f"lambda {lam:4.2f}: QoE {np.mean([x['qoe_lin'] for x in m]):.3f} bitrate {np.mean([x['bitrate_mbps'] for x in m]):.2f} "
              f"stalled {np.mean([x['stalled'] for x in m]):.3f} | t(QoE sup) {tq:+.1f}  t(stalled sup) {ts:+.1f}", flush=True)


if __name__ == "__main__":
    main()
