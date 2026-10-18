"""Unit tests for gate6.check_looks and the sealed-split guard of puffer6."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

import puffer6  # noqa: E402
from gate6 import check_looks  # noqa: E402


def L(event, kind, h="A", **kw):  # type: ignore[no-untyped-def]
    return {"prereg": "PREREG6", "event": event, "kind": kind, "candidate_file_sha256": h, **kw}


def test_a_look_must_be_logged_and_is_used_once() -> None:
    with pytest.raises(SystemExit):
        check_looks([], "confirm6", "A")
    check_looks([L("logged", "confirm6")], "confirm6", "A")
    with pytest.raises(SystemExit):
        check_looks([L("logged", "confirm6"), L("result", "confirm6", PASS=True)], "confirm6", "A")


def test_at_most_two_candidates_reach_confirm6() -> None:
    with pytest.raises(SystemExit):
        check_looks([L("logged", "confirm6", h) for h in "ABC"], "confirm6", "C")


def test_the_test_needs_a_confirm6_pass_of_the_same_candidate_and_runs_once() -> None:
    logged = [L("logged", "test6")]
    with pytest.raises(SystemExit):
        check_looks(logged, "test6", "A")
    with pytest.raises(SystemExit):
        check_looks(logged + [L("result", "confirm6", PASS=False)], "test6", "A")
    with pytest.raises(SystemExit):
        check_looks(logged + [L("result", "confirm6", "B", PASS=True)], "test6", "A")
    check_looks(logged + [L("result", "confirm6", PASS=True)], "test6", "A")
    with pytest.raises(SystemExit):
        check_looks(logged + [L("result", "confirm6", PASS=True), L("result", "test6", "Z", PASS=True)], "test6", "A")


def test_sealed_splits_cannot_be_read_or_built_outside_the_gate() -> None:
    assert not puffer6.SEALED_OK
    for split in ("confirm6", "test6"):
        with pytest.raises(SystemExit):
            puffer6.load(split)
        with pytest.raises(SystemExit):
            puffer6.build(split)
