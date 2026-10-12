#!/usr/bin/env python3
"""Bound check for Amendment 1 metric 2 (CLOUD_LOOP_PROMPT section 4.2): does even a clairvoyant schedule
that maximises the PREREG QoE beat tuned BOLA on P.1203? Same 1-in-5 dev subset as screen.py.

    cd abr_v2 && python ../pipeline/bound_p1203.py <screen_rows.json> [beam]

screen_rows.json: any screen's rows.json (BOLA's metrics on the same windows are read from it).
Writes pipeline/dev_runs/bounds/p1203_ceiling.json and prints the summary. Dev data only.
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from common import MU, PIPE, load_json, metrics_of
from dev_eval import dev_windows

_S: dict = {}


def _init(wins: list, beam: int) -> None:
    _S["wins"], _S["beam"] = wins, beam


def _one(i: int) -> dict:
    from abr.config import Config
    from abr.eval.ceiling import best_schedule
    cfg = Config()
    w = _S["wins"][i]
    return {"name": w.name, "ceiling": metrics_of(best_schedule(w, cfg.ladder, cfg.policy, MU, _S["beam"]))}


def main() -> None:
    screen = load_json(sys.argv[1])["rows"]
    beam = int(sys.argv[2]) if len(sys.argv) > 2 else 64
    bola = {r["name"]: r["m"]["bola"] for r in screen}
    wins = [w for w in sorted(dev_windows(), key=lambda w: w.name) if w.name in bola]
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", str(os.cpu_count() or 2))), initializer=_init,
                             initargs=(wins, beam)) as ex:
        rows = list(ex.map(_one, range(len(wins)), chunksize=1))
    for r in rows:
        r["bola"] = bola[r["name"]]
    d = {k: np.array([r["ceiling"][k] - r["bola"][k] for r in rows])
         for k in ("qoe", "p1203", "bitrate_mbps", "rebuffer_s", "switches")}
    summary = {"windows": len(rows), "beam": beam,
               "mean_diff_ceiling_minus_bola": {k: float(v.mean()) for k, v in d.items()},
               "share_windows_ceiling_p1203_higher": float((d["p1203"] > 0).mean())}
    out = PIPE / "dev_runs" / "bounds"
    out.mkdir(parents=True, exist_ok=True)
    (out / "p1203_ceiling.json").write_text(json.dumps({"summary": summary, "rows": rows}))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
