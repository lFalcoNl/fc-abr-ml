#!/usr/bin/env python3
"""One dash.js session, run inside the mahimahi shell by ``harness14.run_session`` (never directly).

Adapted from ``realplayer13/session.py``: a small torch-free proxy on the shell's loopback that serves the player page,
the pinned dash.js file, the arm rules (arms.js), the per-session MPD (``mpd.py``) and the harness config, forwards the
rules' /decide and /progress calls to the lane's decision worker over its Unix socket, launches headless Chromium as a
plain process with a fresh profile, and writes the player's final report (or the error) to ``--out``. Media come from the
segment server on the host at $MAHIMAHI_BASE, through the emulated link.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mpd import build_mpd  # noqa: E402

DASH_JS = HERE.parent / "third_party" / "dashjs" / "dash.all.min.js"
PORT = 8700
CHROME_FLAGS = ["--headless", "--no-sandbox", "--autoplay-policy=no-user-gesture-required", "--mute-audio",
                "--no-first-run", "--no-default-browser-check", "--disable-background-networking",
                "--disable-component-update", "--disable-sync", "--disable-extensions", "--disable-default-apps",
                "--disable-background-timer-throttling", "--disable-renderer-backgrounding",
                "--disable-backgrounding-occluded-windows", "--disable-dev-shm-usage"]


def fix_a_arm(arm: str) -> bool:
    """R19 fix A applies to the ML slots named in RD14_FIXA_SLOTS (comma list; ``ml`` = the unlabeled slot ml_s<k>, ``ml_<label>`` = labeled slots); default: none (R15 / R18 behaviour)."""
    import re
    m = re.match(r"^svc:(ml(?:_[A-Za-z0-9]+)?)_s\d+$", arm)
    return bool(m) and m.group(1) in [x for x in os.environ.get("RD14_FIXA_SLOTS", "").split(",") if x]


def serve(files: dict[str, tuple[bytes, str]], decider: Any, done: threading.Event, result: dict[str, Any]) -> ThreadingHTTPServer:
    lock = threading.Lock()

    class H(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *_: Any) -> None:
            pass

        def _send(self, body: bytes, ctype: str, code: int = 200) -> None:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            f = files.get(self.path.split("?")[0])
            self._send(*(f if f else (b"{}", "application/json", 404)))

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
    ap.add_argument("--arm", required=True)
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--start-at", type=float, required=True)
    ap.add_argument("--decider", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--chrome", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--play-s", type=float, default=0.0)
    ap.add_argument("--timeout", type=float, default=1100.0)
    a = ap.parse_args()
    result: dict[str, Any] = {}
    done = threading.Event()
    try:
        sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        sock.connect(a.decider)
        decider = sock.makefile("rw")
        decider.write(json.dumps({"policy": a.arm.split(":", 1)[1] if a.arm.startswith("svc:") else "bba", "sid": a.sid}) + "\n")
        decider.flush()
        decider.readline()
        man = json.loads(Path(a.manifest).read_text())
        man["probe"] = os.environ.get("RD14_PROBE", "0") == "1"                      # V4 frame-size probe (off in every official run)
        man["fast_switch"] = os.environ.get("RD14_FASTSWITCH", "1") != "0"      # "0": replicate mode, fastSwitchEnabled=false for every arm
        man["b1"] = os.environ.get("RD14_B1", "1") != "0"                       # R19 B1 (first frame not blocked by the synchronous /decide); "0" = R18 behaviour, service arms only
        man["fix_a"] = fix_a_arm(a.arm)                                         # R19 fix A: dash.js's AbandonRequestsRule on segment 0 for the listed ML slots (RD14_FIXA_SLOTS, default none)
        base = f"http://{os.environ['MAHIMAHI_BASE']}:8800/media"
        files = {"/player": ((HERE / "player.html").read_bytes(), "text/html"),
                 "/dash.js": (DASH_JS.read_bytes(), "application/javascript"),
                 "/arms.js": ((HERE / "arms.js").read_bytes(), "application/javascript"),
                 "/config": (json.dumps(man).encode(), "application/json"),
                 "/manifest.mpd": (build_mpd(man, base, a.sid).encode(), "application/dash+xml")}
        httpd = serve(files, decider, done, result)
        profile = tempfile.mkdtemp(prefix="rp_profile_")
        url = f"http://127.0.0.1:{PORT}/player?sid={a.sid}&arm={a.arm}&n={a.n}&start_at={int(a.start_at * 1000)}&play_s={a.play_s}"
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
