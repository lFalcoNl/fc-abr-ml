"""abr.policy.fugu: the TTP bins, the stochastic-MPC planner on hand-made distributions, determinism."""

from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.policy.base import State
from abr.policy.fugu import BIN_TIME, HORIZON, N_BINS, N_IN, FuguPolicy, features, time_bin


class _SizeOverRate:
    """A stand-in TTP: the chunk takes exactly size / rate seconds (the size is decoded from the feature)."""

    def __init__(self, rate_kbps: float) -> None:
        self.rate = rate_kbps

    def probs(self, x: np.ndarray) -> np.ndarray:
        size = np.exp(x[:, 2 * 8 + 1] * 2.0 + 8.0)                       # undo features(): (log size - 8) / 2
        out = np.zeros((len(x), N_BINS))
        for i, sz in enumerate(size):
            out[i, time_bin(sz / self.rate)] = 1.0
        return out


def _ttp_point_mass(rate_kbps: float) -> _SizeOverRate:
    return _SizeOverRate(rate_kbps)


def test_time_bin_covers_the_range_and_is_monotone() -> None:
    assert time_bin(0.001) == 0 and time_bin(1000.0) == N_BINS - 1
    bins = [time_bin(t) for t in np.geomspace(0.05, 25.0, 40)]
    assert bins == sorted(bins) and BIN_TIME[time_bin(2.0)] > 1.5 and BIN_TIME[time_bin(2.0)] < 2.6


def test_features_shape_and_padding() -> None:
    x = features([(4000.0, 1.0)], 40.0, 8000.0, 2)
    assert x.shape == (N_IN,) and np.all(np.isfinite(x)) and x[-HORIZON + 2] == 1.0
    assert np.array_equal(features([(4000.0, 1.0)] * 8, 40.0, 8000.0, 0)[:16], features([(4000.0, 1.0)], 40.0, 8000.0, 0)[:16])


def _state(buf: float, last: int = 3, tp: float = 6000.0) -> State:
    return State(buffer_s=buf, last_rung=last, throughput_kbps=tp, throughput_history_kbps=(tp,) * 6, rtt_ms=40.0,
                 lcb_kbps=tp * 0.8, playing=True)


def _policy(rate_kbps: float = 6000.0) -> FuguPolicy:
    pol = FuguPolicy(_ttp_point_mass(rate_kbps), Config().ladder)  # type: ignore[arg-type]
    pol._rungs = [3] * 6
    return pol


def test_planner_is_deterministic_and_in_range() -> None:
    a, b = _policy(), _policy()
    ra, rb = a.decide(_state(10.0)), b.decide(_state(10.0))
    assert ra == rb and 0 <= ra < Config().ladder.n_rungs


def test_first_decision_goes_to_the_first_rule_and_history_is_tracked() -> None:
    pol = FuguPolicy(_ttp_point_mass(5000.0), Config().ladder, first_rule=lambda s: 2)  # type: ignore[arg-type]
    first = State(buffer_s=0.0, last_rung=0, throughput_kbps=5000.0, throughput_history_kbps=(), rtt_ms=40.0,
                  lcb_kbps=0.0, playing=False)
    assert pol.decide(first) == 2 and pol._rungs == [2]
    pol.reset()
    assert pol._rungs == []


def test_planner_follows_the_link_rate_and_the_buffer() -> None:
    fast = _policy(60000.0).decide(_state(10.0, last=7))              # a 60 Mb/s link, 10 s buffered: top rung
    slow = _policy(900.0).decide(_state(2.0, last=0))                 # a 0.9 Mb/s link, 2 s buffered: a low rung
    assert fast == 7 and slow <= 2
    assert _policy(6000.0).decide(_state(14.0)) >= _policy(6000.0).decide(_state(2.0))   # more buffer never lowers it
