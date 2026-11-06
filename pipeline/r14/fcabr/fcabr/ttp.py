"""Transmission-time prediction along a capacity path.

A :class:`CapacityPath` is a per-tick capacity sequence (kbit/s) with a constant RTT; time is periodic in the path
(``tick % n``), as in the evaluation simulator's real-time playback. A request sent at ``t0`` receives its first
byte after one RTT and then drains the path tick by tick.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

MAX_DOWNLOAD_S = 600.0


@dataclass(frozen=True)
class CapacityPath:
    """Capacity (kbit/s) per tick; ``rtt_ms`` constant along the path."""

    kbps: Sequence[float]
    rtt_ms: float
    tick_s: float = 1.0

    def at(self, t: float) -> float:
        return self.kbps[max(0, int(t / self.tick_s)) % len(self.kbps)]


def deliver(
    path: CapacityPath, t0: float, size_kbit: float, rtt_s: float, stop_at: float | None = None
) -> tuple[float, float, bool]:
    """Deliver ``size_kbit`` requested at ``t0``: (end time, kbit delivered, capped at MAX_DOWNLOAD_S).

    With ``stop_at`` the transfer is followed only up to that time (end = ``stop_at`` if unfinished).
    """
    remaining, t, got = size_kbit, t0 + rtt_s, 0.0
    while remaining > 1e-9:
        if stop_at is not None and t >= stop_at:
            return stop_at, got, False
        tick_end = (int(t / path.tick_s) + 1) * path.tick_s
        if stop_at is not None:
            tick_end = min(tick_end, stop_at)
        bw = path.at(t)
        dt = max(1e-6, tick_end - t)
        if bw * dt >= remaining:
            t += remaining / bw
            got += remaining
            remaining = 0.0
        else:
            remaining -= bw * dt
            got += bw * dt
            t = tick_end
        if t - t0 > MAX_DOWNLOAD_S:
            return t0 + MAX_DOWNLOAD_S, got, True
    return t, got, False


def transfer_time(path: CapacityPath, t0: float, size_kbit: float, rtt_s: float) -> tuple[float, bool]:
    """Duration of an uninterrupted download (s) and whether it hit MAX_DOWNLOAD_S (the duration then overshoots)."""
    remaining, t = size_kbit, t0 + rtt_s
    while remaining > 1e-9:
        bw = path.at(t)
        if bw <= 1e-9:
            t += path.tick_s
            if t - t0 > MAX_DOWNLOAD_S:
                return t - t0, True
            continue
        tick_end = (int(t / path.tick_s) + 1) * path.tick_s
        delivered = bw * max(1e-6, tick_end - t)
        if delivered >= remaining:
            t += remaining / bw
            remaining = 0.0
        else:
            remaining -= delivered
            t = tick_end
        if t - t0 > MAX_DOWNLOAD_S:
            return t - t0, True
    return t - t0, False


def median_kbps(path: CapacityPath) -> float:
    """Median capacity of the path (Python ``statistics.median`` semantics)."""
    s = sorted(path.kbps)
    n, mid = len(s), len(s) // 2
    return s[mid] if n % 2 else (s[mid - 1] + s[mid]) / 2
