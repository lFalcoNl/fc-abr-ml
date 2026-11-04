#!/usr/bin/env python3
"""dash.js harness: Chromium + unmodified dash.js plays the harness media over a mahimahi link; only the bitrate logic differs.

    python realdash14/harness14.py sanity [--only trace:arm,...]

Network, media staging, segment server and link construction are ``realplayer13/harness.py``'s (unchanged, imported):
mm-delay + mm-link per session, 20 s unshaped warm-up, drop-tail queue of half a second at the median capacity. What
changes is the player (dash.js 4.7.4 with an MPD) and the arms (``arms.js``). Output per session: the event log of
``pipeline/r14/metrics/EVENT_LOG_FORMAT.md`` (``events``) plus the harness extras (requests, abandons, decisions, ML
per-second checks, server log, link).
"""
from __future__ import annotations

import argparse
import json
import os
import re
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
sys.path.insert(0, str(ROOT / "third_party" / "itu_p1203"))
import harness as H  # noqa: E402  (realplayer13/harness.py)

MEDIA14 = os.environ.get("RD14_MEDIA")        # dir with r0..r7/{init.mp4,seg1..N.m4s} + media_spec.json (R14 media); unset: the old media


def stage() -> None:
    """RAM staging. Old media: realplayer13's. R14 media: the segment files and media_spec.json under /dev/shm/rp/media14."""
    if not MEDIA14:
        H.stage()
        stage_chrome()
        return
    src, dst = Path(MEDIA14), H.RAM / "media14"
    H.RAM.mkdir(parents=True, exist_ok=True)
    table = json.loads((src / "vmaf_table.json").read_text())["sha256"]          # sha256 of every segment of the official media
    spec = json.loads((src / "media_spec.json").read_text())
    import hashlib

    def bad_files() -> list[str]:
        bad = []
        for r, files in table.items():
            for name, h in files.items():
                if name == "manifest.mpd":
                    continue
                p = dst / f"r{r}" / name
                if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != h:
                    bad.append(f"r{r}/{name}")
        return bad

    if dst.exists() and bad_files():                                              # stale or foreign RAM copy: restage
        shutil.rmtree(dst)
    if not dst.exists():
        for p in sorted(src.glob("r[0-9]/*")):
            if p.name == "init.mp4" or re.match(r"seg\d+\.m4s$", p.name):
                (dst / p.parent.name).mkdir(parents=True, exist_ok=True)
                shutil.copy(p, dst / p.parent.name / p.name)
    bad = bad_files()
    if bad:
        raise SystemExit(f"staged media differ from the official r14-media (vmaf_table.json sha256): {bad[:5]}")
    for r, row in enumerate(spec["sizes_bytes"]):                                  # the decision services' sizes are the served sizes
        for k, n in enumerate(row):
            if (dst / f"r{r}" / f"seg{k + 1}.m4s").stat().st_size != n:
                raise SystemExit(f"media_spec.json sizes differ from the served segment r{r}/seg{k + 1}.m4s")
    shutil.copy(src / "media_spec.json", dst / "media_spec.json")                 # always refreshed
    stage_chrome()
    subprocess.run(["chmod", "-R", "a+rX", str(H.RAM)], check=True)
    os.environ["RD14_MEDIA_SPEC"] = str(dst / "media_spec.json")


CFT = Path(os.environ.get("RD14_CFT", "/home/user/chrome-cft/chrome-linux64"))   # Chrome for Testing 141.0.7390.37 (pipeline/r14/browser/fetch_chrome.sh)


def chrome14() -> Path:
    """The pinned browser for ALL arms: Chrome for Testing (H.264 capable), staged in RAM like the media."""
    return H.RAM / "cft" / "chrome"


def stage_chrome() -> None:
    if not chrome14().exists():
        shutil.copytree(CFT, H.RAM / "cft")
    subprocess.run(["chmod", "-R", "a+rX", str(H.RAM / "cft")], check=True)


def media_dir() -> Path:
    return H.RAM / ("media14" if MEDIA14 else "media")


class SegmentServer(H.SegmentServer):
    """realplayer13's server wrapper, started on server14.py for the R14 media."""

    def __init__(self) -> None:
        script = HERE / "server14.py" if MEDIA14 else ROOT / "realplayer13" / "server.py"
        self.proc = subprocess.Popen([sys.executable, str(script), "--media", str(media_dir()), "--port", str(H.SERVER_PORT)],
                                     stdout=subprocess.DEVNULL)
        _remember(self.proc.pid)
        for _ in range(3000):
            try:
                self.log("_")
                return
            except OSError:
                time.sleep(0.1)
        raise RuntimeError("segment server did not start")


ARMS = ("dashjs_throughput", "dashjs_bola", "svc:robustmpc", "svc:fugu")      # + "svc:ml_s<k>" (ml); descriptive extra: "dashjs_dynamic"
N_SEGMENTS = 49


PIDFILE = Path("/tmp/rd14_pids")


def _remember(pid: int) -> None:
    with PIDFILE.open("a") as fh:
        fh.write(f"{pid}\n")


class Decider14(H.Decider):
    """``decider14.py`` of lane ``n`` on its Unix socket."""

    def __init__(self, n: int) -> None:
        self.socket = f"/tmp/rd14_decider{n}.sock"
        self.proc = subprocess.Popen([sys.executable, str(HERE / "decider14.py"), "--socket", self.socket],
                                     stdout=subprocess.PIPE, text=True)
        assert self.proc.stdout is not None
        if self.proc.stdout.readline().strip() != "ready":
            raise RuntimeError(f"decider {n} did not start")
        _remember(self.proc.pid)


def run_session(decider: Any, sid: str, arm: str, bw_kbps: list[float], rtt_ms: list[float], n_segments: int | None = None, play_s: float = 0.0) -> dict[str, Any]:
    if n_segments is None:
        n_segments = json.loads((media_dir() / "media_spec.json").read_text())["n_segments"] if MEDIA14 else N_SEGMENTS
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
               "--n", str(n_segments), "--play-s", str(play_s), "--start-at", f"{start_at:.3f}", "--decider", decider.socket,
               "--manifest", str(media_dir() / ("media_spec.json" if MEDIA14 else "manifest.json")), "--chrome", str(chrome14() if chrome14().exists() else H.chrome()), "--out", str(out)]
        proc = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=H.SESSION_TIMEOUT_S)
        if not out.exists():
            raise RuntimeError(f"session {sid} produced no result (exit {proc.returncode}): {proc.stderr[-2000:]}")
        res = json.loads(out.read_text())
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if "error" in res:
        raise RuntimeError(f"player error in {sid}: {res['error']}")
    cc = Path("/proc/sys/net/ipv4/tcp_congestion_control").read_text().strip()
    if cc != "bbr":                                              # run integrity: every session is on bbr (set by runner_setup.sh); a different value voids the session
        raise RuntimeError(f"tcp_congestion_control is {cc!r}, not 'bbr'")
    res.setdefault("extra", {})["tcp_cc"] = cc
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
    stage()
    server, decider = SegmentServer(), Decider14(0)
    try:
        with out.open("w") as fh:
            for tname, bw in SANITY_TRACES.items():
                rtt = [40.0] * len(bw)
                for arm in arms:
                    if only and (tname, arm) not in only:
                        continue
                    res = run_session(decider, f"{tname}-{arm.replace(':', '_')}", arm, bw, rtt)
                    fh.write(json.dumps({"trace": tname, **res}) + "\n")
                    fh.flush()
                    print(f"{tname} {arm}: {summary(res)}", flush=True)
    finally:
        server.close()
        decider.close()


def selfcheck(n: int = 8) -> None:
    """Runner self-check: every arm plays n segments over a short synthetic link and must log n segment_loaded events."""
    stage()
    server, decider, bad = SegmentServer(), None, []
    try:
        decider = Decider14(0)
        bw, rtt = [6000.0] * 120, [40.0] * 120
        for arm in ("dashjs_throughput", "dashjs_bola", "dashjs_dynamic", "svc:robustmpc", "svc:fugu", "svc:ml_s0"):
            res = run_session(decider, f"selfcheck-{arm.replace(':', '_')}", arm, bw, rtt, n)
            got = len([e for e in res["events"] if e["type"] == "segment_loaded"])
            print(f"selfcheck {arm}: {got}/{n} segments; {summary(res)}", flush=True)
            if got < n or res["extra"].get("errors"):
                bad.append(arm)
    finally:
        server.close()
        if decider is not None:
            decider.close()
    if bad:
        raise SystemExit(f"SELFCHECK FAILED: {bad}")
    print("selfcheck OK")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sanity", "selfcheck"])
    ap.add_argument("--only", default="", help="comma-separated trace:arm pairs")
    ap.add_argument("--arms", default=",".join(ARMS))
    ap.add_argument("--out", default=str(HERE / "runs" / "sanity.jsonl"))
    a = ap.parse_args()
    if a.cmd == "selfcheck":
        return selfcheck()
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    only = [tuple(x.split(":", 1)) for x in a.only.split(",") if x]
    sanity(Path(a.out), only, tuple(a.arms.split(",")))


if __name__ == "__main__":
    main()
