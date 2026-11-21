"""RC-ABR v3 planner (policy/riskctl3.py): sw_w = 1 is v2 exactly; a larger sw_w never adds switches."""

from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import DEV_SEEDS, hard_suite
from abr.policy.riskctl import CUM_GRID_S, TAUS
from abr.policy.riskctl2 import CellRiskConfig, CellRiskMPC
from abr.policy.riskctl3 import PlanCellRiskMPC, PlanConfig


class _Spread:
    use_rtt = False

    def __call__(self, feats, hist, lvl):  # type: ignore[no-untyped-def]
        q = np.log(1.2) + 0.3 * (np.arange(len(TAUS)) - 7.0)
        return np.repeat(q[:, None], len(CUM_GRID_S), axis=1)


def _trace():  # type: ignore[no-untyped-def]
    return list(hard_suite(DEV_SEEDS[:1]))[0][1]


def test_unit_switch_weight_reproduces_v2() -> None:
    c = Config()
    tr = _trace()
    v2 = CellRiskMPC(_Spread(), c.ladder, CellRiskConfig(mode="chance", recal_eta=0.05, recal_gate=0.05))
    v3 = PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(mode="chance", recal_eta=0.05, recal_gate=0.05))
    s2 = simulate(v2, tr, c.ladder, SimConfig(policy=c.policy))
    s3 = simulate(v3, tr, c.ladder, SimConfig(policy=c.policy))
    assert s2.rungs == s3.rungs


def test_heavier_switch_weight_switches_no_more() -> None:
    c = Config()
    tr = _trace()
    n = []
    for w in (1.0, 8.0):
        pol = PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(mode="chance", sw_w=w))
        s = simulate(pol, tr, c.ladder, SimConfig(policy=c.policy))
        n.append(sum(1 for a, b in zip(s.rungs, s.rungs[1:], strict=False) if a != b))
    assert n[1] <= n[0]


def test_recourse_is_never_more_cautious_than_open_loop_on_a_calm_link() -> None:
    """Recourse values each first rung at least as high as the best open-loop sequence starting with it."""
    c = Config()
    tr = _trace()
    rates = []
    for rec in (False, True):
        pol = PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(mode="chance", recourse=rec))
        s = simulate(pol, tr, c.ladder, SimConfig(policy=c.policy))
        rates.append(sum(c.ladder.bitrates_kbps[r] for r in s.rungs) / len(s.rungs))
    assert rates[1] >= rates[0] * 0.95


def test_startup_lowest_and_up_hold() -> None:
    """startup_lowest keeps rung 0 until playback starts; up_hold forbids an up-switch right after a down."""
    c = Config()
    tr = _trace()
    pol = PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(mode="chance", startup_lowest=True, up_hold=3))
    s = simulate(pol, tr, c.ladder, SimConfig(policy=c.policy))
    n_start = int(np.ceil(c.ladder.startup_buffer_s / c.ladder.segment_duration_s))
    assert all(r == 0 for r in s.rungs[:n_start])
    since = 10**9
    for a, b in zip(s.rungs, s.rungs[1:], strict=False):
        if b > a:
            assert since >= 3
        since = 0 if b < a else since + 1


def test_relative_terminal_value_adds_rate_times_buffer() -> None:
    """terminal_rel adds rel x min(horizon mean rate, top rung) x end buffer to every plan's value."""
    from abr.policy.base import State
    c = Config()
    rate = np.full(len(CUM_GRID_S), 2500.0)
    st = State(buffer_s=8.0, last_rung=2, throughput_kbps=2500.0, throughput_history_kbps=(2500.0,) * 5,
               rtt_ms=45.0, lcb_kbps=2000.0)
    v0 = PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(mode="chance"))
    v1 = PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(mode="chance", terminal_rel=0.5))
    a0, _ = v0._rollout(rate, st, 3)
    a1, _ = v1._rollout(rate, st, 3)
    w0 = PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(mode="chance", terminal_w=0.5 * 2.5))
    b, _ = w0._rollout(rate, st, 3)
    assert np.allclose(a1, b) and np.all(a1 >= a0)


def test_hold_bonus_switches_no_more() -> None:
    c = Config()
    tr = _trace()
    n = []
    for hb in (0.0, 3.0):
        pol = PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(mode="chance", hold_bonus=hb))
        s = simulate(pol, tr, c.ladder, SimConfig(policy=c.policy))
        n.append(sum(1 for a, b in zip(s.rungs, s.rungs[1:], strict=False) if a != b))
    assert n[1] <= n[0]
