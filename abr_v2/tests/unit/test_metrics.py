"""Unit tests for QoE metrics: scorer parity, mu monotonicity, absolute breakdowns."""

from __future__ import annotations

from abr.config import LadderConfig
from abr.eval.metrics import Session, aggregate_qoe, linear_qoe, rebuffer_ratio

_LAD = LadderConfig()


def _session(rungs: tuple[int, ...], rebuf: tuple[float, ...]) -> Session:
    return Session(rungs=rungs, rebuffer_s=rebuf, ladder=_LAD)


def test_linear_qoe_matches_the_committed_formula_by_hand() -> None:
    # two segments at rungs 5 (6.0) and 7 (16.0), one rebuffer of 0.5 s, mu = 16
    s = _session((5, 7), (0.0, 0.5))
    q = [_LAD.mbps(5), _LAD.mbps(7)]
    mean_q = sum(q) / 2
    smooth = abs(q[1] - q[0]) / 2
    expected = mean_q - 16.0 * 0.5 / 2 - smooth
    assert abs(linear_qoe(s, 16.0).qoe - expected) < 1e-9


def test_qoe_is_monotone_decreasing_in_mu_when_stalls_present() -> None:
    s = _session((5, 5, 5), (0.0, 1.0, 0.0))
    assert linear_qoe(s, 4.3).qoe > linear_qoe(s, 16.0).qoe


def test_qoe_independent_of_mu_when_no_stalls() -> None:
    s = _session((4, 4, 4), (0.0, 0.0, 0.0))
    assert abs(linear_qoe(s, 4.3).qoe - linear_qoe(s, 16.0).qoe) < 1e-9


def test_breakdown_counts_stall_events_and_switches() -> None:
    s = _session((3, 5, 5, 2), (0.0, 0.4, 0.0, 0.9))
    b = linear_qoe(s, 16.0)
    assert b.stall_events == 2
    assert b.switches == 2  # 3->5 and 5->2
    assert abs(b.total_rebuffer_s - 1.3) < 1e-9


def test_rebuffer_ratio_is_between_zero_and_one() -> None:
    s = _session((5, 5, 5), (0.0, 2.0, 0.0))
    r = rebuffer_ratio(s)
    assert 0.0 < r < 1.0


def test_aggregate_qoe_is_the_mean_over_sessions() -> None:
    a = _session((7, 7), (0.0, 0.0))
    b = _session((0, 0), (0.0, 0.0))
    agg = aggregate_qoe([a, b], 16.0)
    assert abs(agg - 0.5 * (linear_qoe(a, 16.0).qoe + linear_qoe(b, 16.0).qoe)) < 1e-9


def test_empty_session_is_zero_not_a_crash() -> None:
    s = _session((), ())
    assert linear_qoe(s, 16.0).qoe == 0.0
    assert rebuffer_ratio(s) == 0.0
