"""Unit tests for gate5.check_looks (the look-accounting rules)."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

from gate5 import check_looks  # noqa: E402


def L(event, kind, h="A", **kw):  # type: ignore[no-untyped-def]
    return {"prereg": "PREREG5", "event": event, "kind": kind, "candidate_file_sha256": h, **kw}


def test_a_look_must_be_logged_and_is_used_once() -> None:
    with pytest.raises(SystemExit):
        check_looks([], "dev-confirm5", "A")
    check_looks([L("logged", "dev-confirm5")], "dev-confirm5", "A")
    with pytest.raises(SystemExit):
        check_looks([L("logged", "dev-confirm5"), L("result", "dev-confirm5", PASS=True)], "dev-confirm5", "A")


def test_at_most_two_candidates_reach_dev_confirm5() -> None:
    looks = [L("logged", "dev-confirm5", h) for h in "ABC"]
    with pytest.raises(SystemExit):
        check_looks(looks, "dev-confirm5", "C")


def test_the_test_needs_a_dev_confirm5_pass_of_the_same_candidate_and_runs_once() -> None:
    logged = [L("logged", "test5")]
    with pytest.raises(SystemExit):
        check_looks(logged, "test5", "A")
    with pytest.raises(SystemExit):
        check_looks(logged + [L("result", "dev-confirm5", PASS=False)], "test5", "A")
    with pytest.raises(SystemExit):
        check_looks(logged + [L("result", "dev-confirm5", "B", PASS=True)], "test5", "A")
    check_looks(logged + [L("result", "dev-confirm5", PASS=True)], "test5", "A")
    with pytest.raises(SystemExit):
        check_looks(logged + [L("result", "dev-confirm5", PASS=True), L("result", "test5", "Z", PASS=True)], "test5", "A")
