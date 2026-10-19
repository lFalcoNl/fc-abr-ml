#!/usr/bin/env python3
"""Segment server and link shaper of the real-player harness. Runs inside the server network namespace.

    ip netns exec rpsrv0 python realplayer/server.py --dev rps0 --addr 10.77.0.1 --peer 10.77.0.2 --media realplayer/media \
        --control /tmp/rp_lane0.sock

The browser (host namespace) reaches this server only through a veth pair; the server-to-client direction of
the pair (egress of ``--dev``) is shaped by a token bucket (tbf; the container's kernel has no fq_codel or netem). The namespace's TCP send buffer is capped at 64 kB (``harness.Lane``),
which bounds the data in flight, so the bottleneck queue never holds more than ~64 kB: without it, a near-zero
path RTT and a short queue make TCP collapse at low rates, and a long queue would hold seconds of an abandoned
request's data. The tbf rate counts Ethernet frames, so it is set to capacity x 1514/1448: the TCP payload
goodput then equals the trace's capacity, which is what Puffer's delivery rate measures. For one session at a time:

- control is a JSON-lines Unix socket (``--control``), never the shaped link:
- ``{"cmd": "arm", "id", "bw_kbps": [...], "rtt_ms": [...]}`` loads a trace (one sample per second). The link
  is unshaped until the session's first media-segment request, which starts the trace clock (t = 0).
- From then on the tbf rate is set to the trace's capacity of second i at t = i (absolute schedule), with no floor
  except a minimum of 1 kbit/s during a zero-capacity second (tc cannot set zero), and no other factor.
- Every media-segment request waits the trace's RTT at its arrival time before the response is sent (physics v4
  charges the RTT once per request).
- ``{"cmd": "end"}`` stops shaping and returns the applied schedule (second, wall offset, rate) and the
  request log (segment, arrival offset, RTT applied, bytes sent, whether the client hung up).

Init segments and the control endpoints are never delayed. Every response carries Cache-Control: no-store.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import socket
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

SEG = re.compile(r"^/media/r(\d+)/seg(\d+)\.m4s$")
INIT = re.compile(r"^/media/r(\d+)/init\.mp4$")
MIN_RATE_KBIT = 1               # tc cannot set a zero rate
KICK_PORT = 9                   # discard
UNSHAPED_KBIT = 10_000_000      # 10 Gbit/s outside sessions
QUEUE_LIMIT_B = 2_000_000       # tbf queue; the 64 kB send buffer keeps the real backlog far below it
FRAME_OVERHEAD = 1514 / 1448    # Ethernet frame bytes per TCP payload byte (MSS 1448 with timestamps)


class Shaper:
    """A token bucket (tbf) at the root of ``dev`` whose rate follows the trace on an absolute 1 s schedule.

    tbf, not htb: htb carries the token debt of a packet sent at a very low rate (one packet costs 12 s at 1 kbit/s)
    across a rate change; tbf never sends into debt, and ``tc qdisc change`` refills its bucket. Both lose the
    pending wake-up on a change, hence the kick in ``set`` (without it a one-second outage froze a transfer for
    six seconds after the capacity came back).
    """

    def __init__(self, dev: str, peer: str) -> None:
        self.dev = dev
        self._tc("qdisc", "replace", "dev", dev, "root", "handle", "1:", *self._tbf(UNSHAPED_KBIT))
        self._kick_to = (peer, KICK_PORT)
        self._kick = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self.applied: list[tuple[int, float, int]] = []

    @staticmethod
    def _tbf(kbit: int) -> list[str]:
        burst = max(3028, int(kbit * 1000 / 8 * 0.005))          # 5 ms of traffic, at least two full frames
        return ["tbf", "rate", f"{kbit}kbit", "burst", str(burst), "limit", str(QUEUE_LIMIT_B)]

    def _tc(self, *args: str) -> None:
        subprocess.run(["tc", *args], check=True)

    def set(self, kbit: int) -> None:
        self._tc("qdisc", "change", "dev", self.dev, "root", "handle", "1:", *self._tbf(kbit))
        # A rate change drops the qdisc's pending wake-up, so packets queued during a low-rate second would wait for
        # the next enqueue (a TCP retransmission, seconds later in backoff) instead of leaving at the new rate.
        # One 1-byte datagram to the discard port makes the kernel run the queue now.
        self._kick.sendto(b"k", self._kick_to)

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

    def do_GET(self) -> None:
        arrival = time.monotonic()
        path = self.path.split("?")[0]
        m_seg, m_init = SEG.match(path), INIT.match(path)
        if not (m_seg or m_init):
            self._json({"error": "not found"}, 404)
            return
        f = self.server.media / path[len("/media/"):]
        size = f.stat().st_size
        rec: dict[str, Any] | None = None
        s = self.server.session
        if m_seg and s is not None:
            with s.lock:
                if s.t0 is None:                              # the session's first segment request: t = 0
                    s.t0 = arrival
                    self.server.shaper.start(s.bw, s.t0)
            t = arrival - s.t0
            rtt = s.rtt[int(t) % len(s.rtt)] / 1000.0
            rec = {"rung": int(m_seg.group(1)), "seg": int(m_seg.group(2)), "t": t, "rtt_s": rtt, "bytes": 0,
                   "hung_up": False}
            s.requests.append(rec)
            time.sleep(max(0.0, arrival + rtt - time.monotonic()))     # the RTT counts from the request's arrival
        self._head(200, size, "video/mp4")
        try:
            self.wfile.flush()
            with f.open("rb") as fh:
                sent = self.connection.sendfile(fh)                     # zero-copy: no Python in the data path
            if rec is not None:
                rec["bytes"] = sent
        except (BrokenPipeError, ConnectionResetError):
            if rec is not None:
                rec["hung_up"] = True
            self.close_connection = True


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request: Any, client_address: Any) -> None:
        """A client closing its connection (a browser context ending, an abandoned request) is not an error."""
        import sys
        if not isinstance(sys.exc_info()[1], (ConnectionResetError, BrokenPipeError)):
            super().handle_error(request, client_address)


def control_loop(srv: Any, path: str) -> None:
    """Serve the JSON-lines control socket: arm a session, or end it and return its logs."""
    if os.path.exists(path):
        os.unlink(path)
    ls = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    ls.bind(path)
    ls.listen(4)
    while True:
        conn, _ = ls.accept()
        with conn, conn.makefile("rw") as f:
            body = json.loads(f.readline())
            if body["cmd"] == "arm":
                srv.shaper.stop()
                srv.session = Session(str(body["id"]), [float(x) for x in body["bw_kbps"]],
                                      [float(x) for x in body["rtt_ms"]])
                out: dict[str, Any] = {"armed": srv.session.id}
            else:                                                   # end
                srv.shaper.stop()
                s, srv.session = srv.session, None
                out = {"id": s.id if s else None, "applied": srv.shaper.applied, "requests": s.requests if s else []}
            f.write(json.dumps(out) + "\n")
            f.flush()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dev", required=True)
    ap.add_argument("--addr", required=True)
    ap.add_argument("--peer", required=True, help="the client's address (where the queue kicks are sent)")
    ap.add_argument("--port", type=int, default=8800)
    ap.add_argument("--media", required=True)
    ap.add_argument("--control", required=True, help="Unix socket path of the control channel")
    a = ap.parse_args()
    srv = Server((a.addr, a.port), Handler)
    srv.media = Path(a.media)
    srv.shaper = Shaper(a.dev, a.peer)
    srv.session = None
    threading.Thread(target=control_loop, args=(srv, a.control), daemon=True).start()
    print(f"serving {a.media} on {a.addr}:{a.port}, shaping {a.dev}", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
