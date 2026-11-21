"""CTA-2066 (CTA/WAVE, "Streaming Quality of Experience Events, Properties and Metrics") metrics from an event log.

Section numbers: the spec PDF was not reachable from the build network (shop.cta.tech blocked); the section
labels below are the spec's metric names and MUST be checked against the PDF before the pre-registration is frozen.
Format of the log: EVENT_LOG_FORMAT.md.
"""
from __future__ import annotations

from typing import Any

Event = dict[str, Any]


def _one(log: list[Event], typ: str) -> Event:
    ev = [e for e in log if e["type"] == typ]
    if len(ev) != 1:
        raise ValueError(f"expected exactly one {typ!r} event, got {len(ev)}")
    return ev[0]


def stalls(log: list[Event]) -> list[tuple[float, float]]:
    """(start_s, duration_s) of each rebuffering event: `waiting` after first_frame until next `playing`/session_end."""
    ff, end = _one(log, "first_frame")["t"], _one(log, "session_end")["t"]
    out, start = [], None
    for e in sorted(log, key=lambda e: e["t"]):
        if e["type"] == "waiting" and e["t"] >= ff and start is None:
            start = e["t"]
        elif e["type"] in ("playing", "session_end") and start is not None:
            out.append((start / 1e3, (e["t"] - start) / 1e3))
            start = None
        elif e["type"] in ("pause", "seek") and start is not None:   # not a stall: drop the open interval
            start = None
    if start is not None:
        out.append((start / 1e3, (end - start) / 1e3))
    return out


def startup_time_s(log: list[Event]) -> float:
    """Startup time: play request -> first frame rendered."""
    return (_one(log, "first_frame")["t"] - _one(log, "play_request")["t"]) / 1e3


def played_segments(log: list[Event]) -> list[Event]:
    mt = _one(log, "session_end")["media_time_s"]
    seg: dict[int, Event] = {}
    for e in log:
        if e["type"] == "segment_loaded":
            seg[int(e["index"])] = e                      # a re-fetch of an index replaces the earlier one
    return [seg[i] for i in sorted(seg) if i * seg[i]["media_duration_s"] < mt - 1e-9]


def delivered_bitrate_kbps(log: list[Event]) -> float:
    """Delivered bytes*8 / media duration of the segments played (not the nominal rung rate)."""
    p = played_segments(log)
    dur = sum(e["media_duration_s"] for e in p)
    return sum(e["bytes"] for e in p) * 8 / dur / 1e3 if dur else 0.0


def switches(log: list[Event], bitrates_kbps: list[float] | None = None) -> dict[str, float]:
    """Count and magnitude of rendition switches (quality_change events with from != to)."""
    q = [e for e in log if e["type"] == "quality_change" and e["from_rung"] != e["to_rung"]]
    out = {"switch_count": float(len(q)), "switch_magnitude_rungs": float(sum(abs(e["to_rung"] - e["from_rung"]) for e in q))}
    if bitrates_kbps is not None:
        out["switch_magnitude_kbps"] = float(sum(abs(bitrates_kbps[e["to_rung"]] - bitrates_kbps[e["from_rung"]]) for e in q))
    return out


def metrics(log: list[Event], bitrates_kbps: list[float] | None = None) -> dict[str, float]:
    st = stalls(log)
    stall_s = sum(d for _, d in st)
    media_s = _one(log, "session_end")["media_time_s"]
    return {"startup_time_s": startup_time_s(log), "stall_count": float(len(st)), "stall_duration_s": stall_s,
            # rebuffer ratio = stall time / (stall time + played media time)
            "rebuffer_ratio": stall_s / (stall_s + media_s) if stall_s + media_s > 0 else 0.0,
            "delivered_bitrate_kbps": delivered_bitrate_kbps(log), **switches(log, bitrates_kbps),
            # worst-case fields (not CTA-2066 metrics; plain extremes of the same events)
            "worst_stall_s": max((d for _, d in st), default=0.0),
            "worst_segment_bitrate_kbps": min((e["bytes"] * 8 / e["media_duration_s"] / 1e3 for e in played_segments(log)), default=0.0),
            "worst_switch_step_rungs": float(max((abs(e["to_rung"] - e["from_rung"]) for e in log if e["type"] == "quality_change"), default=0))}
