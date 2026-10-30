"""The ML's abandonment rule with a graded refetch (research step R12).

R11 traded stall catching for QoE along one line, the trigger's threshold: R10's rule (r10b) caught every real stall
it could at the earliest second but nine in ten of its real fires were false alarms, each refetching the lowest rung
(RP9: QoE against TTP-MPC failed); r11c's 1.5x threshold removes a fifth of the false alarms but catches 15 of 57
real stalls later (``pipeline/r12_obseval.py``). The buffer left does not separate the two (both start near the
11 s request point), so R12 lowers the cost of a false alarm instead of its count.

``fetch_learned12`` is ``abandon11.fetch_learned11`` whose refetch is the highest rung below the abandoned one that
fits: draining the stale bits and fetching it at a cautious rate, after two round trips, leaves at least ``keep_s``
of the buffer left; else the lowest rung. The cautious rate is the smallest of the last second's rate, the average
since the first byte, and ``hist`` times the session's median measured throughput. In an outage the rate is near
zero and the refetch is the lowest rung, as before; after a noisy start the refetch keeps most of the quality.
``up_max`` caps the refetch at ``up_max`` rungs above the lowest (0: R11's rule). ``Learned12`` is the same rule
stepwise for the real player; ``check`` returns the refetch rung (or None).
"""
from __future__ import annotations

import math
import statistics
from collections.abc import Sequence
from typing import Any

from abr.data.traces import Trace
from abr.eval.abandon import MIN_ELAPSED_S, Fetch, _deliver
from abr.eval.abandon9 import N_PROGRESS, FetchRule, progress_features2, session_context
from abr.eval.abandon10 import queue_estimate
from abr.eval.abandon11 import cautious_rate, condition11


def median_tput(policy: Any) -> float:
    """The session's median measured throughput (kbit/s; 0 without history)."""
    h = policy._hist
    tps = [s / d for s, d in zip(h.sizes_kbit, h.dls_s, strict=False) if d > 1e-9]
    return statistics.median(tps) if tps else 0.0


def refetch_rung(sizes: Sequence[float], rung: int, got: float, rates: Sequence[float], k: float, rtt_s: float,
                 left: float, q: float, med: float, keep_s: float, hist: float, up_max: int) -> int:
    """The highest rung below ``rung`` (at most ``up_max``) whose cautious refetch leaves ``keep_s`` of ``left``."""
    if up_max <= 0:
        return 0
    rate = min(cautious_rate(got, rates, k, rtt_s), hist * med if med > 0 else math.inf)
    if rate <= 0.0:
        return 0
    stale = min(q, max(0.0, sizes[rung] - got))
    for r in range(min(rung - 1, up_max), 0, -1):
        if left - 2.0 * rtt_s - (stale + sizes[r]) / rate >= keep_s:
            return r
    return 0


def fetch_learned12(policy: Any, net: Any, threshold: float, margin_s: float = 0.0, fill: float = 0.5,
                    guard_s: float = math.inf, min_k: float = 1.0, steady_min_k: float = 1.0,
                    keep_s: float = 4.0, hist: float = 1.0, up_max: int = 99) -> FetchRule:
    """``fetch_learned11`` (persistence 1) with the graded refetch (module docstring)."""
    def rule(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
             buffer_s: float, playing: bool, wrap: bool) -> Fetch:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or not playing:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        ctx, lvl, rtt_ms = session_context(policy)
        if len(net.mu) <= N_PROGRESS + len(ctx):
            raise ValueError("fetch_learned12 needs a progress_features2 trigger")
        q = fill * queue_estimate(policy)
        med = median_tput(policy)
        k, prev, rates = MIN_ELAPSED_S, 0.0, []
        while t0 + k < end:
            _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
            rates.append(got - prev)
            x = progress_features2(k, got, rates, sizes[rung], sizes[0], buffer_s, seg_s, rung, len(sizes), ctx,
                                   lvl, rtt_ms)
            prev = got
            if condition11(net, x, threshold, sizes, rung, got, rates, k, rtt_s, buffer_s, q, margin_s, guard_s,
                           min_k, steady_min_k):
                r = refetch_rung(sizes, rung, got, rates, k, rtt_s, buffer_s - k, q, med, keep_s, hist, up_max)
                t1 = t0 + k
                end2, _, capped2 = _deliver(trace, t1, sizes[r], rtt_s, wrap)
                return Fetch(r, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    return rule


class Learned12:
    """``fetch_learned12`` stepwise, for the real player: ``check`` returns the refetch rung, or None to go on."""

    def __init__(self, policy: Any, net: Any, threshold: float, margin_s: float = 0.0, fill: float = 0.5,
                 guard_s: float = math.inf, min_k: float = 1.0, steady_min_k: float = 1.0, keep_s: float = 4.0,
                 hist: float = 1.0, up_max: int = 99) -> None:
        self.policy, self.net, self.threshold, self.margin_s, self.fill = policy, net, threshold, margin_s, fill
        self.guard_s, self.min_k, self.steady_min_k = guard_s, min_k, steady_min_k
        self.keep_s, self.hist, self.up_max = keep_s, hist, up_max
        self.active = False

    def start(self, rung: int, sizes: Sequence[float], seg_s: float, buffer_s: float, playing: bool) -> None:
        self.active = rung > 0 and playing
        if not self.active:
            return
        self.rung, self.sizes, self.seg_s, self.buffer_s = rung, list(sizes), seg_s, buffer_s
        self.ctx, self.lvl, self.rtt_ms = session_context(self.policy)
        if len(self.net.mu) <= N_PROGRESS + len(self.ctx):
            raise ValueError("Learned12 needs a progress_features2 trigger")
        self.q = self.fill * queue_estimate(self.policy)
        self.med = median_tput(self.policy)
        self.k, self.prev, self.rates = MIN_ELAPSED_S, 0.0, []

    def check(self, k: float, got: float, rtt_s: float) -> int | None:
        """The refetch rung if the rule abandons at second ``k`` with ``got`` kbit delivered, else None."""
        if not self.active:
            return None
        if abs(k - self.k) > 1e-9:
            raise ValueError(f"checks come every whole second: expected k={self.k}, got {k}")
        self.rates.append(got - self.prev)
        x = progress_features2(k, got, self.rates, self.sizes[self.rung], self.sizes[0], self.buffer_s, self.seg_s,
                               self.rung, len(self.sizes), self.ctx, self.lvl, self.rtt_ms)
        self.prev = got
        self.k = k + 1.0
        if not condition11(self.net, x, self.threshold, self.sizes, self.rung, got, self.rates, k, rtt_s,
                           self.buffer_s, self.q, self.margin_s, self.guard_s, self.min_k, self.steady_min_k):
            return None
        self.active = False
        return refetch_rung(self.sizes, self.rung, got, self.rates, k, rtt_s, self.buffer_s - k, self.q, self.med,
                            self.keep_s, self.hist, self.up_max)
