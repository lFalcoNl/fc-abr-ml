#!/usr/bin/env python3
"""Secondary PREREG3 analysis: the ML against every working competitor, per metric (dev or test rows).

    cd abr_v2 && python ../pipeline/vs_competitors.py <tag>        # reads pipeline/dev_runs/p3/<tag>/rows.json

A competitor counts as WORKING when its mean bitrate is at least WORKING_BITRATE_SHARE of the best baseline's
(the best baseline = highest mean QoE linear, the gate's choice): a controller pinned to the lowest rung does
not stream video at a usable quality, and no controller with a real bitrate can be beaten on stalls or switches
by one that never leaves the lowest rung. The rule is stated before looking at any per-metric outcome and
uses only bitrate; the excluded competitors are listed with their numbers, not hidden.

Per working competitor and per win metric (the 13 of PREREG3): paired recording-clustered bootstrap of the
ML's advantage (5-seed mean per window), one-sided, BH over all tests in each direction; WIN = significantly
better, LOSS = significantly worse, tie = neither. Writes <tag>/vs_competitors.json. A secondary report: the
dev gate (13 wins against the single best baseline) is unchanged.
"""
from __future__ import annotations

import json
import sys

import numpy as np

from common import BASELINES, N_SEEDS, PIPE, bh, clustered_bootstrap, recording_of
from metrics3 import DIRECTION, WIN_METRICS

WORKING_BITRATE_SHARE = 0.5


def main() -> None:
    tag = sys.argv[1]
    rows = json.loads((PIPE / "dev_runs" / "p3" / tag / "rows.json").read_text())["rows"]
    cl = [recording_of(r["name"]) for r in rows]
    mean = lambda b, m: float(np.mean([r["m"][b][m] for r in rows]))      # noqa: E731
    best = max(BASELINES, key=lambda b: mean(b, "qoe_lin"))
    working = [b for b in BASELINES if mean(b, "bitrate_mbps") >= WORKING_BITRATE_SHARE * mean(best, "bitrate_mbps")]
    excluded = {b: {"bitrate_mbps": round(mean(b, "bitrate_mbps"), 3), "qoe_lin": round(mean(b, "qoe_lin"), 3)}
                for b in BASELINES if b not in working}
    ml = {m: np.array([np.mean([r["m"][f"ml_s{i}"][m] for i in range(N_SEEDS)]) for r in rows]) for m in WIN_METRICS}
    keys, res = [], {}
    for b in working:
        for m in WIN_METRICS:
            d = DIRECTION[m] * (ml[m] - np.array([r["m"][b][m] for r in rows]))      # + = ML better
            k = len(keys) + 1
            keys.append((b, m))
            res[(b, m)] = (float(d.mean()), clustered_bootstrap(d, cl, 0.0, 0.1, k).p_sup,
                           clustered_bootstrap(-d, cl, 0.0, 0.1, 1000 + k).p_sup)
    pw, pl = bh([res[x][1] for x in keys]), bh([res[x][2] for x in keys])
    out = {}
    for x, a, c in zip(keys, pw, pl):
        d = res[x][0]
        out[x] = ("WIN" if d > 0 and a < 0.05 else "LOSS" if d < 0 and c < 0.05 else "tie", d)
    table = {b: {m: out[(b, m)][0] for m in WIN_METRICS} for b in working}
    summary = {"best_baseline": best, "working": working, "excluded": excluded,
               "counts": {v: sum(out[x][0] == v for x in keys) for v in ("WIN", "tie", "LOSS")},
               "table": table, "mean_diff": {f"{b}|{m}": round(out[(b, m)][1], 4) for b, m in keys}}
    (PIPE / "dev_runs" / "p3" / tag / "vs_competitors.json").write_text(json.dumps(summary, indent=1))
    print(f"best baseline {best}; working {working}; excluded {excluded}")
    print(f"{'':20s}" + " ".join(f"{m[:7]:>7s}" for m in WIN_METRICS))
    for b in working:
        print(f"{b:20s}" + " ".join(f"{table[b][m][0]:>7s}" for m in WIN_METRICS),
              sum(v == "LOSS" for v in table[b].values()), "losses")
    print(summary["counts"])


if __name__ == "__main__":
    main()
