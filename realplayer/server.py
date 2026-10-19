#!/usr/bin/env python3
"""Segment server and link shaper of the real-player harness. Runs inside the server network namespace.

    ip netns exec rpsrv python realplayer/server.py --dev rps0 --addr 10.77.0.1 --port 8800 --media realplayer/media

The browser (host namespace) reaches this server only through a veth pair; the server-to-client direction of
the pair (egress of ``--dev``) is shaped by an htb class with a drop-tail FIFO leaf (pfifo, 1000 packets; the
container's kernel has no fq_codel or netem). The namespace's TCP send buffer is capped at 64 kB (``harness.Lane``),
which bounds the data in flight, so the bottleneck queue never holds more than ~64 kB: without it, a near-zero
path RTT and a short queue make TCP collapse at low rates, and a long queue would hold seconds of an abandoned
request's data. The htb rate counts Ethernet frames, so it is set to capacity x 1514/1448: the TCP payload
goodput then equals the trace's capacity, which is what Puffer's delivery rate measures. For one session at a time:

- ``POST /control/arm`` {"id", "bw_kbps": [...], "rtt_ms": [...]} loads a trace (one sample per second). The link
  is unshaped until the session's first media-segment request, which starts the trace clock (t = 0).
- From then on the htb rate is set to the trace's capacity of second i at t = i (absolute schedule), with no floor
  except htb's minimum of 1 kbit/s during a zero-capacity second, and no other factor.
- Every media-segment request waits the trace's RTT at its arrival time before the response is sent (physics v4
  charges the RTT once per request).
- ``POST /control/end`` stops shaping and returns the applied schedule (second, wall offset, rate) and the
  request log (segment, arrival offset, RTT applied, bytes sent, whether the client hung up).

Init segments and the control endpoints are never delayed. Every response carries Cache-Control: no-store.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

SEG = re.compile(r"^/media/r(\d+)/seg(\d+)\.m4s$")
INIT = re.compile(r"^/media/r(\d+)/init\.mp4$")
MIN_RATE_KBIT = 1               # htb cannot be set to zero
UNSHAPED_KBIT = 10_000_000      # 10 Gbit/s outside sessions
CHUNK = 64 * 1024
FRAME_OVERHEAD = 1514 / 1448    # Ethernet frame bytes per TCP payload byte (MSS 1448 with timestamps)


class Shaper:
    """The htb class rate on ``dev`` (root 1:, class 1:1, pfifo leaf), changed on an absolute 1 s schedule."""

    def __init__(self, dev: str) -> None:
        self.dev = dev
        self._tc("qdisc", "replace", "dev", dev, "root", "handle", "1:", "htb", "default", "1")
        self._tc("class", "replace", "dev", dev, "parent", "1:", "classid", "1:1", *self._rate(UNSHAPED_KBIT))
        self._tc("qdisc", "replace", "dev", dev, "parent", "1:1", "handle", "10:", "pfifo", "limit", "1000")
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self.applied: list[tuple[int, float, int]] = []

    @staticmethod
    def _rate(kbit: int) -> list[str]:
        burst = max(3000, int(kbit * 1000 / 8 * 0.005))          # 5 ms of traffic, at least two full packets
        return ["htb", "rate", f"{kbit}kbit", "ceil", f"{kbit}kbit", "burst", str(burst), "cburst", str(burst),
                "quantum", "1514"]

    def _tc(self, *args: str) -> None:
        subprocess.run(["tc", *args], check=True)

    def set(self, kbit: int) -> None:
        self._tc("class", "change", "dev", self.dev, "parent", "1:", "classid", "1:1", *self._rate(kbit))

    def start(self, bw_kbps: list[float], t0: float) -> None:
        self.stop()
        self.applied = []
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, args=(bw_kbps, t0), daemon=True)
        self._thread.start()

    def _run(self, bw: list[float], t0: float) -> None:
        i = 0
        while not self._stop.is_set():
            kbit = max(MIN_RATE_KBIT, int(round(bw[i % len(bw)] * FRAME_OVERHEAD)))   # wraps like the simulator
            self.set(kbit)
            self.applied.append((i, time.monotonic() - t0, kbit))
            i += 1
            self._stop.wait(max(0.0, t0 + i - time.monotonic()))

    def stop(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join()
            self._thread = None
        self.set(UNSHAPED_KBIT)


class Session:
    def __init__(self, sid: str, bw: list[float], rtt: list[float]) -> None:
        self.id, self.bw, self.rtt = sid, bw, rtt
        self.t0: float | None = None
        self.requests: list[dict[str, Any]] = []
        self.lock = threading.Lock()


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server: Any

    def log_message(self, *_: Any) -> None:
        pass

    def _head(self, code: int, length: int, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

    def _json(self, obj: Any, code: int = 200) -> None:
        body = json.dumps(obj).encode()
        self._head(code, len(body), "application/json")
        self.wfile.write(body)

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_POST(self) -> None:
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", "0"))) or b"{}")
        srv = self.server
        if self.path == "/control/arm":
            srv.shaper.stop()
            srv.session = Session(str(body["id"]), [float(x) for x in body["bw_kbps"]], [float(x) for x in body["rtt_ms"]])
            self._json({"armed": srv.session.id})
        elif self.path == "/control/end":
            srv.shaper.stop()
            s = srv.session
            srv.session = None
            self._json({"id": s.id if s else None, "applied": srv.shaper.applied, "requests": s.requests if s else []})
        else:
            self._json({"error": "not found"}, 404)

    def do_GET(self) -> None:
        path = self.path.split("?")[0]
        m_seg, m_init = SEG.match(path), INIT.match(path)
        if not (m_seg or m_init):
            self._json({"error": "not found"}, 404)
            return
        f = self.server.media / path[len("/media/"):]
        data = f.read_bytes()
        rec: dict[str, Any] | None = None
        s = self.server.session
        if m_seg and s is not None:
            now = time.monotonic()
            with s.lock:
                if s.t0 is None:                              # the session's first segment request: t = 0
                    s.t0 = now
                    self.server.shaper.start(s.bw, s.t0)
            t = now - s.t0
            rtt = s.rtt[int(t) % len(s.rtt)] / 1000.0
            rec = {"rung": int(m_seg.group(1)), "seg": int(m_seg.group(2)), "t": t, "rtt_s": rtt, "bytes": 0,
                   "hung_up": False}
            s.requests.append(rec)
            time.sleep(rtt)
        self._head(200, len(data), "video/mp4")
        try:
            for i in range(0, len(data), CHUNK):
                self.wfile.write(data[i:i + CHUNK])
                if rec is not None:
                    rec["bytes"] = i + len(data[i:i + CHUNK])
        except (BrokenPipeError, ConnectionResetError):
            if rec is not None:
                rec["hung_up"] = True
            self.close_connection = True


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dev", required=True)
    ap.add_argument("--addr", required=True)
    ap.add_argument("--port", type=int, default=8800)
    ap.add_argument("--media", required=True)
    a = ap.parse_args()
    srv = ThreadingHTTPServer((a.addr, a.port), Handler)
    srv.daemon_threads = True
    srv.media = Path(a.media)
    srv.shaper = Shaper(a.dev)
    srv.session = None
    print(f"serving {a.media} on {a.addr}:{a.port}, shaping {a.dev}", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
