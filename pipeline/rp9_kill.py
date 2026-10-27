#!/usr/bin/env python3
"""Stop every process of an RP9 run (gate, its lanes, deciders, segment server, sessions, mahimahi, Chromium).

    python3 pipeline/rp9_kill.py

Operational only (it changes no data): the PIDs are listed from /proc and filtered here, never by a shell pattern that
could match the caller. SIGTERM, then SIGKILL after 10 s.
"""
from __future__ import annotations

import os
import signal
import time
from pathlib import Path

MARKS = ("gate_rp9.py run", "gate_rp9.py shard", "gate_rp9.py look", "realplayer9/decider.py",
         "realplayer9/server.py", "realplayer9/session.py", "multiprocessing.spawn", "mm-delay", "mm-link",
         "chrome-linux/chrome", "chrome_crashpad")

KEEPERS = ("rp9_kill.py", "rp9_resume.sh", "rp9_machine_keeper.sh", "rp9_look_poller.sh")   # never stopped here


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
    print(f"rp9_kill: {len(targets())} RP9 processes left")


if __name__ == "__main__":
    main()
