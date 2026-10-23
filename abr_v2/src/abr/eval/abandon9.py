"""The controller's own abandonment rule (research step R9): alternatives to the player's rule A1.

The player (``abr.eval.simulator.player_step``, locked) fetches every segment through ``abandon.fetch_a1``. A
controller that watches its own downloads may replace that rule for its own sessions: ``use(rule)`` swaps the fetch
the player calls for the duration of a ``with`` block, and leaves rule A1 in place for every other controller.
Every rule has fetch_a1's signature and returns its ``Fetch``.

Rules:
* ``fetch_oracle``: a clairvoyant bound, never a candidate. It knows the trace. If continuing the download would
  stall, it abandons at the first check (1 s) and refetches the highest lower rung that arrives within the buffer
  left (the lowest rung if none does, unless continuing stalls less).
* ``fetch_low(multiplier)``: A1's test with the given multiplier, refetching the lowest rung. A1 refetches the highest
  rung that fits the buffer left at 0.9 x the download's average rate so far, which a collapse in the middle of the
  download overstates.
* ``fetch_fit(multiplier, factor, margin_s)``: A1's test with the given multiplier; the refetch is the highest lower
  rung that arrives within the buffer left minus ``margin_s`` at ``factor`` x the slower of the average and the last
  second's rate, else the lowest.
* ``fetch_learned(policy, net, threshold)``: a learned trigger. At every whole second of a download it scores
  ``progress_features`` with a classifier of "continuing this download will stall" (``pipeline/abandonnet9.py``,
  trained on TRAIN with counterfactual labels) and abandons to the lowest rung when the probability exceeds
  ``threshold``. The policy supplies the session's download history (its ``_hist``).
* ``fetch_recent(multiplier, margin_s)``: the test projects the remaining bytes at the last second's rate instead of
  the average since the request, keeping ``margin_s`` of buffer in reserve; the refetch is the highest lower rung that
  arrives within the buffer left at 0.9 x the last second's rate, else the lowest.
"""
from __future__ import annotations

import math
from collections.abc import Callable, Iterator, Sequence
from contextlib import contextmanager
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.data.traces import Trace
from abr.eval import abandon
from abr.eval.abandon import MIN_ELAPSED_S, SAFETY, Fetch, _deliver

FetchRule = Callable[[Trace, float, int, Sequence[float], float, float, float, bool, bool], Fetch]


@contextmanager
def use(rule: FetchRule | None) -> Iterator[None]:
    """Fetch every segment with ``rule`` inside the block (None: rule A1, unchanged)."""
    if rule is None:
        yield
        return
    old = abandon.fetch_a1
    abandon.fetch_a1 = rule                     # player_step imports it at call time
    try:
        yield
    finally:
        abandon.fetch_a1 = old


def fetch_oracle(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
                 buffer_s: float, playing: bool, wrap: bool) -> Fetch:
    """Clairvoyant abandonment (a bound): abandon at 1 s exactly when continuing would stall."""
    end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
    if rung == 0 or not playing or end - t0 <= buffer_s:
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    t1 = t0 + MIN_ELAPSED_S
    left = buffer_s - MIN_ELAPSED_S
    for r in range(rung - 1, -1, -1):
        e2, _, c2 = _deliver(trace, t1, sizes[r], rtt_s, wrap)
        if e2 - t1 <= left or r == 0:
            if r == 0 and e2 - t1 > left and e2 >= end:
                break                                           # continuing stalls less than the refetch
            return Fetch(r, e2 - t0, e2 - t1, True, MIN_ELAPSED_S, c2)
    return Fetch(rung, end - t0, end - t0, False, 0.0, capped)


def fetch_low(multiplier: float = abandon.ABANDON_MULTIPLIER) -> FetchRule:
    """A1's test (projected time > multiplier x segment and beyond the buffer left), refetching the lowest rung."""
    def rule(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
             buffer_s: float, playing: bool, wrap: bool) -> Fetch:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or not playing:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        k = MIN_ELAPSED_S
        while t0 + k < end:
            _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
            est = got / k
            projected = sizes[rung] / est if est > 1e-9 else float("inf")
            if projected > multiplier * seg_s and projected - k > buffer_s - k:
                t1 = t0 + k
                end2, _, capped2 = _deliver(trace, t1, sizes[0], rtt_s, wrap)
                return Fetch(0, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    return rule


def fetch_recent(multiplier: float = 1.0, margin_s: float = 1.0) -> FetchRule:
    """Abandon when the remaining bytes at the last second's rate would outlast the buffer left minus a margin."""
    def rule(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
             buffer_s: float, playing: bool, wrap: bool) -> Fetch:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or not playing:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        k, prev = MIN_ELAPSED_S, 0.0
        while t0 + k < end:
            _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
            recent = got - prev if k > MIN_ELAPSED_S else got / k        # kbit in the last second
            prev = got
            remaining_s = (sizes[rung] - got) / recent if recent > 1e-9 else float("inf")
            left = buffer_s - k
            if k + remaining_s > multiplier * seg_s and remaining_s > left - margin_s:
                t1, new = t0 + k, 0
                for r in range(rung - 1, 0, -1):
                    if recent > 1e-9 and sizes[r] / (SAFETY * recent) <= max(0.0, left):
                        new = r
                        break
                end2, _, capped2 = _deliver(trace, t1, sizes[new], rtt_s, wrap)
                return Fetch(new, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    return rule


def fetch_fit(multiplier: float = 1.0, factor: float = 0.5, margin_s: float = 1.0) -> FetchRule:
    """A1's test with ``multiplier``; refetch the highest rung that fits at a conservative rate."""
    def rule(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
             buffer_s: float, playing: bool, wrap: bool) -> Fetch:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or not playing:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        k, prev = MIN_ELAPSED_S, 0.0
        while t0 + k < end:
            _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
            est = got / k
            recent = got - prev if k > MIN_ELAPSED_S else est
            prev = got
            projected = sizes[rung] / est if est > 1e-9 else float("inf")
            left = buffer_s - k
            if projected > multiplier * seg_s and projected - k > left:
                t1, new = t0 + k, 0
                rate = factor * min(est, recent)
                for r in range(rung - 1, 0, -1):
                    if rate > 1e-9 and sizes[r] / rate <= left - margin_s:
                        new = r
                        break
                end2, _, capped2 = _deliver(trace, t1, sizes[new], rtt_s, wrap)
                return Fetch(new, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    return rule


def fetch_oracle_trigger(factor: float = 0.5, margin_s: float = 1.0) -> FetchRule:
    """A bound on triggers: a clairvoyant trigger with a realistic refetch.

    It abandons at 1 s exactly when continuing would stall, then refetches as ``fetch_fit`` does, from the first
    second's observed rate only.
    """
    def rule(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
             buffer_s: float, playing: bool, wrap: bool) -> Fetch:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or not playing or end - t0 <= buffer_s:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        k = MIN_ELAPSED_S
        _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
        left, rate, new = buffer_s - k, factor * got / k, 0
        for r in range(rung - 1, 0, -1):
            if rate > 1e-9 and sizes[r] / rate <= left - margin_s:
                new = r
                break
        t1 = t0 + k
        end2, _, capped2 = _deliver(trace, t1, sizes[new], rtt_s, wrap)
        return Fetch(new, end2 - t0, end2 - t1, True, k, capped2)
    return rule


N_PROGRESS = 11                     # progress features before the session context


def progress_features(k: float, got: float, prev: float, size: float, buffer_s: float, seg_s: float, rung: int,
                      n_rungs: int, ctx: NDArray[Any], lvl: float, rtt_ms: float) -> NDArray[np.float32]:
    """Inputs of the learned trigger at second ``k`` of a download (every one observed by then).

    The elapsed time, the start buffer and the buffer left (/10 s), the segment's size relative to the level, the rung,
    the share delivered, the average and the last second's rate relative to the level (log), the projected stall at
    each of those rates (s, clipped to +-30, /10), the last RTT (/100 ms); then features6 with the session context.
    """
    avg = got / k
    recent = got - prev if k > MIN_ELAPSED_S else avg
    left = buffer_s - k

    def stall_at(rate: float) -> float:
        return max(-30.0, min(30.0, (size - got) / max(rate, 1e-3) - left)) / 10.0

    head = [k / 10.0, buffer_s / 10.0, left / 10.0, math.log(max(size, 1.0) / (lvl * seg_s)), rung / (n_rungs - 1),
            got / size, math.log(max(avg, 1.0) / lvl), math.log(max(recent, 1.0) / lvl), stall_at(avg),
            stall_at(recent), rtt_ms / 100.0]
    return np.concatenate([np.asarray(head, dtype=np.float32), np.asarray(ctx, dtype=np.float32)])


N_RATES = 6                         # per-second rates of the download in progress_features2


def progress_features2(k: float, got: float, rates: Sequence[float], size: float, low_size: float, buffer_s: float,
                       seg_s: float, rung: int, n_rungs: int, ctx: NDArray[Any], lvl: float, rtt_ms: float
                       ) -> NDArray[np.float32]:
    """``progress_features`` (with the last second's rate from ``rates``) and 8 more inputs.

    The kbit delivered in each of the first N_RATES seconds of the download relative to the level (log; 0 for the
    seconds not yet reached), the slowest second so far (log, relative), and the time the lowest rung would take at the
    last second's rate minus the buffer left (s, clipped to +-30, /10).
    """
    prev = got - rates[-1] if len(rates) > 1 else 0.0
    base = progress_features(k, got, prev, size, buffer_s, seg_s, rung, n_rungs, ctx, lvl, rtt_ms)
    per_s = [math.log(max(r, 1.0) / lvl) for r in rates[:N_RATES]] + [0.0] * max(0, N_RATES - len(rates))
    slowest = math.log(max(min(rates), 1.0) / lvl)
    low = max(-30.0, min(30.0, low_size / max(rates[-1], 1e-3) - (buffer_s - k))) / 10.0
    extra = np.asarray(per_s + [slowest, low], dtype=np.float32)
    return np.concatenate([base[:N_PROGRESS], extra, base[N_PROGRESS:]])


def session_context(policy: Any) -> tuple[NDArray[Any], float, float]:
    """(features6 with context, level, last RTT ms) of the policy's session history at this download."""
    from abr.policy.rcabr6 import features6
    h = policy._hist
    ctx, lvl = features6(h.sizes_kbit, h.dls_s, h.rtts_ms, context=True)
    return ctx, lvl, (h.rtts_ms[-1] if h.rtts_ms else 50.0)


def fetch_learned(policy: Any, net: Any, threshold: float, fallback: float = 0.0, margin_s: float = 0.5,
                  fit_factor: float = 0.0, fit_margin_s: float = 0.0) -> FetchRule:
    """Abandon to the lowest rung when the learned trigger's probability exceeds ``threshold``.

    ``fallback`` 1: where the trigger stays silent, rule A1's own test and refetch still apply; 2: A1's test with the
    lowest-rung refetch; 3: a steady-rate check with the lowest-rung refetch (from the second check on, when the last
    two seconds' rates are within 20% of each other and finishing at the last second's rate would stall by more than
    ``margin_s``, default 0.5 s); 4: a guarded projection with the lowest-rung refetch: when the last two seconds'
    rates agree within 20%, abandon if finishing at the last second's rate would stall more than refetching the lowest
    rung at that rate (after the request's RTT) by over ``margin_s``; and every abandonment, the trigger's included,
    must be useful: bytes have arrived and the rest of the download takes longer at that rate than the refetch; 5: as 4,
    with the last second's rate measured over the time since the first byte (the request's RTT), not the whole second;
    0: no fallback.

    ``fit_factor`` > 0 (fallbacks 5 and 6): the refetch is the highest lower rung that arrives, after the RTT, within
    the buffer left minus ``fit_margin_s`` at ``fit_factor`` x a rate: for 5 the slower of the last second's rate and
    the average since the first byte, for 6 (otherwise as 5) the slowest second of the download since the first byte;
    the lowest rung if none does.
    """
    def rule(trace: Trace, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float,
             buffer_s: float, playing: bool, wrap: bool) -> Fetch:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or not playing:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        ctx, lvl, rtt_ms = session_context(policy)
        v2 = len(net.mu) > N_PROGRESS + len(ctx)                 # the input width says which features
        k, prev, rates, slowest = MIN_ELAPSED_S, 0.0, [], float("inf")
        while t0 + k < end:
            _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
            rates.append(got - prev)
            if v2:
                x = progress_features2(k, got, rates, sizes[rung], sizes[0], buffer_s, seg_s, rung, len(sizes), ctx,
                                       lvl, rtt_ms)
            else:
                x = progress_features(k, got, prev, sizes[rung], buffer_s, seg_s, rung, len(sizes), ctx, lvl, rtt_ms)
            prev = got
            est = got / k
            projected = sizes[rung] / est if est > 1e-9 else float("inf")
            a1_fires = fallback in (1, 2) and projected > abandon.ABANDON_MULTIPLIER * seg_s and \
                projected - k > buffer_s - k
            steady = len(rates) >= 2 and min(rates[-2:]) >= 0.8 * max(rates[-2:]) > 0.0
            if fallback == 3 and steady:
                a1_fires = (sizes[rung] - got) / rates[-1] - (buffer_s - k) > margin_s
            if fallback in (4, 5, 6):
                rate = rates[-1] if rates[-1] > 0.0 else got / k
                if fallback in (5, 6):
                    rate = rates[-1] / max(1e-3, min(1.0, k - rtt_s))                # since the first byte
                    slowest = min(slowest, rate) if got > 0.0 else slowest
                if got <= 0.0 or sizes[rung] - got <= sizes[0] + rate * rtt_s:      # abandoning cannot help
                    k += 1.0
                    continue
                if steady:
                    left = buffer_s - k
                    a1_fires = (sizes[rung] - got) / rate - left > max(0.0, rtt_s + sizes[0] / rate - left) + margin_s
            if a1_fires or float(net.prob(x[None, :])[0]) > threshold:
                t1, new = t0 + k, 0
                if a1_fires and fallback == 1:                  # A1's own refetch
                    for r in range(rung - 1, 0, -1):
                        if est > 1e-9 and sizes[r] / (SAFETY * est) <= max(0.0, buffer_s - k):
                            new = r
                            break
                if fit_factor > 0.0 and fallback in (5, 6):
                    slow = fit_factor * (slowest if fallback == 6 else min(rate, got / max(1e-3, k - rtt_s)))
                    for r in range(rung - 1, 0, -1):
                        if slow > 0.0 and rtt_s + sizes[r] / slow <= buffer_s - k - fit_margin_s:
                            new = r
                            break
                end2, _, capped2 = _deliver(trace, t1, sizes[new], rtt_s, wrap)
                return Fetch(new, end2 - t0, end2 - t1, True, k, capped2)
            k += 1.0
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
    return rule


RULES: dict[str, Callable[..., FetchRule]] = {"oracle": lambda: fetch_oracle, "low": fetch_low, "fit": fetch_fit,
                                              "recent": fetch_recent, "otrig": fetch_oracle_trigger}
