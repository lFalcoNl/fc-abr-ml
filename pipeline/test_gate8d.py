"""Unit tests for gate8d.check_looks and the claim8d spec (PREREG8D)."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

from claim8d import COMPARATORS, STALLS, claimed_tests  # noqa: E402
from gate8d import CANDIDATE_SHA256, check_looks  # noqa: E402

H = CANDIDATE_SHA256
C8_FAIL = {"prereg": "PREREG8C", "event": "result", "kind": "confirm8", "candidate_file_sha256": H, "PASS": False}


def D(event, h=H):  # type: ignore[no-untyped-def]
    return {"prereg": "PREREG8D", "event": event, "kind": "test8", "candidate_file_sha256": h}


def test_test8_once_after_the_confirm8_fail_and_a_logged_look() -> None:
    check_looks([C8_FAIL, D("logged")], H)
    with pytest.raises(SystemExit):
        check_looks([D("logged")], H)                                       # the history it follows is missing
    with pytest.raises(SystemExit):
        check_looks([{**C8_FAIL, "PASS": True}, D("logged")], H)            # PREREG8C passed: PREREG8C runs test8
    with pytest.raises(SystemExit):
        check_looks([C8_FAIL], H)                                           # no logged look
    with pytest.raises(SystemExit):
        check_looks([C8_FAIL, D("logged"), D("result")], H)                 # one run only
    with pytest.raises(SystemExit):
        check_looks([C8_FAIL, {**C8_FAIL, "event": "logged", "kind": "test8"}, D("logged")], H)   # test8 not unread


def test_only_the_frozen_candidate() -> None:
    with pytest.raises(SystemExit):
        check_looks([C8_FAIL, D("logged", "0" * 64)], "0" * 64)


def test_the_claim_has_137_tests_and_no_robustmpc_stall_test() -> None:
    mean, seed = claimed_tests("mean"), claimed_tests("s0")
    assert sum(len(v) for v in mean.values()) == 27 and sum(len(v) for v in seed.values()) == 22
    assert 27 + 5 * 22 == 137
    assert mean["robustmpc"] == ("qoe_lin",) and seed["robustmpc"] == ("qoe_lin",)
    assert set(mean["bola"]) == {"qoe_lin", *STALLS} and seed["bola"] == ("qoe_lin",)
    for c in ("ttp_mpc", "ttp_mpc6", "mpc", "pensieve_puffer"):
        assert mean[c] == STALLS and seed[c] == STALLS
    assert set(mean) == set(COMPARATORS)
