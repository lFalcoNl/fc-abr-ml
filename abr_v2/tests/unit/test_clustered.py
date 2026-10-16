"""Known-answer tests of the canonical clustered bootstrap."""
from __future__ import annotations

import numpy as np
import pytest

from abr.eval.clustered import intersection_union, one_sided, replicate_means


def test_clear_effect_is_significant_and_null_is_not() -> None:
    rng = np.random.default_rng(1)
    cl = [f"r{i}" for i in range(300)]
    assert one_sided(rng.normal(1.0, 1.0, 300), cl).p < 0.001
    t0 = one_sided(rng.normal(0.0, 1.0, 300), cl)
    assert 0.01 < t0.p < 0.99


def test_boundary_shifts_the_test() -> None:
    cl = [f"r{i}" for i in range(200)]
    d = np.random.default_rng(2).normal(-0.05, 0.3, 200)
    assert one_sided(d, cl, boundary=0.0).p > 0.5          # not superior
    assert one_sided(d, cl, boundary=-0.5).p < 0.001        # but non-inferior at a 0.5 margin


def test_clustering_widens_the_interval() -> None:
    rng = np.random.default_rng(3)
    per = rng.normal(0.2, 1.0, 50)
    d = np.repeat(per, 6)                                    # 6 identical windows per recording
    clustered = one_sided(d, [f"r{i // 6}" for i in range(300)])
    naive = one_sided(d, [f"w{i}" for i in range(300)])
    assert (clustered.ci_high - clustered.ci_low) > 2.0 * (naive.ci_high - naive.ci_low)


def test_replicates_are_weighted_by_windows_and_deterministic() -> None:
    d = np.array([1.0, 1.0, 1.0, 0.0])
    cl = ["a", "a", "a", "b"]
    m = replicate_means(d, cl, n_boot=2000, seed=5)
    assert set(np.round(np.unique(m), 6)) <= {0.0, 0.75, 1.0}
    assert np.array_equal(m, replicate_means(d, cl, n_boot=2000, seed=5))


def test_nan_is_refused() -> None:
    with pytest.raises(ValueError):
        one_sided([1.0, float("nan")], ["a", "b"])


def test_intersection_union_needs_every_component() -> None:
    cl = [f"r{i}" for i in range(200)]
    good = one_sided(np.full(200, 1.0) + np.random.default_rng(4).normal(0, 0.1, 200), cl)
    bad = one_sided(np.random.default_rng(5).normal(0, 1, 200), cl)
    assert intersection_union({"a": good, "b": good}, 0.05)
    assert not intersection_union({"a": good, "b": bad}, 0.05)
