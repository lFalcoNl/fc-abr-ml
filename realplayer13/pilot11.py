#!/usr/bin/env python3
"""R11 real-player runs on RP9's week (development data since R11-start), with every ML progress check logged.

    cd abr_v2 && python ../realplayer11/pilot11.py --windows extra --tag r10b_extra [--ml r10b] [--slots ttp_mpc,bola]

Plays the chosen windows of RP9's week (``extra``: the windows where RP9's ML abandoned more in the real player than
in the simulator; ``stepN``: every N-th window from 1024; or a JSON file of indices) in the R11 harness copy
(``realplayer11``; RP9's locked files are not changed). The ML seed of window i is i mod 5, as in RP9. With
``RP11_CHECKLOG`` set to ``runs/<tag>_checks/a<start time>`` by this script (one folder per attempt; a window
in flight when a run stops replays in the next), every decision and progress check of every session is
logged with the trigger's probability. Rows go to ``runs/<tag>.jsonl`` (real and simulated metrics, as RP9's).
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
    import gate_rp9 as g
    if spec == "extra":
        rows = g.read_rows(g.OUT / "rows_look3.jsonl")
        return [r["i"] for r in rows if r["i"] >= 1024 and r["real"]["ml"]["abandons"] > r["sim"]["ml"]["abandons"]]
    if spec.startswith("step"):
        return list(range(1024, 3000, int(spec[4:])))
    return [int(x) for x in json.loads(Path(spec).read_text())]


def main() -> None:
    import gate_rp9 as g
    import puffer6
    ap = argparse.ArgumentParser()
    ap.add_argument("--windows", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--lanes", type=int, default=8)
    ap.add_argument("--ml", default="r10b")
    ap.add_argument("--slots", default="", help="comparators to play too, comma-separated (default: the ML alone)")
    a = ap.parse_args()
    idx = indices(a.windows)
    puffer6.FIRST_DAY["rp9"], puffer6.KEEP6["rp9"] = g.first_day(), g.WINDOWS      # burned since R11-start
    puffer6.SEALED_OK = True
    wins = puffer6.load("rp9", idx)
    os.environ["RP11_CHECKLOG"] = str(HERE / "runs" / f"{a.tag}_checks" / f"a{int(time.time())}")   # one folder per attempt
    from play import play
    slots = {"ml": lambda j: f"{a.ml}_s{idx[j] % 5}", **{c: c for c in a.slots.split(",") if c}}
    (HERE / "runs").mkdir(exist_ok=True)
    (HERE / "runs" / f"{a.tag}.indices.json").write_text(json.dumps(idx))
    t0 = time.time()
    try:
        rows = play(wins, slots, a.lanes, HERE / "runs" / f"{a.tag}.jsonl", order_seed=11)
    except RuntimeError as e:                    # a lane died: exit at once (joining the other lanes would hang)
        print(f"lane failure: {e}", flush=True)
        os._exit(3)
    print(f"{len(rows)} windows, {time.time() - t0:.0f} s this run", flush=True)


if __name__ == "__main__":
    main()
