"""Finite-sample correctness of the shared split-conformal quantile."""

from __future__ import annotations

import math
import random

import pytest

from abr.policy.conformal import conformal_margin, min_calibration, quantile_index


@pytest.mark.parametrize("delta,expected", [(0.05, 19), (0.1, 9), (0.2, 4), (0.3, 3), (0.5, 1)])
def test_min_calibration_matches_the_representability_condition(delta: float, expected: int) -> None:
    """``min_calibration`` is the smallest n for which the order statistic exists."""
    n = min_calibration(delta)
    assert n == expected
    assert quantile_index(n, delta) is not None
    if n > 1:
        assert quantile_index(n - 1, delta) is None


def test_quantile_index_is_the_textbook_order_statistic() -> None:
    """0-based index equals ceil((n+1)(1-delta)) - 1, not the old ceil(n(1-delta)) - 1."""
    for n in range(4, 60):
        idx = quantile_index(n, 0.2)
        assert idx is not None
        assert idx == math.ceil((n + 1) * 0.8) - 1
        # the previous implementation was one order statistic lower at most n
        old = min(n - 1, math.ceil(0.8 * n) - 1)
        assert idx >= old


def test_index_is_never_out_of_range() -> None:
    """Whenever an index is returned it addresses a real residual."""
    for delta in (0.05, 0.1, 0.2, 0.3):
        for n in range(1, 80):
            idx = quantile_index(n, delta)
            if idx is not None:
                assert 0 <= idx < n


def test_margin_is_not_clamped_at_zero() -> None:
    """A systematically conservative predictor must be allowed to correct upward."""
    residuals = [-500.0] * 10          # predictor always under-predicts
    margin = conformal_margin(residuals, 0.2)
    assert margin is not None and margin < 0.0


def test_margin_is_none_when_uncalibrated() -> None:
    """Below the representability threshold the honest answer is 'no bound yet'."""
    assert conformal_margin([1.0, 2.0, 3.0], 0.2) is None
    assert conformal_margin([1.0, 2.0, 3.0, 4.0], 0.2) is not None


def test_empirical_coverage_reaches_the_target() -> None:
    """Monte Carlo: the corrected index covers at the stated level, the old one does not.

    Exchangeable residuals, split-conformal: P(next residual <= quantile) should be
    at least 1 - delta. This is the property the certificate's premise rests on.
    """
    rng = random.Random(20261002)
    delta, n, trials = 0.2, 20, 20000
    hits_new = hits_old = 0
    for _ in range(trials):
        sample = [rng.gauss(0.0, 1.0) for _ in range(n)]
        nxt = rng.gauss(0.0, 1.0)
        new_margin = conformal_margin(sample, delta)
        assert new_margin is not None
        old_idx = min(n - 1, math.ceil((1.0 - delta) * n) - 1)
        old_margin = sorted(sample)[old_idx]
        hits_new += nxt <= new_margin
        hits_old += nxt <= old_margin
    cov_new, cov_old = hits_new / trials, hits_old / trials
    assert cov_new >= 1.0 - delta, f"corrected index under-covers: {cov_new:.3f}"
    assert cov_old < cov_new, "the corrected index must be at least as conservative as the old one"
