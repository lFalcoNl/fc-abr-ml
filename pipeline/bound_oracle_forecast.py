#!/usr/bin/env python3
"""Bound check for a better forecaster (CLOUD_LOOP_PROMPT section 4.2): the candidate's own planner fed a
PERFECT forecast, the trace's true future capacity (same value at every quantile), on the screen windows.
If even this cannot win the failing scenarios against tuned BOLA, retraining the forecasters cannot either.

    cd abr_v2 && python ../pipeline/bound_oracle_forecast.py <candidate.json> <variants.json> <tag>

variants.json as for screen.py ({"name": {cfg overrides}}); each variant runs with the learned forecaster
(seed 0) and with the oracle forecast ("<name>+oracle"). BOLA's metrics are recomputed on the same windows.
Bound only: the oracle reads the future, so it is never a candidate. Dev data only.
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from common import PIPE, assign_scenarios, baseline_roster, load_json, metrics_of
from dev_eval import dev_windows

_S: dict = {}
_NOW = {"t": 0.0}


class OracleForecast:
    """The true log mean relative capacity over the next CUM_GRID_S seconds, at every quantile."""

    use_rtt = False

    def __init__(self, trace) -> None:  # type: ignore[no-untyped-def]
        self.bw = np.asarray([s.bandwidth_kbps for s in trace.samples], dtype=np.float64)
        self.tick = float(trace.tick_s)

    def __call__(self, feats, hist, lvl):  # type: ignore[no-untyped-def]
        from abr.policy.riskctl import CUM_GRID_S, TAUS
        i0 = int(_NOW["t"] / self.tick)
        n = int(CUM_GRID_S[-1])
        idx = np.minimum(np.arange(i0, i0 + n), len(self.bw) - 1)
        fut = np.maximum(self.bw[idx], 1e-3)
        cum = np.cumsum(fut)[CUM_GRID_S.astype(int) - 1] / CUM_GRID_S
        row = np.log(cum / max(float(lvl), 1e-3))
        return np.repeat(row[None, :], len(TAUS), axis=0)


def _init(specs: dict, params: dict, wins: list) -> None:
    import torch
    import abr.eval.simulator as sim
    torch.set_num_threads(1)
    orig = sim.build_state

    def build_state(ps, *a, **k):  # type: ignore[no-untyped-def]
        _NOW["t"] = float(ps.t_s)
        return orig(ps, *a, **k)

    sim.build_state = build_state
    _S["specs"], _S["bola"], _S["wins"] = specs, baseline_roster(params)["bola"], wins


def _one(i: int) -> dict:
    import scripts_real10_v4 as V4
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    cfg = Config()
    w = _S["wins"][i]
    run = lambda p: metrics_of(simulate(p, w, cfg.ladder, SimConfig(policy=cfg.policy)))  # noqa: E731
    m = {"bola": run(_S["bola"])}
    for k, s in _S["specs"].items():
        m[k] = run(V4.policy(k, s))
        pol = V4.policy(k + "+oracle", s)
        pol._pred = OracleForecast(w)
        m[k + "+oracle"] = run(pol)
    return {"name": w.name, "m": m}


def main() -> None:
    cand = load_json(sys.argv[1])
    var = load_json(sys.argv[2])
    base = cand["seeds"][0]["spec"]
    specs = {k: {**base, "cfg": {**base["cfg"], **v}} for k, v in var.items()}
    allw = dev_windows()
    wins = sorted(allw, key=lambda w: w.name)[::5]
    scen = assign_scenarios(allw)
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", str(os.cpu_count() or 2))), initializer=_init,
                             initargs=(specs, cand["baseline_params"], wins)) as ex:
        rows = list(ex.map(_one, range(len(wins)), chunksize=1))
    out = PIPE / "dev_runs" / "bounds"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"oracle_forecast_{sys.argv[3]}.json").write_text(json.dumps({"variants": var, "rows": rows}))
    names = [k for k in rows[0]["m"] if k != "bola"]
    groups = {"pool": None, "L3": ["L3"], "L4": ["L4"], "L3+L4": ["L3", "L4"], "L6": ["L6"], "L7": ["L7"], "L9": ["L9"]}
    lines = [f"oracle-forecast bound {sys.argv[3]}: {len(rows)} dev windows (every 5th), QoE minus tuned BOLA", "",
             "| policy | " + " | ".join(groups) + " | dP.1203 pool | dSwitches pool |", "|---" * (len(groups) + 3) + "|"]
    for k in names:
        cells = []
        for g in groups.values():
            rs = [r for r in rows if g is None or scen[r["name"]]["scenario"] in g]
            cells.append(f"{np.mean([r['m'][k]['qoe'] - r['m']['bola']['qoe'] for r in rs]):+.3f}")
        dp = np.mean([r["m"][k]["p1203"] - r["m"]["bola"]["p1203"] for r in rows])
        ds = np.mean([r["m"][k]["switches"] - r["m"]["bola"]["switches"] for r in rows])
        lines.append(f"| {k} | " + " | ".join(cells) + f" | {dp:+.4f} | {ds:+.2f} |")
    (out / f"oracle_forecast_{sys.argv[3]}.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
