#!/usr/bin/env python3
"""Decision worker of one lane (a Unix socket), for the dash.js harness.

    python realdash14/decider14.py --socket /tmp/rd14_decider0.sock

Same JSON-lines protocol as ``realplayer13/decider.py`` (first line ``{"policy", "sid"}``; then /decide and /progress calls
that the dash.js custom rules forward). Policies:
- ``robustmpc`` / ``fugu``: Puffer's released code (pin 7694567) behind the C++ I/O-only shim (``released14.build_released``);
  Fugu reads TCP_INFO from the segment server (``control.RealTCP``); no abandonment (as published);
- ``ml_s<k>``: the ML candidate (``control.MeasuredSession``: planner + learned abandon rule) in the Python decision service.
  (The in-browser ONNX build of the same model is the ``ml_onnx`` arm; this service is its offline reference.)
- ``bba``: unused placeholder for the native dash.js arms (they never call the service).
Every /progress answer carries the abandon trigger's probability (per-second logging for the ML arm).
"""
from __future__ import annotations

import argparse
import json
import os
import socket
import sys
import threading
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "realplayer13"))
sys.path.insert(0, str(ROOT / "pipeline" / "r14"))

from control import Download, MeasuredSession, RealTCP  # noqa: E402
from decider import answer  # noqa: E402  (realplayer13/decider.py, unchanged)

RELEASED = ("robustmpc", "fugu")
N_SEGMENTS = 60
LOG_LOCK = threading.Lock()
LOG: Path | None = None


class ReleasedSession(MeasuredSession):
    """MeasuredSession's bookkeeping with Puffer's released algorithm as the policy (no abandonment)."""

    def __init__(self, name: str, sid: str = "") -> None:
        from abr.config import Config
        from abr.eval.simulator import PlayerState
        from abr.policy.lcb import ConformalLCB
        from p4 import sim_config
        import released14
        sc = sim_config(True)
        self.ladder = Config().ladder
        self.window = sc.feature.window
        self.policy = released14.build_released(name)
        self.abandon = None
        self.ps = PlayerState(lcb=ConformalLCB(sc.policy.step_delta))
        self.policy.reset()
        self.policy.bind(RealTCP(sid), N_SEGMENTS)


def make_session(policy: str, sid: str) -> MeasuredSession:
    return ReleasedSession(policy, sid) if policy in RELEASED else MeasuredSession(policy, sid)


def handle(conn: socket.socket) -> None:
    with conn, conn.makefile("rw") as f:
        first = json.loads(f.readline())
        ms = make_session(first["policy"], first.get("sid", ""))
        probs: list[float] = []
        if ms.abandon is not None:
            net, orig = ms.abandon.net, ms.abandon.net.prob

            def prob(x: Any) -> Any:
                p = orig(x)
                probs.append(float(p[0]))
                return p
            net.prob = prob
        f.write("{}\n")
        f.flush()
        for line in f:
            body = json.loads(line)
            n0 = len(probs)
            t0 = time.time()
            reply = answer(ms, body)
            if body["path"] == "/progress":
                reply["prob"] = probs[-1] if len(probs) > n0 else None
            if LOG is not None:
                with LOG_LOCK, open(LOG, "a") as fh:
                    fh.write(json.dumps({"sid": first.get("sid"), "policy": first["policy"], "t": t0, "dt": time.time() - t0,
                                         **body, **reply}) + "\n")
            f.write(json.dumps(reply) + "\n")
            f.flush()


def main() -> None:
    global LOG
    ap = argparse.ArgumentParser()
    ap.add_argument("--socket", required=True)
    a = ap.parse_args()
    if os.environ.get("RD14_CHECKLOG"):
        Path(os.environ["RD14_CHECKLOG"]).mkdir(parents=True, exist_ok=True)
        LOG = Path(os.environ["RD14_CHECKLOG"]) / f"decisions_{os.getpid()}.jsonl"
    import torch
    torch.set_num_threads(1)
    from control import make_policy
    make_policy("ml_s0")                                   # load the checkpoints once, up front
    if os.path.exists(a.socket):
        os.unlink(a.socket)
    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    srv.bind(a.socket)
    os.chmod(a.socket, 0o777)
    srv.listen(4)
    print("ready", flush=True)
    while True:
        conn, _ = srv.accept()
        threading.Thread(target=handle, args=(conn,), daemon=True).start()


if __name__ == "__main__":
    main()
