"""The controller's own abandonment rule (abr.eval.abandon9): the swap is scoped, A1 is unchanged outside it."""
from __future__ import annotations

from abr.config import LadderConfig
from abr.data.traces import Trace, TraceSample
from abr.eval import abandon
from abr.eval.abandon import fetch_a1
from abr.eval.abandon9 import fetch_learned, fetch_low, fetch_oracle, fetch_recent, use
from abr.eval.simulator import SimConfig, simulate
from abr.policy.base import State
from abr.policy.rcabr6 import History


def _trace(bw: list[float]) -> Trace:
    return Trace(name="t", seed=0, samples=tuple(TraceSample(bandwidth_kbps=b, rtt_ms=50.0, queue_delay_ms=0.0,
                                                             jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                                                 for b in bw))


SIZES = [800.0, 1600.0, 3200.0, 6000.0, 12000.0, 24000.0, 40000.0, 64000.0]


class Top:
    name = "top"

    def reset(self) -> None:
        pass

    def decide(self, state: State) -> int:
        return 7


COLLAPSES = _trace([40000.0] * 60 + [1500.0] * 60 + [40000.0] * 60 + [800.0] * 30 + [40000.0] * 90)


def test_use_swaps_the_players_fetch_only_inside_the_block() -> None:
    sc = SimConfig(physics="v4", abandon=True)
    lad = LadderConfig()
    before = simulate(Top(), COLLAPSES, lad, sc)
    with use(None):
        assert abandon.fetch_a1 is fetch_a1
        same = simulate(Top(), COLLAPSES, lad, sc)
    with use(fetch_oracle):
        assert abandon.fetch_a1 is fetch_oracle
        oracle = simulate(Top(), COLLAPSES, lad, sc)
    assert abandon.fetch_a1 is fetch_a1
    after = simulate(Top(), COLLAPSES, lad, sc)

    def outcome(s):  # type: ignore[no-untyped-def]
        return s.rungs, s.rebuffer_s, s.download_s, s.abandons

    assert outcome(before) == outcome(same) == outcome(after)
    assert sum(oracle.rebuffer_s) < sum(before.rebuffer_s)


def test_the_oracle_abandons_only_downloads_that_would_stall() -> None:
    fast = _trace([50000.0] * 120)
    assert not fetch_oracle(fast, 0.0, 7, SIZES, 0.05, 4.0, 8.0, True, True).abandoned
    slow = _trace([2000.0] * 120)                  # 64 Mbit at 2 Mb/s: 32 s against 8 s of buffer
    f = fetch_oracle(slow, 0.0, 7, SIZES, 0.05, 4.0, 8.0, True, True)
    assert f.abandoned and f.time_s - 0.0 <= 8.0 + 1e-9 and f.rung >= 1     # 3.2 Mbit at 2 Mb/s fits 7 s


def test_fetch_low_refetches_the_lowest_rung_where_a1_would_abandon() -> None:
    slow = _trace([2000.0] * 120)
    a1 = fetch_a1(slow, 0.0, 7, SIZES, 0.05, 4.0, 8.0, True, True)
    low = fetch_low()(slow, 0.0, 7, SIZES, 0.05, 4.0, 8.0, True, True)
    assert a1.abandoned and low.abandoned and low.rung == 0 and low.wasted_s == a1.wasted_s


def test_fetch_recent_reacts_to_a_collapse_the_average_rate_hides() -> None:
    """A fast first second, then a collapse: the recent rate reacts no later than A1's average-rate test."""
    tr = _trace([60000.0] + [500.0] * 200)
    a1 = fetch_a1(tr, 0.0, 7, SIZES, 0.05, 4.0, 6.0, True, True)
    rec = fetch_recent(1.0, 1.0)(tr, 0.0, 7, SIZES, 0.05, 4.0, 6.0, True, True)
    assert rec.abandoned and (not a1.abandoned or rec.wasted_s < a1.wasted_s or rec.time_s < a1.time_s)


class Session:
    """A policy stub: the learned rule reads only the session's download history."""

    def __init__(self) -> None:
        self._hist = History()
        self._hist.sizes_kbit, self._hist.dls_s, self._hist.rtts_ms = [6000.0] * 4, [1.0] * 4, [50.0] * 4


class Always:
    """A trigger network stub that always (p=1) or never (p=0) fires; its width selects progress_features2."""

    mu = [0.0] * 100

    def __init__(self, p: float) -> None:
        self.p = p

    def prob(self, x):  # type: ignore[no-untyped-def]
        return [self.p] * len(x)


def test_the_guard_waits_for_the_first_byte() -> None:
    """With a 3.5 s RTT a refetch pays the RTT again: fallback 5 abandons only once bytes arrive (4 s), not at 1 s."""
    tr = _trace([2000.0] * 120)
    bare = fetch_learned(Session(), Always(1.0), 0.2)(tr, 0.0, 7, SIZES, 3.5, 4.0, 3.0, True, True)
    guarded = fetch_learned(Session(), Always(1.0), 0.2, 5, 0.0)(tr, 0.0, 7, SIZES, 3.5, 4.0, 3.0, True, True)
    assert bare.abandoned and bare.wasted_s == 1.0
    assert guarded.abandoned and guarded.wasted_s == 4.0


def test_the_guard_finishes_a_download_with_less_left_than_the_lowest_rung() -> None:
    tr = _trace([1000.0] * 120)                    # rung 1: 1600 kbit; 950 arrive in the first second, 650 are left
    bare = fetch_learned(Session(), Always(1.0), 0.2)(tr, 0.0, 1, SIZES, 0.05, 4.0, 1.0, True, True)
    guarded = fetch_learned(Session(), Always(1.0), 0.2, 5, 0.0)(tr, 0.0, 1, SIZES, 0.05, 4.0, 1.0, True, True)
    assert bare.abandoned and not guarded.abandoned and guarded.rung == 1


def test_the_fit_refetch_takes_the_highest_rung_that_fits_the_buffer() -> None:
    """8 Mb/s, 10 s of buffer: abandoning rung 7 at 1 s, half the rate leaves room for rung 5 (6 s) but not 6 (10 s)."""
    dl = (_trace([8000.0] * 120), 0.0, 7, SIZES, 0.05, 4.0, 10.0, True, True)
    low = fetch_learned(Session(), Always(1.0), 0.2, 5, 0.0)(*dl)
    fit = fetch_learned(Session(), Always(1.0), 0.2, 5, 0.0, 0.5, 1.0)(*dl)
    assert low.abandoned and low.rung == 0
    assert fit.abandoned and fit.rung == 5 and fit.wasted_s == 1.0
    silent = fetch_learned(Session(), Always(0.0), 0.2, 5, 0.0, 0.5, 1.0)(*dl)
    assert not silent.abandoned                    # 64 Mbit at 8 Mb/s: 8 s, within the 10 s buffer


class Third(Always):
    """Fires at its third check."""

    def __init__(self) -> None:
        super().__init__(0.0)
        self.n = 0

    def prob(self, x):  # type: ignore[no-untyped-def]
        self.n += 1
        return [1.0 if self.n == 3 else 0.0] * len(x)


def test_fallback_6_sizes_the_refetch_by_the_slowest_second() -> None:
    """1 Mb/s, then 8 Mb/s: at the third check 5 refetches rung 4 (the average), 6 rung 1 (the slow first second)."""
    dl = (_trace([1000.0] + [8000.0] * 120), 0.0, 7, SIZES, 0.05, 4.0, 10.0, True, True)
    avg = fetch_learned(Session(), Third(), 0.2, 5, 0.0, 0.5, 1.0)(*dl)
    slow = fetch_learned(Session(), Third(), 0.2, 6, 0.0, 0.5, 1.0)(*dl)
    assert avg.abandoned and avg.wasted_s == 3.0 and avg.rung == 4
    assert slow.abandoned and slow.wasted_s == 3.0 and slow.rung == 1
