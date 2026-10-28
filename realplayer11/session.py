#!/usr/bin/env python3
"""One real-player session, run inside the mahimahi shell by ``harness.run_session`` (never directly).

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
import threading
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


def serve(page: bytes, man: bytes, decider: Any, done: threading.Event, result: dict[str, Any]) -> ThreadingHTTPServer:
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
            path = self.path.split("?")[0]
            self._send(*((page, "text/html") if path == "/player" else (man, "application/json")))

        def do_POST(self) -> None:
            body = self.rfile.read(int(self.headers["Content-Length"]))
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
    a = ap.parse_args()
    result: dict[str, Any] = {}
    done = threading.Event()
    try:
        sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        sock.connect(a.decider)
        decider = sock.makefile("rw")
        decider.write(json.dumps({"policy": a.policy, "sid": a.sid}) + "\n")
        decider.flush()
        decider.readline()
        httpd = serve((HERE / "player.html").read_bytes(), Path(a.manifest).read_bytes(), decider, done, result)
        media = f"http://{os.environ['MAHIMAHI_BASE']}:8800/media"
        profile = tempfile.mkdtemp(prefix="rp_profile_")
        url = (f"http://127.0.0.1:{PORT}/player?sid={a.sid}&n={a.n}&media={media}"
               f"&start_at={int(a.start_at * 1000)}")
        proc = subprocess.Popen([a.chrome, *CHROME_FLAGS, f"--user-data-dir={profile}", url],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            if not done.wait(a.timeout):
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
