#!/usr/bin/env python3
"""Stop every process of an R11 real-player run (pilot, lanes, deciders, segment server, sessions, mahimahi, Chromium).

    python3 realplayer11/kill11.py

Operational only. As ``pipeline/rp9_kill.py``, the PIDs come from /proc and are filtered here, never by a shell pattern
that could match the caller; the keeper script and this script are never stopped. SIGTERM, then SIGKILL after 5 s.
"""
from __future__ import annotations

import os
import signal
import time
from pathlib import Path

MARKS = ("realplayer11/pilot11.py", "realplayer11/decider.py", "realplayer11/server.py", "realplayer11/session.py",
         "multiprocessing.spawn", "multiprocessing.resource_tracker", "mm-delay", "mm-link", "chrome-linux/chrome",
         "chrome_crashpad")
KEEP = ("kill11.py", "keep_pilot.sh", "rp9_kill.py")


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
        if any(m in args for m in MARKS) and not any(k in args for k in KEEP):
            out.append(int(d.name))
    return out


def main() -> None:
    for sig in (signal.SIGTERM, signal.SIGKILL):
        for p in targets():
            try:
                os.kill(p, sig)
            except ProcessLookupError:
                pass
        time.sleep(5)
        if not targets():
            break
    print(f"kill11: {len(targets())} processes left")


if __name__ == "__main__":
    main()
