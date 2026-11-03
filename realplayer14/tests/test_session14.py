"""Tests of realplayer14/session.py's liveness watchdog and /ping handling with a fake clock and a loopback server.
No browser. session.py is stdlib only (it runs under ``python -I -S``), so it is imported by path.

    cd abr_v2 && python -m pytest ../realplayer14/tests/test_session14.py -q
"""
from __future__ import annotations

import importlib.util
import json
import threading
import urllib.request
from pathlib import Path

RP = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("session14", RP / "session.py")
session = importlib.util.module_from_spec(spec)          # type: ignore[arg-type]
spec.loader.exec_module(session)                         # type: ignore[union-attr]


class FakeEvent:
    """threading.Event stand-in on a fake clock: wait(t) advances the clock by t and reports whether the event is set."""

    def __init__(self, clock: list[float], set_at: float | None = None) -> None:
        self.clock, self.set_at = clock, set_at

    def wait(self, t: float) -> bool:
        self.clock[0] += t
        return self.set_at is not None and self.clock[0] >= self.set_at


def run(set_at: float | None, last: list[float], hard: float = 1100.0, quiet: float = 180.0) -> str:
    clock = [0.0]
    return session.wait_result(FakeEvent(clock, set_at), last, hard, quiet, 1.0, lambda: clock[0])    # type: ignore[arg-type]


def test_done_when_the_player_reports() -> None:
    assert run(set_at=50.0, last=[0.0]) == "done"


def test_quiet_when_no_request_for_quiet_s() -> None:
    assert run(set_at=None, last=[0.0]) == "quiet"


def test_quiet_counts_from_the_last_request_not_from_the_start() -> None:
    clock = [0.0]
    last = [0.0]

    class Ev(FakeEvent):
        def wait(self, t: float) -> bool:
            r = super().wait(t)
            if clock[0] < 400:
                last[0] = clock[0]                      # requests keep arriving until t = 400
            return r
    out = session.wait_result(Ev(clock), last, 1100.0, 180.0, 1.0, lambda: clock[0])      # type: ignore[arg-type]
    assert out == "quiet" and 579 <= clock[0] <= 581


def test_hard_timeout_wins_when_requests_never_stop() -> None:
    clock = [0.0]
    last = [0.0]

    class Ev(FakeEvent):
        def wait(self, t: float) -> bool:
            r = super().wait(t)
            last[0] = clock[0]
            return r
    assert session.wait_result(Ev(clock), last, 1100.0, 180.0, 1.0, lambda: clock[0]) == "timeout"      # type: ignore[arg-type]


def test_ping_answers_without_the_decider_and_counts_as_an_event() -> None:
    class NoDecider:
        def write(self, *_: object) -> None:
            raise AssertionError("/ping must not reach the decider")
        flush = readline = write
    last = [0.0]
    httpd = session.serve(b"<html>", b"{}", NoDecider(), threading.Event(), {}, last)
    try:
        port = httpd.server_address[1]
        req = urllib.request.Request(f"http://127.0.0.1:{port}/ping", data=b"{}", method="POST")
        with urllib.request.urlopen(req, timeout=5) as r:
            assert json.loads(r.read()) == {}
        assert last[0] > 0.0
    finally:
        httpd.shutdown()
