"""Input builder for the ITU-T P.1203 reference implementation (itu-p1203, pinned) from REAL session data.

Per played segment: codec, fps, resolution, bitrate = delivered bytes*8/media duration (not the nominal rung rate).
Stalls come from the CTA-2066 stall list; startup is an initial-loading stall at media time 0.
Display: 1920x1080 PC. AUDIO CHOICE: the served media have no audio track, so I11 (audio) is empty and the score is
a video-only P.1203 (O.46 as the reference code computes it with no audio segments); stated in METRICS.md.
RENDITIONS: by default the ACTUAL coded format of the served media (manifest: vp9, 320x180); pass `renditions`
to score a different (e.g. 1080p-ladder) assumption explicitly.
"""
from __future__ import annotations

from typing import Any

import cta2066

DEFAULT_REND = {"codec": "vp9", "fps": 29.97, "resolution": "320x180"}


def p1203_input(log: list[dict[str, Any]], renditions: dict[int, dict[str, Any]] | None = None) -> dict[str, Any]:
    segs: list[dict[str, Any]] = []
    t = 0.0
    for e in cta2066.played_segments(log):
        r = {**DEFAULT_REND, **(renditions or {}).get(int(e["rung"]), {})}
        d = float(e["media_duration_s"])
        segs.append({"bitrate": round(e["bytes"] * 8 / d / 1e3, 3), "codec": r["codec"], "duration": round(d, 6),
                     "fps": r["fps"], "resolution": r["resolution"], "start": round(t, 6)})
        t += d
    stalling = []
    st0 = cta2066.startup_time_s(log)
    if st0 > 0:
        stalling.append([0.0, round(st0, 6)])
    ff_t = next(e["t"] for e in log if e["type"] == "first_frame")
    pt = next(e["t"] for e in log if e["type"] == "play_request")
    for start_s, dur in cta2066.stalls(log):
        # media time of the stall = wall time since first frame minus earlier stall time
        prior = sum(s[1] for s in stalling[1:])
        stalling.append([round(start_s - ff_t / 1e3 - prior, 6), round(dur, 6)])
    return {"I11": {"segments": [], "streamId": 1}, "I13": {"segments": segs, "streamId": 1},
            "I23": {"stalling": stalling, "streamId": 1},
            "IGen": {"device": "pc", "displaySize": "1920x1080", "viewingDistance": "150cm"}}


def p1203_scores(log: list[dict[str, Any]], renditions: dict[int, dict[str, Any]] | None = None) -> dict[str, float] | None:
    """O46 (overall), O35 (audiovisual), O23 (stalling); None if itu-p1203 is not installed."""
    try:
        from itu_p1203 import P1203Standalone
    except ImportError:
        return None
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        r = P1203Standalone(p1203_input(log, renditions)).calculate_complete()
    return {k: float(r[k]) for k in ("O46", "O35", "O23")}
