"""R14 X1 B-fix: R1, a causal kernel-like TCP_INFO emulation for the simulated Fugu (LEDGER_X1 amendment 2).  Sim's comparator emulation only:
Fugu's released code and model are unchanged.  No fitted parameter.
  delivery_rate(k) = trace kbit delivered over the last min(RTT_{k-1}, transfer time) of chunk k-1's simulated transfer, divided by that interval
                     (the simulator transfers from send + RTT at the per-second trace rate: abr/eval/simulator.py _download); chunk 0: ORIG's rule
  rtt(k)           = the RTT chunk k-1's download saw (trace RTT at its send, as the simulator charges it)
  min_rtt(k)       = min of the RTTs the session's downloads saw (no unobserved trace second)
  cwnd             = ORIG's formula (max(10, c x rate x min_rtt)); in_flight = 0 (idle persistent connection at request arrival: 100% of 35460 browser readings)
install(): replaces abr.policy.fugu13.SimTCP (released14.bind_sim imports it at call time)."""
from __future__ import annotations

import math

import numpy as np


def make_class():
    import abr.policy.fugu13 as F
    ORIG = F.SimTCP

    class SimTCPR1(ORIG):
        _orig = ORIG

        def __init__(self, trace, ladder, cwnd_over_bdp, inflight_over_cwnd):
            super().__init__(trace, ladder, cwnd_over_bdp, inflight_over_cwnd)
            bw = np.array([max(0.0, float(s.bandwidth_kbps)) for s in trace.samples], float)
            self._tick, self._n = float(trace.tick_s), len(bw)
            self._bw, self._cs = bw, np.concatenate([[0.0], np.cumsum(bw * float(trace.tick_s))])
            self._seen: list[float] = []

        def _C(self, t: float) -> float:
            n, tick, cs = self._n, self._tick, self._cs
            q, r = divmod(t, n * tick)
            i = min(int(r / tick), n - 1)
            return q * cs[-1] + cs[i] + self._bw[i] * (r - i * tick)

        def at_send(self, k: int):
            if k == 0:
                return ORIG.at_send(self, 0)
            PKT = F.PKT
            s0, te = self.send[k - 1], self.t_dec[k]
            rtt_prev = self._rtt_s(s0)                       # the RTT the simulator charged chunk k-1 (trace RTT at its send)
            while len(self._seen) < k:                       # RTTs of downloads 0..k-1
                self._seen.append(self._rtt_s(self.send[len(self._seen)]))
            transfer = max(1e-6, te - (s0 + rtt_prev))
            w = max(1e-6, min(rtt_prev, transfer))
            kbit = self._C(te) - self._C(te - w)
            rate = max(0.0, kbit / w) * 1000.0 / 8.0 / PKT        # packets/s (ttp.py units, as ORIG)
            min_rtt = min(self._seen[:k])
            cwnd = max(10.0, self.c_bdp * rate * min_rtt)
            return (rate, cwnd, 0.0, min_rtt, rtt_prev)
    return SimTCPR1


def install() -> None:
    import abr.policy.fugu13 as F
    if getattr(F.SimTCP, "_orig", None) is None:
        F.SimTCP = make_class()
