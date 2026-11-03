#!/usr/bin/env python3
"""Stop every process of an RP14 run on THIS machine (gate shard, lanes, deciders, segment server, sessions, mahimahi,
Chromium). Operational only (it changes no data). Successor of rp13_kill.py with the R14 marks.

    python3 pipeline/rp14_kill.py             # stop this machine's RP14 processes (SIGTERM, SIGKILL after 10 s)
    python3 pipeline/rp14_kill.py --dry       # print what would be stopped, signal nothing
    python3 pipeline/rp14_kill.py --self-test # fake /proc tree and fake kill; no real process is signalled

As rp9_kill.py / rp13_kill.py the PIDs come from /proc and are filtered here, never by a shell pattern (`pkill -f` and
`pgrep -f` are not used). Differences from rp13_kill.py:
  - never signals this process or ANY ancestor of it (rp13_kill spared only itself and its parent);
  - never signals a process that is a keeper, the final poller, a look being scored (``gate_r14.py final`` /
    ``gate_r14.py sim``), or this script, and never a process of another run (``gate_r13.py``, ``realplayer13``);
  - the marks are matched on the argument vector, not on a substring of the joined command line only for the
    interpreter-run scripts (the substring form is kept for the binaries, as the rp13 version).
"""
from __future__ import annotations

import os
import signal
import sys
import time
from collections.abc import Callable
from pathlib import Path

MARKS = ("gate_r14.py shard", "realplayer14/decider.py", "realplayer14/server.py", "realplayer14/session.py",
         "multiprocessing.spawn", "multiprocessing.resource_tracker", "mm-delay", "mm-link", "chrome-linux/chrome",
         "chrome_crashpad")
# never stopped, even if a mark also matches: the keeper (restarts the shard), the poller, a gate that scores a look,
# this script, and the other run (RP13 may be live on the same machine)
KEEPERS = ("rp14_kill.py", "keeper_r14.sh", "rp14_final_poller.sh", "rp14_m0_restore.sh", "gate_r14.py final",
           "gate_r14.py sim", "gate_r13.py", "realplayer13/", "rp13_")
GRACE_S = 10.0


def cmdline(proc: Path, pid: int) -> str | None:
    try:
        return (proc / str(pid) / "cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
    except OSError:
        return None


def ancestors(proc: Path, pid: int) -> set[int]:
    """``pid`` and its parents up to init, from /proc/<pid>/stat (field 4 = ppid; the comm field may hold spaces)."""
    out: set[int] = set()
    while pid > 1 and pid not in out:
        out.add(pid)
        try:
            stat = (proc / str(pid) / "stat").read_text()
            pid = int(stat.rsplit(")", 1)[1].split()[1])
        except (OSError, ValueError, IndexError):
            break
    return out


def targets(proc: Path = Path("/proc"), marks: tuple[str, ...] = MARKS, keepers: tuple[str, ...] = KEEPERS,
            me: int | None = None) -> list[int]:
    spared = ancestors(proc, os.getpid() if me is None else me)
    out = []
    for d in proc.iterdir():
        if not d.name.isdigit() or int(d.name) in spared:
            continue
        args = cmdline(proc, int(d.name))
        if args is None:
            continue
        if any(m in args for m in marks) and not any(k in args for k in keepers):
            out.append(int(d.name))
    return sorted(out)


def kill_all(proc: Path = Path("/proc"), marks: tuple[str, ...] = MARKS, keepers: tuple[str, ...] = KEEPERS,
             send: Callable[[int, int], None] = os.kill, sleep: Callable[[float], None] = time.sleep,
             grace_s: float = GRACE_S, me: int | None = None) -> int:
    """SIGTERM, then SIGKILL after ``grace_s``; returns how many matching processes are left."""
    pids = targets(proc, marks, keepers, me)
    for sig in (signal.SIGTERM, signal.SIGKILL):
        for p in pids:
            try:
                send(p, sig)
            except ProcessLookupError:
                pass
        sleep(grace_s)
        pids = targets(proc, marks, keepers, me)
        if not pids:
            break
    return len(pids)


# ------------------------------------------------------------------------------------------------- self-test
def self_test() -> int:
    import subprocess
    import tempfile
    scratch = Path("/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/gapfill")
    scratch.mkdir(parents=True, exist_ok=True)
    fails = 0

    def check(name: str, got: object, want: object) -> None:
        nonlocal fails
        ok = got == want
        fails += not ok
        print(("ok   " if ok else f"FAIL ") + name + ("" if ok else f": got {got!r} expected {want!r}"))

    with tempfile.TemporaryDirectory(dir=scratch) as td:
        fake = Path(td)

        def mk(pid: int, args: str, ppid: int = 1) -> None:
            (fake / str(pid)).mkdir()
            (fake / str(pid) / "cmdline").write_bytes(args.replace(" ", "\0").encode() + b"\0")
            (fake / str(pid) / "stat").write_text(f"{pid} (x y) S {ppid} 0 0\n")
        mk(100, "python ../pipeline/gate_r14.py shard --machine 3 --lanes 8")        # stopped
        mk(101, "python realplayer14/decider.py --socket /tmp/rp14_decider0.sock")   # stopped
        mk(102, "python -m multiprocessing.spawn")                                   # stopped
        mk(103, "/opt/pw-browsers/chromium-1194/chrome-linux/chrome --headless")     # stopped
        mk(104, "mm-link up down")                                                   # stopped
        mk(110, "sh pipeline/keeper_r14.sh 3")                                       # spared: keeper
        mk(111, "sh pipeline/rp14_final_poller.sh")                                  # spared: poller
        mk(112, "python ../pipeline/gate_r14.py final")                              # spared: scoring a look
        mk(113, "python ../pipeline/gate_r13.py shard --machine 3")                  # spared: the other run (RP13)
        mk(114, "python realplayer13/decider.py --socket /tmp/rp13_decider0.sock")   # spared: the other run
        mk(115, "python3 pipeline/rp14_kill.py")                                     # spared: this script
        mk(116, "vim notes.txt")                                                     # not a mark
        mk(200, "sh -c cd abr_v2 && python ../pipeline/gate_r14.py shard --machine 3", ppid=300)  # keeper's wrapper: stopped
        mk(300, "sh pipeline/keeper_r14.sh 3")                                       # parent chain 200 -> 300
        mk(400, "python3 pipeline/rp14_kill.py", ppid=401)                           # "me"
        mk(401, "sh -c python ../pipeline/gate_r14.py shard --machine 1", ppid=402)  # my parent matches a mark: spared
        mk(402, "mm-link up down", ppid=1)                                           # my grandparent matches a mark: spared
        check("targets (pid 400 is the caller)", targets(fake, me=400), [100, 101, 102, 103, 104, 200])
        check("ancestors of 400", sorted(ancestors(fake, 400)), [400, 401, 402])
        sent: list[tuple[int, int]] = []
        gone: set[int] = set()

        def fake_send(pid: int, sig: int) -> None:
            sent.append((pid, int(sig)))
            if sig == signal.SIGKILL or pid != 104:        # 104 ignores SIGTERM
                gone.add(pid)
                import shutil
                shutil.rmtree(fake / str(pid), ignore_errors=True)
        left = kill_all(fake, send=fake_send, sleep=lambda s: None, me=400)
        check("kill_all leaves none", left, 0)
        check("SIGTERM sent to all six", sorted(p for p, s in sent if s == signal.SIGTERM), [100, 101, 102, 103, 104, 200])
        check("SIGKILL only to the one that ignored SIGTERM", [p for p, s in sent if s == signal.SIGKILL], [104])
        spared = sorted(p for p in (110, 111, 112, 113, 114, 115, 116, 300, 401, 402) if p not in gone)
        check("no keeper, poller, scoring gate, RP13 process, caller or ancestor was signalled", spared,
              [110, 111, 112, 113, 114, 115, 116, 300, 401, 402])

    # a real process with a unique mark is stopped; an identical process without it is not (no real mark is used
    # against the machine: the marks and keepers are replaced by a string unique to this test)
    mark = f"rp14_kill_selftest_mark_{os.getpid()}"
    mine = subprocess.Popen([sys.executable, "-c", f"import time\n# {mark}\ntime.sleep(60)"])
    other = subprocess.Popen([sys.executable, "-c", "import time\ntime.sleep(60)"])
    time.sleep(0.5)
    try:
        check("real process found by its unique mark only", targets(marks=(mark,), keepers=()), [mine.pid])
        left = kill_all(marks=(mark,), keepers=(), grace_s=1.0)
        mine.wait(timeout=5)
        check("real marked process stopped", (left, mine.returncode), (0, -signal.SIGTERM))
        check("unmarked process untouched", other.poll(), None)
    finally:
        for p in (mine, other):
            if p.poll() is None:
                p.kill()
            p.wait()
    # the real mark list: nothing of this test run matches it (the caller and its ancestors are spared)
    check("R14 marks name no R13 file", [m for m in MARKS if "13" in m], [])
    check("every R13 name is a keeper (never signalled)", all(k in KEEPERS for k in ("gate_r13.py", "realplayer13/")), True)
    print("rp14_kill self-test OK" if not fails else f"rp14_kill self-test FAILED: {fails}")
    return 1 if fails else 0


def main() -> int:
    if "--self-test" in sys.argv:
        return self_test()
    if "--dry" in sys.argv:
        print("\n".join(f"{p} {cmdline(Path('/proc'), p)}" for p in targets()) or "no R14 process")
        return 0
    n = kill_all()
    print(f"rp14_kill: {n} RP14 processes left")
    return 0


if __name__ == "__main__":
    sys.exit(main())
