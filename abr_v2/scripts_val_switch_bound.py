#!/usr/bin/env python3
"""Upper bound for a competitor switch, on VALIDATION only.

The "perfect switch" follows, at every segment, the expert whose forked session scores best over
the next ``horizon`` segments (abr.training.arbiter.branch_values). It uses the future of the trace,
so it bounds what a learned switch of that horizon could reach. Compared with every expert alone
and with the per-session best expert.

Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_val_switch_bound.py out.json
Env: HORIZONS (5,10,15,30), TB (terminal buffer value, 0.5), WORKERS (3)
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
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.training import arbiter as A

if os.environ.get("ABR_REAL_SPLIT") != "expanded_norway":
    sys.exit("set ABR_REAL_SPLIT=expanded_norway")
HORIZONS = tuple(int(h) for h in os.environ.get("HORIZONS", "5,10,15,30").split(","))
TB = float(os.environ.get("TB", "0.5"))


def _val():
    cfg = Config()
    _, va = selected_train_val_suites(Path(".").resolve().parent)
    return ([("synthetic", t) for t in build_suite(cfg.seeds.val, duration_s=240)]
            + [("real", t) for t in va])


def _episode(i):
    torch.set_num_threads(1)
    cfg = Config()
    sub, trace = _val()[i]
    simc = SimConfig(policy=cfg.policy)
    mu = cfg.eval.mu_primary
    row = {"substrate": sub, "name": trace.name, "q": {}}
    for k, name in enumerate(A.EXPERT_NAMES):
        pol = A.ArbiterPolicy(None, A.build_experts(cfg), cfg.ladder, fixed=k)
        row["q"][name] = linear_qoe(simulate(pol, trace, cfg.ladder, simc), mu).qoe
    for h in HORIZONS:
        ro = A.Rollout(trace, cfg.ladder, simc, A.build_experts(cfg))
        while not ro.done:
            st = ro.state()
            props = [e.decide(st) for e in ro.experts]
            k = int(np.argmax(A.branch_values(ro, props, h, mu, TB)))
            ro.step(props[k], mu)
            for e in ro.experts:
                A.told_played(e, props[k])
        row["q"][f"switch_h{h}"] = linear_qoe(ro.session(), mu).qoe
    print(sub, trace.name, " ".join(f"{k}={v:.2f}" for k, v in row["q"].items()), flush=True)
    return row


def main() -> None:
    out = Path(sys.argv[1])
    n = len(_val())
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "3"))) as ex:
        rows = list(ex.map(_episode, range(n)))
    names = list(rows[0]["q"])
    summary = {}
    for sub in ("synthetic", "real", "all"):
        R = [r for r in rows if sub == "all" or r["substrate"] == sub]
        s = {k: float(np.mean([r["q"][k] for r in R])) for k in names}
        s["per_session_best_expert"] = float(np.mean([max(r["q"][e] for e in A.EXPERT_NAMES) for r in R]))
        summary[sub] = s
    out.write_text(json.dumps({"tb": TB, "horizons": HORIZONS, "summary": summary, "rows": rows}, indent=1))
    for sub, s in summary.items():
        print(f"== {sub}: " + " ".join(f"{k}={v:.3f}" for k, v in s.items()))


if __name__ == "__main__":
    main()
