#!/usr/bin/env python3
"""R14: the registered comparators as the authors' RELEASED code (owner rule, DECISIONS 2026-11-03 16:35Z/16:40Z/20:15Z).

    python pipeline/r14/released14.py build                       # cmake-build third_party/puffer_shim/build/puffer_adapter
    python pipeline/r14/released14.py selftest                    # the adapter's canned-observation self-test
    cd abr_v2 && nice -n 19 python3 ../pipeline/r14/released14.py parity --split rp9 --n 200 [--workers 2]

The four registered arms (pipeline/comparator_defaults14.json "registered": fugu, bba, mpc, robustmpc) are Puffer's
C++ algorithms (StanfordSNR/puffer@7694567, vendored byte-identical, third_party/manifest14.json) compiled unchanged
into ``puffer_adapter`` (third_party/puffer_shim). This module only moves inputs and outputs:

* ``PufferArm`` implements the harness's Policy protocol (abr_v2/src/abr/policy/base.py:42-57: ``name``, ``reset()``,
  ``decide(state) -> int``) and keeps one adapter process alive per arm (JSON lines over stdin/stdout, ~0.1-1 ms per
  decision). ``decide`` returns the adapter's rung verbatim.
* ``observation_from_state`` / ``observation_from_browser``: unit conversion only (kbit -> bytes, s -> ms, TCP_INFO
  in ttp.py units -> the kernel's integer units of Puffer's ``TCPInfo``/``Chunk``, abr_algo.hh:18-28, socket.hh:81-88).
* No fetch rule: Puffer's ABR interface cannot abort a chunk (abr_algo.hh:15-46), so in the simulator a registered
  arm is played with ``fetch_none`` (the no-abandonment branch of abandon.fetch_a1, abandon.py:84-85) and in the
  browser with rule "none". A PufferArm has no ``fetch_rule`` attribute and no startup wrapper.
* TCP_INFO: like Fugu's port (fugu13.py:90-139), the arm reads a TCP source bound per session: ``SimTCP`` in the
  simulator (bound before ``simulate`` exactly as from_findings14.play_one14 binds Fugu, from_findings14.py:808-810),
  ``control.RealTCP`` in the browser (control.py:221-251). linear_bba / mpc never read the TCP fields.
* ``build_released(name)`` reads ONLY pipeline/comparator_defaults14.json, verifies the vendored files against the
  manifest (once per process) and the adapter build stamp, and takes no parameters.

``parity`` (LEDGER R14F-dev-pool-parity, descriptive): each window is played by the released arm (no abandonment);
at every decision our port is asked on the SAME State (shadowed, its answer not used) and disagreements are counted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = Path(os.environ.get("FCABR_REPO") or HERE.parent.parent)
for _p in (REPO / "pipeline", REPO / "abr_v2" / "src", HERE):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

TABLE = REPO / "pipeline" / "comparator_defaults14.json"
SHIM = REPO / "third_party" / "puffer_shim"
BUILD = SHIM / "build"
ADAPTER = Path(os.environ.get("PUFFER_ADAPTER") or BUILD / "puffer_adapter")
STAMP = BUILD / "stamp14.json"
PUFFER = REPO / "third_party" / "StanfordSNR" / "puffer@7694567162669c9067123bcf09c7f1a712f42e7e"
COMPILED = ["src/abr/abr_algo.hh", "src/abr/abr_algo.cc", "src/abr/linear_bba.hh", "src/abr/linear_bba.cc",
            "src/abr/mpc.hh", "src/abr/mpc.cc", "src/abr/puffer.hh", "src/abr/puffer.cc", "src/abr/puffer_ttp.hh",
            "src/abr/puffer_ttp.cc", "src/util/media_formats.hh", "src/util/media_formats.cc", "src/util/yaml.hh",
            "src/util/filesystem.hh"]
SHIM_FILES = ["adapter.cc", "CMakeLists.txt", "include/ws_client.hh", "include/channel.hh", "include/config.h"]
TIMESCALE = 90000                 # Puffer's timescale; 4.004 s = 360360 / 90000
PKT = 1500.0
OUT = HERE / "results_released14"
_VERIFIED: dict[str, bool] = {}


# ------------------------------------------------------------------------------------------------ table / build
def table() -> dict[str, Any]:
    return json.loads(TABLE.read_text())


def registered() -> list[str]:
    """The registered comparator names, from the committed table only."""
    t = table()
    return [k for k in t["registered"] if t["comparators"][k].get("registered") is True]


def _sources_digest() -> dict[str, str]:
    out = {f"puffer/{p}": hashlib.sha256((PUFFER / p).read_bytes()).hexdigest() for p in COMPILED}
    out.update({f"shim/{p}": hashlib.sha256((SHIM / p).read_bytes()).hexdigest() for p in SHIM_FILES})
    return out


def build_adapter(ttp: bool = True) -> None:
    """cmake build of puffer_adapter from the vendored files in place; writes the stamp (sha256 of every input)."""
    import torch
    tdir = os.path.dirname(torch.__file__)
    subprocess.run(["cmake", "-S", str(SHIM), "-B", str(BUILD), f"-DPUFFER_TTP={'ON' if ttp else 'OFF'}",
                    f"-DTORCH_DIR={tdir}"], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["nice", "-n", "19", "cmake", "--build", str(BUILD), "-j2"], check=True)
    STAMP.write_text(json.dumps({"ttp": ttp, "torch": torch.__version__, "sources": _sources_digest(),
                                 "binary_sha256": hashlib.sha256(ADAPTER.read_bytes()).hexdigest()}, indent=1) + "\n")


def check_build() -> dict[str, Any]:
    """The adapter exists and was built from exactly the current vendored + shim files."""
    if not ADAPTER.is_file() or not STAMP.is_file():
        raise RuntimeError(f"puffer_adapter not built: run `python {Path(__file__).name} build`")
    st = json.loads(STAMP.read_text())
    if st["sources"] != _sources_digest():
        raise RuntimeError("puffer_adapter was built from different sources than the vendored/shim files now: rebuild")
    if st["binary_sha256"] != hashlib.sha256(ADAPTER.read_bytes()).hexdigest():
        raise RuntimeError("puffer_adapter binary differs from its build stamp: rebuild")
    return st


def verify_vendor() -> None:
    if not _VERIFIED.get("ok"):
        import vendor14
        probs = vendor14.verify(online=False)
        if probs:
            raise RuntimeError("vendored comparator code differs from third_party/manifest14.json:\n" + "\n".join(probs))
        check_build()
        _VERIFIED["ok"] = True


# ---------------------------------------------------------------------------------------------- the adapter I/O
class Adapter:
    """One long-lived puffer_adapter process (line protocol, see third_party/puffer_shim/adapter.cc)."""

    def __init__(self, path: Path = ADAPTER) -> None:
        log = os.environ.get("RELEASED14_ADAPTER_LOG")
        self._err = open(log, "a") if log else subprocess.DEVNULL
        # one intra-op thread (harness-level, like torch.set_num_threads(1) in every worker): <= 1 CPU per adapter
        env = {**os.environ, "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"}
        self.p = subprocess.Popen([str(path)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self._err,
                                  text=True, bufsize=1, env=env)

    def call(self, msg: dict[str, Any]) -> dict[str, Any]:
        assert self.p.stdin is not None and self.p.stdout is not None
        self.p.stdin.write(json.dumps(msg, separators=(",", ":")) + "\n")
        self.p.stdin.flush()
        line = self.p.stdout.readline()
        if not line:
            raise RuntimeError(f"puffer_adapter exited (code {self.p.poll()})")
        r = json.loads(line)
        if "error" in r:
            raise RuntimeError(f"puffer_adapter: {r['error']}")
        return r

    def close(self) -> None:
        if self.p.poll() is None:
            self.p.stdin.close()  # type: ignore[union-attr]
            self.p.wait(timeout=5)

    def __del__(self) -> None:
        try:
            self.close()
        except Exception:  # noqa: BLE001
            pass


# --------------------------------------------------------------------------------------------- unit conversion
def tcp_ints(tcp5: tuple[float, float, float, float, float] | None) -> list[int] | None:
    """ttp.py units (delivery_rate pkts/s, cwnd, in_flight, min_rtt s, rtt s; fugu13.TCP5, tcpinfo.fugu5) -> Puffer's
    TCPInfo integers [cwnd, in_flight, min_rtt us, rtt us, delivery_rate B/s] (socket.hh:81-88). Rounding to the
    integer the kernel reports is the only change; puffer_ttp.cc:144-148 divides them back."""
    if tcp5 is None:
        return None
    rate, cwnd, fl, mrtt, rtt = (float(x) for x in tcp5)
    v = [round(cwnd), round(fl), round(mrtt * 1e6), round(rtt * 1e6), round(rate * PKT)]
    if min(v) < 0:
        raise ValueError(f"negative TCP field {tcp5}")
    return v


def media_table(ladder: Any, ssim_raw: list[list[float]], n_segments: int) -> tuple[list[list[int]], list[list[float]]]:
    """Sizes (bytes) and SSIM index of segments 0..n-1 at every rung, from the harness's media manifest (kbit,
    abr.config real_sizes, indexed seg % len as simulator.player_step does) and the SSIM table (seg % len as metrics13)."""
    sizes, ssim = [], []
    for k in range(n_segments):
        sizes.append([round(float(ladder.real_sizes[r][k % len(ladder.real_sizes[r])]) * 1000.0 / 8.0)
                      for r in range(ladder.n_rungs)])
        ssim.append([float(ssim_raw[r][k % len(ssim_raw[r])]) for r in range(ladder.n_rungs)])
    return sizes, ssim


def formats(ladder: Any, res: list[list[int]]) -> list[str]:
    """Puffer VideoFormat strings '<w>x<h>-<crf>' (media_formats.cc:10-25); the crf field carries the rung index."""
    return [f"{res[r][0]}x{res[r][1]}-{r}" for r in range(ladder.n_rungs)]


def observation_from_state(state: Any, arm: PufferArm, k: int) -> dict[str, Any]:
    """The adapter's "step" message for decision k >= 1 from the simulator's / MeasuredSession's State: the ack of
    chunk k-1 (as delivered: its rung, SSIM index, size, transmission time, TCP at its send) and the decision inputs
    (next segment k, the buffer the player reports, TCP now). Unit conversion only."""
    tcp_prev = tcp_now = None
    if arm.tcp is not None:
        tcp_prev, tcp_now = arm.tcp.at_send(k - 1), arm.tcp.at_send(k)
    r = int(state.last_rung)
    ack = {"rung": r, "ssim": arm.ssim_of(r, k - 1), "size": round(float(state.size_history_kbit[-1]) * 1000.0 / 8.0),
           "trans_time_ms": round(float(state.download_history_s[-1]) * 1000.0), "tcp": tcp_ints(tcp_prev)}
    return {"cmd": "step", "ack": ack, "decide": {"seg": k, "buffer_s": float(state.buffer_s), "tcp": tcp_ints(tcp_now)}}


def observation_from_browser(download: Any, tcp: dict[str, float] | None, arm: PufferArm, k: int) -> dict[str, Any]:
    """The ack of chunk k-1 from the real player: a control.Download (rung, size_kbit, fetch_s) and the segment
    server's TCP_INFO dict at that chunk's send (tcpinfo.read: cwnd, in_flight, min_rtt_us, rtt_us,
    delivery_rate_Bps). Unit conversion only. (A PufferArm bound to control.RealTCP builds the same message from
    MeasuredSession's State; this helper exists for a decider that forwards downloads directly.)"""
    t = None if tcp is None else [round(tcp["cwnd"]), round(tcp["in_flight"]), round(tcp["min_rtt_us"]),
                                  round(tcp["rtt_us"]), round(tcp["delivery_rate_Bps"])]
    return {"rung": int(download.rung), "ssim": arm.ssim_of(int(download.rung), k - 1),
            "size": round(float(download.size_kbit) * 1000.0 / 8.0), "trans_time_ms": round(float(download.fetch_s) * 1000.0),
            "tcp": t}


# ------------------------------------------------------------------------------------------------- the arm
class PufferArm:
    """A registered comparator: Puffer's released algorithm behind puffer_adapter (Policy protocol, base.py:42-57)."""

    def __init__(self, name: str, abr_name: str, abr_config: dict[str, Any], ladder: Any, ssim_raw: list[list[float]],
                 res: list[list[int]]) -> None:
        self._name, self.abr_name, self.abr_config = name, abr_name, dict(abr_config)
        self.lad, self.ssim_raw, self.formats = ladder, ssim_raw, formats(ladder, res)
        self.vduration = round(ladder.segment_duration_s * TIMESCALE)
        if abs(self.vduration / TIMESCALE - ladder.segment_duration_s) > 1e-12:
            raise ValueError("segment duration is not a whole number of 1/90000 s")
        self.tcp: Any = None
        self.n_segments: int | None = None
        self._adapter: Adapter | None = None
        self._open = False
        self._inspect = False              # parity only: also return Puffer's Q-values (read after the decision)
        self.last_q: list[float | None] | None = None
        self.k = 0

    @property
    def name(self) -> str:
        return self._name

    def bind(self, tcp: Any, n_segments: int | None = None) -> None:
        """Per session: the TCP_INFO source (SimTCP / RealTCP) and the session's segment count (VOD: all ready).
        With a SimTCP the count is the simulator's own (simulator.n_segments_for)."""
        self.tcp = tcp
        if n_segments is None and hasattr(tcp, "trace"):
            from abr.eval.simulator import n_segments_for
            n_segments = n_segments_for(tcp.trace, tcp.lad)
        self.n_segments = n_segments

    def reset(self) -> None:
        self.k = 0
        self._open = False

    def ssim_of(self, rung: int, seg: int) -> float:
        row = self.ssim_raw[rung]
        return float(row[seg % len(row)])

    def _new_session(self) -> None:
        if self.n_segments is None:
            raise RuntimeError(f"{self._name}: bind(tcp, n_segments) before the session")
        if self._adapter is None:
            self._adapter = Adapter()
        sizes, ssim = media_table(self.lad, self.ssim_raw, self.n_segments)
        self._adapter.call({"cmd": "new", "abr": self.abr_name, "config": self.abr_config, "timescale": TIMESCALE,
                            "vduration": self.vduration, "formats": self.formats, "sizes": sizes, "ssim": ssim,
                            "inspect": self._inspect})
        self._open = True

    def decide(self, state: Any) -> int:
        """Decision k = 1, 2, ... (chunk 0 is the harness's rung 0, simulator.py:309-310): the adapter's answer."""
        self.k += 1
        if self.tcp is not None:
            self.tcp.observe(state)
        if not self._open:
            self._new_session()
        r = self._adapter.call(observation_from_state(state, self, self.k))  # type: ignore[union-attr]
        self.last_q = r.get("q")
        return int(r["rung"])

    def close(self) -> None:
        if self._adapter is not None:
            self._adapter.close()
            self._adapter = None


def build_released(name: str) -> PufferArm:
    """The registered comparator ``name``, built from pipeline/comparator_defaults14.json only (no parameters)."""
    t = table()
    c = t["comparators"].get(name)
    if c is None or c.get("registered") is not True:
        raise ValueError(f"{name!r} is not a registered released comparator ({registered()})")
    verify_vendor()
    cfg = dict(c["abr_config"])
    allowed = {"model_dir"}
    if set(cfg) - allowed:
        raise ValueError(f"{name}: abr_config keys {set(cfg) - allowed} not allowed")
    if "model_dir" in cfg:
        if cfg["model_dir"] != c["params"]["model_dir"]["value"]:
            raise ValueError(f"{name}: abr_config.model_dir differs from params.model_dir")
        cfg["model_dir"] = str(REPO / cfg["model_dir"])
        if json.loads(STAMP.read_text()).get("ttp") is not True:
            raise RuntimeError("puffer_adapter was built without puffer_ttp")
    from abr.config import Config
    ss = json.loads((REPO / "pipeline" / "p13" / "ssim_ladder.json").read_text())
    return PufferArm(name, c["abr_name"], cfg, Config().ladder, ss["ssim"], ss["res"])


def fetch_none(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float,
               playing: bool, wrap: bool) -> Any:
    """No abandonment (Puffer's published behaviour): exactly abandon.fetch_a1's no-abandon branch (abandon.py:84-85)."""
    from abr.eval.abandon import Fetch, _deliver
    end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
    return Fetch(rung, end - t0, end - t0, False, 0.0, capped)


def bind_sim(pol: Any, w: Any, tcp_stats: dict[str, float]) -> None:
    """Bind a fresh SimTCP for window ``w`` (as from_findings14.play_one14 does for Fugu, from_findings14.py:808-810)."""
    from abr.config import Config
    from abr.policy.fugu13 import SimTCP
    pol.bind(SimTCP(w, Config().ladder, tcp_stats["cwnd_over_bdp"], tcp_stats["inflight_over_cwnd"]))


def play_released(pol: PufferArm, w: Any, tcp_stats: dict[str, float], variants: bool = False) -> tuple[dict[str, float], Any]:
    """One window with a registered arm: SimTCP bound, no abandonment, through from_findings14.play_one14 unchanged."""
    import from_findings14 as ff
    bind_sim(pol, w, tcp_stats)
    return ff.play_one14(pol, w, tcp_stats, fetch_none, variants)


# ---------------------------------------------------------------------------------------------------- parity
def released_ttp13() -> Any:
    """The RELEASED TTP weights (bbr-20220115-1 cpp-i.pt, float64 Sequential Linear-ReLU-Linear-ReLU-Linear) as a
    fugu13.TTP13 for our port, so port and released code use the same network."""
    import torch

    from abr.policy.fugu13 import TTP13
    md = REPO / table()["comparators"]["fugu"]["params"]["model_dir"]["value"]
    nets = []
    for i in range(5):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", FutureWarning)
            m = torch.jit.load(str(md / f"cpp-{i}.pt"), map_location="cpu")
        sd = m.state_dict()
        meta = json.loads((md / f"cpp-meta-{i}.json").read_text())
        nets.append({"layers": [[sd[f"{j}.weight"].double().T.tolist(), sd[f"{j}.bias"].double().tolist()] for j in (0, 2, 4)],
                     "obs_mean": meta["obs_mean"], "obs_std": meta["obs_std"], "_module": m})
    ttp = TTP13(nets)
    import numpy as np
    rng = np.random.default_rng(0)
    for i, n in enumerate(nets):                    # the conversion reproduces the TorchScript module
        x = rng.normal(size=(8, 62)) * np.asarray(n["obs_std"]) + np.asarray(n["obs_mean"])
        sd = np.where(np.asarray(n["obs_std"]) != 0, np.asarray(n["obs_std"]), 1.0)
        with torch.no_grad():
            ref = torch.softmax(n["_module"](torch.from_numpy((x - np.asarray(n["obs_mean"])) / sd)), 1).numpy()
        assert np.allclose(ttp.probs(i, x), ref, atol=1e-12), f"TTP13 conversion differs from cpp-{i}.pt"
    return ttp


def _port_fugu(ttp: Any) -> Any:
    """Our port fugu13.FuguPolicy (released weights, a1_start=False, no StartupLowest), recording its Q-values: the
    same arithmetic as FuguPolicy._dp (fugu13.py:239-267), returning q as well (parity reporting only)."""
    import metrics13
    import numpy as np

    from abr.config import Config
    from abr.policy import fugu13 as F

    class QFugu(F.FuguPolicy):
        last_q: Any = None

        def _dp(self, prob: Any, ban: Any, ssims: Any, b0: int, last_ssim: float | None) -> int:
            H, n_f, _ = prob.shape
            B = self.n_buf + 1
            st = np.arange(F.DIM_OUT)
            b = np.arange(B)
            reb = st[None, :] - b[:, None]
            nxt = np.minimum(np.maximum(-reb, 0) + self.chunk_len, self.n_buf)
            real_reb = np.maximum(reb, 0) * F.UNIT_BUF
            v = np.repeat(ssims[H - 1][None, :], B, axis=0)
            for i in range(H - 1, -1, -1):
                cont = np.einsum("gs,bsg->bg", prob[i], v[nxt] - F.REBUFFER_COEFF * real_reb[:, :, None])
                cont = np.where(ban[i][None, :], -np.inf, cont)
                if i == 0:
                    pen = 0.0 if last_ssim is None else F.SSIM_DIFF_COEFF * np.abs(last_ssim - ssims[0])
                    q = cont[b0] - pen
                    self.last_q = q
                    return int(np.argmax(q))
                diff = F.SSIM_DIFF_COEFF * np.abs(ssims[i - 1][:, None] - ssims[i][None, :])
                v = ssims[i - 1][None, :] + (cont[:, None, :] - diff[None, :, :]).max(axis=2)
            raise AssertionError

    return QFugu(ttp, Config().ladder, metrics13.table(), name="fugu13_port", a1_start=False)


def ports() -> dict[str, Any]:
    """released name -> our port (descriptive arms): fugu13 / LinearBBA ports, comparators8 MPC / RobustMPC as in the
    R13 pool (specs13.pool(), unwrapped from StartupLowest so that the decision rules themselves are compared)."""
    import specs13

    from abr.config import Config
    from abr.policy.fugu13 import LinearBBA
    pool = specs13.pool()
    out = {"bba": LinearBBA(Config().ladder, 0.2, 0.8, name="bba13_port"),
           "fugu": _port_fugu(released_ttp13())}
    for k in ("mpc", "robustmpc"):
        p = specs13.build(pool[k])
        out[k] = getattr(p, "inner", p)
    return out


class Shadow:
    """Plays the released arm; asks the port on the same State and records both answers (the port's is not used)."""

    def __init__(self, rel: PufferArm, port: Any, ladder: Any) -> None:
        self.rel, self.port, self.lad = rel, port, ladder
        self.rows: list[dict[str, Any]] = []

    @property
    def name(self) -> str:
        return f"shadow:{self.rel.name}"

    def reset(self) -> None:
        self.rel.reset()
        self.port.reset()
        self.rows = []

    def decide(self, state: Any) -> int:
        t0 = time.perf_counter()
        r = self.rel.decide(state)
        dt = time.perf_counter() - t0
        p = int(self.port.decide(state))
        row: dict[str, Any] = {"k": self.rel.k, "rel": r, "port": p, "buf": round(float(state.buffer_s), 4),
                               "playing": bool(state.playing), "ms": round(dt * 1000, 3),
                               "left": (self.rel.n_segments or 0) - self.rel.k}
        if self.rel.last_q is not None:
            row["q_rel"] = self.rel.last_q
            pq = getattr(self.port, "last_q", None)
            row["q_port"] = None if pq is None else [None if not math.isfinite(x) else float(x) for x in pq]
        self.rows.append(row)
        return r


_W: dict[str, Any] = {}


def _w_init(split: str, pos: list[int]) -> None:
    import torch
    torch.set_num_threads(1)
    import r13
    import specs13
    _W.update(wins=r13.r9.windows(split, pos), tcp=specs13.tcp_stats(),
              rel={k: build_released(k) for k in registered()}, ports=ports())
    from abr.config import Config
    _W["lad"] = Config().ladder
    for k, a in _W["rel"].items():
        a._inspect = k == "fugu"


def _w_one(j: int) -> dict[str, Any]:
    w = _W["wins"][j]
    out: dict[str, Any] = {"j": j, "name": w.name, "arms": {}}
    for k, rel in _W["rel"].items():
        port = _W["ports"][k]
        sh = Shadow(rel, port, _W["lad"])
        bind_sim(rel, w, _W["tcp"])
        if hasattr(port, "bind"):
            bind_sim(port, w, _W["tcp"])            # the port gets its own SimTCP: same trace, same states
        m, _ = _play_shadow(sh, w)
        out["arms"][k] = {"rows": sh.rows, "m": m}
    return out


def _play_shadow(sh: Shadow, w: Any) -> tuple[dict[str, float], Any]:
    import from_findings14 as ff
    return ff.play_one14(sh, w, _W["tcp"], fetch_none, False)


def cmd_parity(a: argparse.Namespace) -> None:
    if a.split != "rp9":
        raise SystemExit("parity is defined on rp9 (LEDGER R14F-dev-pool-parity)")
    pos = list(range(0, 3000, 2))[:a.n]            # exp_r11c_variants.positions("rp9", n), exp_r11c_variants.py:78-79
    out = OUT / f"parity_{a.split}"
    out.mkdir(parents=True, exist_ok=True)
    rows_path = out / "rows.jsonl"
    done = set()
    if rows_path.exists():
        done = {json.loads(x)["i"] for x in rows_path.read_text().splitlines() if x.strip()}
    todo = [j for j, i in enumerate(pos) if i not in done]
    t0 = time.time()
    with rows_path.open("a") as fh:
        if a.workers <= 1:
            _w_init(a.split, pos)
            it = map(_w_one, todo)
            ex = None
        else:
            from concurrent.futures import ProcessPoolExecutor
            ex = ProcessPoolExecutor(a.workers, initializer=_w_init, initargs=(a.split, pos))
            it = ex.map(_w_one, todo, chunksize=1)
        for n, r in enumerate(it, 1):
            fh.write(json.dumps({"i": pos[r["j"]], **r}) + "\n")
            fh.flush()
            el = time.time() - t0
            print(f"[parity] window {pos[r['j']]} ({n}/{len(todo)}) {el:.0f} s, eta {el / n * (len(todo) - n):.0f} s",
                  flush=True)
        if ex is not None:
            ex.shutdown()
    report(out, a.n)


def report(out: Path, n: int) -> None:
    import numpy as np
    rows = [json.loads(x) for x in (out / "rows.jsonl").read_text().splitlines() if x.strip()]
    rows = sorted(rows, key=lambda r: r["i"])[:n]
    arms = list(rows[0]["arms"])
    port_name = {"bba": "fugu13.LinearBBA (0.2/0.8)", "fugu": "fugu13.FuguPolicy, released weights, a1_start=False",
                 "mpc": "comparators8 MPC8 (mpc|h3|mu32, StartupLowest removed)",
                 "robustmpc": "comparators8 RobustMPC8 (robustmpc|h3|mu16, StartupLowest removed)"}
    L = [f"# R14F-dev-pool-parity: released Puffer code vs our ports on rp9 ({len(rows)} windows)", "",
         "LEDGER R14F-dev-pool-parity (committed before this run): descriptive, no acceptance rule. Each window is played "
         "by the RELEASED arm (puffer_adapter, vendored StanfordSNR/puffer@7694567 unmodified, no abandonment, chunk 0 "
         "at rung 0); at every decision the port is asked on the same State and its answer is only recorded. "
         "Windows: rp9 positions 0, 2, ..., (exp_r11c_variants.positions), loaded by r13.r9.windows as "
         "from_findings14._init does (from_findings14.py:828). Physics v5 harness (from_findings14.play_one14) with the "
         "no-abandonment fetch (released14.fetch_none). Produced by `released14.py parity --split rp9 --n 200`.", "",
         "| arm (released) | port | decisions | disagreements | per 1000 | lookahead not truncated (>= 10 segments left): decisions / disagreements / per 1000 | |rung diff| mean (when disagreeing) | released decision ms (median / p99) |",
         "|---|---|---|---|---|---|---|---|"]
    detail = {}
    for k in arms:
        rs = [x for r in rows for x in r["arms"][k]["rows"]]
        dis = [x for x in rs if x["rel"] != x["port"]]
        mid = [x for x in rs if x["left"] >= 10]
        mdis = [x for x in mid if x["rel"] != x["port"]]
        ms = np.asarray([x["ms"] for x in rs])
        diff = np.mean([abs(x["rel"] - x["port"]) for x in dis]) if dis else 0.0
        L.append(f"| {k} | {port_name.get(k, '?')} | {len(rs)} | {len(dis)} | {1000 * len(dis) / max(1, len(rs)):.1f} | "
                 f"{len(mid)} / {len(mdis)} / {1000 * len(mdis) / max(1, len(mid)):.1f} | {diff:.2f} | "
                 f"{np.median(ms):.2f} / {np.quantile(ms, 0.99):.2f} |")
        detail[k] = (rs, dis)
    L += ["", "The 'lookahead not truncated' column drops the decisions whose lookahead reaches the end of the session: the "
          "released code limits its horizon to the remaining segments (vready_frontier = last segment, puffer.cc:66-68, "
          "mpc.cc:78-80) while the ports plan over the next segments of the looping media regardless (fugu13.py:211-212).", ""]
    rs, dis = detail.get("fugu", ([], []))
    if rs:
        gaps = []
        for x in dis:
            qr, qp = x.get("q_rel"), x.get("q_port")
            g_rel = None if (qr is None or qr[x["rel"]] is None or qr[x["port"]] is None) else qr[x["rel"]] - qr[x["port"]]
            g_port = None if (qp is None or qp[x["port"]] is None or qp[x["rel"]] is None) else qp[x["port"]] - qp[x["rel"]]
            gaps.append((x, g_rel, g_port))
        fin = [g for _, g, _ in gaps if g is not None]
        L += ["## Fugu: Q-value gaps of the disagreements", "",
              "gap_released = Q_released(released pick) - Q_released(port pick) (>= 0; None if the port's pick is banned "
              "in the released DP); gap_port = Q_port(port pick) - Q_port(released pick) (None if banned in the port). "
              "Q from puffer.cc get_qvalue read after the decision (adapter inspect mode) and from the port's own DP.", "",
              f"- disagreements: {len(dis)} of {len(rs)} decisions; released gap finite for {len(fin)}"
              + (f", median {np.median(fin):.4g}, max {np.max(fin):.4g}, share < 0.01: {np.mean(np.asarray(fin) < 0.01):.3f}"
                 if fin else ""), ""]
        L += ["| window | k | segments left | buffer s | released | port | gap_released | gap_port |", "|---|---|---|---|---|---|---|---|"]
        win_of = {}
        for r in rows:
            for x in r["arms"]["fugu"]["rows"]:
                win_of[id(x)] = r["i"]
        for x, gr, gp in gaps:
            fmt = lambda v: "None" if v is None else f"{v:.4g}"  # noqa: E731
            L.append(f"| {win_of.get(id(x), '?')} | {x['k']} | {x['left']} | {x['buf']} | {x['rel']} | {x['port']} | {fmt(gr)} | {fmt(gp)} |")
    (out.parent / f"parity_{out.name.split('_', 1)[1]}.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:12 + len(arms)]))


# ------------------------------------------------------------------------------------------------------ CLI
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--no-ttp", action="store_true")
    sub.add_parser("selftest")
    p = sub.add_parser("parity")
    p.add_argument("--split", default="rp9")
    p.add_argument("--n", type=int, default=200)
    p.add_argument("--workers", type=int, default=1)
    r = sub.add_parser("report")
    r.add_argument("--split", default="rp9")
    r.add_argument("--n", type=int, default=200)
    a = ap.parse_args()
    if a.cmd == "build":
        build_adapter(not a.no_ttp)
        print(f"[build] {ADAPTER} stamp {STAMP}")
    elif a.cmd == "selftest":
        check_build()
        md = REPO / table()["comparators"]["fugu"]["params"]["model_dir"]["value"]
        sys.exit(subprocess.run([str(ADAPTER), "--selftest", str(md)]).returncode)
    elif a.cmd == "parity":
        cmd_parity(a)
    elif a.cmd == "report":
        report(OUT / f"parity_{a.split}", a.n)


if __name__ == "__main__":
    main()
