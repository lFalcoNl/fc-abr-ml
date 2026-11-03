#!/usr/bin/env python3
"""One real-player session, run inside the mahimahi shell by ``harness.run_session`` (never directly).

R14 changes (PIPELINE_R14.md 6.3; stdlib only, this script runs under ``python -I -S``): (1) a liveness watchdog,
``wait_result``: a session with no player request for ``--quiet`` seconds (default 180) ends with the error
"no player event for N s" (the page also posts a loopback /ping every 5 s, so a slow network never looks quiet: only a hung
page or browser does) (class ``quiet_hang`` in ``from_findings14.classify_failure``) instead of waiting for the 1100 s
limit; (2) the browser profile lives inside the session's work directory (the current directory, removed by the harness),
not loose in /tmp; (3) SIGTERM (``rp14_kill.py``) terminates Chromium and removes the profile before exiting.

R11 copy of ``realplayer9/session.py``: the first line to the decider also carries the session id.

    session.py --sid S --policy P --n 49 --start-at EPOCH --decider SOCK --manifest M --chrome C --out result.json

A small proxy, deliberately without torch (a cold import takes 40 s on this VM): it serves the player page and the
manifest on the shell's own loopback, forwards the player's /decide and /progress calls to the lane's
decision worker (``decider.py``) over its Unix socket, launches headless Chromium ``C`` as a plain process with a
fresh profile, and writes the player's final report (or the error) to ``--out``. The player fetches media from the segment server
on the host at ``$MAHIMAHI_BASE``, through the emulated link, and sends its first media request at ``--start-at``.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import socket
import subprocess
import tempfile
import signal
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
PORT = 8700
CHROME_FLAGS = ["--headless", "--no-sandbox", "--autoplay-policy=no-user-gesture-required", "--mute-audio",
                "--no-first-run", "--no-default-browser-check", "--disable-background-networking",
                "--disable-component-update", "--disable-sync", "--disable-extensions", "--disable-default-apps",
                "--disable-background-timer-throttling", "--disable-renderer-backgrounding",
                "--disable-backgrounding-occluded-windows", "--disable-dev-shm-usage"]


def serve(page: bytes, man: bytes, decider: Any, done: threading.Event, result: dict[str, Any],
          last: list[float] | None = None) -> ThreadingHTTPServer:
    """GET /player and /manifest, POST /decide and /progress (forwarded to the decider) and /done, on loopback."""
    lock = threading.Lock()

    class H(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *_: Any) -> None:
            pass

        def _send(self, body: bytes, ctype: str) -> None:
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            if last is not None:
                last[0] = time.monotonic()
            path = self.path.split("?")[0]
            self._send(*((page, "text/html") if path == "/player" else (man, "application/json")))

        def do_POST(self) -> None:
            if last is not None:
                last[0] = time.monotonic()
            body = self.rfile.read(int(self.headers["Content-Length"]))
            if self.path == "/ping":                                            # R14: the page's 5 s liveness heartbeat
                self._send(b"{}", "application/json")
                return
            if self.path in ("/decide", "/progress"):
                with lock:
                    decider.write(json.dumps({**json.loads(body), "path": self.path}) + "\n")
                    decider.flush()
                    reply = decider.readline().encode()
                self._send(reply, "application/json")
            else:                                                               # /done
                result.update(json.loads(body))
                done.set()
                self._send(b"{}", "application/json")

    httpd = ThreadingHTTPServer(("127.0.0.1", PORT), H)
    httpd.daemon_threads = True
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def wait_result(done: threading.Event, last: list[float], hard_s: float, quiet_s: float, poll_s: float = 1.0,
                clock: Any = time.monotonic) -> str:
    """"done" when the player reports, "quiet" when no request arrived for ``quiet_s``, "timeout" at ``hard_s``.
    Same logic as ``from_findings14.quiet_watchdog`` (not importable here: this script runs without site-packages)."""
    t0 = clock()
    while True:
        if done.wait(poll_s):
            return "done"
        now = clock()
        if now - t0 >= hard_s:
            return "timeout"
        if now - last[0] >= quiet_s:
            return "quiet"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sid", required=True)
    ap.add_argument("--policy", required=True)
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--start-at", type=float, required=True)
    ap.add_argument("--decider", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--chrome", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--timeout", type=float, default=1100.0)
    ap.add_argument("--quiet", type=float, default=180.0, help="end the session after this many seconds without a player request")
    a = ap.parse_args()
    result: dict[str, Any] = {}
    done = threading.Event()
    last = [time.monotonic()]

    def on_term(*_: Any) -> None:                                   # rp14_kill.py: clean up, do not leave Chromium or a profile
        raise SystemExit(143)
    signal.signal(signal.SIGTERM, on_term)
    try:
        sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        sock.connect(a.decider)
        decider = sock.makefile("rw")
        decider.write(json.dumps({"policy": a.policy, "sid": a.sid}) + "\n")
        decider.flush()
        decider.readline()
        httpd = serve((HERE / "player.html").read_bytes(), Path(a.manifest).read_bytes(), decider, done, result, last)
        media = f"http://{os.environ['MAHIMAHI_BASE']}:8800/media"
        profile = tempfile.mkdtemp(prefix="rp_profile_", dir=os.getcwd())   # inside the harness's work directory
        url = (f"http://127.0.0.1:{PORT}/player?sid={a.sid}&n={a.n}&media={media}"
               f"&start_at={int(a.start_at * 1000)}")
        proc = subprocess.Popen([a.chrome, *CHROME_FLAGS, f"--user-data-dir={profile}", url],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            how = wait_result(done, last, a.timeout, a.quiet)
            if how == "quiet":
                result = {"error": f"session {a.sid}: no player event for {a.quiet:.0f} s"}
            elif how == "timeout":
                result = {"error": f"session {a.sid} did not finish in {a.timeout} s"}
        finally:
            proc.terminate()
            try:
                proc.wait(10)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
            shutil.rmtree(profile, ignore_errors=True)
            httpd.shutdown()
            sock.close()
    except Exception as e:                                                     # reported, never swallowed
        result = {"error": f"{type(e).__name__}: {e}"}
    Path(a.out).write_text(json.dumps(result))


if __name__ == "__main__":
    main()
