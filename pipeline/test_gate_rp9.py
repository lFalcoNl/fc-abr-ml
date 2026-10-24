"""Tests of the RP9 gate and claim (no sealed data is read).

    cd abr_v2 && python -m pytest ../pipeline/test_gate_rp9.py -q
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "realplayer9"))

import claim_rp9  # noqa: E402
import gate_rp9  # noqa: E402

H = "a" * 64


def _logged() -> dict:
    return {"prereg": "RP9", "event": "logged", "kind": "rp9", "candidate_file_sha256": H}


def test_gate_refuses_without_a_logged_look() -> None:
    with pytest.raises(SystemExit):
        gate_rp9.check_looks([], H)
    with pytest.raises(SystemExit):
        gate_rp9.check_looks([{**_logged(), "candidate_file_sha256": "b" * 64}], H)
    gate_rp9.check_looks([_logged()], H)


def test_gate_refuses_after_a_final_result_but_not_after_an_interim_one() -> None:
    interim = {"prereg": "RP9", "event": "result", "kind": "rp9", "look": 1, "final": False}
    gate_rp9.check_looks([_logged(), interim], H)
    with pytest.raises(SystemExit):
        gate_rp9.check_looks([_logged(), interim, {**interim, "look": 2, "final": True}], H)


def test_nominal_levels_follow_obrien_fleming_spending() -> None:
    """The nominal levels spend one-sided alpha 0.05 at information 1/3, 2/3, 1 (Lan-DeMets O'Brien-Fleming)."""
    from scipy.stats import norm
    t = np.array([1 / 3, 2 / 3, 1.0])
    spend = 2 - 2 * norm.cdf(norm.ppf(1 - 0.05 / 2) / np.sqrt(t))
    rng = np.random.default_rng(1)
    z = np.cumsum(rng.standard_normal((400_000, 3)), axis=1) / np.sqrt([1, 2, 3])
    crossed = np.zeros(len(z), bool)
    for k, a in enumerate(claim_rp9.NOMINAL):
        crossed |= z[:, k] > norm.ppf(1 - a)
        assert abs(crossed.mean() - spend[k]) < 0.0015, (k, crossed.mean(), spend[k])
    assert claim_rp9.LOOKS == (1000, 2000, 3000) and gate_rp9.WINDOWS == claim_rp9.LOOKS[-1]


def _rows(n: int, ml_better: float, seed: int = 0) -> list[dict]:
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n):
        base = {m: float(rng.random()) for m in claim_rp9.TESTS}
        base["qoe_lin"] = 10 + rng.normal()
        base["bitrate_mbps"] = 10 + rng.normal()
        base["startup_s"] = 0.6
        m = {c: dict(base) for c in claim_rp9.COMPARATORS}
        ml = dict(base)
        for k in claim_rp9.TESTS:
            if k in ("qoe_lin", "bitrate_mbps"):
                ml[k] = base[k] + ml_better
            elif k != "startup_s":
                ml[k] = max(0.0, base[k] - ml_better)
        m["ml"] = ml
        rows.append({"name": f"rec{i}#0.{i}", "m": m})
    return rows


def test_look_decisions() -> None:
    assert claim_rp9.look(_rows(1000, 0.5), 0, 9950)["decision"] == "PASS"
    worse = claim_rp9.look(_rows(1000, -0.5), 0, 9950)
    assert worse["decision"] == "FUTILITY" and worse["passed"] < worse["of"]
    assert claim_rp9.look(_rows(3000, -0.5), 2, 9950)["decision"] == "FAIL"
    with pytest.raises(ValueError):
        claim_rp9.look(_rows(999, 0.5), 0, 9950)


def test_the_real_player_runs_prereg9s_frozen_candidate() -> None:
    """realplayer9's controllers are PREREG9's frozen specs (gate9.candidate_specs) and comparators (specs8)."""
    import control
    import gate9
    import specs8
    assert control._specs() == {**gate9.candidate_specs(), **specs8.comparators()}
    assert tuple(specs8.comparators()) == control.COMPARATORS == claim_rp9.COMPARATORS
