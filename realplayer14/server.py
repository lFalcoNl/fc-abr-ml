#!/usr/bin/env python3
"""Segment server of the real-player harness: a plain static HTTP/1.1 server on the host.

R13 copy of ``realplayer11/server.py``. Added, for Fugu (pipeline/R13_DESIGN.md section 2d): when a segment request
arrives, the server reads its socket's TCP_INFO (``tcpinfo.read``) into the request's log record (``tcp``), and keeps
the session's latest connection; ``GET /tcpinfo?sid=...`` (from the host, never through the emulated link) returns
``{"live": TCP_INFO of that connection now or null, "segs": {seg: the record of its latest request}}``. Nothing else
changes: the bytes, timing and padding are realplayer11's.

    python realplayer9/server.py --media realplayer/media [--port 8800]

The network between it and the player is emulated by mahimahi (``harness.py``): the player and its decision
service run inside ``mm-delay`` + ``mm-link`` shells and reach this server at the shell's ``$MAHIMAHI_BASE``
address, through the trace-driven link. The server itself adds nothing: no shaping, no waiting.

Every segment file is the encoded media followed by one ISO-BMFF ``free`` box of padding (``media.py``). The
server holds only the media part and the box header in memory and sends the padding's zeros from one shared
buffer: the bytes on the wire are exactly the file's (checked at start), while the working set is ~70 MB instead
of 1.2 GB. A thread keeps it resident (``WARM_EVERY_S``): this VM's memory goes cold within ~20 s of idleness and
faults back at 25-40 MB/s, which delayed responses by seconds when segments were read from files. Responses
carry ``Cache-Control: no-store``, and keeps a per-session request log (the ``sid`` query
parameter): arrival time, rung, segment, bytes sent and whether the client hung up. ``GET /log?sid=...``
returns and forgets a session's log; it is called from the host, never through the emulated link.
"""
from __future__ import annotations

import argparse
import json
import re
import struct
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

import tcpinfo

SEG = re.compile(r"^/media/r(\d+)/seg(\d+)\.m4s$")
INIT = re.compile(r"^/media/r(\d+)/init\.mp4$")


WARM_EVERY_S = 3.0


def load_media(media: Path) -> tuple[dict[str, bytes], dict[str, int], bytes]:
    """{published path: media part incl. the free-box header}, {path: zero bytes after it}, the shared zeros."""
    heads: dict[str, bytes] = {}
    pads: dict[str, int] = {}
    for f in sorted(media.rglob("*.m4s")) + sorted(media.rglob("init.mp4")):
        data = f.read_bytes()
        rel = "/media/" + str(f.relative_to(media))
        if f.suffix == ".m4s":
            n = len(data)
            i = 0                                         # walk the top-level boxes to the trailing free box
            while i < n:
                size = struct.unpack(">I", data[i:i + 4])[0]
                if data[i + 4:i + 8] == b"free" and i + size == n:
                    break
                i += size
            if i >= n or data[i + 8:].count(0) != n - i - 8:
                raise SystemExit(f"{rel}: no trailing all-zero free box")
            heads[rel], pads[rel] = data[:i + 8], n - i - 8
        else:
            heads[rel], pads[rel] = data, 0
    return heads, pads, bytes(max(pads.values()))


class Server(ThreadingHTTPServer):
    daemon_threads = True
    request_queue_size = 64

    def __init__(self, addr: tuple[str, int], media: Path) -> None:
        super().__init__(addr, Handler)
        self.heads, self.pads, self.zeros = load_media(media)
        self.logs: dict[str, list[dict[str, Any]]] = {}
        self.live: dict[str, Any] = {}
        self.lock = threading.Lock()
        threading.Thread(target=self._keep_warm, daemon=True).start()

    def _keep_warm(self) -> None:
        while True:
            for b in self.heads.values():
                b.count(1)
            self.zeros.count(1)
            time.sleep(WARM_EVERY_S)

    def handle_error(self, request: Any, client_address: Any) -> None:
        """A client closing its connection (a browser ending, an abandoned request) is not an error."""
        if not isinstance(sys.exc_info()[1], (ConnectionResetError, BrokenPipeError)):
            super().handle_error(request, client_address)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server: Server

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

    def do_GET(self) -> None:
        arrival = time.time()
        u = urlparse(self.path)
        sid = parse_qs(u.query).get("sid", [""])[0]
        if u.path == "/log":
            with self.server.lock:
                self.server.live.pop(sid, None)
                self._json(self.server.logs.pop(sid, []))
            return
        if u.path == "/tcpinfo":
            with self.server.lock:
                conn = self.server.live.get(sid)
                segs = {str(r["seg"]): r.get("tcp") for r in self.server.logs.get(sid, [])}
            self._json({"live": tcpinfo.read(conn) if conn is not None else None, "segs": segs})
            return
        m_seg, m_init = SEG.match(u.path), INIT.match(u.path)
        if not (m_seg or m_init):
            self._json({"error": "not found"}, 404)
            return
        head, pad = self.server.heads.get(u.path), self.server.pads.get(u.path, 0)
        if head is None:
            self._json({"error": "not found"}, 404)
            return
        rec: dict[str, Any] | None = None
        if m_seg and sid:
            rec = {"rung": int(m_seg.group(1)), "seg": int(m_seg.group(2)), "arrival": arrival, "bytes": 0,
                   "hung_up": False, "tcp": tcpinfo.read(self.connection)}
            with self.server.lock:
                self.server.logs.setdefault(sid, []).append(rec)
                self.server.live[sid] = self.connection
        self._head(200, len(head) + pad, "video/mp4")
        try:
            self.wfile.flush()
            self.connection.sendall(head)
            if pad:
                self.connection.sendall(memoryview(self.server.zeros)[:pad])
            if rec is not None:
                rec["bytes"] = len(head) + pad
        except (BrokenPipeError, ConnectionResetError):
            if rec is not None:
                rec["hung_up"] = True
            self.close_connection = True


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--media", required=True)
    ap.add_argument("--port", type=int, default=8800)
    a = ap.parse_args()
    srv = Server(("0.0.0.0", a.port), Path(a.media))
    print(f"serving {a.media} on port {a.port}", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
