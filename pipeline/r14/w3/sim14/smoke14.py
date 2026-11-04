"""3-window smoke of every arm through sim14 + the pinned scorer.  python3 -I smoke14.py [--n 3] [--out smoke14.json]"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sim14  # noqa: E402

ARMS = ["ml", *sim14.COMPARATORS]
PRIMARY = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")
WORST = ("worst_stall_s", "worst_segment_bitrate_kbps", "worst_switch_step_rungs", "worst_segment_vmaf", "vmaf_p5")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--out", default=str(HERE / "smoke14.json"))
    a = ap.parse_args()
    import ladder14 as L
    sim14.init()
    import score14
    print("pins vs git:", score14.verify_against_git(), flush=True)
    rows = []
    for i in L.pilot_positions(a.n):
        w = sim14._D["C"].window("rp9", i)
        for arm in ARMS:
            t0 = time.perf_counter()
            r = sim14.play(arm, i, w)
            r["secs"] = round(time.perf_counter() - t0, 2)
            rows.append(r)
            m = r["m"]
            print(i, arm, {k: round(m[k], 4) for k in PRIMARY}, "stalls", m["stall_count"], "startup", round(m["startup_s"], 3),
                  "worst", {k: round(m[k], 3) for k in WORST}, f"{r['secs']}s", flush=True)
    print("stats", sim14.STATS)
    Path(a.out).write_text(json.dumps(rows))
