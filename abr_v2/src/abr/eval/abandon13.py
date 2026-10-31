"""R13: R11's abandonment rule with a graded refetch (research step R13, LEDGER R13-refetch).

``fetch_learned11`` (the rule of r11c) refetches the lowest rung after every abandonment: one segment at 0.2 Mb/s and
180p, which the ITU-T P.1203 model punishes as a deep quality dip. Here the trigger is unchanged (``condition11``),
but the refetch takes the highest rung r below the abandoned one whose download, at ``frac`` times the download's
cautious rate (the slower of its last second and its average), behind the stale queued bits and two round trips,
ends at least ``margin_s`` before the buffer left at the abandonment runs out; if none does, the lowest rung, as
before. ``frac`` = 0 gives r11c's rule exactly.
"""
from __future__ import annotations

import math
from collections.abc import Sequence
from typing import Any

from abr.data.traces import Trace
from abr.eval.abandon import MIN_ELAPSED_S, Fetch, _deliver
from abr.eval.abandon9 import N_PROGRESS, FetchRule, progress_features2, session_context
from abr.eval.abandon10 import queue_estimate
from abr.eval.abandon11 import Learned11, cautious_rate, condition11


def refetch_rung(sizes: Sequence[float], rung: int, got: float, rates: Sequence[float], k: float, rtt_s: float,
                 buffer_s: float, stale: float, frac: float, margin_s: float) -> int:
    if frac <= 0.0:
        return 0
    rate = frac * cautious_rate(got, rates, k, rtt_s)
    if rate <= 0.0:
        return 0
    left = buffer_s - k
    for r in range(rung - 1, 0, -1):
        if 2.0 * rtt_s + (stale + sizes[r]) / rate <= left - margin_s:
            return r
    return 0


def fetch_learned13(policy: Any, net: Any, threshold: float, margin_s: float = 0.0, fill: float = 0.5,
                    guard_s: float = math.inf, min_k: float = 1.0, steady_min_k: float = 1.0, persist: int = 1,
                    frac: float = 0.0, refetch_margin_s: float = 1.0) -> FetchRule:
    """``fetch_learned11`` with the graded refetch (module docstring)."""
    def rule(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
             buffer_s: float, playing: bool, wrap: bool) -> Fetch:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or not playing:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        ctx, lvl, rtt_ms = session_context(policy)
        if len(net.mu) <= N_PROGRESS + len(ctx):
            raise ValueError("fetch_learned13 needs a progress_features2 trigger")
        q = fill * queue_estimate(policy)
        k, prev, rates, run = MIN_ELAPSED_S, 0.0, [], 0
        while t0 + k < end:
            _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
            rates.append(got - prev)
            x = progress_features2(k, got, rates, sizes[rung], sizes[0], buffer_s, seg_s, rung, len(sizes), ctx,
                                   lvl, rtt_ms)
            prev = got
            run = run + 1 if condition11(net, x, threshold, sizes, rung, got, rates, k, rtt_s, buffer_s, q,
                                         margin_s, guard_s, min_k, steady_min_k) else 0
            if run >= persist:
                stale = min(q, max(0.0, sizes[rung] - got))
                r2 = refetch_rung(sizes, rung, got, rates, k, rtt_s, buffer_s, stale, frac, refetch_margin_s)
                t1 = t0 + k
                end2, _, capped2 = _deliver(trace, t1, sizes[r2], rtt_s, wrap)
                return Fetch(r2, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    return rule


class Learned13(Learned11):
    """``fetch_learned13`` stepwise, for the real player: after ``check`` returns True, ``refetch`` holds the rung."""

    def __init__(self, *a: Any, frac: float = 0.0, refetch_margin_s: float = 1.0, **kw: Any) -> None:
        super().__init__(*a, **kw)
        self.frac, self.refetch_margin_s = frac, refetch_margin_s
        self.refetch = 0

    def check(self, k: float, got: float, rtt_s: float) -> bool:
        fired = super().check(k, got, rtt_s)
        if fired:
            stale = min(self.q, max(0.0, self.sizes[self.rung] - got))
            self.refetch = refetch_rung(self.sizes, self.rung, got, self.rates, k, rtt_s, self.buffer_s, stale,
                                        self.frac, self.refetch_margin_s)
        return fired
