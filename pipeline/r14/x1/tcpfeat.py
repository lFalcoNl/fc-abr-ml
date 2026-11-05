"""R14 X1 B1: the forecaster's extra TCP_INFO inputs (LEDGER_X1 cells B, amendment 3), identical in training (forecast8 bank rollouts) and serving (sim15).
features6(...) is wrapped so that it returns features6 + [log(rate / lvl), rtt_ms / 100, min_rtt_ms / 100]:
  rate    = R1: trace kbit delivered over the last min(RTT, transfer) of the previous download / that interval (transfer = dl - RTT), times exp(e),
            e = a browser sample of log(kernel delivery_rate / end-of-download capacity) (x1/tcp_browser_burned.npz, same duration bin as the download),
            drawn by a hash of (trace name, decision index): deterministic, identical for every policy in the same state
  rtt     = the RTT the previous download saw; min_rtt = min over the session's downloads (the history the features see)
The trace and the decision time come from the world's own _sample_at call that builds the decision state (rollout_a1 / sim15 both call it at the
decision instant before the policy decides); a tap records the last (trace, t) of the WORLD (synthetic srch rollout traces are ignored by name).
In the browser the same three numbers are read from RealTCP (server /tcpinfo): that port is W6's, not here.
  install(world_names) before any policy is built; set_world(trace) at the start of each session."""
from __future__ import annotations

import hashlib
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
_BR = None
_BINS = (0.0, 0.5, 2.0, math.inf)
_W = {"trace": None, "t": None, "cs": None}
N_EXTRA = 3


def _browser():
    global _BR
    if _BR is None:
        z = np.load(HERE / "tcp_browser_burned.npz")
        _BR = [np.sort(z["lr"][(z["dur"] >= lo) & (z["dur"] < hi)]) for lo, hi in zip(_BINS[:-1], _BINS[1:])]
    return _BR


def set_world(trace) -> None:
    bw = np.array([max(0.0, float(s.bandwidth_kbps)) for s in trace.samples], float)
    _W.update(trace=trace, t=None, bw=bw, cs=np.concatenate([[0.0], np.cumsum(bw * float(trace.tick_s))]), tick=float(trace.tick_s))


def _C(t: float) -> float:
    bw, cs, tick = _W["bw"], _W["cs"], _W["tick"]
    n = len(bw)
    q, r = divmod(t, n * tick)
    i = min(int(r / tick), n - 1)
    return q * cs[-1] + cs[i] + bw[i] * (r - i * tick)


def extra(dls_s: list[float], rtts_ms: list[float], lvl: float) -> list[float]:
    if not dls_s or _W["trace"] is None or _W["t"] is None:
        return [0.0, (rtts_ms[-1] if rtts_ms else 50.0) / 100.0, (min(rtts_ms) if rtts_ms else 50.0) / 100.0]
    t = float(_W["t"])
    dl, rtt = float(dls_s[-1]), float(rtts_ms[-1]) / 1000.0
    w = max(1e-3, min(rtt, dl - rtt)) if dl > rtt else max(1e-3, dl)
    rate = max(1.0, (_C(t) - _C(t - w)) / w)
    b = 0 if dl - rtt < 0.5 else (1 if dl - rtt < 2.0 else 2)
    pool = _browser()[b]
    h = int(hashlib.sha1(f"{_W['trace'].name}|{len(dls_s)}".encode()).hexdigest()[:8], 16)
    e = float(pool[h % len(pool)])
    return [math.log(rate * math.exp(e) / max(lvl, 1.0)), rtts_ms[-1] / 100.0, min(rtts_ms) / 100.0]


def install() -> None:
    import abr.eval.simulator as SIM
    import abr.policy.rcabr6 as R6
    if getattr(R6.features6, "_x1", False):
        return
    f0, s0 = R6.features6, SIM._sample_at

    def sample_at(trace, t):
        if _W["trace"] is not None and trace is _W["trace"]:
            _W["t"] = t
        return s0(trace, t)

    def features6(sizes_kbit, dls_s, rtts_ms, context=False):
        f, lvl = f0(sizes_kbit, dls_s, rtts_ms, context)
        return np.concatenate([f, np.asarray(extra(dls_s, rtts_ms, lvl), np.float32)]).astype(np.float32), lvl
    features6._x1 = True
    SIM._sample_at, R6.features6 = sample_at, features6
    import abr.policy.rcabr9 as R9
    R9.features6 = features6
