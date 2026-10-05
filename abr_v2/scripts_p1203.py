#!/usr/bin/env python3
"""ITU-T P.1203 (mode 0, metadata only) for one real-player run (BROWSER_PUBLICATION_RULE.md, amendment 2).

The player logs one sample per wall-clock second: the rendition it is playing (delivered_bitrate, kbps)
and the cumulative stall time (total_stall_duration_s). From that the P.1203 input is built as:
* video (I13): each second contributes (1 - stall seconds added in that second) of media at the ladder
  rung nearest to delivered_bitrate; consecutive seconds on the same rung merge into one segment.
  Bitrate = the rung's CBR bitrate, codec h264, 30 fps, resolution from scripts/encode_ladder_4k.sh.
* stalls (I23): consecutive seconds with added stall time merge into one event, placed at the media
  time reached when it began. There is no initial loading entry: the testbed excludes startup.
* audio (I11): none (the ladder is encoded with -an).
* IGen: device pc, display 3840x2160 (the top rung), viewing distance 150 cm.

Scored with the reference implementation, itu-p1203 (Raake et al. 2017; Robitza et al. MMSys 2018),
reporting O46, the overall MOS on 1..5.

Usage: python scripts_p1203.py <run.json>   (prints the input report and O46)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

FPS = 30.0
DISPLAY = "3840x2160"
LADDER = {200: "256x144", 400: "426x240", 800: "640x360", 1500: "854x480", 3000: "1280x720",
          6000: "1920x1080", 10000: "2560x1440", 16000: "3840x2160"}
STALL_EPS = 0.05   # seconds; below this a per-second stall increment is logging noise


def nearest_rung(kbps: float) -> int:
    """Ladder rung (kbps) closest to a measured bitrate."""
    return min(LADDER, key=lambda r: abs(r - kbps))


def build_input(ticks: list[dict]) -> dict:
    """P.1203 mode 0 input report from the per-second player samples of one run."""
    segs: list[dict] = []
    stalls: list[list[float]] = []
    media_t, prev_cum, in_stall = 0.0, 0.0, False
    for t in ticks:
        cum = float(t.get("total_stall_duration_s") or 0.0)
        add = max(0.0, cum - prev_cum)
        prev_cum = max(prev_cum, cum)
        if add > STALL_EPS:
            if in_stall:
                stalls[-1][1] += add
            else:
                stalls.append([media_t, add])
            in_stall = True
        else:
            add, in_stall = 0.0, False
        played = max(0.0, 1.0 - add)
        kbps = float(t.get("delivered_bitrate") or 0.0)
        if played <= 0.0 or kbps <= 0.0:
            continue
        rung = nearest_rung(kbps)
        if segs and segs[-1]["bitrate"] == rung:
            segs[-1]["duration"] += played
        else:
            segs.append({"bitrate": rung, "codec": "h264", "duration": played, "fps": FPS,
                         "resolution": LADDER[rung], "start": media_t})
        media_t += played
    for s in segs:
        s["duration"] = round(s["duration"], 6)
    return {"I11": {"segments": [], "streamId": 1},
            "I13": {"segments": segs, "streamId": 1},
            "I23": {"stalling": [[round(a, 6), round(b, 6)] for a, b in stalls], "streamId": 1},
            "IGen": {"device": "pc", "displaySize": DISPLAY, "viewingDistance": "150cm"}}


def o46(ticks: list[dict]) -> float:
    """Overall MOS (O46, 1..5). Fails loudly if itu-p1203 is missing: amendment 2 makes it mandatory."""
    try:
        from itu_p1203 import P1203Standalone
    except ImportError as exc:
        raise SystemExit("itu-p1203 is not installed; BROWSER_PUBLICATION_RULE.md amendment 2 requires it "
                         "(pip install git+https://github.com/itu-p1203/itu-p1203)") from exc
    return float(P1203Standalone(build_input(ticks)).calculate_complete()["O46"])


if __name__ == "__main__":
    ticks = json.loads(Path(sys.argv[1]).read_text()).get("results") or []
    print(json.dumps(build_input(ticks), indent=1))
    print("O46", o46(ticks))
