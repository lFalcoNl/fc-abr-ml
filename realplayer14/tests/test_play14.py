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


def test_timeout_is_window_level_a_failed_row_after_the_retries() -> None:
    """Phase B review M1: a session that hit the hard limit while the page kept reporting is a WINDOW failure (a failed
    row after the retries), not a machine fault: replaying it "unseen" would censor the stalliest slot's worst draws."""
    import subprocess
    n = {"calls": 0}

    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, nseg: int) -> dict[str, Any]:
        n["calls"] += 1
        raise subprocess.TimeoutExpired("mm-delay", 1200)
    row = play._play_job(job(), 0, FakeDecider(), run, REAL, SIM, retries=2, sleep=NOSLEEP)
    assert row["failed"] is True and row["failure"]["class"] == "timeout" and n["calls"] == 3
    assert [t["class"] for t in row["tries"]] == ["timeout"] * 3 and "timeout" not in ff.MACHINE_CLASSES


def _stamp(t: float) -> str:
    import time
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


def test_two_lanes_failing_within_ten_minutes_escalate_to_the_machine(tmp_path: Path) -> None:
    """M1: any failure of a second lane within 10 minutes (lane_failures.log) stops the shard (MachineFault)."""
    import time
    log = tmp_path / "lane_failures.log"
    now = time.time()
    log.write_text(f"{_stamp(now - 120)} lane 5 window 21 attempt 0 slot bba class init_fetch\n")

    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        if pol == "pol_bba":
            raise RuntimeError("Failed to fetch")
        return good_result(pol)
    j = {**job(), "fail_log": str(log), "since": now - 600}
    with pytest.raises(ff.MachineFault, match="machine-level escalation: lanes \\[2, 5\\]"):
        play._play_job(j, 2, FakeDecider(), run, REAL, SIM, retries=3, sleep=NOSLEEP)
    assert len(log.read_text().splitlines()) == 2                                 # lane 2's own line was written first


def test_one_lane_failing_repeatedly_and_old_lines_do_not_escalate(tmp_path: Path) -> None:
    import time
    log = tmp_path / "lane_failures.log"
    now = time.time()
    log.write_text(f"{_stamp(now - 3600)} lane 5 window 21 attempt 0 slot bba class init_fetch\n"      # older than 10 min
                   f"{_stamp(now - 100)} lane 6 window 22 attempt 0 slot bba class init_fetch\n")      # before this play started

    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        if pol == "pol_bba":
            raise RuntimeError("Failed to fetch")
        return good_result(pol)
    row = play._play_job({**job(), "fail_log": str(log), "since": now - 50}, 2, FakeDecider(), run, REAL, SIM, retries=3,
                         sleep=NOSLEEP)
    assert row["failed"] is True and len(row["tries"]) == 4                       # one lane, four attempts: a failed window


def test_p1203_variants_must_agree_with_metrics4(monkeypatch: pytest.MonkeyPatch) -> None:
    """L8: the registered variant recomputed on the same session equals metrics4's p1203, else the run stops."""
    monkeypatch.setattr(ff, "p1203_variants", lambda s, which=None: {"p1203_reg": 3.0, "p1203_14": 3.1, "p1203_1080": 3.2})
    assert play._p1203_extra(object(), 3.0) == {"p1203_14": 3.1, "p1203_1080": 3.2}
    with pytest.raises(ValueError, match="P.1203 consistency"):
        play._p1203_extra(object(), 3.5)


def test_play_repairs_a_truncated_rows_file(tmp_path: Path) -> None:
    """L3: a half-written last line is cut, complete lines are read (no JSONDecodeError on every restart)."""
    f = tmp_path / "rows.jsonl"
    f.write_text('{"i": 1}\n{"i": 2}\n{"i": 3, "na')
    assert [r["i"] for r in ff.read_jsonl(f)] == [1, 2]
    assert ff.repair_jsonl(f) == len('{"i": 3, "na') and f.read_text() == '{"i": 1}\n{"i": 2}\n'
    assert ff.repair_jsonl(f) == 0
    f.write_text('{"i": 1}\nnot json\n{"i": 2}\n')
    with pytest.raises(ValueError):                                              # a bad line in the middle is a real error
        ff.read_jsonl(f)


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


# ----------------------------------------------------------------------------------------------- T2 additions
@pytest.mark.parametrize("err,cls", [("session w7-ml: no player event for 180 s", "quiet_hang"),
                                     ("player error in w7-ml: ConnectionRefusedError: [Errno 111]", "conn_refused"),
                                     ("the decider of /tmp/rp14_decider0.sock is dead (exit -9)", "decider_dead")])
def test_machine_level_class_raises_and_writes_no_failed_row(err: str, cls: str, tmp_path: Path) -> None:
    """F-operations-3: the lane stops (the keeper restarts the shard, the window replays unseen); nothing is returned, so
    play() writes no row for the window; the failed attempt is in the keeper's lane_failures.log; no backoff is slept."""
    slept: list[float] = []
    log = tmp_path / "m3" / "lane_failures.log"

    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        if pol == "pol_bba":
            raise RuntimeError(err)
        return good_result(pol)
    j = {**job(), "fail_log": str(log)}
    with pytest.raises(ff.MachineFault) as ei:
        play._play_job(j, 4, FakeDecider(), run, REAL, SIM, sleep=slept.append)
    assert ei.value.tries == [{"attempt": 0, "slot": "bba", "class": cls, "err": err[:300]}] and slept == []
    import re
    lines = log.read_text().splitlines()
    assert len(lines) == 1 and re.fullmatch(rf"\d{{4}}-\d\d-\d\dT\d\d:\d\d:\d\dZ lane 4 window 7 attempt 0 slot bba class {cls}",
                                            lines[0]), lines


def test_window_level_failure_keeps_every_attempts_slot_and_class(tmp_path: Path) -> None:
    """statistics-8 / F-statistics-4: the failed row stores, per attempt, the slot that failed and its class (different
    slots and classes across attempts); the backoff is 10, 30, 60 s; every attempt has its lane_failures.log line."""
    slept: list[float] = []
    plan = iter([("ml", "Failed to fetch"), ("bba", "player error in w7-bba: boom"), ("fugu", "Failed to fetch"),
                 ("bba", "player error in w7-bba: boom")])
    cur = {"x": next(plan)}

    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        slot = pol[4:]
        if slot == cur["x"][0]:
            e = cur["x"][1]
            cur["x"] = next(plan, ("none", ""))
            raise RuntimeError(e)
        return good_result(pol)
    # order ml, bba, fugu; attempt 0 fails at ml, 1 at bba, 2 at fugu (after ml, bba play), 3 at bba
    log = tmp_path / "lf.log"
    row = play._play_job({**job(), "fail_log": str(log)}, 1, FakeDecider(), run, REAL, SIM, sleep=slept.append)
    assert row["failed"] is True and row["retries"] == 4 and "real" not in row
    assert [(t["attempt"], t["slot"], t["class"]) for t in row["tries"]] == [
        (0, "ml", "init_fetch"), (1, "bba", "player_error"), (2, "fugu", "init_fetch"), (3, "bba", "player_error")]
    assert row["failure"]["class"] == "player_error" and row["failure"]["slot"] == "bba"
    assert slept == [10.0, 30.0, 60.0]
    assert [x.split(" attempt ")[1] for x in log.read_text().splitlines()] == [
        "0 slot ml class init_fetch", "1 slot bba class player_error", "2 slot fugu class init_fetch",
        "3 slot bba class player_error"]


def test_successful_retry_stores_the_failing_slot() -> None:
    boom = {"n": 0}

    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        if pol == "pol_fugu" and boom["n"] == 0:
            boom["n"] += 1
            raise RuntimeError("player error in x: Failed to fetch")
        return good_result(pol)
    row = play._play_job(job(), 0, FakeDecider(), run, REAL, SIM, sleep=NOSLEEP)
    assert row["tries"] == [{"attempt": 0, "slot": "fugu", "class": "init_fetch", "err": row["tries"][0]["err"]}]


def test_failure_row_keeps_the_failing_slots() -> None:
    tries = [{"attempt": 0, "slot": "ml", "class": "init_fetch"}, {"attempt": 1, "slot": "ml", "class": "init_fetch"},
             {"attempt": 2, "slot": "bba", "class": "player_error"}]
    r = ff.failure_row("ml", 1200.0, tries=tries)
    assert r["failing_slots"] == {"ml": 2, "bba": 1} and r["classes"] == ["init_fetch", "init_fetch", "player_error"]
    assert "failing_slots" not in ff.failure_row("ml", 1200.0)


def test_quiet_watchdog_ends_a_silent_session() -> None:
    import threading
    t = {"now": 0.0}

    def clock() -> float:
        t["now"] += 1.0
        return t["now"]
    assert ff.quiet_watchdog(threading.Event(), lambda: 0.0, hard_s=1000, quiet_s=5, poll_s=0.0, clock=clock) == "quiet"


def test_the_chrome_hash_is_in_each_slots_logs() -> None:
    def run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, n: int) -> dict[str, Any]:
        return {**good_result(pol), "chrome_sha256": "ab" * 32}
    row = play._play_job(job(), 0, FakeDecider(), run, REAL, SIM, sleep=NOSLEEP)
    assert {v["chrome_sha256"] for v in row["logs"].values()} == {"ab" * 32}


def test_lane_failure_log_path(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("RP14_LANE_FAILURES", raising=False)
    monkeypatch.delenv("RP14_MACHINE", raising=False)
    assert play.lane_failure_log() is None
    monkeypatch.setenv("RP14_MACHINE", "17")
    assert play.lane_failure_log() == play.ROOT / "pipeline" / "p14_runs" / "rp14_ops" / "m17" / "lane_failures.log"
    assert play.lane_failure_log(3).parts[-2:] == ("m3", "lane_failures.log")
    monkeypatch.setenv("RP14_LANE_FAILURES", "/x/y.log")
    assert play.lane_failure_log() == Path("/x/y.log")


def test_p1203_variants_on_both_sides() -> None:
    """Real and simulated metrics carry p1203 (registered input), p1203_14 and p1203_1080; the sim side is r13.play_one's
    computation (same p1203, same qoe) plus the variants of the same session."""
    from abr.config import Config
    from abr.data.traces import Trace, TraceSample
    import r13
    import specs13
    from control import make_policy
    bw, rtt = [3000.0] * 150 + [600.0] * 150, [40.0] * 300
    sim = play._sim_metrics("bba", bw, rtt, "w#0")
    tr = Trace("w#0", 0, tuple(TraceSample(b, r, 0.0, 0.0, 0.0, 0.0) for b, r in zip(bw, rtt)))
    ref = r13.play_one(make_policy("bba"), tr, specs13.tcp_stats())
    for k in ("p1203", "qoe_lin", "rebuffer_s", "ssim_db"):
        assert sim[k] == ref[k], k
    assert {"p1203", "p1203_14", "p1203_1080"} <= set(sim) and "p1203_14" not in ref
    # the real side, on a hand-made player log of 49 segments at rung 2
    lad = Config().ladder
    log = [{"rung": 2, "buffer_before_s": 8.0, "fetch_s": 1.0, "decide_s": 0.001, "abandoned": False} for _ in range(49)]
    res = {"log": log, "stalls": [], "startup_s": 1.5, "t_end": 250.0, "bw_kbps": bw}
    real = play._real_metrics(res, "w#0")
    assert {"p1203", "p1203_14", "p1203_1080"} <= set(real) and lad.n_rungs > 2
    for k in ("p1203", "p1203_14", "p1203_1080"):
        assert 1.0 <= real[k] <= 5.0 and 1.0 <= sim[k] <= 5.0, k
    from harness import to_session
    assert abs(ff.p1203_variants(to_session(res, "w#0"))["p1203_reg"] - real["p1203"]) < 1e-9
