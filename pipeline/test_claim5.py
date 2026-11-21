"""Unit tests for claim5.py (synthetic windows)."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

from claim5 import STALL, claim5  # noqa: E402


def _rows(n: int = 600, ml_gain: float = 0.5, stall_gain: float = 0.3, seed_shift: float = 0.0, seed: int = 0):  # type: ignore[no-untyped-def]
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n):
        base = {"qoe_lin": 10 + rng.normal(0, 1), "startup_s": 1.0 + abs(rng.normal(0, 0.1))}
        base.update({m: abs(rng.normal(1.0, 0.5)) for m in STALL})
        m = {"B": base}
        for s in range(5):
            u = {"qoe_lin": base["qoe_lin"] + ml_gain + (seed_shift if s == 4 else 0.0) + rng.normal(0, 0.1),
                 "startup_s": base["startup_s"] - 0.1}
            u.update({k: max(0.0, base[k] - stall_gain + rng.normal(0, 0.05)) for k in STALL})
            m[f"ml_s{s}"] = u
        rows.append({"name": f"puffer/sess{i // 2}#0.{i % 2}", "m": m})
    return rows


def test_claim_passes_for_the_mean_and_every_seed_when_the_ml_dominates() -> None:
    r = claim5(_rows(), ["B"], "superior", 1)
    assert r["PASS"] and set(r["units"]) == {"mean", *[f"ml_s{i}" for i in range(5)]}
    assert all(t["pass"] for t in r["units"]["mean"]["B"]["tests"].values())


def test_one_failing_seed_fails_the_claim_but_not_the_mean() -> None:
    r = claim5(_rows(ml_gain=0.05, seed_shift=-0.6), ["B"], "superior", 1)
    assert not r["units"]["ml_s4"]["PASS"] and not r["PASS"]
    assert r["units"]["ml_s0"]["B"]["tests"]["qoe_lin_sup"]["pass"] is True


def test_superiority_needs_a_gain_but_non_inferiority_tolerates_a_small_loss() -> None:
    rows = _rows(ml_gain=-0.05)
    assert not claim5(rows, ["B"], "superior", 1)["PASS"]
    assert claim5(rows, ["B"], "NI", 1)["PASS"]


def test_a_comparator_that_stalls_less_fails_the_stall_tests() -> None:
    r = claim5(_rows(stall_gain=-0.3), ["B"], "NI", 1)
    assert not r["PASS"] and not r["units"]["mean"]["B"]["tests"]["stalled_sup"]["pass"]


def test_a_tiered_claim_applies_each_comparators_own_qoe_mode() -> None:
    rows = _rows(ml_gain=-0.05)
    for r in rows:                                        # a second comparator the ML beats clearly on QoE
        r["m"]["C"] = {**r["m"]["B"], "qoe_lin": r["m"]["B"]["qoe_lin"] - 1.0}
    ok = claim5(rows, ["B", "C"], {"B": "NI", "C": "superior"}, 1)
    assert ok["PASS"]
    bad = claim5(rows, ["B", "C"], {"B": "superior", "C": "superior"}, 1)
    assert not bad["PASS"] and bad["units"]["mean"]["C"]["pass"] and not bad["units"]["mean"]["B"]["pass"]
