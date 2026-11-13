"""R14 X1, audit R3 C1: TCP_INFO emulation for the simulated Fugu on sim15's REAL clock.  Sim's comparator emulation only: Fugu's released code and
model are unchanged, sim15 is unchanged (read-only taps installed around one session).

Problem (AUDIT_ML_R3 C1): fugu13.SimTCP rebuilds send times from the policy states it sees (t(k+1) = t(k) + wait(k) + download(k), wait with a 12-s cap),
so it misses fastSwitch replacement downloads, the 0.36-s quality-change dead time and sim15's real idle rule (target + seg: 14 s, 32 s at the top rung):
its clock drifts by tens of seconds on slow windows.
Fix: taps record, for the world trace of the current session, (a) every decision instant (sim15 calls _sample_at(trace, t) right before policy.decide),
(b) every request: new segments through the session's fetch rule (t_req, t_req + time_s), replacements through simulator._download (t, t + dl).
  ClockTCP (ORIG semantics on the real clock):  for chunk j the reading is taken at s = its real request time (the chunk about to be chosen: the decision
    instant); delivery_rate = trace capacity 1 ms before the end of the last transfer completed by s (any transfer, replacements included: one
    persistent connection), chunk 0 / none completed: capacity at s; rtt = trace RTT at s; min_rtt = min trace RTT over every second up to s;
    cwnd / in_flight = ORIG formulas.
  ClockR1 (R1 semantics on the real clock): rate = trace kbit over the last min(RTT, transfer) of that last completed transfer / that interval;
    rtt = the RTT that transfer saw; min_rtt = min over the RTTs of completed transfers; in_flight = 0; cwnd = ORIG formula.
  install() wraps sim15.policy_for15 (fetch-rule tap) and abr.eval.simulator._download / _sample_at; set_mode('orig'|'r1'|'c'|'r1c')."""
from __future__ import annotations

import bisect

import numpy as np

_CUR: dict = {"src": None}
_ORIG_SAMPLE: list = [None]
MODE = {"m": "orig"}


def _mk_classes():
    import abr.policy.fugu13 as F
    ORIG = getattr(F.SimTCP, "_orig_simtcp", F.SimTCP)
    PKT = F.PKT

    class ClockTCP(ORIG):
        r1 = False

        def __init__(self, trace, ladder, cwnd_over_bdp, inflight_over_cwnd):
            super().__init__(trace, ladder, cwnd_over_bdp, inflight_over_cwnd)
            self.dec: list[float] = []            # decision instants k = 1, 2, ...
            self.req: list[float] = [0.0]         # real request time of new chunk k (chunk 0 at 0)
            self.tr: list[tuple[float, float, float]] = []      # completed transfers (start, end, rtt_s), in time order
            self.t_last = 0.0
            bw = np.array([max(0.0, float(s.bandwidth_kbps)) for s in trace.samples], float)
            self._bw, self._cs, self._tk = bw, np.concatenate([[0.0], np.cumsum(bw * float(trace.tick_s))]), float(trace.tick_s)
            self._sample = _ORIG_SAMPLE[0]        # ORIG's trace sampler, untapped (the tap is for the world's calls only)
            _CUR["src"] = self

        # world taps
        def _tap_sample(self, t):
            self.t_last = float(t)

        def _new_request(self, t_req, dur, rtt_s):
            if len(self.req) <= len(self.dec):
                self.req.append(float(t_req))
            self.tr.append((float(t_req), float(t_req + dur), float(rtt_s)))

        def _replacement(self, t, dur, rtt_s):
            self.tr.append((float(t), float(t + dur), float(rtt_s)))

        # policy side
        def observe(self, state):
            self.dec.append(self.t_last)

        def _C(self, t):
            n, tk, cs = len(self._bw), self._tk, self._cs
            q, r = divmod(t, n * tk)
            i = min(int(r / tk), n - 1)
            return q * cs[-1] + cs[i] + self._bw[i] * (r - i * tk)

        def _s(self, k):
            return self.req[k] if k < len(self.req) else self.dec[k - 1]

        def at_send(self, k):
            s = self._s(k)
            done = [x for x in self.tr if x[1] <= s + 1e-9]
            if not self.r1:
                while self._scanned <= int(s):
                    self.min_rtt = min(self.min_rtt, self._rtt_s(float(self._scanned)))
                    self._scanned += 1
                t_rate = (max(x[1] for x in done) - 1e-3) if done else s
                rate = max(0.0, float(self._sample(self.trace, max(0.0, t_rate)).bandwidth_kbps)) * 1000.0 / 8.0 / PKT
                rtt = self._rtt_s(s)
                min_rtt = min(self.min_rtt, rtt)
                cwnd = max(10.0, self.c_bdp * rate * min_rtt)
                return (rate, cwnd, self.c_fl * cwnd, min_rtt, rtt)
            if not done:
                return ORIG.at_send(self, 0) if k == 0 else (0.0, 10.0, 0.0, self._rtt_s(s), self._rtt_s(s))
            a, e, rtt_prev = max(done, key=lambda x: x[1])
            w = max(1e-6, min(rtt_prev, max(1e-6, e - (a + rtt_prev))))
            rate = max(0.0, (self._C(e) - self._C(e - w)) / w) * 1000.0 / 8.0 / PKT
            min_rtt = min(x[2] for x in done)
            cwnd = max(10.0, self.c_bdp * rate * min_rtt)
            return (rate, cwnd, 0.0, min_rtt, rtt_prev)

    class ClockR1(ClockTCP):
        r1 = True

    return ORIG, ClockTCP, ClockR1


def install():
    """Taps (idempotent)."""
    import abr.eval.simulator as SIM
    import sim15
    import abr.policy.fugu13 as F
    if getattr(SIM, "_x1_clock", False):
        return
    ORIG, C, CR = _mk_classes()
    s0, d0, p0 = SIM._sample_at, SIM._download, sim15.policy_for15
    _ORIG_SAMPLE[0] = s0
    ctx = {"in_rule": False}

    def sample_at(trace, t):
        src = _CUR["src"]
        if src is not None and trace is src.trace:
            src._tap_sample(t)
        return s0(trace, t)

    def download(trace, t, size, rtt_s):
        out = d0(trace, t, size, rtt_s)
        src = _CUR["src"]
        if src is not None and trace is src.trace and not ctx["in_rule"]:
            src._replacement(t, out[0], rtt_s)
        return out

    def policy_for15(*a, **k):
        pol, rule, first = p0(*a, **k)
        from abr.eval import abandon
        base = rule or abandon.fetch_a1

        def rule_tap(trace, t, rung, row_sizes, rtt_s, *rest):
            ctx["in_rule"] = True
            try:
                f = base(trace, t, rung, row_sizes, rtt_s, *rest)
            finally:
                ctx["in_rule"] = False
            src = _CUR["src"]
            if src is not None and trace is src.trace:
                src._new_request(t, f.time_s, rtt_s)
            return f
        return pol, rule_tap, first

    SIM._sample_at, SIM._download, sim15.policy_for15 = sample_at, download, policy_for15
    SIM._x1_clock = True
    install.classes = {"orig": ORIG, "c": C, "r1c": CR}


def set_mode(m: str) -> None:
    import abr.policy.fugu13 as F
    import simtcp_r1
    cls = {"orig": install.classes["orig"], "r1": simtcp_r1.make_class(), "c": install.classes["c"], "r1c": install.classes["r1c"]}[m]
    if m != "orig":
        cls._orig_simtcp = install.classes["orig"]
    F.SimTCP = cls
    _CUR["src"] = None
