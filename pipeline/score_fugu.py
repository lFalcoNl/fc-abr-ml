#!/usr/bin/env python3
"""Score the Fugu-style competitor on every Puffer dev window (the 14 metrics) and compare it with the ML.

    cd abr_v2 && python ../pipeline/score_fugu.py <ml_gate_tag>

Writes pipeline/dev_runs/p3/fugu/rows.json ({"rows": [{"name", "m": {"fugu": metrics14}}]}), resumable. Then prints, for
Fugu-style and for the ML of <ml_gate_tag> (e.g. P20), their mean on the main metrics and the ML's
WIN / tie / LOSS against Fugu-style on the 13 metrics (paired, recording-clustered bootstrap, one-sided, BH over the 26
tests). Dev only: the locked test runner does not score this competitor.
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

from common import N_SEEDS, PIPE, bh, clustered_bootstrap, load_json, recording_of
from metrics3 import DIRECTION, WIN_METRICS, metrics14

_S: dict = {}


def _init(wins: list, spec: dict) -> None:
    import torch
    torch.set_num_threads(1)
    _S["wins"], _S["spec"] = wins, spec


def _one(i: int) -> dict:
    import scripts_real10_v4 as V4
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    cfg = Config()
    return {"name": _S["wins"][i].name, "m": {"fugu": metrics14(simulate(V4.policy("fugu", _S["spec"]), _S["wins"][i],
                                                                         cfg.ladder, SimConfig(policy=cfg.policy)))}}


def main() -> None:
    from concurrent.futures import ProcessPoolExecutor
    from puffer import load
    tag = sys.argv[1]
    ml_rows = json.loads((PIPE / "dev_runs" / "p3" / tag / "rows.json").read_text())["rows"]
    cand = load_json(PIPE / "candidates" / "P21_pf4_sb8.json")
    spec = {"kind": "fugu", "ttp": "pipeline/baselines/fugu_ttp.json", "first_decision": cand["seeds"][0]["spec"]["first_decision"]}
    wins = load("dev")
    out = PIPE / "dev_runs" / "p3" / "fugu"
    out.mkdir(parents=True, exist_ok=True)
    f = out / "rows.json"
    if f.exists():
        rows = json.loads(f.read_text())["rows"]
    else:
        with ProcessPoolExecutor(int(os.environ.get("WORKERS", str(os.cpu_count() or 2))), initializer=_init,
                                 initargs=(wins, spec)) as ex:
            rows = list(ex.map(_one, range(len(wins)), chunksize=4))
        f.write_text(json.dumps({"spec": spec, "rows": rows}))
    fm = {r["name"]: r["m"]["fugu"] for r in rows}
    ml = [r for r in ml_rows if r["name"] in fm]
    cl = [recording_of(r["name"]) for r in ml]
    cols = ["qoe_lin", "bitrate_mbps", "rebuffer_s", "stalled", "switches", "p1203"]
    mean_ml = {m: float(np.mean([np.mean([r["m"][f"ml_s{i}"][m] for i in range(N_SEEDS)]) for r in ml])) for m in WIN_METRICS}
    for nm, get in (("fugu-style", lambda r: fm[r["name"]]), ("mpc", lambda r: r["m"]["mpc"]), ("ML", None)):
        vals = mean_ml if get is None else {m: float(np.mean([get(r)[m] for r in ml])) for m in WIN_METRICS}
        print(f"{nm:12s}" + " ".join(f"{c[:11]}={vals[c]:.3f}" for c in cols))
    ps, ds = [], []
    for k, m in enumerate(WIN_METRICS):
        d = DIRECTION[m] * np.array([np.mean([r["m"][f"ml_s{i}"][m] for i in range(N_SEEDS)]) - fm[r["name"]][m] for r in ml])
        ds.append(float(d.mean()))
        ps.append((clustered_bootstrap(d, cl, 0.0, 0.1, k + 1).p_sup, clustered_bootstrap(-d, cl, 0.0, 0.1, 500 + k).p_sup))
    pw, pl = bh([p[0] for p in ps]), bh([p[1] for p in ps])
    cls = ["WIN" if d > 0 and a < 0.05 else "LOSS" if d < 0 and b < 0.05 else "tie" for d, a, b in zip(ds, pw, pl)]
    print(f"\nML ({tag}) against the Fugu-style competitor, {len(ml)} dev windows:")
    for m, d, c in zip(WIN_METRICS, ds, cls):
        print(f"  {m:18s} {d:+.4f}  {c}")
    print(f"  wins {cls.count('WIN')}, ties {cls.count('tie')}, losses {cls.count('LOSS')}")
    (out / "vs_ml.json").write_text(json.dumps({"ml_tag": tag, "diff": dict(zip(WIN_METRICS, ds)), "class": dict(zip(WIN_METRICS, cls))}, indent=1))


if __name__ == "__main__":
    main()
