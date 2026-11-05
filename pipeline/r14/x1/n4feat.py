"""R14 X1 N4: intra-download progress inputs (LEDGER_X1 "N4").  Sim side: a read-only tap on the session's fetch rule records every new-segment request
(t_req, TTFB = request RTT, duration, kbit, abandoned); n4(records, trace, lvl) turns the last downloads into the 8 inputs on the browser's /progress grid
(bytes at whole seconds since request start).  Browser side (W6/W1 port): the same function on /decide `last` + the /progress checkpoints."""
from __future__ import annotations

import math

import numpy as np

N_EXTRA = 8
_REC: dict = {"trace": None, "recs": []}


def cum(trace):
    bw = np.array([max(0.0, float(s.bandwidth_kbps)) for s in trace.samples], float)
    tk = float(trace.tick_s)
    cs = np.concatenate([[0.0], np.cumsum(bw * tk)])
    n = len(bw)

    def C(t):
        q, r = divmod(float(t), n * tk)
        i = min(int(r / tk), n - 1)
        return q * cs[-1] + cs[i] + bw[i] * (r - i * tk)
    return C


def one(rec, C, lvl):
    t_req, T, D, kbit, ab = rec
    if ab or D <= T:
        return [0.0, 0.0, 0.0]
    j = math.floor(D - 0.25)
    if j <= T or j < 1:
        return [0.0, 0.0, 0.0]
    got = min(kbit, max(0.0, C(t_req + j) - C(t_req + T)))
    head = got / max(j - T, 1e-3)
    tail = (kbit - got) / max(D - j, 1e-3)
    if head <= 0 or tail <= 0:
        return [0.0, 0.0, 0.0]
    return [float(np.clip(math.log(tail / head), -3, 3)), math.log(tail / max(lvl, 1.0)), 1.0]


def n4(recs, C, lvl):
    out = []
    for m in (1, 2):
        out += one(recs[-m], C, lvl) if len(recs) >= m else [0.0, 0.0, 0.0]
    for m in (2, 3):
        out.append(recs[-m][1] * 1000.0 / 100.0 if len(recs) >= m else 0.0)      # TTFB s -> /100 ms
    return out


def install_tap():
    """Wrap sim15.run_session15 so the session's fetch rule records new-segment requests in _REC (read-only)."""
    import sim15
    if getattr(sim15.run_session15, "_n4", False):
        return
    r0 = sim15.run_session15

    def run_session15(pol, rule, w, first, native, o=sim15.ON):
        from abr.eval import abandon
        base = rule or abandon.fetch_a1
        _REC.update(trace=w, recs=[])

        def tap(trace, t, rung, row_sizes, rtt_s, *rest):
            f = base(trace, t, rung, row_sizes, rtt_s, *rest)
            if trace is w:
                _REC["recs"].append((float(t), float(rtt_s), float(f.time_s), float(row_sizes[f.rung]), bool(f.abandoned)))
            return f
        return r0(pol, tap, w, first, native, o)
    run_session15._n4 = True
    sim15.run_session15 = run_session15
