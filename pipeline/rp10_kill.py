#!/usr/bin/env python3
"""Stop every process of an RP10 run on this machine (gate, lanes, deciders, segment server, sessions, mahimahi,
Chromium). Operational only (it changes no data).

    python3 pipeline/rp10_kill.py

As rp9_kill.py: the PIDs come from /proc and are filtered here, never by a shell pattern that could match the caller.
The keeper, the look poller, a look being scored (machine 0's poller) and this script are never stopped. SIGTERM, then SIGKILL after 10 s.
"""
from __future__ import annotations

import os
import signal
import time
from pathlib import Path

MARKS = ("gate_rp10.py shard", "realplayer11/decider.py", "realplayer11/server.py",
         "realplayer11/session.py", "multiprocessing.spawn", "multiprocessing.resource_tracker", "mm-delay", "mm-link",
         "chrome-linux/chrome", "chrome_crashpad")
KEEPERS = ("rp10_kill.py", "rp10_machine_keeper.sh", "rp10_look_poller.sh")


def targets() -> list[int]:
    me = {os.getpid(), os.getppid()}
    out = []
    for d in Path("/proc").iterdir():
        if not d.name.isdigit() or int(d.name) in me:
            continue
        try:
            args = (d / "cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
        except OSError:
            continue
        if any(m in args for m in MARKS) and not any(k in args for k in KEEPERS):
            out.append(int(d.name))
    return out


def main() -> None:
    pids = targets()
    for sig in (signal.SIGTERM, signal.SIGKILL):
        for p in pids:
            try:
                os.kill(p, sig)
            except ProcessLookupError:
                pass
        time.sleep(10)
        pids = targets()
        if not pids:
            break
    print(f"rp10_kill: {len(targets())} RP10 processes left")


if __name__ == "__main__":
    main()
