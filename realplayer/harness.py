#!/usr/bin/env python3
"""Real-player harness: Chromium plays real VP9 media over a shaped Linux link, the exact Python controllers decide.

    python realplayer/harness.py sanity [--lane 0]          # synthetic traces only: shaping and physics parity

One lane is one isolated testbed:
- a network namespace ``rpsrv{n}`` holding the segment server and the shaper (``server.py``), joined to the host
  by a veth pair (host 10.77.{n}.2, server 10.77.{n}.1), offloads off so the shaper sees real packets, TCP send buffer
  capped at 64 kB;
- a decision service on 127.0.0.1:{8700 + n} (host loopback, never shaped) that serves the player page and runs
  the controller of the current session (``control.MeasuredSession``);
- headless Chromium launched as a plain process per session (fresh profile directory, no automation protocol: the
  page reports to the decision service by itself), so no cache, connection or instrumentation survives or interferes.

``run_session`` plays one trace with one controller and returns the player's log; ``to_session`` turns that
log into the simulator's ``Session``, scored by the same ``metrics4`` as every simulated result:
- rung, download time and buffer per segment as measured;
- a stall is a "waiting" -> "playing" interval that began with less than STALL_BUFFER_S of video buffered (the
  buffer ran dry, as in Puffer and the simulator); a "waiting" with more buffered is a browser hiccup, kept in the
  log and reported separately, not rebuffering;
- the rebuffering of segment k is the total of the stalls that began while segment k was being fetched;
- startup is the time from the first request to the first "playing" event.
"""
from __future__ import annotations

import argparse
import glob
import json
import socket
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from control import Download, MeasuredSession, make_policy  # noqa: E402

MEDIA = HERE / "media"
SESSION_TIMEOUT_S = 1200.0
STALL_BUFFER_S = 0.2           # a "waiting" event is a stall only when less than this was buffered
SNDBUF_B = 65536                # server TCP send buffer cap: bounds the bottleneck queue (server.py)


def sh(*args: str, check: bool = True) -> None:
    subprocess.run(list(args), check=check, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL if not check else None)


# ------------------------------------------------------------------------------------------------- lane
class Lane:
    """Namespace, veth pair, segment server and decision service of lane ``n``."""

    def __init__(self, n: int) -> None:
        self.n = n
        self.ns, self.host_dev, self.ns_dev = f"rpsrv{n}", f"rph{n}", f"rps{n}"
        self.server_addr, self.host_addr = f"10.77.{n}.1", f"10.77.{n}.2"
        self.media_url = f"http://{self.server_addr}:8800/media"
        self.decide_port = 8700 + n
        self.control_path = f"/tmp/rp_lane{n}.sock"
        self.server: subprocess.Popen[bytes] | None = None
        self.decisions: DecisionService | None = None

    def up(self) -> None:
        self.down()
        sh("ip", "netns", "add", self.ns)
        sh("ip", "link", "add", self.host_dev, "type", "veth", "peer", "name", self.ns_dev)
        sh("ip", "link", "set", self.ns_dev, "netns", self.ns)
        sh("ip", "addr", "add", f"{self.host_addr}/24", "dev", self.host_dev)
        sh("ip", "netns", "exec", self.ns, "ip", "addr", "add", f"{self.server_addr}/24", "dev", self.ns_dev)
        sh("ip", "link", "set", self.host_dev, "up")
        sh("ip", "netns", "exec", self.ns, "ip", "link", "set", self.ns_dev, "up")
        sh("ip", "netns", "exec", self.ns, "ip", "link", "set", "lo", "up")
        for dev, pre in ((self.host_dev, []), (self.ns_dev, ["ip", "netns", "exec", self.ns])):
            sh(*pre, "ethtool", "-K", dev, "tso", "off", "gso", "off", "gro", "off")
        sh("ip", "netns", "exec", self.ns, "sysctl", "-q", "-w", f"net.ipv4.tcp_wmem=4096 {SNDBUF_B} {SNDBUF_B}")
        # static neighbours: ARP must not cross the shaped link (a starved ARP reply in an outage second made the
        # host declare the server unreachable)
        mac_host = Path(f"/sys/class/net/{self.host_dev}/address").read_text().strip()
        mac_ns = subprocess.run(["ip", "netns", "exec", self.ns, "cat", f"/sys/class/net/{self.ns_dev}/address"],
                                capture_output=True, text=True, check=True).stdout.strip()
        sh("ip", "neigh", "replace", self.server_addr, "lladdr", mac_ns, "dev", self.host_dev, "nud", "permanent")
        sh("ip", "netns", "exec", self.ns, "ip", "neigh", "replace", self.host_addr, "lladdr", mac_host, "dev",
           self.ns_dev, "nud", "permanent")
        self.server = subprocess.Popen(["ip", "netns", "exec", self.ns, sys.executable, str(HERE / "server.py"),
                                        "--dev", self.ns_dev, "--addr", self.server_addr, "--peer", self.host_addr,
                                        "--media", str(MEDIA), "--control", self.control_path])
        self.decisions = DecisionService(self.decide_port)
        for _ in range(100):
            try:
                self.control("end", {})
                return
            except OSError:              # the socket is not there yet
                time.sleep(0.1)
        raise RuntimeError("segment server did not start")

    def down(self) -> None:
        if self.server is not None:
            self.server.terminate()
            self.server.wait()
            self.server = None
        if self.decisions is not None:
            self.decisions.close()
            self.decisions = None
        sh("ip", "netns", "del", self.ns, check=False)
        sh("ip", "link", "del", self.host_dev, check=False)

    def control(self, what: str, body: dict[str, Any]) -> dict[str, Any]:
        """One command on the server's Unix control socket (never the shaped link)."""
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
            s.settimeout(30)
            s.connect(self.control_path)
            with s.makefile("rw") as f:
                f.write(json.dumps({"cmd": what, **body}) + "\n")
                f.flush()
                return json.loads(f.readline())


# ------------------------------------------------------------------------------------- decision service
def manifest() -> dict[str, Any]:
    from abr.config import Config
    lad = Config().ladder
    m = json.loads((MEDIA / "manifest.json").read_text())
    return {"codec": m["codec"], "n_rungs": lad.n_rungs, "segment_duration_s": lad.segment_duration_s,
            "buffer_cap_s": lad.buffer_cap_s, "startup_buffer_s": lad.startup_buffer_s,
            "sizes_kbit": [list(map(float, row)) for row in lad.real_sizes],
            "media_bytes": [[b - p for b, p in zip(sz, pad)] for sz, pad in zip(m["sizes_bytes"], m["padding_bytes"])]}


class DecisionService:
    """The player page, the manifest and the controller of the session in progress, on host loopback."""

    def __init__(self, port: int) -> None:
        self.sessions: dict[str, dict[str, Any]] = {}
        self.lock = threading.Lock()
        page, man = (HERE / "player.html").read_bytes(), json.dumps(manifest()).encode()
        svc = self

        class H(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *_: Any) -> None:
                pass

            def _send(self, body: bytes, ctype: str) -> None:
                self.send_response(200)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(body)

            def do_GET(self) -> None:
                path = self.path.split("?")[0]
                self._send(*((page, "text/html") if path == "/player" else (man, "application/json")))

            def do_POST(self) -> None:
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                s = svc.sessions[body["sid"]]
                if self.path == "/decide":
                    with svc.lock:
                        if body.get("last"):
                            x = body["last"]
                            s["ms"].record(Download(int(x["rung"]), x["bytes"] * 8 / 1000.0, float(x["fetch_s"]),
                                                    float(x["final_s"]), float(x["ttfb_s"]) * 1000.0, bool(x["abandoned"])))
                        rung = s["ms"].decide(float(body["buffer_s"]), bool(body["playing"]))
                    self._send(json.dumps({"rung": rung}).encode(), "application/json")
                else:                                                           # /done
                    s["result"] = body
                    s["done"].set()
                    self._send(b"{}", "application/json")

        self.httpd = ThreadingHTTPServer(("127.0.0.1", port), H)
        self.httpd.daemon_threads = True
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def open(self, sid: str, policy_name: str) -> threading.Event:
        ev = threading.Event()
        self.sessions[sid] = {"ms": MeasuredSession(make_policy(policy_name)), "done": ev, "result": None}
        return ev

    def close(self) -> None:
        self.httpd.shutdown()
        self.httpd.server_close()


# ------------------------------------------------------------------------------------------------ session
CHROME_FLAGS = ["--headless", "--no-sandbox", "--autoplay-policy=no-user-gesture-required", "--mute-audio",
                "--no-first-run", "--no-default-browser-check", "--disable-background-networking",
                "--disable-component-update", "--disable-sync", "--disable-extensions", "--disable-default-apps",
                "--disable-background-timer-throttling", "--disable-renderer-backgrounding",
                "--disable-backgrounding-occluded-windows", "--disable-dev-shm-usage"]


def chromium() -> str:
    return sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux/chrome"))[-1]


def cpu_times() -> tuple[int, int]:
    """(busy, total) jiffies of the whole machine, from /proc/stat."""
    v = [int(x) for x in Path("/proc/stat").read_text().split("\n", 1)[0].split()[1:]]
    idle = v[3] + v[4]                                   # idle + iowait
    return sum(v) - idle, sum(v)


def cpu_busy(a: tuple[int, int], b: tuple[int, int]) -> float:
    """Machine CPU utilisation between two cpu_times() readings (0..1)."""
    return (b[0] - a[0]) / max(1, b[1] - a[1])


def run_session(lane: Lane, sid: str, policy_name: str, bw_kbps: list[float], rtt_ms: list[float],
                n_segments: int) -> dict[str, Any]:
    """Play ``n_segments`` over the trace with the controller ``policy_name``; the player log plus the server's."""
    import shutil
    import tempfile
    assert lane.decisions is not None
    cpu0 = cpu_times()
    done = lane.decisions.open(sid, policy_name)
    lane.control("arm", {"id": sid, "bw_kbps": bw_kbps, "rtt_ms": rtt_ms})
    profile = tempfile.mkdtemp(prefix="rp_profile_")
    url = f"http://127.0.0.1:{lane.decide_port}/player?sid={sid}&n={n_segments}&media={lane.media_url}"
    proc = subprocess.Popen([chromium(), *CHROME_FLAGS, f"--user-data-dir={profile}", url],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        if not done.wait(SESSION_TIMEOUT_S):
            raise TimeoutError(f"session {sid} did not finish")
    finally:
        proc.terminate()
        try:
            proc.wait(10)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
        shutil.rmtree(profile, ignore_errors=True)
        server_log = lane.control("end", {})
    res = dict(lane.decisions.sessions.pop(sid)["result"])
    if "error" in res:
        raise RuntimeError(f"player error in {sid}: {res['error']}")
    res["server"] = server_log
    res["policy"] = policy_name
    res["cpu_busy"] = cpu_busy(cpu0, cpu_times())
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
def sanity(lane_n: int, out: Path, only: list[tuple[str, ...]] | None = None) -> None:
    """Synthetic traces (no Puffer data): constant capacities and a step trace, every controller once each.

    Writes ``out`` (JSON lines): per session the player log, the server log and, per segment, the simulator's
    download time for the same request (``_download`` from the request's wall offset with the RTT applied).
    """
    from abr.eval.simulator import _download
    from abr.data.traces import Trace, TraceSample
    traces = {"const_1500": [1500.0] * 300, "const_6000": [6000.0] * 300, "const_25000": [25000.0] * 300,
              "step_8000_800": ([8000.0] * 60 + [800.0] * 60) * 3,
              "outage_6000": ([6000.0] * 50 + [0.0] * 6 + [300.0] * 10) * 5}
    lane = Lane(lane_n)
    lane.up()
    try:
        with out.open("w") as fh:
            for tname, bw in traces.items():
                rtt = [40.0] * len(bw)
                tr = Trace(tname, 0, tuple(TraceSample(b, r, 0, 0, 0, 0) for b, r in zip(bw, rtt)))
                for pol in ("ml_s0", "ttp_mpc", "mpc", "pensieve_puffer"):
                    if only and (tname, pol) not in only:
                        continue
                    res = run_session(lane, f"{tname}-{pol}", pol, bw, rtt, 49)
                    for e in res["log"]:
                        if not e["abandoned"]:
                            e["sim_final_s"] = _download(tr, e["end_t"] - e["final_s"], e["bytes"] * 8 / 1000.0, 0.040)[0]
                    fh.write(json.dumps({"trace": tname, **res}) + "\n")
                    fh.flush()
                    r = [e["final_s"] / e["sim_final_s"] for e in res["log"] if "sim_final_s" in e and e["sim_final_s"] > 1.0]
                    print(f"{tname} {pol}: rungs {''.join(str(e['rung']) for e in res['log'])} stalls "
                          f"{len(stalls_of(res))} (hiccups {len(res['stalls']) - len(stalls_of(res))}) startup {res['startup_s']:.2f}s real/sim dl (>1 s) median "
                          f"{sorted(r)[len(r) // 2] if r else float('nan'):.3f} cpu {res['cpu_busy']:.2f}", flush=True)
    finally:
        lane.down()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sanity"])
    ap.add_argument("--lane", type=int, default=0)
    ap.add_argument("--only", default="", help="comma-separated trace:policy pairs to run instead of all")
    ap.add_argument("--out", default=str(HERE / "runs" / "sanity.jsonl"))
    a = ap.parse_args()
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    sanity(a.lane, Path(a.out), [tuple(x.split(":")) for x in a.only.split(",") if x])


if __name__ == "__main__":
    main()
