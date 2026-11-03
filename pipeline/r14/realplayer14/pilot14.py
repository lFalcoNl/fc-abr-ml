#!/usr/bin/env python3
"""R14 browser leg of the planner ablation (brief 3.6; AUDIT_R14 6.3). Development data only: RP9's week.

    cd abr_v2 && python ../pipeline/r14/realplayer14/pilot14.py --windows ablation --tag p14_ablation [--lanes 8]

Plays the windows of ``--windows`` in the R14 harness. ``ablation``: the 160 windows of
``realplayer11/runs/r10b_extra.indices.json`` plus every 37th window from 18 (81 windows; 3 coincide, 238 distinct). Six
slots per window, the seed of window i being i mod 5:
  ml = full ML | a1 = ML planner under rule A1 | ttpt = TTP-MPC + the ML's trigger | ttpa = TTP-MPC under A1 |
  rmpct = RobustMPC + the ML's trigger | rmpc = RobustMPC under A1.
Contrasts (AUDIT_R14 6.3): ml - a1, ml - ttpt, ttpt - ttpa, rmpct - rmpc. Rows: ``<RUNS>/<tag>.jsonl`` (default
``pipeline/r14/realplayer14/runs``), resumable. Never run on the coordinator or on main.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("FCABR_REPO") or "/home/user/fc-abr")
for p in (str(ROOT / "abr_v2" / "src"), str(ROOT / "pipeline"), str(HERE)):
    sys.path.insert(0, p)


def indices(spec: str) -> list[int]:
    if spec == "ablation":
        a = json.loads((ROOT / "realplayer11" / "runs" / "r10b_extra.indices.json").read_text())
        return sorted(set(a) | set(range(18, 3000, 37)))
    if spec.startswith("step"):
        return list(range(0, 3000, int(spec[4:])))
    return [int(x) for x in json.loads(Path(spec).read_text())]


def slots_for(idx: list[int], cand: str = "r11c") -> dict:
    return {"ml": lambda j: f"{cand}:ml_s{idx[j] % 5}",
            "a1": lambda j: f"a1:{cand}:ml_s{idx[j] % 5}",
            "ttpt": lambda j: f"trig:ttp_mpc:s{idx[j] % 5}",
            "ttpa": "a1:ttp_mpc",
            "rmpct": lambda j: f"trig:robustmpc:s{idx[j] % 5}",
            "rmpc": "robustmpc"}


def main() -> None:
    import gate_rp9 as g
    import puffer6
    ap = argparse.ArgumentParser()
    ap.add_argument("--windows", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--lanes", type=int, default=8)
    ap.add_argument("--ml", default="r11c")
    a = ap.parse_args()
    idx = indices(a.windows)
    puffer6.FIRST_DAY["rp9"], puffer6.KEEP6["rp9"] = g.first_day(), g.WINDOWS      # burned since R11-start
    puffer6.SEALED_OK = True
    wins = puffer6.load("rp9", idx)
    from play import play
    out = HERE / "runs"
    out.mkdir(exist_ok=True)
    (out / f"{a.tag}.indices.json").write_text(json.dumps(idx))
    t0 = time.time()
    try:
        rows = play(wins, slots_for(idx, a.ml), a.lanes, out / f"{a.tag}.jsonl", order_seed=14)
    except RuntimeError as e:
        print(f"lane failure: {e}", flush=True)
        os._exit(3)
    print(f"{len(rows)} windows, {time.time() - t0:.0f} s this run", flush=True)


if __name__ == "__main__":
    main()
