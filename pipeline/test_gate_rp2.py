"""Unit tests for gate_rp2.check_looks, the RP1 claim spec and its use of the real (not simulated) metrics."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

from claim6 import PREREG6_SPEC, STRICT  # noqa: E402
from claim_rp2 import PRIMARY, SECONDARY  # noqa: E402
from gate_rp2 import H1_SHA256, check_looks, claim_rows  # noqa: E402


def L(event, h=H1_SHA256):  # type: ignore[no-untyped-def]
    return {"prereg": "RP2", "event": event, "kind": "rp2", "candidate_file_sha256": h}


def test_only_the_frozen_h1_once_after_a_logged_look() -> None:
    with pytest.raises(SystemExit):
        check_looks([], H1_SHA256)
    with pytest.raises(SystemExit):
        check_looks([L("logged", "0" * 64)], "0" * 64)
    check_looks([L("logged")], H1_SHA256)
    with pytest.raises(SystemExit):
        check_looks([L("logged"), L("result")], H1_SHA256)


def test_primary_is_rp1_claim_with_a_floor_on_the_ratio_margin_and_secondary_is_strict() -> None:
    from claim_rp2 import RATIO_FLOOR
    want = {**PREREG6_SPEC["ttp_mpc"], "rebuffer_ratio": ("NI", 0.10, RATIO_FLOOR)}
    assert PRIMARY == {"ttp_mpc": want}
    assert abs(RATIO_FLOOR - 0.05 / 196.196) < 1e-9 and want != PREREG6_SPEC["ttp_mpc"]
    assert SECONDARY == {"ttp_mpc": STRICT}


def test_claim_rows_read_the_requested_source() -> None:
    row = {"name": "x", "real": {"ml": {"q": 1}, "ttp_mpc": {"q": 2}}, "sim": {"ml": {"q": 3}, "ttp_mpc": {"q": 4}}}
    assert claim_rows([row], "real") == [{"name": "x", "m": {"ml_s0": {"q": 1}, "ttp_mpc": {"q": 2}}}]
    assert claim_rows([row], "sim")[0]["m"]["ml_s0"] == {"q": 3}
