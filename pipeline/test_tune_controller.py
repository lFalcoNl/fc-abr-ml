"""Unit tests for tune_controller.py (synthetic data only).

    cd abr_v2 && python -m pytest ../pipeline/test_tune_controller.py -q
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

from metrics3 import DIRECTION, WIN_METRICS  # noqa: E402
from tune_controller import SPACE, T_CAP, CrossEntropy, Param, objective  # noqa: E402


def test_param_clip_respects_bounds_and_integers() -> None:
    p, q = Param("a", 0.0, 1.0), Param("b", 0, 3, integer=True)
    assert p.clip(-1.0) == 0.0 and p.clip(2.0) == 1.0 and p.clip(0.4) == 0.4
    assert q.clip(2.6) == 3 and isinstance(q.clip(1.2), int) and q.clip(9) == 3


def test_cross_entropy_finds_the_optimum_of_a_quadratic() -> None:
    space = (Param("x", -5.0, 5.0), Param("y", -5.0, 5.0))
    opt = CrossEntropy(space, {"x": 4.0, "y": -4.0}, seed=1)
    for _ in range(25):
        pts = opt.ask(16)
        opt.tell([(s, -((s["x"] - 1.0) ** 2 + (s["y"] + 2.0) ** 2)) for s in pts])
    best, _ = opt.best()
    assert abs(best["x"] - 1.0) < 0.3 and abs(best["y"] + 2.0) < 0.3


def test_state_round_trip_resumes_identically() -> None:
    a = CrossEntropy(SPACE, {}, seed=3)
    a.tell([(s, float(i)) for i, s in enumerate(a.ask(6))])
    b = CrossEntropy(SPACE, {}, seed=99)
    b.load(a.state())
    assert a.ask(4) == b.ask(4)


def _rows(shift: float, startup_shift: float = 0.0, n: int = 50, seed: int = 0):  # type: ignore[no-untyped-def]
    rng = np.random.default_rng(seed)
    base = [{m: float(rng.normal(5, 1)) for m in DIRECTION} for _ in range(n)]
    ml = [{m: b[m] + DIRECTION[m] * shift + float(rng.normal(0, 0.1)) for m in DIRECTION} for b in base]
    for r, b in zip(ml, base):
        r["startup_s"] = b["startup_s"] + startup_shift
    return ml, base


def test_objective_caps_at_significance_and_ranks_better_settings_higher() -> None:
    strong, base = _rows(1.0)
    weak, _ = _rows(0.01)
    s_strong, t = objective(strong, base)
    s_weak, _ = objective(weak, base)
    assert np.isclose(s_strong, T_CAP) and all(t[m] > T_CAP for m in WIN_METRICS)
    assert s_strong > s_weak


def test_objective_penalizes_only_a_clearly_worse_startup() -> None:
    ml, base = _rows(1.0, startup_shift=0.0)
    ok, _ = objective(ml, base)
    ml_bad, _ = _rows(1.0, startup_shift=1.0)
    bad, t = objective(ml_bad, base)
    assert t["startup_s"] < -2.0 and bad < ok


def test_softmin_lies_between_min_and_mean_and_favours_balanced_wins() -> None:
    from tune_controller import aggregate
    t = [3.0] * 12 + [-2.0]
    sm = aggregate(t, "softmin", 0.5)
    assert min(t) <= sm <= float(np.mean(t)) and sm < 0.0
    assert np.isclose(aggregate([1.5] * 13, "softmin", 0.5), 1.5)
    assert abs(aggregate(t, "softmin", 0.01) - min(t)) < 0.05
    balanced = [1.0] * 13                        # every metric a modest win
    assert aggregate(balanced, "softmin") > aggregate(t, "softmin")
    assert aggregate(balanced, "mean") < aggregate(t, "mean")
    assert np.isclose(aggregate([5.0] * 13, "softmin"), T_CAP)


def test_qoe_bonus_rewards_quality_beyond_the_significance_cap() -> None:
    strong, base = _rows(1.0)
    stronger = [{**r, "qoe_lin": r["qoe_lin"] + 0.5} for r in strong]
    s0, _ = objective(strong, base, "mean", 0.5, 0.0)
    s1, _ = objective(stronger, base, "mean", 0.5, 0.0)
    b0, _ = objective(strong, base, "mean", 0.5, 0.2)
    b1, _ = objective(stronger, base, "mean", 0.5, 0.2)
    assert np.isclose(s0, s1)                  # both capped: no difference without the bonus
    assert b1 > b0 > s0                        # with the bonus, more quality scores higher
