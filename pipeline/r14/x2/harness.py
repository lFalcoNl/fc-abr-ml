"""X2 harness: the pick (srch_abm + rq bins1 + never-abandon + j2) with a probe on its search, development only.

At every new-segment decision the probe records the pick's own causal inputs (forecaster features, the rq-recalibrated quantile table, the rebuilt
model state, the scenario paths, the per-scenario values J[s, r] and their combination) and, when labelling, the CLAIRVOYANT values of the same search
(the pick's own sim_b model, lambda, H, beam, j2, tv, never-abandon fetch rule) on the TRUE future trace from the decider's state on the true clock
(= progF blend:1, the D1 w = 1 cell): Jt[r].  The teacher's label is argmax Jt (ties -> lower, as srch), its cost vector Jt.max() - Jt.

The decider of a session is set per session: 'pick' (unchanged rows), or a callable (rec) -> rung (the student, or a student-restricted search).
Nothing of the true trace reaches the decider: Jt is computed after the decider's inputs are frozen and is only stored.
"""
from __future__ import annotations

import dataclasses
import math
import os
import sys
from pathlib import Path
from typing import Any, Callable

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent / "w3"
for p in (W3 / "progF", W3 / "cand15", W3 / "search15", W3 / "oracle15", W3 / "sim15", W3 / "sim14"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

PICK = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2"
TRAIN6 = Path(os.environ.get("R15_MAIN", "/home/user/fc-abr")) / "datasets" / "puffer" / "windows6_train6.npz"
TRAIN6_SHA = "491a57ff43329fa4b16e09dad32d598bff223b12155609b79f8294eadd594499"

R = S = FB = None
_LV: dict[str, Any] = {}


def init() -> None:
    global R, S, FB
    import screen as S_  # noqa: E402
    import run15 as R_  # noqa: E402
    import f0_blend as FB_  # noqa: E402
    import json
    R, S, FB = R_, S_, FB_
    S.set_list("sel")
    allv = {v["name"]: v["levers"] for v in json.loads((W3 / "cand15" / "variants15.json").read_text())["variants"]}
    _LV.update(allv[PICK])
    R.init()
    FB.install_clock()
    install_clock2()


def train6_loader() -> Callable[[int], Any]:
    import hashlib
    from abr.data.traces import Trace, TraceSample
    assert hashlib.sha256(TRAIN6.read_bytes()).hexdigest() == TRAIN6_SHA
    z = dict(np.load(TRAIN6))

    def mk(p: int) -> Any:
        return Trace(name=str(z["names"][p]), seed=0, samples=tuple(
            TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
            for b, r in zip(z["cap"][p], z["rtt"][p])))
    return mk


class Probe:
    """Installed once on a cached candidate (R._BUILT); per-session state set by start()."""

    def __init__(self, cand: Any) -> None:
        self.pol = cand.policy
        self.srch = self.pol._srch
        inner = self.pol.inner
        self._fc0 = inner._fc
        self._ch0 = self.srch.choose
        inner._fc = self._fc
        self.srch.choose = self._choose
        self.decider: Any = "pick"
        self.label = False
        self.world = None
        self.recs: list[dict] = []
        self._last_fc: tuple | None = None
        self.post: Any = None

    def start(self, trace: Any, decider: Any = "pick", label: bool = False) -> None:
        self.decider, self.label, self.recs, self._last_fc = decider, label, [], None
        self.world = FB.BlendWorld(trace, "blend:1", self.srch.K) if label else None

    def _fc(self, feats: Any) -> Any:
        out = self._fc0(feats)
        rqf = getattr(self.pol, "_rq", None)
        self._last_fc = (np.asarray(feats, float).copy(), np.sort(np.asarray(out, float), axis=0), getattr(rqf, "lvl", None))
        return out

    def _choose(self, traces: list, St: Any) -> int:
        import time
        t0 = time.perf_counter()
        r_pick = int(self._ch0(traces, St))
        last = self.srch.last
        rec = {"k": St.ptr, "buf": St.buf, "playing": St.playing, "last": St.last, "ab": (St.abandon_until - St.t) if St.abandon_until > -1e17 else 0.0,
               "last_dl": [int(x) for x in St.last_dl[:St.ptr]], "J": np.asarray(last["J"], float), "comb": np.asarray(last["comb"], float),
               "r_pick": r_pick, "scen": np.array([[s.bandwidth_kbps for s in tr.samples[:24]] for tr in traces[:3]], float),
               "rtt": float(traces[0].samples[0].rtt_ms)}
        tb = FB.CLOCK.get("t_dec")
        if tb is not None and abs(tb[1] - St.buf) < 1e-9:
            rec["t"] = float(tb[0])                                         # the true clock: stored for offline labels only, never read by a decider
        if self._last_fc is not None:
            rec["f6"], rec["tab"], rec["lvl"] = self._last_fc
        self._last_fc = None
        self._cur = (traces, St)
        if callable(self.decider):
            r = int(self.decider(rec, self))
        else:
            r = r_pick
        rec["r"] = r
        rec["lat"] = time.perf_counter() - t0                                 # pick search + decider (excludes the forecaster call and the label)
        if self.label:
            t, b = FB.CLOCK["t_dec"]
            assert abs(b - St.buf) < 1e-9, (b, St.buf)
            tr = self.world._paths(traces[:1], t, rec["rtt"])[0]
            St_t = dataclasses.replace(St, t=t, t_last_new=t, abandon_until=(t + rec["ab"]) if rec["ab"] > 1e-9 else -1e18)
            rec["Jt"] = np.asarray(self.srch.values_on([tr], St_t), float)[0]
            if self.post is not None:                                       # offline audit hook (mistake audit); never changes the decision
                self.post(rec, traces, St, St_t, tr, self)
        self.srch.last = last
        self.recs.append(rec)
        return r

    # helper for search-based students: the pick's values restricted/re-weighted
    @staticmethod
    def first_max(v: np.ndarray) -> int:
        m = float(np.max(v))
        return int(np.flatnonzero(v >= m - 1e-12)[0])


_PROBES: dict[int, Probe] = {}


def install_clock2() -> None:
    """Keep the decision clock for the label after the pick's own D.now() would have consumed it (the probe never uses D; t_dec = last build_state t)."""
    import abr.eval.simulator as SIM
    if getattr(SIM.build_state, "_x2", False):
        return
    orig = SIM.build_state

    def build_state(ps: Any, *a: Any, **kw: Any) -> Any:
        FB.CLOCK["t_dec"] = (ps.t_s, ps.buffer_s)
        return orig(ps, *a, **kw)

    build_state._x2 = True  # type: ignore[attr-defined]
    SIM.build_state = build_state


def probe_for(seed: int, lv: dict | None = None) -> tuple[Any, Probe]:
    lv = dict(_LV if lv is None else lv)
    c = R.cand15(seed, lv)
    if id(c) not in _PROBES:
        _PROBES[id(c)] = Probe(c)
    return c, _PROBES[id(c)]


def run(trace: Any, seed: int, decider: Any = "pick", label: bool = False, scored: bool = False, lv: dict | None = None) -> tuple[list[dict], Any]:
    """One sim15 session (SCREEN_OPTS_V2, the screen's v2 rules: rung-2 start for every arm).  Returns (decision records, session)."""
    c, pr = probe_for(seed, lv)
    pr.start(trace, decider, label)
    s = R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule, trace, c.first_rung(), False, R.SCREEN_OPTS_V2)
    return pr.recs, s
