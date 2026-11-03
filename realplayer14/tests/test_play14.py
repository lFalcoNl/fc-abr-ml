"""Tests of realplayer14/play.py's retry and failed-window handling with FAKE sessions (no browser, no mahimahi, no
torch, no sealed data). Runs in seconds:

    cd abr_v2 && PYTHONPATH=../pipeline python -m pytest ../realplayer14/tests/test_play14.py -q

What is NOT tested here: a real Chromium session (PIPELINE_R14.md 6.3 says so: not verified in a browser).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

HERE = Path(__file__).resolve().parent
RP = HERE.parent
ROOT = Path(os.environ.get("FCABR_REPO") or RP.parent)
for p in (str(RP), str(RP.parent), str(ROOT / "pipeline"), str(ROOT / "pipeline" / "r14")):
    if p not in sys.path:
        sys.path.append(p)

import from_findings14 as ff  # noqa: E402
import play  # noqa: E402


class FakeDecider:
    def __init__(self, alive: bool = True) -> None:
        self.proc = SimpleNamespace(poll=lambda: None if alive else 1)


def job(i: int = 7, slots: tuple[str, ...] = ("ml", "bba", "fugu")) -> dict[str, Any]:
    return {"i": i, "name": f"rec{i}#w", "n_segments": 49, "bw": [1000.0] * 5, "rtt": [40.0] * 5,
            "order": [(s, f"pol_{s}") for s in slots]}


def good_result(pol: str) -> dict[str, Any]:
    return {"log": [], "stalls": [], "startup_s": 1.0, "t_end": 200.0, "dropped": 0, "server": [], "link": {},
            "cpu_busy": 0.2, "policy": pol}


REAL = lambda res, name: {"qoe_lin": 1.0, "policy": res["policy"]}                     # noqa: E731
SIM = lambda pol, bw, rtt, name: {"qoe_lin": 2.0, "policy": pol}                        # noqa: E731
NOSLEEP = lambda s: None                                                                # noqa: E731


def test_success_has_no_retries_and_all_slots() -> None:
    calls: list[str] = []

    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        calls.append(sid)
        return good_result(pol)
    row = play._play_job(job(), 3, FakeDecider(), run, REAL, SIM, sleep=NOSLEEP)
    assert row["retries"] == 0 and "tries" not in row and not row.get("failed")
    assert calls == ["w7-ml", "w7-bba", "w7-fugu"]
    assert sorted(row["real"]) == ["bba", "fugu", "ml"] and row["lane"] == 3 and set(row["logs"]) == {"ml", "bba", "fugu"}


def test_a_failed_session_replays_the_whole_window_in_the_same_order() -> None:
    calls: list[str] = []
    boom = {"n": 0}

    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        calls.append(sid)
        if pol == "pol_bba" and boom["n"] == 0:
            boom["n"] += 1
            raise RuntimeError(f"player error in {sid}: Failed to fetch")
        return good_result(pol)
    row = play._play_job(job(), 0, FakeDecider(), run, REAL, SIM, sleep=NOSLEEP)
    assert calls == ["w7-ml", "w7-bba", "w7-ml-r1", "w7-bba-r1", "w7-fugu-r1"]       # slot ml re-played: the pairing is kept
    assert row["retries"] == 1 and row["tries"][0]["class"] == "init_fetch" and not row.get("failed")
    assert sorted(row["real"]) == ["bba", "fugu", "ml"]


def test_a_window_that_always_fails_becomes_a_failed_row() -> None:
    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        raise RuntimeError(f"session {sid} produced no result (exit 1)")
    row = play._play_job(job(), 5, FakeDecider(), run, REAL, SIM, retries=2, sleep=NOSLEEP)
    assert row["failed"] is True and row["retries"] == 3 and "real" not in row and "logs" not in row
    assert row["i"] == 7 and row["name"] == "rec7#w" and "failed 3 times (no_result)" in row["failure"]["error"]


def test_timeout_is_machine_level_and_stops_the_lane() -> None:
    import subprocess

    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, nseg: int) -> dict[str, Any]:
        raise subprocess.TimeoutExpired("mm-delay", 1200)
    with pytest.raises(ff.MachineFault) as ei:
        play._play_job(job(), 0, FakeDecider(), run, REAL, SIM, sleep=NOSLEEP)
    assert ei.value.tries[0]["class"] == "timeout" and len(ei.value.tries) == 1


def test_a_dead_decider_kills_the_lane() -> None:
    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        raise RuntimeError("Connection refused")
    with pytest.raises(RuntimeError, match="the decider of lane 2 died"):
        play._play_job(job(), 2, FakeDecider(alive=False), run, REAL, SIM, retries=1, sleep=NOSLEEP)


def test_a_non_session_error_is_not_swallowed() -> None:
    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        raise KeyError("a bug, not a session failure")
    with pytest.raises(KeyError):
        play._play_job(job(), 0, FakeDecider(), run, REAL, SIM, sleep=NOSLEEP)


def test_no_window_metric_reaches_stdout(capsys: pytest.CaptureFixture[str]) -> None:
    # the source of the per-window print in play(): no qoe / rebuffer text (statistics-7)
    src = (RP / "play.py").read_text()
    line = [x for x in src.splitlines() if "window {r['i']} lane" in x][0]
    assert "qoe" not in line.lower() and "rebuf" not in line.lower()
    assert "qoe" not in src[src.index("FAILED after retries") - 200:src.index("FAILED after retries") + 200].lower()
