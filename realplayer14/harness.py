#!/usr/bin/env python3
"""R14 copy of realplayer13/harness.py (decider sockets rp14_*; sessions carry a liveness limit QUIET_S and keep their browser
profile inside the per-session work directory; see PIPELINE_R14.md 6.3). R13 copy of realplayer11/harness.py (decider sockets rp13_*, sanity runs R13 policies). R11 copy of the RP9 real-player harness (realplayer9/harness.py; only the decider sockets renamed): Chromium plays real VP9 media over a mahimahi link, the exact Python controllers decide.

    python realplayer9/harness.py sanity [--only trace:policy,...]     # synthetic traces only

RP1's harness (``realplayer/``, locked) with one change: each controller downloads with its own abandonment rule,
as in PREREG9's simulator. A comparator runs rule A1 in the page (as in RP1); the ML (PREREG9's frozen candidate)
runs its own rule in the decision worker, which the page asks at every whole second of a download
(``control.MeasuredSession.check``). The media are RP1's (``realplayer/media``, unchanged).

The network is mahimahi (Netravali et al., USENIX ATC 2015), the trace-driven emulator of the ABR literature:
- ``mm-delay D`` adds a one-way propagation delay of D ms in each direction: D is half the window's median RTT, so
  every packet (handshakes, requests, data, ACKs) sees a real round-trip time on the path;
- ``mm-link UPLINK DOWNLINK`` delivers the downlink at the trace's capacity: second s of the window becomes evenly spaced delivery
  opportunities of one 1500-byte packet (one TCP payload of 1448 bytes), so the TCP goodput of second s is the
  trace's capacity, and a zero-capacity second delivers nothing (no floor, no token debt). The uplink is
  200 Mbit/s. The downlink queue is drop-tail, half a second at the window's median capacity (64 kB to 4 MB);
- the trace starts with WARMUP_S seconds at 200 Mbit/s, during which the player loads and fetches its init
  segments; its first media request is sent at exactly WARMUP_S after the link started, so trace second 0 is
  the first request, as in the simulator. The window then repeats (the simulator wraps a session that outlasts
  its trace in the same way).

Inside the emulated link (one mahimahi shell per session, run as the unprivileged user ``rp`` as mahimahi
requires), ``session.py`` serves the player page on the shell's own loopback (never through the link), forwards
the player's decision requests to the lane's long-lived decision worker (``decider.py``, the exact controllers,
torch loaded once) over a Unix socket, and runs headless Chromium as a plain process with a fresh profile (no
automation protocol). The segment server (``server.py``) runs on the host.

This VM's memory goes cold within ~20 s of idleness and faults back at 25-40 MB/s (a cold torch import takes
40 s), so everything on the timing path is kept small and hot: the media and Chromium are staged in RAM
(``/dev/shm/rp``), the server holds only the media parts and sends the padding from one zero buffer, and the
decision workers stay loaded for the whole run.

``to_session`` turns the player's log into the simulator's ``Session``, scored by the same ``metrics4`` as every
simulated result:
- rung, download time and buffer per segment as measured;
- a stall is a "waiting" -> "playing" interval that began with less than STALL_BUFFER_S of video buffered (the
  buffer ran dry, as in Puffer and the simulator); a "waiting" with more buffered is a browser hiccup, kept in the
  log and reported separately, not rebuffering;
- the rebuffering of segment k is the total of the stalls that began while segment k was being fetched;
- startup is the time from the first request to the first "playing" event.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import urllib.request
from collections.abc import Iterator
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

ROOT = Path(os.environ.get("FCABR_REPO") or HERE.parent)   # FCABR_REPO: tests staged elsewhere
MEDIA = ROOT / "realplayer" / "media"       # RP1's media, read only
RAM = Path("/dev/shm/rp")
PINNED_CHROME_SRC = "/opt/pw-browsers/chromium-1194"
PINNED_CHROME_SHA = "85918a9937192b78da8edb51c38a7af4920ac6bd9ba19939ecb0bb724d5a1a95"
CHROME_SRC = Path(os.environ.get("RP14_CHROME_SRC") or PINNED_CHROME_SRC)   # the PINNED build, nothing else
CHROME_SHA = os.environ.get("RP14_CHROME_SHA") or PINNED_CHROME_SHA
SERVER_PORT = 8800
SESSION_TIMEOUT_S = 1200.0
QUIET_S = 180.0                 # R14: a session with no player event for this long is ended (R13: only the 1200 s limit)
STALL_BUFFER_S = 0.2            # a "waiting" event is a stall only when less than this was buffered
WARMUP_S = 20                   # unshaped seconds before the first media request (shell, proxy and Chromium start-up)
UPLINK_KBPS = 200_000
WARMUP_KBPS = 200_000
PACKET_PAYLOAD_B = 1448         # TCP payload of one 1500-byte delivery opportunity
QUEUE_S, QUEUE_MIN_B, QUEUE_MAX_B = 0.5, 64_000, 4_000_000
REPEATS = 3                     # the window repeats after its end, like the simulator's wrap
USER = "rp"                     # mahimahi refuses to run as root


# ------------------------------------------------------------------------------------------- link traces
def opportunities_by_second(kbps_per_second: list[float]) -> Iterator[list[int]]:
    """mahimahi delivery-opportunity timestamps (ms) for per-second capacities, one second at a time: evenly spaced
    within each second."""
    carry = 0.0
    for s, kbps in enumerate(kbps_per_second):
        exact = kbps * 1000 / 8 / PACKET_PAYLOAD_B + carry       # packets this second, fractional part carried
        n = int(exact)
        carry = exact - n
        yield [s * 1000 + int((j + 0.5) * 1000 / n) for j in range(n)]


def opportunities(kbps_per_second: list[float]) -> list[int]:
    """mahimahi delivery-opportunity timestamps (ms) for per-second capacities: evenly spaced within each second."""
    return [t for second in opportunities_by_second(kbps_per_second) for t in second]


def write_traces(bw_kbps: list[float], d: Path) -> tuple[Path, Path]:
    # The downlink trace is written one second at a time (RP9 Amendment 2): the file is byte-identical to joining the
    # whole schedule, but a fast window's schedule held in memory at once ran past 6 GB.
    down, up = d / "down.tr", d / "up.tr"
    with down.open("w") as fh:
        for second in opportunities_by_second([WARMUP_KBPS] * WARMUP_S + list(bw_kbps) * REPEATS):
            fh.write("".join(f"{max(1, t)}\n" for t in second))
    up.write_text("".join(f"{max(1, t)}\n" for t in opportunities([UPLINK_KBPS])))
    return down, up


def link_params(bw_kbps: list[float], rtt_ms: list[float]) -> tuple[int, int]:
    """(one-way delay ms, downlink queue bytes) of a window."""
    delay = max(1, int(round(statistics.median(rtt_ms) / 2)))
    queue = int(min(QUEUE_MAX_B, max(QUEUE_MIN_B, statistics.median(bw_kbps) * 1000 / 8 * QUEUE_S)))
    return delay, queue


# --------------------------------------------------------------------------------------------- RAM staging
def chrome() -> Path:
    return RAM / "chromium" / "chrome-linux" / "chrome"


class ChromeMismatch(SystemExit):
    """The RAM copy of Chromium is not the pinned build (operations-6): no session may start. A SystemExit, so that no
    retry loop swallows it: the lane stops and the keeper's pre-flight check reports the build."""


_SHA_CACHE: dict[tuple[str, int, int, int], str] = {}


def chrome_override() -> bool:
    """L5: True when the environment replaced the pinned build path or sha256 (``RP14_CHROME_SRC`` / ``RP14_CHROME_SHA``;
    for tests only). The gate refuses to play a shard with an override, so an override can never reach a registered row."""
    return str(CHROME_SRC) != PINNED_CHROME_SRC or CHROME_SHA != PINNED_CHROME_SHA


def chrome_sha256() -> str:
    """sha256 of the RAM Chromium binary (cached while the file is unchanged: path, inode, size, mtime). Each row's logs
    carry it and the gate's shard commit can record it."""
    p = chrome()
    st = p.stat()
    key = (str(p), st.st_ino, st.st_size, st.st_mtime_ns)
    if key not in _SHA_CACHE:
        h = hashlib.sha256()
        with p.open("rb") as fh:
            for block in iter(lambda: fh.read(1 << 20), b""):
                h.update(block)
        _SHA_CACHE.clear()
        _SHA_CACHE[key] = h.hexdigest()
    return _SHA_CACHE[key]


def verify_chrome() -> str:
    """The RAM Chromium's sha256, or ChromeMismatch if it is not ``CHROME_SHA`` (or is missing)."""
    if not chrome().exists():
        raise ChromeMismatch(f"no Chromium at {chrome()}: run stage()")
    got = chrome_sha256()
    if got != CHROME_SHA:
        raise ChromeMismatch(f"the RAM Chromium {chrome()} has sha256 {got}, the pinned build has {CHROME_SHA}: refusing to "
                             f"start a session (rebuild /dev/shm/rp from the pinned chromium-1194 via the machine setup)")
    return got


def stage() -> None:
    """Media, Chromium and the player manifest in RAM, the media checked byte for byte against the repository's. Chromium
    is copied from ``CHROME_SRC`` (the pinned chromium-1194) ONLY, and the RAM copy is checked against ``CHROME_SHA``
    whether it was just made or already existed (operations-6)."""
    import filecmp
    RAM.mkdir(parents=True, exist_ok=True)
    if not (RAM / "media").exists():
        shutil.copytree(MEDIA, RAM / "media")
    if chrome().exists() and chrome_sha256() != CHROME_SHA and CHROME_SRC.is_dir():
        shutil.rmtree(RAM / "chromium", ignore_errors=True)      # L5: a RAM copy that differs is made again from the pinned build
        _SHA_CACHE.clear()
    if not chrome().exists():
        if not CHROME_SRC.is_dir():
            raise ChromeMismatch(f"the pinned Chromium {CHROME_SRC} is not installed: run the machine setup")
        shutil.copytree(CHROME_SRC, RAM / "chromium")
    (RAM / "chrome.sha256").write_text(verify_chrome() + "\n")
    names = sorted(str(p.relative_to(MEDIA)) for p in MEDIA.rglob("*") if p.is_file())
    match, bad, err = filecmp.cmpfiles(MEDIA, RAM / "media", names, shallow=False)
    if bad or err:
        raise SystemExit(f"RAM media differ from {MEDIA}: {bad + err}")
    (RAM / "manifest.json").write_text(json.dumps(manifest()))
    subprocess.run(["chmod", "-R", "a+rX", str(RAM)], check=True)


def manifest() -> dict[str, Any]:
    """What the player needs: ladder, buffer rules, segment sizes (kbit, as the simulator) and media-part bytes."""
    from abr.config import Config
    lad = Config().ladder
    m = json.loads((MEDIA / "manifest.json").read_text())
    return {"codec": m["codec"], "n_rungs": lad.n_rungs, "segment_duration_s": lad.segment_duration_s,
            "buffer_cap_s": lad.buffer_cap_s, "startup_buffer_s": lad.startup_buffer_s,
            "sizes_kbit": [list(map(float, row)) for row in lad.real_sizes],
            "media_bytes": [[b - p for b, p in zip(sz, pad)] for sz, pad in zip(m["sizes_bytes"], m["padding_bytes"])]}


# ----------------------------------------------------------------------------------- server and deciders
class Decider:
    """``decider.py`` of lane ``n`` on its Unix socket, loaded once for the run."""

    def __init__(self, n: int) -> None:
        self.socket = f"/tmp/rp14_decider{n}.sock"
        self.proc = subprocess.Popen([sys.executable, str(HERE / "decider.py"), "--socket", self.socket],
                                     stdout=subprocess.PIPE, text=True)
        assert self.proc.stdout is not None
        if self.proc.stdout.readline().strip() != "ready":
            raise RuntimeError(f"decider {n} did not start")

    def close(self) -> None:
        self.proc.terminate()
        self.proc.wait()


class SegmentServer:
    """``server.py`` on the host for the whole run, serving the RAM-staged media."""

    def __init__(self) -> None:
        self.proc = subprocess.Popen([sys.executable, str(HERE / "server.py"), "--media", str(RAM / "media"),
                                      "--port", str(SERVER_PORT)], stdout=subprocess.DEVNULL)
        for _ in range(3000):
            try:
                self.log("_")
                return
            except OSError:
                time.sleep(0.1)
        raise RuntimeError("segment server did not start")

    @staticmethod
    def log(sid: str) -> list[dict[str, Any]]:
        with urllib.request.urlopen(f"http://127.0.0.1:{SERVER_PORT}/log?sid={sid}", timeout=30) as r:
            return json.loads(r.read())

    def close(self) -> None:
        self.proc.terminate()
        self.proc.wait()


# ------------------------------------------------------------------------------------------------ session
def cpu_times() -> tuple[int, int]:
    """(busy, total) jiffies of the whole machine, from /proc/stat."""
    v = [int(x) for x in Path("/proc/stat").read_text().split("\n", 1)[0].split()[1:]]
    idle = v[3] + v[4]                                   # idle + iowait
    return sum(v) - idle, sum(v)


def cpu_busy(a: tuple[int, int], b: tuple[int, int]) -> float:
    """Machine CPU utilisation between two cpu_times() readings (0..1)."""
    return (b[0] - a[0]) / max(1, b[1] - a[1])


def run_session(decider: Decider, sid: str, policy_name: str, bw_kbps: list[float], rtt_ms: list[float],
                n_segments: int) -> dict[str, Any]:
    """Play ``n_segments`` over the window with the controller ``policy_name``; the player's log and the server's."""
    verify_chrome()                                     # operations-6: never play in an unpinned browser
    if decider.proc.poll() is not None:                 # a dead decider fails every session: name it (class decider_dead)
        raise RuntimeError(f"the decider of {decider.socket} is dead (exit {decider.proc.returncode})")
    work = Path(tempfile.mkdtemp(prefix=f"rp_{sid}_"))
    os.chmod(work, 0o777)
    try:
        down, up = write_traces(bw_kbps, work)
        delay, queue = link_params(bw_kbps, rtt_ms)
        out = work / "result.json"
        cpu0 = cpu_times()
        start_at = time.time() + WARMUP_S                 # mm-link's clock starts with the shell, right below
        cmd = ["runuser", "-u", USER, "--", "mm-delay", str(delay), "mm-link", str(up), str(down),
               "--downlink-queue=droptail", f"--downlink-queue-args=bytes={queue}", "--",
               sys.executable, "-I", "-S", str(HERE / "session.py"), "--sid", sid, "--policy", policy_name,
               "--n", str(n_segments), "--quiet", str(QUIET_S), "--start-at", f"{start_at:.3f}", "--decider", decider.socket,
               "--manifest", str(RAM / "manifest.json"), "--chrome", str(chrome()), "--out", str(out)]
        proc = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=SESSION_TIMEOUT_S)
        if not out.exists():
            raise RuntimeError(f"session {sid} produced no result (exit {proc.returncode}): {proc.stderr[-2000:]}")
        res = json.loads(out.read_text())
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if "error" in res:
        raise RuntimeError(f"player error in {sid}: {res['error']}")
    res.update(server=SegmentServer.log(sid), policy=policy_name, cpu_busy=cpu_busy(cpu0, cpu_times()),
               link={"delay_ms": delay, "queue_bytes": queue}, chrome_sha256=chrome_sha256())
    return res


def stalls_of(res: dict[str, Any]) -> list[dict[str, Any]]:
    """The player's "waiting" intervals that are rebuffering (buffer ran dry)."""
    return [s for s in res["stalls"] if float(s["buffer_s"]) < STALL_BUFFER_S]


def to_session(res: dict[str, Any], name: str) -> Any:
    """The simulator's Session from a player log (see the module docstring for the definitions)."""
    from abr.config import Config
    from abr.eval.metrics import Session
    lad = Config().ladder
    log = res["log"]
    rebuf = [0.0] * len(log)
    for s in stalls_of(res):
        rebuf[min(int(s["seg"]), len(log) - 1)] += float(s["end"]) - float(s["start"])
    return Session(rungs=tuple(int(e["rung"]) for e in log), rebuffer_s=tuple(rebuf), ladder=lad, scenario=name,
                   startup_s=float(res["startup_s"]), buffer_before_s=tuple(float(e["buffer_before_s"]) for e in log),
                   download_s=tuple(float(e["fetch_s"]) for e in log), decide_s=tuple(float(e["decide_s"]) for e in log),
                   wrapped_s=max(0.0, float(res["t_end"]) - len(res["bw_kbps"])) if "bw_kbps" in res else 0.0,
                   abandons=sum(1 for e in log if e["abandoned"]))


# ------------------------------------------------------------------------------------------------- sanity
SANITY_TRACES = {"const_1500": [1500.0] * 300, "const_6000": [6000.0] * 300, "const_25000": [25000.0] * 300,
                 "step_8000_800": ([8000.0] * 60 + [800.0] * 60) * 3,
                 "outage_6000": ([6000.0] * 50 + [0.0] * 6 + [300.0] * 10) * 5}


def sanity(out: Path, only: list[tuple[str, ...]] | None = None) -> None:
    """Synthetic traces (no Puffer data), every controller once each, with the simulator's download time per segment.

    Writes ``out`` (JSON lines): per session the player log, the server log and, per segment, the simulator's
    download time for the same request (``_download`` from the request's wall offset with the path RTT).
    """
    from abr.data.traces import Trace, TraceSample
    from abr.eval.simulator import _download
    stage()
    server, decider = SegmentServer(), Decider(0)
    try:
        with out.open("w") as fh:
            for tname, bw in SANITY_TRACES.items():
                rtt = [40.0] * len(bw)
                tr = Trace(tname, 0, tuple(TraceSample(b, r, 0, 0, 0, 0) for b, r in zip(bw, rtt)))
                for pol in ("ml_s0", "fugu", "bba", "bola", "robustmpc"):
                    if only and (tname, pol) not in only:
                        continue
                    res = run_session(decider, f"{tname}-{pol}", pol, bw, rtt, 49)
                    for e in res["log"]:
                        if not e["abandoned"]:
                            e["sim_final_s"] = _download(tr, e["end_t"] - e["final_s"], e["bytes"] * 8 / 1000.0, 0.040)[0]
                    fh.write(json.dumps({"trace": tname, **res}) + "\n")
                    fh.flush()
                    r = [e["final_s"] / e["sim_final_s"] for e in res["log"] if "sim_final_s" in e and e["sim_final_s"] > 1.0]
                    print(f"{tname} {pol}: rungs {''.join(str(e['rung']) for e in res['log'])} stalls "
                          f"{len(stalls_of(res))} (hiccups {len(res['stalls']) - len(stalls_of(res))}) startup "
                          f"{res['startup_s']:.2f}s real/sim dl (>1 s) median "
                          f"{sorted(r)[len(r) // 2] if r else float('nan'):.3f} cpu {res['cpu_busy']:.2f}", flush=True)
    finally:
        server.close()
        decider.close()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sanity"])
    ap.add_argument("--only", default="", help="comma-separated trace:policy pairs to run instead of all")
    ap.add_argument("--out", default=str(HERE / "runs" / "sanity.jsonl"))
    a = ap.parse_args()
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    sanity(Path(a.out), [tuple(x.split(":")) for x in a.only.split(",") if x])


if __name__ == "__main__":
    main()
