"""The one recording-clustered paired bootstrap of the project (PREREG4 section 6; audit 2026-10-16, P1.1).

Window-level paired differences are resampled by recording (Puffer session): each bootstrap replicate draws
recordings with replacement and takes the window-weighted mean difference. A one-sided test of
H1: mean difference > boundary reports p = (1 + #{replicates <= boundary}) / (B + 1), the bootstrap
CI-inversion p-value, consistent with the reported percentile interval.

A claim that requires EVERY component test to pass is an intersection-union test: it holds at level alpha
when each component is tested at alpha, with no multiplicity adjustment (Berger 1982). Adjusting such a claim
(Bonferroni, BH) only lowers its power. A claim that ANY of several tests passes needs an adjustment and is
not provided here.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

N_BOOT = 10000


@dataclass(frozen=True)
class OneSided:
    """A one-sided clustered bootstrap test of H1: mean(diff) > boundary."""

    mean_diff: float
    boundary: float
    ci_low: float           # two-sided 95% percentile interval of the mean difference
    ci_high: float
    p: float
    n_windows: int
    n_clusters: int

    def passes(self, alpha: float) -> bool:
        """The observed mean beyond the boundary and p below alpha."""
        return bool(self.mean_diff > self.boundary and self.p < alpha)


def replicate_means(diff: Sequence[float] | NDArray[np.float64], clusters: Sequence[str], n_boot: int = N_BOOT,
                    seed: int = 0) -> NDArray[np.float64]:
    """Bootstrap replicates of the window-weighted mean difference, resampling clusters with replacement."""
    d = np.asarray(diff, dtype=np.float64)
    if d.ndim != 1 or len(d) != len(clusters) or len(d) == 0:
        raise ValueError("diff must be a non-empty 1-D array aligned with clusters")
    if not np.all(np.isfinite(d)):
        raise ValueError("diff contains NaN or inf; refusing to test (a metric failed upstream)")
    ids = sorted(set(clusters))
    pos = {c: i for i, c in enumerate(ids)}
    k = np.fromiter((pos[c] for c in clusters), dtype=np.int64, count=len(clusters))
    sums = np.bincount(k, weights=d, minlength=len(ids))
    cnts = np.bincount(k, minlength=len(ids)).astype(np.float64)
    pick = np.random.default_rng(seed).integers(0, len(ids), size=(n_boot, len(ids)))
    out: NDArray[np.float64] = sums[pick].sum(axis=1) / cnts[pick].sum(axis=1)
    return out


def one_sided(diff: Sequence[float] | NDArray[np.float64], clusters: Sequence[str], boundary: float = 0.0,
              n_boot: int = N_BOOT, seed: int = 0) -> OneSided:
    """Test H1: mean(diff) > boundary (diff already oriented so that larger is better)."""
    m = replicate_means(diff, clusters, n_boot, seed)
    lo, hi = np.quantile(m, [0.025, 0.975])
    p = (1 + int(np.sum(m <= boundary))) / (n_boot + 1)
    return OneSided(float(np.mean(np.asarray(diff, dtype=np.float64))), float(boundary), float(lo), float(hi),
                    float(p), len(clusters), len(set(clusters)))


def intersection_union(tests: Mapping[str, OneSided], alpha: float) -> bool:
    """True only if every component test passes at alpha (no adjustment: intersection-union test)."""
    if not tests:
        raise ValueError("an intersection-union claim needs at least one test")
    return all(t.passes(alpha) for t in tests.values())
