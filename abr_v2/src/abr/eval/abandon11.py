"""The ML's abandonment rule with a guard against false alarms (research step R11).

RP9 (the real-player test of r10b) failed one test of 48: QoE against TTP-MPC. R11's diagnosis (``pipeline/r11_gap.py``,
``r11_replay.py``): the gap sits in the windows where the ML abandons more in the real player than in the simulator,
and 86% of the ML's real abandonments were false alarms. Replayed on the trace, finishing the original download would
not have stalled (median 4 s of buffer to spare), yet each abandonment refetched the lowest rung.

``fetch_learned11`` is ``abandon10.fetch_learned10`` with two options:
- ``guard_s``: an abandonment the learned trigger asks for is blocked when finishing the download at a cautious rate
  still leaves at least ``guard_s`` of buffer. The cautious rate is the slower of the last second's rate and the
  average since the first byte. The steady-rate test is unguarded, since it fires only on a projected stall.
- ``min_k``: the learned trigger is consulted only from second ``min_k`` of the download (the steady-rate test from
  the first check, as before).

With ``guard_s = inf`` and ``min_k = 1``, it is ``fetch_learned10``. ``Learned11`` is the same rule stepwise, for the
real player (the protocol of ``abandon_rt.Learned10``).
"""
from __future__ import annotations

import math
from collections.abc import Sequence
from typing import Any

from abr.data.traces import Trace
from abr.eval.abandon import MIN_ELAPSED_S, Fetch, _deliver
from abr.eval.abandon9 import N_PROGRESS, FetchRule, progress_features2, session_context
from abr.eval.abandon10 import queue_estimate, steady_fires, worth_it


def cautious_rate(got: float, rates: Sequence[float], k: float, rtt_s: float) -> float:
    """The slower of the last second's rate and the average since the first byte (kbit/s)."""
    since = max(1e-3, k - rtt_s)
    last = rates[-1] / max(1e-3, min(1.0, k - rtt_s))
    return min(last, got / since)


def guard_blocks(size: float, got: float, rate: float, left: float, guard_s: float) -> bool:
    """Finishing at ``rate`` leaves at least ``guard_s`` of the ``left`` seconds of buffer."""
    if math.isinf(guard_s) or rate <= 0.0:
        return False
    return left - (size - got) / rate >= guard_s


def fetch_learned11(policy: Any, net: Any, threshold: float, margin_s: float = 0.0, fill: float = 0.5,
                    guard_s: float = math.inf, min_k: float = 1.0) -> FetchRule:
    """``fetch_learned10`` with the guard and the later start of the learned trigger (module docstring)."""
    def rule(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
             buffer_s: float, playing: bool, wrap: bool) -> Fetch:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or not playing:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        ctx, lvl, rtt_ms = session_context(policy)
        if len(net.mu) <= N_PROGRESS + len(ctx):
            raise ValueError("fetch_learned11 needs a progress_features2 trigger")
        q = fill * queue_estimate(policy)
        k, prev, rates = MIN_ELAPSED_S, 0.0, []
        while t0 + k < end:
            _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
            rates.append(got - prev)
            x = progress_features2(k, got, rates, sizes[rung], sizes[0], buffer_s, seg_s, rung, len(sizes), ctx,
                                   lvl, rtt_ms)
            prev = got
            if decide11(net, x, threshold, sizes, rung, got, rates, k, rtt_s, buffer_s, q, margin_s, guard_s, min_k):
                t1 = t0 + k
                end2, _, capped2 = _deliver(trace, t1, sizes[0], rtt_s, wrap)
                return Fetch(0, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    return rule


def decide11(net: Any, x: Any, threshold: float, sizes: Sequence[float], rung: int, got: float,
             rates: Sequence[float], k: float, rtt_s: float, buffer_s: float, q: float, margin_s: float,
             guard_s: float, min_k: float) -> bool:
    """One second's answer of the R11 rule: fetch_learned10's tests, the learned trigger guarded and started late."""
    rate = rates[-1] / max(1e-3, min(1.0, k - rtt_s))                             # since the first byte
    stale = min(q, max(0.0, sizes[rung] - got))
    if not worth_it(sizes[rung], got, sizes[0], rate, rtt_s, stale):
        return False
    steady = len(rates) >= 2 and min(rates[-2:]) >= 0.8 * max(rates[-2:]) > 0.0
    if steady and steady_fires(sizes[rung], got, sizes[0], rate, rtt_s, stale, buffer_s - k, margin_s):
        return True
    if k < min_k or float(net.prob(x[None, :])[0]) <= threshold:
        return False
    return not guard_blocks(sizes[rung], got, cautious_rate(got, rates, k, rtt_s), buffer_s - k, guard_s)


class Learned11:
    """``fetch_learned11`` stepwise, for the real player (``abandon_rt.Learned10``'s protocol)."""

    def __init__(self, policy: Any, net: Any, threshold: float, margin_s: float = 0.0, fill: float = 0.5,
                 guard_s: float = math.inf, min_k: float = 1.0) -> None:
        self.policy, self.net, self.threshold, self.margin_s, self.fill = policy, net, threshold, margin_s, fill
        self.guard_s, self.min_k = guard_s, min_k
        self.active = False

    def start(self, rung: int, sizes: Sequence[float], seg_s: float, buffer_s: float, playing: bool) -> None:
        self.active = rung > 0 and playing
        if not self.active:
            return
        self.rung, self.sizes, self.seg_s, self.buffer_s = rung, list(sizes), seg_s, buffer_s
        self.ctx, self.lvl, self.rtt_ms = session_context(self.policy)
        if len(self.net.mu) <= N_PROGRESS + len(self.ctx):
            raise ValueError("Learned11 needs a progress_features2 trigger")
        self.q = self.fill * queue_estimate(self.policy)
        self.k, self.prev, self.rates = MIN_ELAPSED_S, 0.0, []

    def check(self, k: float, got: float, rtt_s: float) -> bool:
        """Whether to abandon at second ``k`` of the download, with ``got`` kbit delivered by then."""
        if not self.active:
            return False
        if abs(k - self.k) > 1e-9:
            raise ValueError(f"checks come every whole second: expected k={self.k}, got {k}")
        self.rates.append(got - self.prev)
        x = progress_features2(k, got, self.rates, self.sizes[self.rung], self.sizes[0], self.buffer_s, self.seg_s,
                               self.rung, len(self.sizes), self.ctx, self.lvl, self.rtt_ms)
        self.prev = got
        self.k = k + 1.0
        if decide11(self.net, x, self.threshold, self.sizes, self.rung, got, self.rates, k, rtt_s, self.buffer_s,
                    self.q, self.margin_s, self.guard_s, self.min_k):
            self.active = False
            return True
        return False
