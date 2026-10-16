#!/usr/bin/env python3
"""Can any controller dominate the competitors? A bound check on Puffer dev (PREREG3 metrics, never the test split).

    cd abr_v2 && python ../pipeline/bound_dominance.py <candidate.json> <tag> [--every 5]

On every 5th dev window, per window and per metric (the 13 win metrics):
* "ml": the candidate's controller with its learned forecaster (seed 0);
* "ml+oracle": the same controller fed the TRUE future capacity as its forecast (a bound, never a candidate: it
  reads the future), so what it cannot do, no causal forecaster can do with this planner;
* "floor": the always-lowest-rung policy, which minimises every stall metric on every window (a lower rung
  never downloads more), so it bounds how few stalls any controller can have;
* the competitors (BOLA, the dash.js throughput rule, tuned MPC, and the Fugu-style controller when trained).
For each competitor and metric the paired, recording-clustered bootstrap of (policy minus competitor) in the
metric's better direction, one-sided, BH over all tests: WIN / tie / LOSS, for ml, ml+oracle and floor.
Writes pipeline/dev_runs/bounds/dominance_<tag>.json and prints the tables.
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from common import PIPE, baseline_roster, bh, clustered_bootstrap, load_json, recording_of
from metrics3 import DIRECTION, WIN_METRICS, metrics14

_S: dict = {}
_NOW = {"t": 0.0}
COMPETITORS = ("bola", "dashjs_throughput", "mpc", "fugu")


class OracleForecast:
    """The true log mean relative capacity over the next CUM_GRID_S seconds, at every quantile."""

    use_rtt = False

    def __init__(self, trace) -> None:  # type: ignore[no-untyped-def]
        self.bw = np.asarray([s.bandwidth_kbps for s in trace.samples], dtype=np.float64)
        self.tick = float(trace.tick_s)

    def __call__(self, feats, hist, lvl):  # type: ignore[no-untyped-def]
        from abr.policy.riskctl import CUM_GRID_S, TAUS
        i0 = int(_NOW["t"] / self.tick)
        idx = np.minimum(np.arange(i0, i0 + int(CUM_GRID_S[-1])), len(self.bw) - 1)
        cum = np.cumsum(np.maximum(self.bw[idx], 1e-3))[CUM_GRID_S.astype(int) - 1] / CUM_GRID_S
        return np.repeat(np.log(cum / max(float(lvl), 1e-3))[None, :], len(TAUS), axis=0)


class _Floor:
    name = "floor"

    def reset(self) -> None:
        pass

    def decide(self, state) -> int:  # type: ignore[no-untyped-def]
        return 0


def _core(pol):  # type: ignore[no-untyped-def]
    while not hasattr(pol, "_pred"):
        pol = pol.inner
    return pol


def _init(spec: dict, params: dict, wins: list, fugu_spec: dict | None) -> None:
    import torch
    import abr.eval.simulator as sim
    torch.set_num_threads(1)
    orig = sim.build_state

    def build_state(ps, *a, **k):  # type: ignore[no-untyped-def]
        _NOW["t"] = float(ps.t_s)
        return orig(ps, *a, **k)

    sim.build_state = build_state
    _S.update(spec=spec, params=params, wins=wins, fugu=fugu_spec)


def _one(i: int) -> dict:
    import scripts_real10_v4 as V4
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    cfg, w = Config(), _S["wins"][i]
    run = lambda p: metrics14(simulate(p, w, cfg.ladder, SimConfig(policy=cfg.policy)))  # noqa: E731
    roster = baseline_roster(_S["params"])
    m = {b: run(roster[b]) for b in ("bola", "dashjs_throughput", "mpc")}
    if _S["fugu"] is not None:
        m["fugu"] = run(V4.policy("fugu", _S["fugu"]))
    m["ml"] = run(V4.policy("ml", _S["spec"]))
    orc = V4.policy("ml+oracle", _S["spec"])
    _core(orc)._pred = OracleForecast(w)
    m["ml+oracle"] = run(orc)
    m["floor"] = run(_Floor())
    return {"name": w.name, "m": m}


def main() -> None:
    cand = load_json(sys.argv[1])
    tag = sys.argv[2]
    every = int(sys.argv[sys.argv.index("--every") + 1]) if "--every" in sys.argv else 5
    from puffer import load
    wins = sorted(load("dev"), key=lambda w: w.name)[::every]
    params = load_json(PIPE / "dev_runs" / "p3" / "tune" / "baseline_params.json")["baseline_params"]
    ttp = PIPE / "baselines" / "fugu_ttp.json"
    fugu = ({"kind": "fugu", "ttp": "pipeline/baselines/fugu_ttp.json", "first_decision": cand["seeds"][0]["spec"]["first_decision"]}
            if ttp.exists() else None)
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", str(os.cpu_count() or 2))), initializer=_init,
                             initargs=(cand["seeds"][0]["spec"], params, wins, fugu)) as ex:
        rows = list(ex.map(_one, range(len(wins)), chunksize=1))
    comps = [c for c in COMPETITORS if c in rows[0]["m"]]
    cl = [recording_of(r["name"]) for r in rows]
    who = ("ml", "ml+oracle", "floor")
    keys, res = [], {}
    for c in comps:
        for p in who:
            for m in WIN_METRICS:
                d = DIRECTION[m] * np.array([r["m"][p][m] - r["m"][c][m] for r in rows])
                k = len(keys) + 1
                keys.append((c, p, m))
                res[(c, p, m)] = (float(d.mean()), clustered_bootstrap(d, cl, 0.0, 0.1, k).p_sup,
                                  clustered_bootstrap(-d, cl, 0.0, 0.1, 5000 + k).p_sup)
    pw, pl = bh([res[x][1] for x in keys]), bh([res[x][2] for x in keys])
    cls = {x: ("WIN" if res[x][0] > 0 and a < 0.05 else "LOSS" if res[x][0] < 0 and b < 0.05 else "tie")
           for x, a, b in zip(keys, pw, pl)}
    out = PIPE / "dev_runs" / "bounds"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"dominance_{tag}.json").write_text(json.dumps({
        "n_windows": len(rows), "competitors": comps,
        "means": {p: {m: float(np.mean([r["m"][p][m] for r in rows])) for m in WIN_METRICS + ["startup_s"]}
                  for p in rows[0]["m"]},
        "class": {f"{c}|{p}|{m}": cls[(c, p, m)] for (c, p, m) in keys},
        "diff": {f"{c}|{p}|{m}": round(res[(c, p, m)][0], 5) for (c, p, m) in keys}}, indent=1))
    print(f"{len(rows)} dev windows (every {every}th). Means:")
    cols = ["qoe_lin", "bitrate_mbps", "rebuffer_s", "stalled", "switches", "p1203"]
    print(f"{'':20s}" + " ".join(f"{c[:10]:>10s}" for c in cols))
    for p in rows[0]["m"]:
        print(f"{p:20s}" + " ".join(f"{np.mean([r['m'][p][c] for r in rows]):10.3f}" for c in cols))
    for p in who:
        print(f"\n{p} vs each competitor (W win / T tie / L loss), metrics: " + ", ".join(m[:6] for m in WIN_METRICS))
        for c in comps:
            line = [cls[(c, p, m)][0] for m in WIN_METRICS]
            print(f"  {c:18s} {' '.join(line)}   W{line.count('W')} T{line.count('t')} L{line.count('L')}")


if __name__ == "__main__":
    main()
