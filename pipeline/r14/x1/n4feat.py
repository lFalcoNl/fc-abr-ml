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


# ---- the forecaster's input: features6 (28) + N4 (8) = 36 -------------------------------------------------------------------------------------------
D_BASE, D_N4 = 28, 28 + N_EXTRA
_C: dict = {"trace": None, "C": None}


def _cum_of(trace):
    if _C["trace"] is not trace:
        _C.update(trace=trace, C=cum(trace))
    return _C["C"]


def augment(feats):
    """features6(context=True) of the current decision (28) -> + the 8 N4 inputs from the current session's recorded requests.  The level is
    features6's own (index 16 = log(lvl / 1000 kbit/s))."""
    f = np.asarray(feats, np.float32)
    if f.shape[-1] != D_BASE:
        return f
    lvl = 1000.0 * math.exp(float(f[16]))
    tr = _REC["trace"]
    x = n4(_REC["recs"], _cum_of(tr), lvl) if tr is not None else [0.0] * N_EXTRA
    return np.concatenate([f, np.asarray(x, np.float32)])


def install_forecaster():
    """capacity6.as_forecaster: a net with 36 inputs gets augment() in front (every loader imports it at call time: ml6, roster8, candidate15)."""
    import abr.training.capacity6 as C6
    if getattr(C6.as_forecaster, "_n4", False):
        return
    a0 = C6.as_forecaster

    def as_forecaster(net):
        f = a0(net)
        if int(net.mu.shape[-1]) != D_N4:
            return f
        return lambda feats: f(augment(feats))
    as_forecaster._n4 = True
    C6.as_forecaster = as_forecaster


def install_bank():
    """Bank processes only (forecast8 rollouts, simulator.player_step physics under rule A1): record every fetch of the rolled-out trace, reset per
    rollout, and give the bank rows (and ml6's own forecaster call) the 36 inputs."""
    import abr.eval.abandon as AB
    import abr.policy.rcabr6 as R6
    import forecast8 as F8
    if getattr(AB.fetch_a1, "_n4", False):
        return
    fa0, ro0, f60 = AB.fetch_a1, F8.rollout_a1, R6.features6

    def fetch_a1(trace, t0, rung, sizes, rtt_s, *rest):
        f = fa0(trace, t0, rung, sizes, rtt_s, *rest)
        if trace is _REC["trace"]:
            _REC["recs"].append((float(t0), float(rtt_s), float(f.time_s), float(sizes[f.rung]), bool(f.abandoned)))
        return f

    def rollout_a1(policy, trace, ladder, on_decision):
        _REC.update(trace=trace, recs=[])
        return ro0(policy, trace, ladder, on_decision)

    def features6(sizes_kbit, dls_s, rtts_ms, context=False):
        f, lvl = f60(sizes_kbit, dls_s, rtts_ms, context)
        return (augment(f) if context else f), lvl
    fetch_a1._n4 = True
    AB.fetch_a1, F8.rollout_a1, R6.features6 = fetch_a1, rollout_a1, features6
    install_forecaster()
    import ml6                                                   # the DAgger behaviour: ml6 infers context from the net width (28 = features6 + context);
    if not getattr(ml6.ml_policy, "_n4", False):                 # a 36-input net is features6 + context + N4, so context stays on
        mp0 = ml6.ml_policy

        def ml_policy(net_path, *a, **k):
            import dataclasses
            from abr.training.capacity6 import load
            pol = mp0(net_path, *a, **k)
            if int(load(str(ml6.REPO / net_path))[0].d_in) == D_N4 and not pol.cfg.context:
                pol.cfg = dataclasses.replace(pol.cfg, context=True)
            return pol
        ml_policy._n4 = True
        ml6.ml_policy = ml_policy
