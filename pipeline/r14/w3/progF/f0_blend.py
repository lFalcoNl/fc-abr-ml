"""Program F, F0: forecast-quality sensitivity of srch.  Development only (subB windows of SEL, no training).

The srch decider normally searches on K = 3 scenario paths built from its own forecaster (rebased to t = 0 at the decision).  F0 replaces them, per decision,
by paths that mix in the TRUE future capacity of the window, to measure how much forecast improvement would close the VMAF-vs-Fugu gap and which error
matters.  Everything else (state rebuilt from the decider's observations, the search, lambda, terminal value, rq) is the anchor's.

The world is sim15 (the same loop as every screen row, the candidate's own abandonment rule).  The decision's true wall clock t is sim15's own (recorded by
install_clock(); the buffer it records must equal the decider's state, asserted every decision).

  fc           control: the forecast's own rebased paths, untouched (rows must equal the anchor's bit for bit)
Paths are built on the ABSOLUTE clock (1-s ticks of the true trace, wrap included, unrolled to t + 128 s), the state carries the true t:
  blend a      every scenario q:  log bw = (1 - a) log fc_q + a log true;  rtt and the other per-second fields: (1 - a) * scenario value + a * true
               (a = 1: the true trace itself for all three scenarios = srch's 'true_trace' debug mode = oracle B searching from the rebuilt state)
  shift d      one path (all three scenarios): true capacity displaced in time, path(j) = true(j + d).  d > 0: dips seen d s EARLY; d < 0: d s LATE
  depth b      one path: log path = m + b (log true - m), m = mean log true over [t, t + 20 s).  b = 0: only the 20-s mean level is known
  smooth w     one path: centred moving average of the true bw, width w s (blurs onset and duration, keeps level and slow trends)
  level        the forecast's three scenarios, each multiplied by one factor so the median (P50) path's mean log bw over [t, t + 20 s) equals the truth's
               (forecast spread and shape kept, level error removed)
Forecast paths on the absolute clock: cumulative capacity of the rebased scenario, Cf(tau), read at (j - t) and (j + 1 - t); the tick that holds t gets the
forecast rate on [t, j + 1).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(W3 / "search15")]
import srch15 as SR  # noqa: E402

HORIZON_S = 20.0
CLOCK: dict[str, Any] = {"t": None, "buf": None}


def install_clock() -> None:
    """Wrap abr.eval.simulator.build_state (sim15 imports it inside _simulate15, at every session) so that the wall clock at a decision is recorded."""
    import abr.eval.simulator as SIM
    if getattr(SIM.build_state, "_f0", False):
        return
    orig = SIM.build_state

    def build_state(ps: Any, *a: Any, **kw: Any) -> Any:
        CLOCK["t"], CLOCK["buf"] = ps.t_s, ps.buffer_s
        return orig(ps, *a, **kw)

    build_state._f0 = True  # type: ignore[attr-defined]
    SIM.build_state = build_state


FIELDS = ("rtt_ms", "queue_delay_ms", "jitter_ms", "packet_loss", "cross_traffic")


def parse(mode: str) -> tuple[str, float]:
    kind, _, v = mode.partition(":")
    if kind not in ("fc", "blend", "shift", "depth", "smooth", "level"):
        raise ValueError(mode)
    return kind, float(v) if v else 0.0


class BlendWorld(SR.DebugWorld):
    """DebugWorld with mode 'blend' and a path spec; candidate15._decide_srch asks blend_traces() for the scenario traces."""

    blend = True

    def __init__(self, trace: Any, spec: str, K: int = 50) -> None:
        self.spec = spec
        self.kind, self.val = parse(spec)
        super().__init__(trace, "true_trace", K)
        self.mode = "blend"
        self.n = len(trace.samples)
        self.tb = np.array([s.bandwidth_kbps for s in trace.samples], float)
        self.tf = {f: np.array([getattr(s, f) for s in trace.samples], float) for f in FIELDS}
        self.dev: list[float] = []

    # -- the true clock: the runner records sim15's wall clock at every decision (CLOCK, set by a wrapper of abr.eval.simulator.build_state) --------
    def now(self, k: int, buf: float) -> float:
        t, b = CLOCK["t"], CLOCK["buf"]
        assert t is not None and abs(b - buf) < 1e-9, (k, b, buf)
        CLOCK["t"] = None
        return float(t)

    def reset(self) -> None:                     # no shadow model: the clock comes from the world itself
        self.diffs = []

    def advance(self, rung: int) -> None:
        pass

    # -- helpers on the absolute clock --------------------------------------------------------------------------------------------------
    def _true(self, j: np.ndarray) -> np.ndarray:
        return self.tb[np.mod(j, self.n)]

    def _abs_fc(self, scen: Any, t: float, j: np.ndarray) -> np.ndarray:
        bw = np.array([s.bandwidth_kbps for s in scen.samples], float)                   # rebased ticks [i, i+1)
        c = np.concatenate([[0.0], np.cumsum(bw)])
        x = np.arange(len(c), dtype=float)
        lo = np.maximum(j - t, 0.0)
        hi = j + 1.0 - t
        width = np.maximum(hi - lo, 1e-9)
        out = (np.interp(hi, x, c) - np.interp(lo, x, c)) / width
        return np.maximum(out, 1.0)

    def _mean_log_true(self, t: float) -> float:
        j = np.arange(int(math.floor(t)), int(math.floor(t + HORIZON_S)))
        return float(np.mean(np.log(np.maximum(self._true(j), 1.0))))

    def _mk(self, bw_abs: np.ndarray, j0: int, a_fields: float, rtt_obs: float, name: str) -> Any:
        """Trace of length j0 + len(bw_abs): ticks < j0 keep the true samples (never read: the search starts at t >= j0), ticks >= j0 get bw_abs; other
        fields (1 - a_fields) * scenario value (rtt_obs, zeros) + a_fields * true."""
        from abr.data.traces import Trace, TraceSample
        L = j0 + len(bw_abs)
        jj = np.arange(L)
        idx = np.mod(jj, self.n)
        bw = self.tb[idx].copy()
        bw[j0:] = bw_abs
        f = {k: a_fields * v[idx] for k, v in self.tf.items()}
        f["rtt_ms"] = f["rtt_ms"] + (1.0 - a_fields) * rtt_obs
        for k in FIELDS[1:]:
            f[k] = f[k] + 0.0
        return Trace(name=name, seed=0, samples=tuple(TraceSample(float(bw[i]), float(f["rtt_ms"][i]), float(f["queue_delay_ms"][i]), float(f["jitter_ms"][i]),
                                                                  float(f["packet_loss"][i]), float(f["cross_traffic"][i])) for i in range(L)))

    def blend_traces(self, scen: list[Any], t: float, rtt_obs: float) -> tuple[list[Any], float]:
        """(scenario traces, the state's clock on them)."""
        if self.kind == "fc":                                                                 # control: the anchor's own rebased paths (must equal its rows)
            return scen, 0.0
        return self._paths(scen, t, rtt_obs), t

    def _paths(self, scen: list[Any], t: float, rtt_obs: float) -> list[Any]:
        j0 = int(math.floor(t))
        j = np.arange(j0, j0 + SR.N_TICKS + 1)
        tru = np.maximum(self._true(j), 1.0)
        k, v = self.kind, self.val
        if k == "blend":
            if v >= 1.0:
                return [self._mk(tru, j0, 1.0, rtt_obs, "true")] * len(scen)
            out = []
            for s in scen:
                fc = self._abs_fc(s, t, j)
                out.append(self._mk(np.exp((1.0 - v) * np.log(fc) + v * np.log(tru)), j0, v, rtt_obs, f"blend{v}"))
            return out
        if k == "level":
            m = self._mean_log_true(t)
            jh = np.arange(j0, int(math.floor(t + HORIZON_S)))
            med = scen[-1]                                                                   # q_set is ordered low -> high: the last is P50
            fm = float(np.mean(np.log(self._abs_fc(med, t, jh))))
            f = math.exp(m - fm)
            return [self._mk(self._abs_fc(s, t, j) * f, j0, 0.0, rtt_obs, "level") for s in scen]
        if k == "shift":
            p = np.maximum(self._true(j + int(v)), 1.0)
        elif k == "depth":
            m = self._mean_log_true(t)
            p = np.exp(m + v * (np.log(tru) - m))
        else:                                                                                 # smooth
            w = int(v)
            h = w // 2
            jj = np.arange(j0 - h, j0 + SR.N_TICKS + 1 + (w - h))
            raw = np.maximum(self._true(jj), 1.0)
            p = np.convolve(raw, np.ones(w) / w, mode="valid")[: len(j)]
        tr = self._mk(np.maximum(p, 1.0), j0, 1.0, rtt_obs, f"{k}{v}")
        return [tr] * len(scen)
