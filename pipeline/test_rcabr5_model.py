"""The public entry point reproduces committed dev-select rows exactly, and refuses a tampered checkpoint."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

ROWS = PIPE / "p4_runs" / "p5" / "dev_select_c2r" / "rows.jsonl"
KEYS = ("qoe_lin", "rebuffer_s", "stall_count", "startup_s", "bitrate_mbps", "switches")


def _committed_row(i: int) -> dict:
    with ROWS.open() as fh:
        for line in fh:
            e = json.loads(line)
            if e["i"] == i:
                return e["row"]
    raise KeyError(i)


@pytest.mark.skipif(not ROWS.exists(), reason="committed dev-select rows not present")
@pytest.mark.parametrize("policy", ["ml_s0", "ml_s3", "ttp_mpc", "mpc", "pensieve_puffer"])
def test_play_matches_committed_dev_select(policy: str) -> None:
    import puffer4
    from rcabr5_model import load_comparator, load_controller, play
    row = _committed_row(0)
    trace = puffer4.load("dev", range(0, 1))[0]
    assert trace.name == row["name"]
    pol = load_controller(int(policy[-1])) if policy.startswith("ml_s") else load_comparator(policy)
    got = play(pol, trace)
    for k in KEYS:
        assert got[k] == pytest.approx(row["m"][policy][k], rel=1e-9, abs=1e-9), k


def test_tampered_checkpoint_is_refused(tmp_path: Path) -> None:
    from rcabr5_model import CANDIDATE, load_controller
    cand = json.loads(CANDIDATE.read_text())
    cand["seeds"][0]["sha256"] = "0" * 64
    bad = tmp_path / "c2r_bad.json"
    bad.write_text(json.dumps(cand))
    with pytest.raises(SystemExit):
        load_controller(0, bad)


def test_bad_names_are_refused() -> None:
    from rcabr5_model import load_comparator, load_controller
    with pytest.raises(ValueError):
        load_controller(5)
    with pytest.raises(ValueError):
        load_comparator("bola")
