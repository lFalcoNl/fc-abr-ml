#!/usr/bin/env python3
"""dash.js harness: Chromium + unmodified dash.js plays the harness media over a mahimahi link; only the bitrate logic differs.

    python realdash14/harness14.py sanity [--only trace:arm,...]

Network, media staging, segment server and link construction are ``realplayer13/harness.py``'s (unchanged, imported):
mm-delay + mm-link per session, 20 s unshaped warm-up, drop-tail queue of half a second at the median capacity. What
changes is the player (dash.js 5.2.1 with an MPD) and the arms (``arms.js``). Output per session: the event log of
``pipeline/r14/metrics/EVENT_LOG_FORMAT.md`` (``events``) plus the harness extras (requests, abandons, decisions, ML
per-second checks, server log, link).
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "realplayer13"))
import harness as H  # noqa: E402  (realplayer13/harness.py)

ARMS = ("dashjs_throughput", "dashjs_bola", "svc:robustmpc", "svc:fugu")      # + "svc:ml_s<k>" (ml)
N_SEGMENTS = 49


class Decider14(H.Decider):
    """``decider14.py`` of lane ``n`` on its Unix socket."""

    def __init__(self, n: int) -> None:
        self.socket = f"/tmp/rd14_decider{n}.sock"
        self.proc = subprocess.Popen([sys.executable, str(HERE / "decider14.py"), "--socket", self.socket],
                                     stdout=subprocess.PIPE, text=True)
        assert self.proc.stdout is not None
        if self.proc.stdout.readline().strip() != "ready":
            raise RuntimeError(f"decider {n} did not start")


def run_session(decider: Any, sid: str, arm: str, bw_kbps: list[float], rtt_ms: list[float], n_segments: int = N_SEGMENTS) -> dict[str, Any]:
    work = Path(tempfile.mkdtemp(prefix=f"rd_{sid}_"))
    os.chmod(work, 0o777)
    try:
        down, up = H.write_traces(bw_kbps, work)
        delay, queue = H.link_params(bw_kbps, rtt_ms)
        out = work / "result.json"
        cpu0 = H.cpu_times()
        start_at = time.time() + H.WARMUP_S
        cmd = ["runuser", "-u", H.USER, "--", "mm-delay", str(delay), "mm-link", str(up), str(down),
               "--downlink-queue=droptail", f"--downlink-queue-args=bytes={queue}", "--",
               sys.executable, "-I", "-S", str(HERE / "session.py"), "--sid", sid, "--arm", arm,
               "--n", str(n_segments), "--start-at", f"{start_at:.3f}", "--decider", decider.socket,
               "--manifest", str(H.RAM / "media" / "manifest.json"), "--chrome", str(H.chrome()), "--out", str(out)]
        proc = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=H.SESSION_TIMEOUT_S)
        if not out.exists():
            raise RuntimeError(f"session {sid} produced no result (exit {proc.returncode}): {proc.stderr[-2000:]}")
        res = json.loads(out.read_text())
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if "error" in res:
        raise RuntimeError(f"player error in {sid}: {res['error']}")
    res.update(server=H.SegmentServer.log(sid), arm=arm, cpu_busy=H.cpu_busy(cpu0, H.cpu_times()),
               link={"delay_ms": delay, "queue_bytes": queue})
    return res


def summary(res: dict[str, Any]) -> str:
    ev = res["events"]
    seg = sorted((e for e in ev if e["type"] == "segment_loaded"), key=lambda e: e["index"])
    stalls = 0
    ff = next((e["t"] for e in ev if e["type"] == "first_frame"), None)
    wait = None
    for e in ev:
        if e["type"] == "waiting" and ff is not None:
            wait = e["t"]
        elif e["type"] == "playing" and wait is not None:
            stalls += 1
            wait = None
    start = next(e["t"] for e in ev if e["type"] == "play_request")
    return (f"rungs {''.join(str(e['rung']) for e in seg)} stalls {stalls} (+open {int(wait is not None)}) abandons "
            f"{len(res['extra']['abandons'])} startup {((ff or 0) - start) / 1000:.2f}s cpu {res['cpu_busy']:.2f}")


SANITY_TRACES = H.SANITY_TRACES


def sanity(out: Path, only: list[tuple[str, ...]] | None, arms: tuple[str, ...]) -> None:
    H.stage()
    server, decider = H.SegmentServer(), Decider14(0)
    try:
        with out.open("w") as fh:
            for tname, bw in SANITY_TRACES.items():
                rtt = [40.0] * len(bw)
                for arm in arms:
                    if only and (tname, arm) not in only:
                        continue
                    res = run_session(decider, f"{tname}-{arm.replace(':', '_')}", arm, bw, rtt, 49)
                    fh.write(json.dumps({"trace": tname, **res}) + "\n")
                    fh.flush()
                    print(f"{tname} {arm}: {summary(res)}", flush=True)
    finally:
        server.close()
        decider.close()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sanity"])
    ap.add_argument("--only", default="", help="comma-separated trace:arm pairs")
    ap.add_argument("--arms", default=",".join(ARMS))
    ap.add_argument("--out", default=str(HERE / "runs" / "sanity.jsonl"))
    a = ap.parse_args()
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    only = [tuple(x.split(":", 1)) for x in a.only.split(",") if x]
    sanity(Path(a.out), only, tuple(a.arms.split(",")))


if __name__ == "__main__":
    main()
