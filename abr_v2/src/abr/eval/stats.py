"""Paired statistics for controller comparison: Wilcoxon + bootstrap CI + effect size + BH-FDR.

Pairing unit is the (scenario, seed) session: the method and a baseline are compared on identical episodes.
Every reported comparison carries a two-sided Wilcoxon signed-rank p-value, a bootstrap CI of the mean
paired difference, and a rank-biserial effect size. Multiple comparisons are corrected across the full
family with Benjamini-Hochberg. This is the rigor the audit's Phase-3 spec requires.
"""

from __future__ import annotations

import random
from collections.abc import Sequence
from dataclasses import dataclass

from scipy import stats


@dataclass(frozen=True)
class Comparison:
    """A paired method-vs-baseline comparison on identical episodes."""

    baseline: str
    n: int
    mean_diff: float          # mean(method - baseline)
    ci_low: float
    ci_high: float
    wilcoxon_p: float
    rank_biserial: float      # effect size in [-1, 1]
    wins: int                 # sessions where method > baseline
    p_adjusted: float = float("nan")  # filled by bh_fdr
    significant: bool = False


def _diffs(method: Sequence[float], baseline: Sequence[float]) -> list[float]:
    if len(method) != len(baseline):
        raise ValueError("paired sequences must have equal length")
    return [m - b for m, b in zip(method, baseline, strict=True)]


def bootstrap_ci_mean_diff(
    method: Sequence[float], baseline: Sequence[float], resamples: int, alpha: float, rng_seed: int = 0
) -> tuple[float, float]:
    """Percentile bootstrap CI of the mean paired difference at level ``alpha`` (two-sided)."""
    d = _diffs(method, baseline)
    n = len(d)
    if n == 0:
        return (0.0, 0.0)
    rng = random.Random(rng_seed)
    means = []
    for _ in range(resamples):
        sample = [d[rng.randrange(n)] for _ in range(n)]
        means.append(sum(sample) / n)
    means.sort()
    lo = means[int((alpha / 2) * resamples)]
    hi = means[min(resamples - 1, int((1 - alpha / 2) * resamples))]
    return (lo, hi)


def rank_biserial(method: Sequence[float], baseline: Sequence[float]) -> float:
    """Matched-pairs rank-biserial correlation, an effect size in [-1, 1] for the signed-rank test."""
    d = [x for x in _diffs(method, baseline) if x != 0.0]
    if not d:
        return 0.0
    ranks = stats.rankdata([abs(x) for x in d])
    r_plus = sum(r for r, x in zip(ranks, d, strict=True) if x > 0)
    r_minus = sum(r for r, x in zip(ranks, d, strict=True) if x < 0)
    total = r_plus + r_minus
    return (r_plus - r_minus) / total if total > 0 else 0.0


def compare(
    method: Sequence[float], baseline: Sequence[float], baseline_name: str,
    resamples: int = 10000, alpha: float = 0.05,
) -> Comparison:
    """Full paired comparison of ``method`` vs ``baseline`` on identical episodes."""
    d = _diffs(method, baseline)
    n = len(d)
    mean_diff = sum(d) / n if n else 0.0
    lo, hi = bootstrap_ci_mean_diff(method, baseline, resamples, alpha)
    if any(x != 0 for x in d):
        try:
            _, p = stats.wilcoxon(list(method), list(baseline), zero_method="wilcox", alternative="two-sided")
        except ValueError:
            p = 1.0
    else:
        p = 1.0
    return Comparison(
        baseline=baseline_name, n=n, mean_diff=mean_diff, ci_low=lo, ci_high=hi,
        wilcoxon_p=float(p), rank_biserial=rank_biserial(method, baseline),
        wins=sum(1 for x in d if x > 0),
    )


def bh_fdr(comparisons: Sequence[Comparison], alpha: float = 0.05) -> list[Comparison]:
    """Benjamini-Hochberg FDR across the full family; returns comparisons with p_adjusted + significant."""
    m = len(comparisons)
    if m == 0:
        return []
    order = sorted(range(m), key=lambda i: comparisons[i].wilcoxon_p)
    adjusted = [0.0] * m
    prev = 1.0
    for rank, idx in enumerate(reversed(order), start=1):
        k = m - rank + 1  # BH rank from largest p down
        adj = min(prev, comparisons[idx].wilcoxon_p * m / k)
        adjusted[idx] = adj
        prev = adj
    out = []
    for i, c in enumerate(comparisons):
        out.append(Comparison(
            baseline=c.baseline, n=c.n, mean_diff=c.mean_diff, ci_low=c.ci_low, ci_high=c.ci_high,
            wilcoxon_p=c.wilcoxon_p, rank_biserial=c.rank_biserial, wins=c.wins,
            p_adjusted=adjusted[i], significant=adjusted[i] < alpha,
        ))
    return out
