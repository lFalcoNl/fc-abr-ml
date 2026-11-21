#!/usr/bin/env python3
"""Real-player pilot on open development data (dev-select-6), before any real-player protocol is frozen.

    cd abr_v2 && python ../realplayer/pilot.py [--first 0] [--n 30] [--lanes 3] [--first-lane 0]

Plays dev-select-6 windows (hash positions first..first+n-1; open data, read throughout PREREG6 development) with
the ML (candidate h1, seed i mod 5 on window i) and TTP-MPC, and prints real against simulated means, the paired
ML - TTP-MPC differences in both, browser hiccups and wall time. Its purpose is the pipeline check and a variance
estimate for sizing the protocol; it decides nothing.
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "pipeline"))
sys.path.insert(0, str(HERE.parent / "abr_v2" / "src"))

from play import play  # noqa: E402

METRICS = ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "longest_stall_s", "startup_s", "bitrate_mbps", "switches")


def main() -> None:
    import puffer6
    ap = argparse.ArgumentParser()
    ap.add_argument("--first", type=int, default=0)
    ap.add_argument("--n", type=int, default=30)
    ap.add_argument("--lanes", type=int, default=3)
    ap.add_argument("--first-lane", type=int, default=0)
    a = ap.parse_args()
    wins = puffer6.load("dev6", list(range(a.first, a.first + a.n)))
    t0 = time.time()
    rows = play(wins, {"ml": lambda i: f"ml_s{(a.first + i) % 5}", "ttp_mpc": "ttp_mpc"}, a.lanes,
                HERE / "runs" / f"pilot_dev6_{a.first}_{a.n}.jsonl", order_seed=1, first_lane=a.first_lane)
    print(f"{len(rows)} windows, {time.time() - t0:.0f} s this run")
    for src in ("real", "sim"):
        print(f"\n{src}: " + " | ".join(f"{m} ML {np.mean([r[src]['ml'][m] for r in rows]):.3f} TTP-MPC "
                                         f"{np.mean([r[src]['ttp_mpc'][m] for r in rows]):.3f}" for m in METRICS))
    print("\npaired ML - TTP-MPC (mean, sd):")
    for m in METRICS:
        d = {s: np.array([r[s]["ml"][m] - r[s]["ttp_mpc"][m] for r in rows]) for s in ("real", "sim")}
        print(f"  {m}: real {d['real'].mean():+.4f} ({d['real'].std():.3f})  sim {d['sim'].mean():+.4f} ({d['sim'].std():.3f})")
    print("hiccups per session:", np.mean([v for r in rows for v in r["hiccups"].values()]))
    cpu = [v for r in rows for v in r.get("cpu_busy", {}).values()]
    if cpu:
        print(f"machine CPU per session: mean {np.mean(cpu):.2f}, max {np.max(cpu):.2f}")


if __name__ == "__main__":
    main()
