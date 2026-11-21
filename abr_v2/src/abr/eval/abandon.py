"""Player abandonment rule A1 (PREREG4 section 3.6): dash.js AbandonRequestsRule semantics at dash.js defaults.

A player feature applied identically under every controller: the controller picks a rung, the player may give
up the download in progress and refetch the segment lower. Evaluated at every whole second of a download after
its first, for a rung above the lowest, during playback only (in the startup fill nothing drains, so no stall
is possible):

* est = bits delivered so far / time since the request was sent; projected = size / est;
* abandon if projected > ABANDON_MULTIPLIER x segment duration AND the projected remaining time exceeds the
  buffer left at that moment;
* the time already spent is lost; the segment is refetched (one more request round trip) at the highest rung
  whose real size downloads within the remaining buffer at SAFETY x est, else the lowest rung;
* at most one abandonment per segment.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from abr.data.traces import Trace

ABANDON_MULTIPLIER = 1.8      # dash.js AbandonRequestsRule ABANDON_MULTIPLIER
SAFETY = 0.9                  # dash.js throughput safety factor
MIN_ELAPSED_S = 1.0           # the rule starts after the first second of a download
MAX_DOWNLOAD_S = 600.0


@dataclass(frozen=True)
class Fetch:
    """Outcome of fetching one segment under A1."""

    rung: int                 # the rung finally delivered
    time_s: float             # wall time from the first request to the end of the delivered download
    final_dl_s: float         # duration of the delivered download alone (its own request round trip included)
    abandoned: bool
    wasted_s: float           # time spent on the abandoned request
    capped: bool


def _bw(trace: Trace, t: float, wrap: bool) -> float:
    i = max(0, int(t / trace.tick_s))
    n = len(trace.samples)
    return trace.samples[i % n if wrap else min(n - 1, i)].bandwidth_kbps


def _deliver(trace: Trace, t0: float, size: float, rtt_s: float, wrap: bool, stop_at: float | None = None
             ) -> tuple[float, float, bool]:
    """Deliver ``size`` kbit from request time t0. Returns (end time, kbit delivered, capped).

    With ``stop_at`` the delivery is followed only up to that wall time (end time = stop_at if unfinished).
    """
    remaining, t, got = size, t0 + rtt_s, 0.0
    limit = t0 + MAX_DOWNLOAD_S
    while remaining > 1e-9:
        if stop_at is not None and t >= stop_at:
            return stop_at, got, False
        tick_end = (int(t / trace.tick_s) + 1) * trace.tick_s
        if stop_at is not None:
            tick_end = min(tick_end, stop_at)
        bw = _bw(trace, t, wrap)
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
            return limit, got, True
    return t, got, False


def fetch_a1(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
             buffer_s: float, playing: bool, wrap: bool) -> Fetch:
    """Fetch one segment requested at rung ``rung`` at time ``t0`` under rule A1.

    ``sizes[r]``: the real size in kbit of THIS segment at every rung; ``buffer_s``: buffer when the request is sent.
    """
    end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
    if rung == 0 or not playing:
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    k = MIN_ELAPSED_S
    while t0 + k < end:
        _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
        est = got / k
        projected = sizes[rung] / est if est > 1e-9 else float("inf")
        left = buffer_s - k
        if projected > ABANDON_MULTIPLIER * seg_s and projected - k > left:
            room = max(0.0, left)
            new = 0
            for r in range(rung - 1, 0, -1):
                if est > 1e-9 and sizes[r] / (SAFETY * est) <= room:
                    new = r
                    break
            t1 = t0 + k
            end2, _, capped2 = _deliver(trace, t1, sizes[new], rtt_s, wrap)
            return Fetch(new, end2 - t0, end2 - t1, True, k, capped2)
        k += 1.0
    return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
