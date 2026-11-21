#!/usr/bin/env python3
"""Cheap PREREG3 dev screen: every 5th Puffer dev window, forecaster seed 0, vs the tuned best baseline (MPC).

    cd abr_v2 && python ../pipeline/screen3.py <base_candidate.json> <variants.json> <tag>

variants.json: {"name": {cfg overrides}}; "base" (no overrides) is always included. Prints, per variant, the
mean of each PREREG3 metric minus the baseline's, in the metric's better direction (+ = ML better). A screen
never decides anything: only a full p3.py score and gate3 can.
"""
from __future__ import annotations

import sys

import numpy as np

from common import PIPE, load_json
from metrics3 import DIRECTION
from p3 import run

BEST = "mpc"


def main() -> None:
    cand = load_json(sys.argv[1])
    var = {"base": {}, **load_json(sys.argv[2])}
    base = cand["seeds"][0]["spec"]
    params = load_json(PIPE / "dev_runs" / "p3" / "tune" / "baseline_params.json")["baseline_params"]
    from puffer import load
    wins = sorted(load("dev"), key=lambda w: w.name)[::5]
    out = PIPE / "dev_runs" / "p3" / "screens" / sys.argv[3]
    out.mkdir(parents=True, exist_ok=True)
    names = list(var)
    spec = {"kind": "score", "params": params,
            "seeds": [{"spec": {**base, "cfg": {**base["cfg"], **var[k]}}} for k in names]}
    rs = run(wins, spec, out / "partial.jsonl")      # variant i is scored as ml_s<i>, baselines once
    (out / "partial.jsonl").unlink()
    rows = [(k, [{"m": {"ml_s0": r["m"][f"ml_s{i}"], BEST: r["m"][BEST]}} for r in rs]) for i, k in enumerate(names)]
    lines = [f"screen3 {sys.argv[3]}: {len(wins)} Puffer dev windows (every 5th), seed 0, vs tuned {BEST}; + = ML better", "",
             "| variant | " + " | ".join(DIRECTION) + " |", "|---" * (len(DIRECTION) + 1) + "|"]
    for k, rs in rows:
        d = [np.mean([DIRECTION[m] * (r["m"]["ml_s0"][m] - r["m"][BEST][m]) for r in rs]) for m in DIRECTION]
        lines.append(f"| {k} | " + " | ".join(f"{x:+.3f}" for x in d) + " |")
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
