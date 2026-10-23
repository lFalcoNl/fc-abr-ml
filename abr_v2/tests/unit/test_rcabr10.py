"""RC-ABR 10: RC-ABR 9 plus a no-drain cap on the low rungs only."""
from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.policy.base import State
from abr.policy.rcabr9 import MEDIAN, RCABR9, RCABR9Config
from abr.policy.rcabr10 import RCABR10
from tests.unit.test_rcabr9 import GRID, SESSION, TAIL_S, FakeStallNet, _fc, _nets

LAD = Config().ladder
CFG = RCABR9Config(horizon=5, stall_weight=24.0, stall_weight_after=24.0, stall_cap=1.0, stall_cap_after=1.0,
                   max_dl_ratio=100.0)


def _pair(low_kbps: float, ratio: float) -> tuple[RCABR9, RCABR10]:
    nets, clf = _nets(), FakeStallNet()
    return (RCABR9(_fc, LAD, nets, TAIL_S, clf, CFG, grid=GRID),
            RCABR10(RCABR9(_fc, LAD, nets, TAIL_S, clf, CFG, grid=GRID), low_kbps, ratio))


def test_without_low_rungs_it_scores_as_rcabr9() -> None:
    old, new = _pair(0.0, 1.0)
    old.reset()
    new.reset()
    for st in SESSION:
        assert np.array_equal(old.scores(st), new.scores(st))


def _slow(buffer_s: float, last_rung: int) -> State:
    """A near-outage link: every recent download of ~1 Mbit took ~3.5 s (~0.27 Mb/s)."""
    ahead = tuple(tuple(r * LAD.segment_duration_s for r in LAD.bitrates_kbps) for _ in range(8))
    return State(buffer_s=buffer_s, last_rung=last_rung, throughput_kbps=270.0, throughput_history_kbps=(270.0,) * 5,
                 rtt_ms=40.0, lcb_kbps=0.0, playing=True, size_history_kbit=(940.0,) * 5,
                 download_history_s=(3.5,) * 5, sizes_ahead_kbit=ahead)


def test_it_forbids_exactly_the_low_rungs_that_drain_the_buffer() -> None:
    """On a near-outage link the low rungs whose median download outlasts the segment are forbidden.

    Every other rung keeps RC-ABR 9's score.
    """
    old, new = _pair(1500.0, 1.0)
    caught = 0
    for pol in (old, new):
        pol.reset()
    for _ in range(6):
        st = _slow(11.0, 0)
        a, b = old.scores(st), new.scores(st)
        assert a is not None and b is not None
        median_dl = st.rtt_ms / 1000.0 + np.asarray(st.sizes_ahead_kbit[0]) / new._step_rates[MEDIAN, 0]
        drains = (np.asarray(LAD.bitrates_kbps) <= 1500.0) & (median_dl > LAD.segment_duration_s)
        drains[0] = False
        caught += int(drains.any())
        assert np.all(np.isinf(b[drains])) and np.array_equal(a[~drains], b[~drains])
    assert caught > 0
