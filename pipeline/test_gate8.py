"""Unit tests for gate8.check_looks and the claim8c spec (PREREG8 Part C)."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

from claim8c import COMPARATORS, QOE_VS, STALLS  # noqa: E402
from gate8 import check_looks  # noqa: E402

H = "a" * 64


def L(event, kind="confirm8", h=H, PASS=None):  # type: ignore[no-untyped-def]
    e = {"prereg": "PREREG8C", "event": event, "kind": kind, "candidate_file_sha256": h}
    return e if PASS is None else {**e, "PASS": PASS}


def test_confirm8_once_after_a_logged_look_of_this_candidate() -> None:
    with pytest.raises(SystemExit):
        check_looks([], "confirm8", H)
    with pytest.raises(SystemExit):
        check_looks([L("logged", h="b" * 64)], "confirm8", H)
    check_looks([L("logged")], "confirm8", H)
    with pytest.raises(SystemExit):
        check_looks([L("logged"), L("result", PASS=False)], "confirm8", H)


def test_test8_only_after_a_passed_confirm8_of_the_same_candidate() -> None:
    logged = L("logged", "test8")
    with pytest.raises(SystemExit):
        check_looks([logged], "test8", H)
    with pytest.raises(SystemExit):
        check_looks([logged, L("result", PASS=False)], "test8", H)
    with pytest.raises(SystemExit):
        check_looks([logged, L("result", h="b" * 64, PASS=True)], "test8", H)
    check_looks([logged, L("result", PASS=True)], "test8", H)
    with pytest.raises(SystemExit):
        check_looks([logged, L("result", PASS=True), L("result", "test8", PASS=True)], "test8", H)


def test_unknown_looks_are_refused() -> None:
    with pytest.raises(SystemExit):
        check_looks([L("logged", "dev6")], "dev6", H)


def test_the_claim_is_stalls_against_all_six_and_qoe_against_the_low_stall_two() -> None:
    assert set(COMPARATORS) == {"ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola", "pensieve_puffer"}
    assert len(STALLS) == 5 and set(QOE_VS) == {"bola", "robustmpc"}
    assert 6 * (len(STALLS) * len(COMPARATORS) + len(QOE_VS)) == 192
