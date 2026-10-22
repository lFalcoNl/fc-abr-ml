"""RC-ABR 9: the final candidate's settings of RC-ABR 8, written out alone; it must decide exactly as RC-ABR 8."""
from __future__ import annotations

from dataclasses import replace
from typing import Any

import numpy as np
import pytest

from abr.config import Config
from abr.policy.base import State
from abr.policy.rcabr6 import TAUS6, RCABR6Config
from abr.policy.rcabr8 import RCABR8
from abr.policy.rcabr9 import FINAL, RCABR9, RCABR9Config
from abr.policy.stallnet import stall_inputs
from abr.policy.ttp_mpc import N_BINS, N_FEAT, TTPNet

LAD = Config().ladder
GRID = np.asarray([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48], dtype=np.float64)
TAIL_S = 12.7


def _nets() -> list[TTPNet]:
    """Transmission-time predictors whose bins depend on the segment size (the last input)."""
    rng = np.random.default_rng(0)
    w = [rng.normal(0, 0.3, (N_FEAT, 4)).astype(np.float32), rng.normal(0, 1.0, (4, N_BINS)).astype(np.float32)]
    b = [np.zeros(4, np.float32), np.zeros(N_BINS, np.float32)]
    return [TTPNet(np.zeros(N_FEAT, np.float32), np.full(N_FEAT, 10.0, np.float32), w, b) for _ in range(3)]


def _fc(feats: np.ndarray) -> np.ndarray:
    """Quantiles of capacity from 0.3x to 1.6x the level, moved by the last goodput ratio (the first feature)."""
    return np.tile(np.log(np.linspace(0.3, 1.6, len(TAUS6)))[:, None], (1, len(GRID))) + 0.3 * feats[7]


class FakeStallNet:
    """Stall probability rising with the rung's size relative to the level and falling with the start buffer."""

    def prob(self, x: np.ndarray) -> np.ndarray:
        return 1.0 / (1.0 + np.exp(-(6.0 * x[:, 29] - 8.0 * x[:, 28] + 2.0)))


def _state(buffer_s: float, last_dl_s: float, last_rung: int = 4) -> State:
    ahead = tuple(tuple(r * LAD.segment_duration_s * (1.0 + 0.05 * k) for r in LAD.bitrates_kbps) for k in range(8))
    return State(buffer_s=buffer_s, last_rung=last_rung, throughput_kbps=8000.0,
                 throughput_history_kbps=(8000.0,) * 5, rtt_ms=40.0, lcb_kbps=0.0, playing=True,
                 size_history_kbit=(24000.0,) * 5, download_history_s=(3.0,) * 4 + (last_dl_s,),
                 sizes_ahead_kbit=ahead)


# each download is shorter than the buffer the previous state started it with, except the sixth (12 s > 11 s)
SESSION = [_state(2.0, 1.0, 0), _state(5.0, 1.5, 2), _state(9.0, 2.5, 4), _state(11.0, 3.0, 5), _state(14.0, 4.5, 5),
           _state(3.0, 12.0, 5), _state(6.0, 2.0, 3), _state(10.0, 4.0, 4)]


def _pair(cfg: RCABR9Config = FINAL) -> tuple[RCABR8, RCABR9]:
    clf, nets = FakeStallNet(), _nets()

    def sn(sizes: Any, dls: Any, rtts: Any, state: State) -> Any:
        return clf.prob(stall_inputs(sizes, dls, rtts, state.buffer_s, state.sizes_ahead_kbit, LAD))

    old = RCABR8(_fc, LAD, RCABR6Config(horizon=cfg.horizon, risk_tau=cfg.risk_tau, planner="dp", context=True,
                                        stall_weight=cfg.stall_weight, ttp_mix=cfg.ttp_mix), grid=GRID,
                 ttp_nets=nets, tail_s=TAIL_S, stall_net=sn, stall_cap=cfg.stall_cap, max_dl_ratio=cfg.max_dl_ratio,
                 stall_weight_after=cfg.stall_weight_after, stall_cap_after=cfg.stall_cap_after)
    return old, RCABR9(_fc, LAD, nets, TAIL_S, clf, cfg, grid=GRID)


@pytest.mark.parametrize("cfg", [FINAL, RCABR9Config(horizon=5, stall_cap=0.3, stall_cap_after=0.05, max_dl_ratio=0.8),
                                 RCABR9Config(horizon=8, stall_weight=24.0, stall_weight_after=24.0, ttp_mix=0.5)])
def test_rcabr9_scores_equal_rcabr8_with_the_same_settings(cfg: RCABR9Config) -> None:
    """Over a session with a stall, every rung's score is bit-identical (the forbidden ones -inf in both)."""
    old, new = _pair(cfg)
    old.reset()
    new.reset()
    for k, st in enumerate(SESSION):
        a, b = old.scores(st), new.scores(st)
        assert a is not None and b is not None
        assert np.array_equal(a, b)
        assert old._stalled == new._stalled == (k >= 5)


def test_the_filters_bite_in_the_equivalence_session() -> None:
    """The session exercises every filter: some rung above the lowest is forbidden and some is allowed."""
    _, new = _pair(RCABR9Config(horizon=5, stall_cap=0.3, stall_cap_after=0.05, max_dl_ratio=0.8))
    new.reset()
    forbidden = allowed = 0
    for st in SESSION:
        sc = new.scores(st)
        assert sc is not None and np.isfinite(sc[0])
        forbidden += int(np.isinf(sc[1:]).sum())
        allowed += int(np.isfinite(sc[1:]).sum())
    assert forbidden > 0 and allowed > 0


def test_a_stall_tightens_the_cap_and_the_stall_price_for_the_session() -> None:
    cfg = RCABR9Config(horizon=5, stall_cap=0.3, stall_cap_after=0.05)
    _, pol = _pair(cfg)
    pol.reset()
    for st in SESSION[:5]:
        pol.decide(st)
    assert not pol._stalled
    before = pol.scores(_state(6.0, 2.0, 3))
    pol.reset()
    for st in SESSION[:6]:
        pol.decide(st)
    assert pol._stalled
    after = pol.scores(_state(6.0, 2.0, 3))
    assert before is not None and after is not None
    assert np.isfinite(after).sum() <= np.isfinite(before).sum() and not np.array_equal(before, after)
    pol.reset()
    assert not pol._stalled


def test_startup_plays_the_lowest_rung() -> None:
    _, pol = _pair()
    pol.reset()
    startup = replace(SESSION[0], playing=False)
    assert pol.scores(startup) is None and pol.decide(startup) == 0


@pytest.mark.parametrize("bad", [{"stall_cap_after": 0.01, "stall_cap": 0.002}, {"stall_weight_after": 10.0},
                                 {"ttp_mix": 0.0}, {"risk_tau": 0.5e-2}, {"max_dl_ratio": 0.0}])
def test_invalid_settings_are_refused(bad: dict[str, float]) -> None:
    with pytest.raises(ValueError):
        RCABR9Config(**bad)


def test_a_cautious_start_uses_the_cautious_settings_for_the_first_decisions_only() -> None:
    """With cautious_start = 2 the first two playback decisions score as after a stall, the third as normal."""
    base = RCABR9Config(horizon=5, stall_cap=0.3, stall_cap_after=0.05)
    _, plain = _pair(base)
    _, careful = _pair(RCABR9Config(horizon=5, stall_cap=0.3, stall_cap_after=0.05, cautious_start=2))
    _, stalled = _pair(RCABR9Config(horizon=5, stall_cap=0.05, stall_cap_after=0.05, stall_weight=1000.0))
    for pol in (plain, careful, stalled):
        pol.reset()
    for k, st in enumerate(SESSION[:3]):
        a, b, c = plain.scores(st), careful.scores(st), stalled.scores(st)
        assert a is not None and b is not None and c is not None
        if k < 2:
            assert np.array_equal(b, c) and careful._cautious
        else:
            assert np.array_equal(a, b) and not careful._cautious


def test_a_higher_switch_weight_prices_moving_away_from_the_last_rung() -> None:
    """With a one-segment plan, weight 2 lowers each rung's score by exactly its change from the last rung.

    Weight 1 is the metric's own price (the default, as RC-ABR 8).
    """
    _, w1 = _pair(RCABR9Config(horizon=1, stall_cap=1.0, stall_cap_after=1.0, max_dl_ratio=100.0))
    _, w2 = _pair(RCABR9Config(horizon=1, stall_cap=1.0, stall_cap_after=1.0, max_dl_ratio=100.0, switch_weight=2.0))
    st = SESSION[2]
    for pol in (w1, w2):
        pol.reset()
        for s in SESSION[:2]:
            pol.decide(s)
    a, b = w1.scores(st), w2.scores(st)
    assert a is not None and b is not None
    q = np.asarray(LAD.bitrates_kbps) / 1000.0
    moved = np.abs(q - q[st.last_rung])
    ok = np.isfinite(a) & np.isfinite(b)
    assert np.allclose((a - b)[ok], moved[ok])


def test_a_stall_price_lowers_each_rung_by_its_priced_stall_probability() -> None:
    """With no cap (1.0), a price k subtracts k x the classifier's probability from each rung's score."""
    cfg = RCABR9Config(horizon=5, stall_cap=1.0, stall_cap_after=1.0, max_dl_ratio=100.0)
    _, free = _pair(cfg)
    _, priced = _pair(RCABR9Config(horizon=5, stall_cap=1.0, stall_cap_after=1.0, max_dl_ratio=100.0, stall_price=50.0))
    for pol in (free, priced):
        pol.reset()
    st = SESSION[0]
    a, b = free.scores(st), priced.scores(st)
    assert a is not None and b is not None
    sizes, dls, rtts = free._hist.sizes_kbit, free._hist.dls_s, free._hist.rtts_ms
    p = FakeStallNet().prob(stall_inputs(sizes, dls, rtts, st.buffer_s, st.sizes_ahead_kbit, LAD))
    ok = np.isfinite(a)
    assert np.allclose(a[ok] - b[ok], 50.0 * p[ok]) and p.max() > p.min()
