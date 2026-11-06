"""Per-decision latency of fcabr configurations on W3's 20 held-out latency windows (progF/lc/lists/eval_E.json, first
20; train6, SEL-free), in the sim15 world, one thread, as W3's cand15/n1p_latency.py measures it (sim15 ``decide_s`` =
perf_counter around ``policy.decide``; instance = window position mod 5).

    OMP_NUM_THREADS=1 FCABR_W3=... R15_PLAN_K=76 taskset -c 0 python3 -I tests/equivalence/latency.py CONFIG [...]

FCABR_LATENCY_OUT=PATH writes the raw per-decision times (ms) of each configuration to PATH instead of updating
results/LATENCY.json (several processes in parallel: the latency under load, pooled by the caller).
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
PKG_ROOT = HERE.parents[1]
W3 = Path(os.environ.get("FCABR_W3", "/home/user/w3")) / "pipeline" / "r14" / "w3"


def main() -> int:
    torch.set_num_threads(1)
    os.environ.pop("R15_SELNPZ", None)
    sys.path[:0] = [str(W3 / "cand15"), str(PKG_ROOT)]
    import run15
    import screen

    from fcabr.adapters import SimPolicy
    from fcabr.config import CONFIGS
    from fcabr.controller import Controller

    run15.init()
    screen.LIST = W3 / "progF" / "lc" / "lists" / "eval_E.json"
    load = screen.loader()
    windows = json.loads(screen.LIST.read_text())["windows"][:20]
    out: dict[str, dict[str, float]] = {}
    raw: dict[str, list[float]] = {}
    for name in sys.argv[1:]:
        ds: list[float] = []
        for w in windows:
            ctl = Controller.build(w["pos"] % 5, CONFIGS / f"{name}.json")
            pol = SimPolicy(ctl)
            s = run15.sim15.run_session15(
                pol, pol.fetch_rule, load(w["set"], w["pos"]), ctl.first_rung(), False, run15.SCREEN_OPTS_V2
            )
            ds += list(s.decide_s)
        d = np.asarray(ds) * 1e3
        out[name] = {
            "n": len(d),
            "median_ms": float(np.median(d)),
            "p95_ms": float(np.percentile(d, 95)),
            "p99_ms": float(np.percentile(d, 99)),
            "max_ms": float(d.max()),
        }
        print(name, out[name], flush=True)
        raw[name] = d.tolist()
    if os.environ.get("FCABR_LATENCY_OUT"):
        Path(os.environ["FCABR_LATENCY_OUT"]).write_text(json.dumps(raw) + "\n")
        return 0
    res = HERE / "results" / "LATENCY.json"
    res.parent.mkdir(exist_ok=True)
    prev = json.loads(res.read_text()) if res.exists() else {}
    res.write_text(json.dumps({**prev, **out}, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
