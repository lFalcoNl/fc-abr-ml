#!/usr/bin/env python3
"""Long-lived decision worker of one lane, on the host: the exact Python controllers behind a Unix socket.

    python realplayer9/decider.py --socket /tmp/rp9_decider0.sock

Started once per lane by ``harness`` so torch and the checkpoints load once (on this VM a cold torch import takes
40 s). One connection is one session, in JSON lines:
- first line ``{"policy": name}``: a fresh ``control.MeasuredSession`` (controller and abandonment rule);
- a decision ``{"path": "/decide", "buffer_s", "playing", "last": {...} or null}``, answered ``{"rung": r,
  "rule": "a1" | "ml", "check": bool}``; ``last`` is the player's measurement of the previous download, recorded
  before deciding; ``check`` says whether the player must report this download's progress (the ML's rule is on);
- a progress report ``{"path": "/progress", "sec": k, "got_kbit", "ttfb_s", "buffer_s"}`` at second k of the
  download (``buffer_s``: at the request), answered ``{"abandon": bool}`` (the ML's rule,
  ``MeasuredSession.check``).
The in-shell session proxy (``session.py``) forwards the player's /decide and /progress calls here; a Unix socket
crosses the mahimahi network namespaces without touching the emulated link.
"""
from __future__ import annotations

import argparse
import json
import os
import socket
import sys
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from control import Download, MeasuredSession, make_policy  # noqa: E402


def answer(ms: MeasuredSession, body: dict) -> dict:
    """The reply to one forwarded player call."""
    if body["path"] == "/progress":
        ttfb = body.get("ttfb_s")
        return {"abandon": ms.check(float(body["sec"]), float(body["got_kbit"]), None if ttfb is None else float(ttfb),
                                    float(body["buffer_s"]))}
    if body.get("last"):
        x = body["last"]
        ms.record(Download(int(x["rung"]), x["bytes"] * 8 / 1000.0, float(x["fetch_s"]), float(x["final_s"]),
                           float(x["ttfb_s"]) * 1000.0, bool(x["abandoned"])))
    rung = ms.decide(float(body["buffer_s"]), bool(body["playing"]))
    return {"rung": rung, "rule": ms.rule, "check": ms.checking}


def handle(conn: socket.socket) -> None:
    with conn, conn.makefile("rw") as f:
        ms = MeasuredSession(json.loads(f.readline())["policy"])
        f.write("{}\n")
        f.flush()
        for line in f:
            f.write(json.dumps(answer(ms, json.loads(line))) + "\n")
            f.flush()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--socket", required=True)
    a = ap.parse_args()
    import torch
    torch.set_num_threads(1)
    for name in ("ml_s0", "ttp_mpc"):                      # load the code paths and checkpoints once, up front
        make_policy(name)
    if os.path.exists(a.socket):
        os.unlink(a.socket)
    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    srv.bind(a.socket)
    os.chmod(a.socket, 0o777)                              # the in-shell proxy runs as the mahimahi user
    srv.listen(4)
    print("ready", flush=True)
    while True:
        conn, _ = srv.accept()
        threading.Thread(target=handle, args=(conn,), daemon=True).start()


if __name__ == "__main__":
    main()
