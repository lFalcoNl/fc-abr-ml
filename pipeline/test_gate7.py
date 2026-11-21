"""Unit tests for gate7.check_looks and the PREREG7 claim spec."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

from claim6 import STRICT  # noqa: E402
from claim7 import PRIMARY, SECONDARY  # noqa: E402
from gate7 import H1_SHA256, check_looks  # noqa: E402


def L(event, h=H1_SHA256):  # type: ignore[no-untyped-def]
    return {"prereg": "PREREG7", "event": event, "kind": "test7", "candidate_file_sha256": h}


def test_only_the_frozen_h1_once_after_a_logged_look() -> None:
    with pytest.raises(SystemExit):
        check_looks([], H1_SHA256)
    with pytest.raises(SystemExit):
        check_looks([L("logged", "0" * 64)], "0" * 64)
    check_looks([L("logged")], H1_SHA256)
    with pytest.raises(SystemExit):
        check_looks([L("logged"), L("result")], H1_SHA256)


def test_primary_is_strict_against_the_fugu_approximation_mpc_and_pensieve() -> None:
    for c in ("ttp_mpc", "mpc", "pensieve_puffer"):
        assert PRIMARY[c] == STRICT
    assert PRIMARY["ttp_mpc6"]["qoe_lin"] == "sup" and SECONDARY["ttp_mpc6"] == STRICT
