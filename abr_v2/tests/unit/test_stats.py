"""Unit tests for the paired statistics: CI coverage, effect-size sign, BH-FDR monotonicity."""

from __future__ import annotations

from abr.eval.stats import bh_fdr, bootstrap_ci_mean_diff, compare, rank_biserial


def test_compare_detects_a_clear_positive_shift() -> None:
    baseline = [1.0, 1.1, 0.9, 1.0, 1.05, 0.95, 1.0, 1.02]
    method = [x + 0.5 for x in baseline]  # method uniformly better
    c = compare(method, baseline, "baseline")
    assert c.mean_diff > 0.4
    assert c.wilcoxon_p < 0.05
    assert c.rank_biserial > 0.9  # all pairs favor the method
    assert c.wins == len(baseline)


def test_no_difference_is_not_significant() -> None:
    xs = [1.0, 2.0, 3.0, 4.0, 5.0]
    c = compare(xs, list(xs), "same")
    assert c.wilcoxon_p == 1.0
    assert c.rank_biserial == 0.0


def test_bootstrap_ci_brackets_the_mean_difference() -> None:
    baseline = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
    method = [1.3, 1.2, 1.4, 1.1, 1.3, 1.2]
    lo, hi = bootstrap_ci_mean_diff(method, baseline, resamples=2000, alpha=0.05)
    mean_diff = sum(m - b for m, b in zip(method, baseline)) / len(baseline)
    assert lo <= mean_diff <= hi
    assert lo > 0.0  # clearly positive shift


def test_rank_biserial_sign_flips_with_direction() -> None:
    a = [1.0, 2.0, 3.0, 4.0]
    b = [0.0, 1.0, 2.0, 3.0]  # a > b everywhere
    assert rank_biserial(a, b) == 1.0
    assert rank_biserial(b, a) == -1.0


def test_bh_fdr_adjusted_p_is_at_least_raw_and_monotone() -> None:
    baseline = [1.0, 1.05, 0.95, 1.0, 1.02, 0.98, 1.0, 1.01]
    comparisons = [
        compare([x + 0.5 for x in baseline], baseline, "big"),      # strong effect
        compare([x + 0.02 for x in baseline], baseline, "tiny"),    # weak effect
        compare([x + 0.3 for x in baseline], baseline, "medium"),   # medium effect
    ]
    adjusted = bh_fdr(comparisons, alpha=0.05)
    for raw, adj in zip(comparisons, adjusted):
        assert adj.p_adjusted >= raw.wilcoxon_p - 1e-12
        assert 0.0 <= adj.p_adjusted <= 1.0


def test_bh_fdr_empty_family_is_empty() -> None:
    assert bh_fdr([], alpha=0.05) == []
