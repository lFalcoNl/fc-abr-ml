"""Audit-1 E4 / Program F1: serve a learned conditional-quantile forecaster (progF/f1 models: GRU / TCN, conformal-recalibrated) inside srch (lever fc_f1).
Development only.

The net's inputs are built exactly as progF/f1/dataset.py built them for training, one token per consulted decision (= per completed NEW segment):
  token  [size_kbit, dl_s, rtt_ms, buffer_s, abandons since the previous decision, rung, idle before the request]   (size / dl / rtt / rung: the decision
         state's size_history_kbit[-1], download_history_s[-1], rtt_ms, last_rung; buffer: state.buffer_s; idle = this download's start - the previous end)
  scal   [wall clock, buffer, playing, last rung, number of tokens, cumulative stall s, abandons]
The wall clock, the cumulative stall time and the abandonment count are not fields of the decision state; a browser decider knows them (performance.now(), its
own stall log, its own abandon count).  In the simulator they are read from the player state at the decision by a wrapper of abr.eval.simulator.build_state
(install_clock; read-only, decisions untouched).  The table replaces inner._fc(feats) (log relative capacity quantiles, 15 taus x 12 horizons, relative to
the same features6 level), then srch proceeds unchanged.  rq (the old net's recalibration map) is refused with fc_f1: the F1 model carries its own conformal map.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
F1_DIR = HERE.parent / "progF" / "f1"
OBS: dict[str, Any] = {"t": None, "buf": None, "stall": 0.0, "ab": 0}


def install_clock() -> None:
    """Wrap abr.eval.simulator.build_state (sim15 imports it at every session) to record the player's wall clock, buffer, cumulative stall s and abandons."""
    import abr.eval.simulator as SIM
    if getattr(SIM.build_state, "_fcf1", False):
        return
    orig = SIM.build_state

    def build_state(ps: Any, *a: Any, **kw: Any) -> Any:
        OBS.update(t=float(ps.t_s), buf=float(ps.buffer_s), stall=float(ps.cum_stall_s), ab=int(ps.abandons))
        return orig(ps, *a, **kw)

    build_state._fcf1 = True  # type: ignore[attr-defined]
    for k in ("_f0",):                                         # chain with progF/f0_blend.install_clock if present
        if getattr(orig, k, False):
            build_state._f0 = True  # type: ignore[attr-defined]
    SIM.build_state = build_state


class F1Serve:
    def __init__(self, model_rel: str) -> None:
        if str(F1_DIR) not in sys.path:
            sys.path.insert(0, str(F1_DIR))
        import models as MD
        self.MD = MD
        self.fc = MD.F1Forecaster.load(HERE.parent / model_rel)
        install_clock()
        self.reset()

    def reset(self) -> None:
        self.trk = self.MD.TokenTracker()
        self.prev_ab = 0
        self.n_seen = 0

    def table(self, state: Any, feats: Any) -> np.ndarray:
        """(15, 12) log relative capacity table for this decision (the previous download is registered first)."""
        t, buf = OBS["t"], OBS["buf"]
        assert t is not None and abs(buf - float(state.buffer_s)) < 1e-9, "fc_f1: the clock hook did not see this decision"
        n = len(state.download_history_s)
        if n > self.n_seen:                                      # one new completed segment since the previous decision
            ab = OBS["ab"]
            self.trk.update(size_kbit=float(state.size_history_kbit[-1]), dl_s=float(state.download_history_s[-1]), rtt_ms=float(state.rtt_ms),
                            buffer_s=float(state.buffer_s), aband=float(ab - self.prev_ab), rung=int(state.last_rung), t_end_s=t)
            self.prev_ab, self.n_seen = ab, n
        scal = self.trk.scal(t, float(state.buffer_s), bool(state.playing), int(state.last_rung), OBS["stall"], float(OBS["ab"]))
        OBS["t"] = None
        return np.sort(self.fc.predict(self.trk.seq(), np.asarray(feats, np.float32), scal, False), axis=0)
