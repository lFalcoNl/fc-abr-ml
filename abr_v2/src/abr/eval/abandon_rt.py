"""PREREG9's abandonment rule as a step function, for a real player that reports a download's progress each second.

``abandon9.fetch_learned`` (locked) runs the rule inside the simulator: it replays the trace to know the kbit delivered
at every whole second of a download. A real player knows the same things as they happen: the kbit received by each
whole second since the request and, once the first byte has arrived, the request's time to first byte. ``Learned``
takes them one second at a time and answers whether to abandon (and refetch the lowest rung), making exactly the
decisions of ``fetch_learned`` with fallback 4, 5 or 6 and no fit refetch (``tests/unit/test_abandon_rt.py``).

Per download: ``start`` at the request (rung, segment sizes, buffer and playing state at the request), then
``check(k, got_kbit, rtt_s)`` at k = 1, 2, ... s for as long as the download is in progress. ``rtt_s`` is the
request's time to first byte, used only once bytes have arrived (as in the simulator, where it is the RTT the
request is charged).
"""
from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from abr.eval.abandon import MIN_ELAPSED_S
from abr.eval.abandon9 import N_PROGRESS, progress_features, progress_features2, session_context


class Learned:
    """``fetch_learned(policy, net, threshold, fallback, margin_s)`` (fallback 4-6, lowest-rung refetch), stepwise."""

    def __init__(self, policy: Any, net: Any, threshold: float, fallback: float = 5.0, margin_s: float = 0.0) -> None:
        if fallback not in (4, 5, 6):
            raise ValueError("the step function covers fallbacks 4-6 (the guarded rules)")
        self.policy, self.net, self.threshold, self.fallback, self.margin_s = policy, net, threshold, fallback, margin_s
        self.active = False

    def start(self, rung: int, sizes: Sequence[float], seg_s: float, buffer_s: float, playing: bool) -> None:
        """A request for ``rung`` (``sizes``: the segment's size at every rung, kbit) with ``buffer_s`` buffered."""
        self.active = rung > 0 and playing
        if not self.active:
            return
        self.rung, self.sizes, self.seg_s, self.buffer_s = rung, list(sizes), seg_s, buffer_s
        self.ctx, self.lvl, self.rtt_ms = session_context(self.policy)
        self.v2 = len(self.net.mu) > N_PROGRESS + len(self.ctx)
        self.k, self.prev, self.rates, self.slowest = MIN_ELAPSED_S, 0.0, [], float("inf")

    def check(self, k: float, got: float, rtt_s: float) -> bool:
        """Whether to abandon at second ``k`` of the download, with ``got`` kbit delivered by then."""
        if not self.active:
            return False
        if abs(k - self.k) > 1e-9:
            raise ValueError(f"checks come every whole second: expected k={self.k}, got {k}")
        sizes, rung, buffer_s = self.sizes, self.rung, self.buffer_s
        rates = self.rates
        rates.append(got - self.prev)
        if self.v2:
            x = progress_features2(k, got, rates, sizes[rung], sizes[0], buffer_s, self.seg_s, rung, len(sizes),
                                   self.ctx, self.lvl, self.rtt_ms)
        else:
            x = progress_features(k, got, self.prev, sizes[rung], buffer_s, self.seg_s, rung, len(sizes), self.ctx,
                                  self.lvl, self.rtt_ms)
        self.prev = got
        self.k = k + 1.0
        steady = len(rates) >= 2 and min(rates[-2:]) >= 0.8 * max(rates[-2:]) > 0.0
        rate = rates[-1] if rates[-1] > 0.0 else got / k
        if self.fallback in (5, 6):
            rate = rates[-1] / max(1e-3, min(1.0, k - rtt_s))                      # since the first byte
            self.slowest = min(self.slowest, rate) if got > 0.0 else self.slowest
        if got <= 0.0 or sizes[rung] - got <= sizes[0] + rate * rtt_s:            # abandoning cannot help
            return False
        fires = False
        if steady:
            left = buffer_s - k
            fires = (sizes[rung] - got) / rate - left > max(0.0, rtt_s + sizes[0] / rate - left) + self.margin_s
        if fires or float(self.net.prob(x[None, :])[0]) > self.threshold:
            self.active = False
            return True
        return False


class Learned10:
    """``abandon10.fetch_learned10(policy, net, threshold, margin_s, fill)`` stepwise, for the real player.

    The real link's abandonment cost is in the rule's tests; the protocol is ``Learned``'s.
    """

    def __init__(self, policy: Any, net: Any, threshold: float, margin_s: float = 0.0, fill: float = 0.5) -> None:
        self.policy, self.net, self.threshold, self.margin_s, self.fill = policy, net, threshold, margin_s, fill
        self.active = False

    def start(self, rung: int, sizes: Sequence[float], seg_s: float, buffer_s: float, playing: bool) -> None:
        """A request for ``rung`` (``sizes``: the segment's size at every rung, kbit) with ``buffer_s`` buffered."""
        from abr.eval.abandon10 import queue_estimate
        self.active = rung > 0 and playing
        if not self.active:
            return
        self.rung, self.sizes, self.seg_s, self.buffer_s = rung, list(sizes), seg_s, buffer_s
        self.ctx, self.lvl, self.rtt_ms = session_context(self.policy)
        if len(self.net.mu) <= N_PROGRESS + len(self.ctx):
            raise ValueError("Learned10 needs a progress_features2 trigger")
        self.q = self.fill * queue_estimate(self.policy)
        self.k, self.prev, self.rates = MIN_ELAPSED_S, 0.0, []

    def check(self, k: float, got: float, rtt_s: float) -> bool:
        """Whether to abandon at second ``k`` of the download, with ``got`` kbit delivered by then."""
        from abr.eval.abandon10 import steady_fires, worth_it
        if not self.active:
            return False
        if abs(k - self.k) > 1e-9:
            raise ValueError(f"checks come every whole second: expected k={self.k}, got {k}")
        sizes, rung, rates = self.sizes, self.rung, self.rates
        rates.append(got - self.prev)
        x = progress_features2(k, got, rates, sizes[rung], sizes[0], self.buffer_s, self.seg_s, rung, len(sizes),
                               self.ctx, self.lvl, self.rtt_ms)
        self.prev = got
        self.k = k + 1.0
        rate = rates[-1] / max(1e-3, min(1.0, k - rtt_s))                         # since the first byte
        stale = min(self.q, max(0.0, sizes[rung] - got))
        if not worth_it(sizes[rung], got, sizes[0], rate, rtt_s, stale):
            return False
        steady = len(rates) >= 2 and min(rates[-2:]) >= 0.8 * max(rates[-2:]) > 0.0
        fires = steady and steady_fires(sizes[rung], got, sizes[0], rate, rtt_s, stale, self.buffer_s - k,
                                        self.margin_s)
        if fires or float(self.net.prob(x[None, :])[0]) > self.threshold:
            self.active = False
            return True
        return False
