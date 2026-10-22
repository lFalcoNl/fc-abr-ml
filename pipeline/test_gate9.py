"""Unit tests for gate9.check_looks (PREREG9)."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

from gate9 import WEEKS, check_looks  # noqa: E402

H = "c" * 64


def L(event, kind="confirm9", h=H, PASS=None):  # type: ignore[no-untyped-def]
    e = {"prereg": "PREREG9", "event": event, "kind": kind, "candidate_file_sha256": h}
    return e if PASS is None else {**e, "PASS": PASS}


def test_confirm9_once_after_a_logged_look_of_this_candidate() -> None:
    with pytest.raises(SystemExit):
        check_looks([], "confirm9", H)
    with pytest.raises(SystemExit):
        check_looks([L("logged", h="d" * 64)], "confirm9", H)
    check_looks([L("logged")], "confirm9", H)
    with pytest.raises(SystemExit):
        check_looks([L("logged"), L("result", PASS=False)], "confirm9", H)


def test_test9_only_after_a_passed_confirm9_of_the_same_candidate() -> None:
    logged = L("logged", "test9")
    with pytest.raises(SystemExit):
        check_looks([logged], "test9", H)
    with pytest.raises(SystemExit):
        check_looks([logged, L("result", PASS=False)], "test9", H)
    with pytest.raises(SystemExit):
        check_looks([logged, L("result", h="d" * 64, PASS=True)], "test9", H)
    check_looks([logged, L("result", PASS=True)], "test9", H)
    with pytest.raises(SystemExit):
        check_looks([logged, L("result", PASS=True), L("result", "test9", PASS=True)], "test9", H)


def test_only_the_two_registered_weeks() -> None:
    assert set(WEEKS) == {"confirm9", "test9"}
    with pytest.raises(SystemExit):
        check_looks([L("logged", "test8")], "test8", H)
