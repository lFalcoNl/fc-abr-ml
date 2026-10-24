"""Physics v5: physics v4 plus what a real link charges an abandonment, the stale bytes of the aborted transfer.

In the real player (realplayer9: Chromium over a mahimahi link) an aborted download does not vanish: the bytes the
server already sent sit in the bottleneck queue and still cross the link, ahead of the refetch, which also needs a
new connection (an aborted HTTP/1.1 response closes its connection). RP1's 600 real sessions: the refetch's time
to first byte had median 0.61 s (90th percentile 1.5 s, 99th 4.6 s) against 0.07 s for other requests; in an
outage it took 8 s (realplayer9/runs/sanity_outage.jsonl). Physics v4 refetches at once with one round trip.

v5 changes only an abandoned fetch's refetch: at the abandonment (second k of the download) the queue holds

    stale = min(FILL x queue, bits of the segment not yet received)

where ``queue`` is the link's drop-tail queue (the harness's: half a second of the window's median capacity,
64 kB to 4 MB); the refetch delivers ``stale`` and then the new segment, after two round trips (connection set-up
and request). Every fetch rule is wrapped the same way (``penalized``), so the rule's decisions (when to abandon,
which rung to refetch) are unchanged and only their cost is real. ``FILL`` is fitted on development data.
"""
from __future__ import annotations

import statistics
from collections.abc import Callable
from typing import Any

from abr.data.traces import Trace
from abr.eval.abandon import Fetch, _deliver

QUEUE_S, QUEUE_MIN_B, QUEUE_MAX_B = 0.5, 64_000, 4_000_000      # realplayer/harness.py link_params
FILL = 0.5                        # fitted to the real-player pilot (pipeline/r10_fitfill.py, LEDGER R10-fill)


def queue_kbit(trace: Trace) -> float:
    """The link's drop-tail queue for this window, in kbit (realplayer/harness.py ``link_params``)."""
    med = statistics.median(s.bandwidth_kbps for s in trace.samples)
    return min(QUEUE_MAX_B, max(QUEUE_MIN_B, med * 1000 / 8 * QUEUE_S)) * 8 / 1000


def penalized(rule: Callable[..., Fetch], fill: float = FILL) -> Callable[..., Fetch]:
    """``rule`` (a fetch rule of ``abandon`` / ``abandon9``) with v5's cost on every abandonment."""
    cache: dict[int, float] = {}

    def fetch(trace: Trace, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float,
              playing: bool, wrap: bool) -> Fetch:
        f = rule(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
        if not f.abandoned:
            return f
        q = cache.get(id(trace))
        if q is None:
            q = cache[id(trace)] = queue_kbit(trace)
        t1 = t0 + f.wasted_s
        got = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t1)[1]
        stale = min(fill * q, max(0.0, sizes[rung] - got))
        end, _, capped = _deliver(trace, t1, stale + sizes[f.rung], 2.0 * rtt_s, wrap)
        return Fetch(f.rung, end - t0, end - t1, True, f.wasted_s, capped)

    return fetch
