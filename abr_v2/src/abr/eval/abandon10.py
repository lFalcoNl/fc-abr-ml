"""The ML's abandonment rule made aware of what an abandonment costs on a real link (research step R10).

PREREG9's rule (``abandon9.fetch_learned`` with fallback 5 and the lowest-rung refetch) judges an abandonment useful
when the rest of the download takes longer than refetching the lowest rung. On a real link the refetch first waits
for the aborted transfer's bytes still queued at the bottleneck (physics v5, ``abr.eval.physics5``; RP9's pilot:
refetch time to first byte median 0.65 s). Under v5 that rule abandons into stalls: on confirm8 (dev use) nearly
every stall of the ML followed one of its own abandonments.

``fetch_learned10`` is PREREG9's rule with that cost in its two tests. The player cannot see the bottleneck queue,
so it estimates it as the link queue of physics v5 (half a second of the session's median measured throughput,
64 kB to 4 MB) times ``fill``; the stale bits are at most the bits not yet received. An abandonment must save time:
bytes have arrived and the rest of the download minus the stale bits exceeds the lowest rung plus two round trips
at the current rate; the steady-rate test compares finishing now with draining the stale bits and refetching the
lowest rung after two round trips. The trigger network and its threshold are PREREG9's.
"""
from __future__ import annotations

import statistics
from collections.abc import Sequence
from typing import Any

from abr.data.traces import Trace
from abr.eval.abandon import MIN_ELAPSED_S, Fetch, _deliver
from abr.eval.abandon9 import N_PROGRESS, FetchRule, progress_features2, session_context

QUEUE_S, QUEUE_MIN_KBIT, QUEUE_MAX_KBIT = 0.5, 64_000 * 8 / 1000, 4_000_000 * 8 / 1000


def queue_estimate(policy: Any) -> float:
    """The bottleneck queue the player assumes, kbit: half a second of its median measured throughput (clamped)."""
    h = policy._hist
    tps = [s / d for s, d in zip(h.sizes_kbit, h.dls_s, strict=False) if d > 1e-9]
    med = statistics.median(tps) if tps else 0.0
    return min(QUEUE_MAX_KBIT, max(QUEUE_MIN_KBIT, med * QUEUE_S))


def worth_it(size: float, got: float, low: float, rate: float, rtt_s: float, stale: float) -> bool:
    """Whether abandoning can save time.

    Bytes have arrived, and the rest of the download minus the stale bits exceeds the lowest rung plus two round
    trips at ``rate``.
    """
    return got > 0.0 and size - got - stale > low + 2.0 * rate * rtt_s


def steady_fires(size: float, got: float, low: float, rate: float, rtt_s: float, stale: float, left: float,
                 margin_s: float) -> bool:
    """Finishing at ``rate`` stalls longer than draining the stale bits and refetching the lowest rung."""
    return (size - got) / rate - left > max(0.0, 2.0 * rtt_s + (stale + low) / rate - left) + margin_s


def fetch_learned10(policy: Any, net: Any, threshold: float, margin_s: float = 0.0, fill: float = 0.5) -> FetchRule:
    """PREREG9's learned rule (fallback 5, lowest-rung refetch) with the real link's abandonment cost in its tests."""
    def rule(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
             buffer_s: float, playing: bool, wrap: bool) -> Fetch:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or not playing:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        ctx, lvl, rtt_ms = session_context(policy)
        if len(net.mu) <= N_PROGRESS + len(ctx):
            raise ValueError("fetch_learned10 needs a progress_features2 trigger")
        q = fill * queue_estimate(policy)
        k, prev, rates = MIN_ELAPSED_S, 0.0, []
        while t0 + k < end:
            _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
            rates.append(got - prev)
            x = progress_features2(k, got, rates, sizes[rung], sizes[0], buffer_s, seg_s, rung, len(sizes), ctx,
                                   lvl, rtt_ms)
            prev = got
            rate = rates[-1] / max(1e-3, min(1.0, k - rtt_s))                    # since the first byte
            stale = min(q, max(0.0, sizes[rung] - got))
            if not worth_it(sizes[rung], got, sizes[0], rate, rtt_s, stale):
                k += 1.0
                continue
            steady = len(rates) >= 2 and min(rates[-2:]) >= 0.8 * max(rates[-2:]) > 0.0
            fires = steady and steady_fires(sizes[rung], got, sizes[0], rate, rtt_s, stale, buffer_s - k, margin_s)
            if fires or float(net.prob(x[None, :])[0]) > threshold:
                t1 = t0 + k
                end2, _, capped2 = _deliver(trace, t1, sizes[0], rtt_s, wrap)
                return Fetch(0, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    return rule
