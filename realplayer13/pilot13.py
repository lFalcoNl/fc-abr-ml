#!/usr/bin/env python3
"""R13 real-player pilot on RP9's week (development data since R11-start): an ML candidate and R13's pool.

    cd abr_v2 && python ../realplayer13/pilot13.py --windows step75 --tag r11c_pool [--ml r11c] [--lanes 8]

Plays the chosen windows of RP9's week (``stepN``: every N-th window from 0; or a JSON file of indices) in the R13
harness (``realplayer13``: Fugu reads the segment server's TCP_INFO). Every window plays the ML (candidate ``--ml``
of pipeline/cand13.py, seed i mod 5) and the six comparators, in a per-window order. Rows go to
``runs/<tag>.jsonl`` (real and simulated metrics, with the SSIM metrics), resumable.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "pipeline"))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))


def indices(spec: str) -> list[int]:
    if spec.startswith("step"):
        return list(range(0, 3000, int(spec[4:])))
    return [int(x) for x in json.loads(Path(spec).read_text())]


def main() -> None:
    import gate_rp9 as g
    import puffer6
    ap = argparse.ArgumentParser()
    ap.add_argument("--windows", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--lanes", type=int, default=8)
    ap.add_argument("--ml", default="r11c")
    ap.add_argument("--ml2", default="", help="a second ML candidate, played as slot 'ml2'")
    ap.add_argument("--slots", default="fugu,bba,mpc,robustmpc,bola,pensieve_puffer")
    a = ap.parse_args()
    idx = indices(a.windows)
    puffer6.FIRST_DAY["rp9"], puffer6.KEEP6["rp9"] = g.first_day(), g.WINDOWS      # burned since R11-start
    puffer6.SEALED_OK = True
    wins = puffer6.load("rp9", idx)
    from play import play
    slots = {"ml": lambda j: f"{a.ml}:ml_s{idx[j] % 5}", **{c: c for c in a.slots.split(",") if c}}
    if a.ml2:
        slots["ml2"] = lambda j: f"{a.ml2}:ml_s{idx[j] % 5}"
    (HERE / "runs").mkdir(exist_ok=True)
    (HERE / "runs" / f"{a.tag}.indices.json").write_text(json.dumps(idx))
    t0 = time.time()
    try:
        rows = play(wins, slots, a.lanes, HERE / "runs" / f"{a.tag}.jsonl", order_seed=13)
    except RuntimeError as e:
        print(f"lane failure: {e}", flush=True)
        os._exit(3)
    print(f"{len(rows)} windows, {time.time() - t0:.0f} s this run", flush=True)


if __name__ == "__main__":
    main()
