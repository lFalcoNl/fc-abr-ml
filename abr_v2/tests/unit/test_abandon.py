"""Abandonment rule A1 (PREREG4 section 3.6)."""
from __future__ import annotations

from abr.data.traces import Trace, TraceSample
from abr.eval.abandon import fetch_a1
from abr.eval.simulator import _download


def _trace(bw: list[float]) -> Trace:
    return Trace(name="t", seed=0, samples=tuple(TraceSample(bandwidth_kbps=b, rtt_ms=50.0, queue_delay_ms=0.0,
                                                             jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                                                 for b in bw))


SIZES = [800.0, 1600.0, 3200.0, 6000.0, 12000.0, 24000.0, 40000.0, 64000.0]     # kbit at 0.2 .. 16 Mb/s x 4 s


def test_fast_link_never_abandons_and_matches_the_plain_download() -> None:
    tr = _trace([50000.0] * 120)
    f = fetch_a1(tr, 0.0, 7, SIZES, 0.05, 4.0, 10.0, True, True)
    assert not f.abandoned and f.rung == 7
    assert abs(f.time_s - _download(tr, 0.0, SIZES[7], 0.05)[0]) < 1e-9


def test_collapse_abandons_to_a_rung_that_fits() -> None:
    tr = _trace([2000.0] * 120)                    # 64 Mbit at 2 Mb/s: 32 s projected, buffer 8 s
    f = fetch_a1(tr, 0.0, 7, SIZES, 0.05, 4.0, 8.0, True, True)
    assert f.abandoned and f.rung < 7
    assert abs(f.wasted_s - 1.0) < 1e-9            # decided at the first check, after 1 s
    assert SIZES[f.rung] / (0.9 * 1900.0) <= 7.0 or f.rung == 0
    assert f.time_s == f.wasted_s + f.final_dl_s


def test_no_abandon_in_startup_or_at_lowest_rung() -> None:
    tr = _trace([300.0] * 600)
    assert not fetch_a1(tr, 0.0, 5, SIZES, 0.05, 4.0, 0.0, False, True).abandoned
    assert not fetch_a1(tr, 0.0, 0, SIZES, 0.05, 4.0, 0.0, True, True).abandoned


def test_slow_but_buffered_download_is_kept() -> None:
    tr = _trace([4000.0] * 120)                    # rung 4 (12 Mbit) takes ~3 s; buffer 14 s: no reason to abandon
    assert not fetch_a1(tr, 0.0, 4, SIZES, 0.05, 4.0, 14.0, True, True).abandoned


def test_simulator_wires_a1_and_off_is_unchanged() -> None:
    import pytest

    from abr.config import LadderConfig
    from abr.eval.simulator import SimConfig, simulate
    from abr.policy.base import State

    class Top:
        name = "top"

        def reset(self) -> None:
            pass

        def decide(self, state: State) -> int:
            return 7

    lad = LadderConfig()
    tr = _trace([40000.0] * 60 + [1500.0] * 60 + [40000.0] * 120)
    off = simulate(Top(), tr, lad, SimConfig(physics="v4"))
    on = simulate(Top(), tr, lad, SimConfig(physics="v4", abandon=True))
    assert off.abandons == 0 and on.abandons >= 1
    assert sum(on.rebuffer_s) < sum(off.rebuffer_s)
    assert min(on.rungs) < 7 == min(off.rungs[1:])
    with pytest.raises(ValueError):
        SimConfig(abandon=True)
