#!/usr/bin/env python3
"""R12: score buffer-aware abandonment rules on whole real downloads (the observe-only run of R11).

    python pipeline/r12_obseval.py [r10b_obs]          # -> r12_runs/obseval_<tag>.json

Reads R11's per-second states of every checked download (``r11_runs/obseval_<tag>.json``: usefulness, steady-rate
test, trigger probability, real outcome) and adds each download's buffer at its request from the real player's check
log (``r11_progress.checks_by_download``). A variant scales the seed's trigger threshold by ``lo`` while the buffer
left (buffer at the request minus the seconds elapsed) is below ``b_s`` and by ``hi`` otherwise; the steady-rate test
is R10's. Scored per variant: false alarms, stalled downloads caught at the same second as R10's rule or earlier,
later, and missed, and the stall seconds of the downloads caught no later than R10's rule. r11c is (1.5, 1.5, any).
"""
from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

GRID = {"lo": (0.75, 1.0, 1.25, 1.5), "hi": (1.5, 2.0, 3.0, 5.0, math.inf), "b_s": (2.0, 3.0, 4.0, 5.0, 6.0, 8.0)}


def fires(dl: dict[str, Any], lo: float, hi: float, b_s: float) -> float | None:
    for k, useful, steady, prob in dl["secs"]:
        scale = lo if dl["buf"] - k < b_s else hi
        if useful and (steady or prob > dl["threshold"] * scale):
            return k
    return None


def score(dls: list[dict[str, Any]], lo: float, hi: float, b_s: float) -> dict[str, Any]:
    out = {"fires": 0, "false_alarms": 0, "same_or_earlier": 0, "later": 0, "missed": 0, "on_time_stall_s": 0.0}
    for d in dls:
        k, ref = fires(d, lo, hi, b_s), fires(d, 1.0, 1.0, 0.0)
        if k is not None:
            out["fires"] += 1
            out["false_alarms"] += int(d["stall_s"] == 0)
        if d["stall_s"] > 0:
            if k is None:
                out["missed"] += 1
            elif ref is None or k <= ref:
                out["same_or_earlier"] += 1
                out["on_time_stall_s"] += d["stall_s"]
            else:
                out["later"] += 1
    out["on_time_stall_s"] = round(out["on_time_stall_s"], 1)
    return out


def main() -> None:
    import r11_progress
    tag = sys.argv[1] if len(sys.argv) > 1 else "r10b_obs"
    obs = json.loads((PIPE / "r11_runs" / f"obseval_{tag}.json").read_text())
    checks = r11_progress.checks_by_download(tag)
    dls = []
    for s in obs["sessions"]:
        for d in s["downloads"]:
            cs = checks[(f"w{s['pos']}-ml", d["j"])]
            dls.append({**d, "buf": float(cs[0]["buffer_s"])})
    res = {f"lo{lo}_hi{hi}_b{b}": score(dls, lo, hi, b) for lo, hi, b in itertools.product(*GRID.values())}
    res["r10"] = score(dls, 1.0, 1.0, 0.0)
    res["r11c"] = score(dls, 1.5, 1.5, 0.0)
    stalled = [d for d in dls if d["stall_s"] > 0]
    fa_buf = sorted(d["buf"] for d in dls if d["stall_s"] == 0 and fires(d, 1.0, 1.0, 0.0) is not None)
    info = {"downloads": len(dls), "stalled": len(stalled),
            "stalled_buf_at_request": sorted(round(d["buf"], 2) for d in stalled),
            "r10_false_alarm_buf_quartiles": [round(fa_buf[int(q * (len(fa_buf) - 1))], 2) for q in (0.1, 0.25, 0.5,
                                                                                                    0.75, 0.9)]}
    dest = PIPE / "r12_runs" / f"obseval_{tag}.json"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps({"info": info, "variants": res}, indent=1) + "\n")
    print(json.dumps(info))
    print("r10 ", res["r10"], "\nr11c", res["r11c"])
    for name, v in sorted(res.items(), key=lambda kv: kv[1]["false_alarms"]):
        if v["same_or_earlier"] >= res["r11c"]["same_or_earlier"] and v["false_alarms"] <= res["r11c"]["false_alarms"]:
            print(name, v)


if __name__ == "__main__":
    main()
