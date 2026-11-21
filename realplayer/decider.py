#!/usr/bin/env python3
"""Long-lived decision worker of one lane, on the host: the exact Python controllers behind a Unix socket.

    python realplayer/decider.py --socket /tmp/rp_decider0.sock

Started once per lane by ``harness`` so torch and the checkpoints load once (on this VM a cold torch import takes
40 s). One connection is one session, in JSON lines:
- first line ``{"policy": name}``: a fresh controller (``control.make_policy``) and ``control.MeasuredSession``;
- then one line per decision ``{"buffer_s", "playing", "last": {...} or null}``, answered ``{"rung": r}``;
  ``last`` is the player's measurement of the previous download, recorded before deciding.
The in-shell session proxy (``session.py``) forwards the player's /decide calls here; a Unix socket crosses the
mahimahi network namespaces without touching the emulated link.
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


def handle(conn: socket.socket) -> None:
    with conn, conn.makefile("rw") as f:
        ms = MeasuredSession(make_policy(json.loads(f.readline())["policy"]))
        f.write("{}\n")
        f.flush()
        for line in f:
            body = json.loads(line)
            if body.get("last"):
                x = body["last"]
                ms.record(Download(int(x["rung"]), x["bytes"] * 8 / 1000.0, float(x["fetch_s"]), float(x["final_s"]),
                                   float(x["ttfb_s"]) * 1000.0, bool(x["abandoned"])))
            f.write(json.dumps({"rung": ms.decide(float(body["buffer_s"]), bool(body["playing"]))}) + "\n")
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
