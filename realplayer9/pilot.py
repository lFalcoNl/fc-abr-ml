#!/usr/bin/env python3
"""RP9 real-player pilot on open development data (dev-select-6), before any RP9 protocol is frozen.

    cd abr_v2 && python ../realplayer9/pilot.py --positions runs/pilot_positions.json --tag pilot [--lanes 8]

Plays the listed dev-select-6 windows (hash positions; open data, read throughout development) with the ML
(PREREG9's frozen candidate, seed i mod 5 on the i-th listed window, its own abandonment rule) and the six
comparators of PREREG9 (rule A1), and prints real against simulated means per policy and the paired differences
ML - comparator in both. Its purpose is the pipeline check, the real-vs-simulated comparison and a variance
estimate for sizing the protocol; it decides nothing.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "pipeline"))
sys.path.insert(0, str(HERE.parent / "abr_v2" / "src"))

from control import COMPARATORS  # noqa: E402
from play import play  # noqa: E402

METRICS = ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "longest_stall_s", "startup_s", "bitrate_mbps",
           "abandons")


def summarize(rows: list[dict]) -> None:
    slots = ("ml", *COMPARATORS)
    for src in ("real", "sim"):
        print(f"\n{src} means ({len(rows)} windows):")
        for s in slots:
            print(f"  {s:16s} " + " ".join(f"{m} {np.mean([r[src][s][m] for r in rows]):.4f}" for m in METRICS))
    print("\npaired ML - comparator, real (sim):")
    for c in COMPARATORS:
        parts = []
        for m in METRICS[:-1]:
            d = {s: np.mean([r[s]["ml"][m] - r[s][c][m] for r in rows]) for s in ("real", "sim")}
            parts.append(f"{m} {d['real']:+.4f} ({d['sim']:+.4f})")
        print(f"  {c:16s} " + " ".join(parts))
    print("hiccups per session:", np.mean([v for r in rows for v in r["hiccups"].values()]))
    cpu = [v for r in rows for v in r.get("cpu_busy", {}).values()]
    if cpu:
        print(f"machine CPU per session: mean {np.mean(cpu):.2f}, max {np.max(cpu):.2f}")


def main() -> None:
    import puffer6
    ap = argparse.ArgumentParser()
    ap.add_argument("--positions", required=True, help="JSON list of dev-select-6 hash positions")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--lanes", type=int, default=6)
    ap.add_argument("--first-lane", type=int, default=0)
    ap.add_argument("--ml", default="ml", help="the ML's policy prefix: ml (PREREG9's) or a development candidate's")
    ap.add_argument("--ml-only", action="store_true", help="play the ML alone (the comparators' rows exist already)")
    a = ap.parse_args()
    pos = json.loads(Path(a.positions).read_text())
    wins = puffer6.load("dev6", pos)
    t0 = time.time()
    slots = {"ml": lambda i: f"{a.ml}_s{i % 5}", **({} if a.ml_only else {c: c for c in COMPARATORS})}
    rows = play(wins, slots, a.lanes, HERE / "runs" / f"{a.tag}.jsonl", order_seed=9, first_lane=a.first_lane)
    print(f"{len(rows)} windows, {time.time() - t0:.0f} s this run")
    if not a.ml_only:
        summarize(rows)


if __name__ == "__main__":
    main()
