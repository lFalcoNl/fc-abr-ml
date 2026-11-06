"""Step 0 statistic (G4): REPRODUCES iff the 20th percentile of the window-clustered bootstrap of the pooled per-window (R15 - Thr) replay-mean difference is > 0; synthetic only."""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14")]
import r17_step0_analysis as S  # noqa: E402


def test_reproduces_only_with_a_clear_positive_effect():
    rng = np.random.default_rng(3); recs = [f"r{i}" for i in range(10)]
    pos = list(0.01 + rng.normal(0, 0.002, 10)); null = list(rng.normal(0, 0.01, 10))
    assert np.percentile(S.boot_means(pos, recs, 400), 20) > 0
    assert np.percentile(S.boot_means(null, recs, 400), 20) <= 0.005 and np.percentile(S.boot_means([-0.01] * 10, recs, 400), 20) < 0


def test_seeded_and_clustered():
    a = S.boot_means([0.1, 0.2, 0.3, 0.4], ["x", "x", "y", "y"], 200); b = S.boot_means([0.1, 0.2, 0.3, 0.4], ["x", "x", "y", "y"], 200)
    assert (a == b).all() and set(np.round(a, 3)) <= {0.15, 0.25, 0.35}                                          # whole recordings are resampled
