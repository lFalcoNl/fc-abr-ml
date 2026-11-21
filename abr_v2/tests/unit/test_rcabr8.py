"""RC-ABR 8 (PREREG8 Part B): without its new settings it plans exactly as RC-ABR 6; the open bin's price moves."""
from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.policy.base import State
from abr.policy.rcabr6 import TAUS6, RCABR6, RCABR6Config
from abr.policy.rcabr8 import RCABR8
from abr.policy.ttp_mpc import N_BINS, N_FEAT, TTPNet

LAD = Config().ladder
NR = LAD.n_rungs
GRID = np.asarray([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48], dtype=np.float64)


def _nets(last_bin_logit: float) -> list[TTPNet]:
    """Predictors that put most mass on the open last bin for every input."""
    w = [np.zeros((N_FEAT, 4), np.float32), np.zeros((4, N_BINS), np.float32)]
    b = [np.zeros(4, np.float32), np.zeros(N_BINS, np.float32)]
    b[1][-1] = last_bin_logit
    return [TTPNet(np.zeros(N_FEAT, np.float32), np.ones(N_FEAT, np.float32), w, b) for _ in range(3)]


def _fc(feats: np.ndarray) -> np.ndarray:
    return np.tile(np.log(np.linspace(0.5, 1.5, len(TAUS6)))[:, None], (1, len(GRID)))


def _state(buffer_s: float) -> State:
    ahead = tuple(tuple(r * LAD.segment_duration_s for r in LAD.bitrates_kbps) for _ in range(8))
    return State(buffer_s=buffer_s, last_rung=4, throughput_kbps=8000.0, throughput_history_kbps=(8000.0,) * 5,
                 rtt_ms=40.0, lcb_kbps=0.0, playing=True, size_history_kbit=(24000.0,) * 5,
                 download_history_s=(3.0,) * 5, sizes_ahead_kbit=ahead)


def _q(pol: RCABR6, st: State) -> np.ndarray:
    pol.reset()
    pol.decide(st)
    rates = np.exp(np.sort(_fc(np.zeros(1)), axis=0)) * 8000.0
    return pol._dp_mix(rates, st, np.asarray(st.sizes_ahead_kbit), [40.0] * 5)


CFG = RCABR6Config(horizon=3, planner="dp", ttp_mix=0.5)


def test_without_tail_rcabr8_plans_as_rcabr6() -> None:
    st = _state(9.0)
    nets = _nets(3.0)
    a = _q(RCABR6(_fc, LAD, CFG, grid=GRID, ttp_nets=nets), st)
    b = _q(RCABR8(_fc, LAD, CFG, grid=GRID, ttp_nets=nets), st)
    assert np.allclose(a, b)


def test_tail_prices_the_open_bin_at_its_mean() -> None:
    """With most predicted mass on the >= 10 s bin, a 20 s tail costs more than the 11 s default, in every rung."""
    st = _state(9.0)
    nets = _nets(6.0)
    a = _q(RCABR8(_fc, LAD, CFG, grid=GRID, ttp_nets=nets), st)
    b = _q(RCABR8(_fc, LAD, CFG, grid=GRID, ttp_nets=nets, tail_s=20.0), st)
    assert np.all(b < a - 1.0)


def test_without_max_risk_rcabr8_decides_as_rcabr6() -> None:
    nets = _nets(1.0)
    a, b = RCABR6(_fc, LAD, CFG, grid=GRID, ttp_nets=nets), RCABR8(_fc, LAD, CFG, grid=GRID, ttp_nets=nets)
    for buf in (2.0, 5.0, 8.0, 11.0, 14.0):
        a.reset()
        b.reset()
        assert a.decide(_state(buf)) == b.decide(_state(buf))


def test_max_risk_caps_the_rung_by_the_first_download_risk() -> None:
    """At a 5 s buffer the 16 Mb/s rung (64 Mbit at 4-12 Mb/s) is likely to outlast the buffer: capped below it."""
    st = _state(5.0)
    cfg = RCABR6Config(horizon=3, planner="dp", risk_tau=0.99)
    free = RCABR8(_fc, LAD, cfg, grid=GRID)
    capped = RCABR8(_fc, LAD, cfg, grid=GRID, max_risk=0.01)
    free.reset()
    capped.reset()
    r_free, r = free.decide(st), capped.decide(st)
    p = capped.first_risk(np.sort(_fc(np.zeros(1)), axis=0), capped._lvl, st, [40.0] * 5)
    assert p[r_free] > 0.01 and p[r] <= 0.01 and r < r_free


def test_a1_plan_equals_the_plain_dp_when_nothing_would_be_abandoned() -> None:
    """Fast link (capacity atoms 4-12 Mb/s x 4, every download < 7.2 s) and TTP mass on short bins: same values."""
    nets = _nets(-20.0)
    nets_short = []
    for n in nets:
        b1 = n.b[1].copy()
        b1[:] = -20.0
        b1[2] = 5.0                                     # all TTP mass on the 1.0-1.5 s bin
        nets_short.append(TTPNet(n.mu, n.sd, n.w, [n.b[0], b1]))
    st = _state(9.0)
    fast = lambda feats: _fc(feats) + np.log(4.0)       # noqa: E731
    plain = RCABR8(fast, LAD, CFG, grid=GRID, ttp_nets=nets_short)
    a1 = RCABR8(fast, LAD, CFG, grid=GRID, ttp_nets=nets_short, a1_plan=True)
    rates = np.exp(np.sort(fast(np.zeros(1)), axis=0)) * 8000.0
    ahead = np.asarray(st.sizes_ahead_kbit)
    for pol in (plain, a1):
        pol.reset()
        pol.decide(st)
    assert np.allclose(plain._dp_mix(rates, st, ahead, [40.0] * 5), a1._dp_a1(rates, st, ahead, [40.0] * 5))


def test_a1_plan_prices_an_abandoned_download_as_a_refetch() -> None:
    """With TTP mass on the open bin, the top rung's stall under A1 is a refetch, not a 20 s download: valued higher.
    (Every first rung's value moves, because the later segments of the plan are priced under A1 too.)"""
    nets = _nets(8.0)
    st = _state(9.0)
    plain = RCABR8(_fc, LAD, CFG, grid=GRID, ttp_nets=nets, tail_s=20.0)
    a1 = RCABR8(_fc, LAD, CFG, grid=GRID, ttp_nets=nets, tail_s=20.0, a1_plan=True)
    rates = np.exp(np.sort(_fc(np.zeros(1)), axis=0)) * 8000.0
    ahead = np.asarray(st.sizes_ahead_kbit)
    for pol in (plain, a1):
        pol.reset()
        pol.decide(st)
    v_plain, v_a1 = plain._dp_mix(rates, st, ahead, [40.0] * 5), a1._dp_a1(rates, st, ahead, [40.0] * 5)
    assert v_a1[-1] > v_plain[-1] + 1.0


def test_collapse_hazard_costs_long_transfers_more() -> None:
    """The collapse branch lowers every rung's value, the top rung (longest transfer) by more than the lowest."""
    nets = _nets(-5.0)
    st = _state(9.0)
    plain = RCABR8(_fc, LAD, CFG, grid=GRID, ttp_nets=nets)
    hazard = RCABR8(_fc, LAD, CFG, grid=GRID, ttp_nets=nets, collapse_rate=0.05, collapse_frac=0.25)
    rates = np.exp(np.sort(_fc(np.zeros(1)), axis=0)) * 8000.0
    ahead = np.asarray(st.sizes_ahead_kbit)
    for pol in (plain, hazard):
        pol.reset()
        pol.decide(st)
    v0, v1 = plain._dp_mix(rates, st, ahead, [40.0] * 5), hazard._dp_mix(rates, st, ahead, [40.0] * 5)
    drop = v0 - v1
    assert np.all(drop >= -1e-9) and drop[-1] > drop[0] + 1.0


def test_stall_weight_after_switches_on_an_observed_stall() -> None:
    """The weight stays until a download outlasts the buffer it started with, then switches for the session."""
    pol = RCABR8(_fc, LAD, CFG, grid=GRID, ttp_nets=_nets(1.0), stall_weight_after=500.0)
    pol.reset()
    pol.decide(_state(9.0))                              # requested at a 9 s start buffer
    assert pol._mu_now == CFG.stall_weight
    ahead = _state(9.0).sizes_ahead_kbit
    stalled = State(buffer_s=4.0, last_rung=4, throughput_kbps=2000.0, throughput_history_kbps=(8000.0,) * 5 + (2000.0,),
                    rtt_ms=40.0, lcb_kbps=0.0, playing=True, size_history_kbit=(24000.0,) * 6,
                    download_history_s=(3.0,) * 5 + (12.0,), sizes_ahead_kbit=ahead)
    pol.decide(stalled)                                  # the last download took 12 s > 9 s
    assert pol._mu_now == 500.0
    pol.reset()
    assert pol._mu_now == CFG.stall_weight


def test_max_dl_ratio_forbids_rungs_the_link_cannot_sustain() -> None:
    """Median forecast 8 Mb/s: the 10 and 16 Mb/s rungs take longer than a segment, so a 0.9 cap forbids them."""
    cfg = RCABR6Config(horizon=3, planner="dp", risk_tau=0.99)
    pol = RCABR8(_fc, LAD, cfg, grid=GRID, max_dl_ratio=0.9)
    pol.reset()
    sc = pol.scores(_state(11.0))
    assert sc is not None
    q = np.asarray(LAD.bitrates_kbps)
    assert np.all(np.isinf(sc[q > 8000])) and np.all(np.isfinite(sc[q <= 6000]))


def test_buffer_ratio_shrinks_the_segment_at_a_low_buffer() -> None:
    """At a 5 s buffer a 0.35 ratio allows median downloads up to 1.75 s: the 6 Mb/s rung (3 s at 8 Mb/s) is
    forbidden; at a full buffer (11 s, up to 3.85 s) it is allowed."""
    cfg = RCABR6Config(horizon=3, planner="dp", risk_tau=0.99)
    pol = RCABR8(_fc, LAD, cfg, grid=GRID, buffer_ratio=0.35)
    q = np.asarray(LAD.bitrates_kbps)
    pol.reset()
    low = pol.scores(_state(5.0))
    pol.reset()
    full = pol.scores(_state(14.0))
    assert low is not None and full is not None
    assert np.isinf(low[q == 6000][0]) and np.isfinite(full[q == 6000][0])


def test_a1_plan_refuses_the_collapse_branch_it_would_ignore() -> None:
    import pytest
    with pytest.raises(ValueError):
        RCABR8(_fc, LAD, CFG, grid=GRID, ttp_nets=_nets(1.0), a1_plan=True, collapse_rate=0.05)
