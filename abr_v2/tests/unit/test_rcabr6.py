"""RC-ABR 6: RTT-corrected goodputs, feature alignment, full-range scenario weights, and planner sanity."""
from __future__ import annotations

import math

import numpy as np
import pytest

from abr.config import Config
from abr.policy.base import State
from abr.policy.rcabr6 import (CUM_GRID_S, N_FEAT6, TAUS6, RCABR6, RCABR6Config, features6, scenario_weights,
                               transfer_goodputs)

LAD = Config().ladder


def _state(playing: bool = True, buffer_s: float = 10.0, n_hist: int = 4, rtt_ms: float = 40.0) -> State:
    sizes = tuple(LAD.bitrates_kbps[3] * LAD.segment_duration_s for _ in range(n_hist))
    ahead = tuple(tuple(r * LAD.segment_duration_s for r in LAD.bitrates_kbps) for _ in range(8))
    return State(buffer_s=buffer_s, last_rung=3, throughput_kbps=5000.0, throughput_history_kbps=(5000.0,) * n_hist,
                 rtt_ms=rtt_ms, lcb_kbps=0.0, playing=playing, size_history_kbit=sizes,
                 download_history_s=(1.0,) * n_hist, sizes_ahead_kbit=ahead)


def _flat(level_ratio: float) -> object:
    """A forecaster that predicts a constant capacity of level_ratio x the reference level at every quantile."""
    return lambda feats: np.full((len(TAUS6), len(CUM_GRID_S)), math.log(level_ratio))


def test_transfer_goodput_removes_the_round_trip() -> None:
    # 800 kbit fetched in 0.13 s with a 50 ms RTT: the transfer took 0.08 s -> 10 Mb/s, not 6.15 Mb/s
    assert transfer_goodputs([800.0], [0.13], [50.0])[0] == pytest.approx(10000.0)
    # the transfer floor: never less than half the download time
    assert transfer_goodputs([800.0], [0.06], [50.0])[0] == pytest.approx(800.0 / 0.03)


def test_features_have_fixed_width_and_level() -> None:
    f, lvl = features6([1000.0] * 3, [0.1] * 3, [0.0] * 3)
    assert f.shape == (N_FEAT6,)
    assert lvl == pytest.approx(10000.0)
    f0, _ = features6([], [], [])
    assert f0.shape == (N_FEAT6,)


def test_scenario_weights_cover_the_whole_distribution() -> None:
    w = scenario_weights()
    assert w.sum() == pytest.approx(1.0)
    assert (w > 0).all()
    assert w[-1] < 0.02            # the top quantile (0.99) carries only the upper 1.5%, not 15% as in RC-ABR 5


@pytest.mark.parametrize("planner", ["paths", "dp"])
def test_lowest_rung_during_startup(planner: str) -> None:
    pol = RCABR6(_flat(100.0), LAD, RCABR6Config(planner=planner))
    pol.reset()
    assert pol.decide(_state(playing=False)) == 0


@pytest.mark.parametrize("planner", ["paths", "dp"])
def test_rung_follows_the_forecast(planner: str) -> None:
    hi = RCABR6(_flat(50.0), LAD, RCABR6Config(planner=planner))       # capacity far above every rung
    lo = RCABR6(_flat(0.02), LAD, RCABR6Config(planner=planner))       # capacity far below the second rung
    hi.reset()
    lo.reset()
    assert hi.decide(_state()) == LAD.n_rungs - 1      # MAX_STEP limits steps within a plan, not the first jump
    assert lo.decide(_state(buffer_s=4.0)) <= 1


def test_config_validation() -> None:
    with pytest.raises(ValueError):
        RCABR6Config(risk_tau=0.0)
    with pytest.raises(ValueError):
        RCABR6Config(horizon=0)


def test_segment_rates_of_a_flat_forecast_are_flat() -> None:
    pol = RCABR6(_flat(1.0), LAD, RCABR6Config(planner="dp"))
    rates = np.full((len(TAUS6), len(CUM_GRID_S)), 5000.0)
    assert np.allclose(pol.segment_rates(rates), 5000.0)


def test_history_accumulates_the_whole_session() -> None:
    from abr.policy.rcabr6 import History
    h = History()
    for k in range(12):
        st = _state(n_hist=min(k + 1, 10), rtt_ms=30.0 + k)
        sizes, dls, rtts = h.observe(st)
    assert len(sizes) == len(dls) == len(rtts) == 12
    assert rtts[0] == 30.0 and rtts[-1] == 41.0


def test_context_features_extend_the_vector() -> None:
    from abr.policy.rcabr6 import N_CONTEXT
    f, _ = features6([1000.0] * 20, [0.1] * 19 + [1.0], [0.0] * 20, context=True)
    assert f.shape == (N_FEAT6 + N_CONTEXT,)
    assert f[-2] == pytest.approx(0.0)          # the newest download is a dip: 0 segments since it
    assert f[-3] == pytest.approx(1 / 20)       # one dip in 20 downloads
