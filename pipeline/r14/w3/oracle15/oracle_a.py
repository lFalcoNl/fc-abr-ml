"""Oracle A: the cand15 F1 cell (f1_c1_Fnone_sw0.75, credit 1, no floor) with the planner's capacity forecast replaced by the TRUE future delivered rate.

Only the forecaster output is swapped (rest of the planner, DP, stall classifier, F1 burst model unchanged):
  * every one of the 15 quantile rows = the true cumulative capacity curve of the window trace from the DECISION time (the sim15 loop time at which the
    policy is consulted, recorded through a wrapper of build_state), rates[j] = (C(t+grid_j) - C(t)) / grid_j, with C the integral of the trace bandwidth
    under the same wrap-around physics sim15 delivers with (abandon._bw / simulator._bandwidth); table = log(rates / lvl) so exp(table) * lvl = rates;
  * TTP mixing off (cfg.ttp_mix = 0: all probability on the capacity atoms, which are all the true path).
Development only (SEL).  Nothing in abr_v2 / sim14 / sim15 / cand15 is edited.
"""
from __future__ import annotations

import dataclasses
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(W3 / "cand15"), str(W3 / "sim15"), str(W3 / "sim14")]
import run15 as R  # noqa: E402
import candidate15 as C15  # noqa: E402

CTX: dict[str, Any] = {"trace": None, "t": 0.0, "lvl": None, "cum": None}


class TraceCum:
    """C(t) = kbit deliverable from time 0 with the trace wrapping (physics of abandon._deliver, no RTT)."""

    def __init__(self, trace: Any) -> None:
        bw = np.array([s.bandwidth_kbps for s in trace.samples], float)
        self.tick = float(trace.tick_s)
        self.n = len(bw)
        self.p = np.concatenate([[0.0], np.cumsum(bw * self.tick)])
        self.period = self.n * self.tick

    def __call__(self, t: np.ndarray) -> np.ndarray:
        t = np.asarray(t, float)
        q, r = np.divmod(t, self.period)
        return q * self.p[-1] + np.interp(r, np.arange(self.n + 1) * self.tick, self.p)


class OracleFc:
    """Replacement of the planner's forecaster: returns the true log relative capacity table (taus, horizons)."""

    def __init__(self, inner_fc: Any, grid: np.ndarray, n_taus: int) -> None:
        self.inner, self.grid, self.n_taus = inner_fc, np.asarray(grid, float), n_taus

    def __call__(self, feats: Any) -> np.ndarray:
        if CTX["cum"] is None:
            return self.inner(feats)
        t0, lvl, C = CTX["t"], CTX["lvl"], CTX["cum"]
        rates = np.maximum((C(t0 + self.grid) - C(t0)) / self.grid, 1e-3)
        return np.tile(np.log(rates / lvl)[None, :], (self.n_taus, 1))


_PATCHED = {"done": False}


def patch_once() -> None:
    """Wrap rcabr9.features6 (to read lvl) and simulator.build_state (to read the decision time).  Transparent when CTX['cum'] is None."""
    if _PATCHED["done"]:
        return
    import abr.eval.simulator as SIM
    import abr.policy.rcabr9 as P9
    f6 = P9.features6

    def features6(*a: Any, **k: Any) -> Any:
        out = f6(*a, **k)
        CTX["lvl"] = float(out[1])
        return out
    P9.features6 = features6
    bs = SIM.build_state

    def build_state(ps: Any, *a: Any, **k: Any) -> Any:
        CTX["t"] = float(ps.t_s)
        return bs(ps, *a, **k)
    SIM.build_state = build_state
    _PATCHED["done"] = True


def build_oracle_a(seed: int, stall_weight: float, vu: float) -> Any:
    """A cand15 candidate (F1 credit 1 no floor, switch_weight 0.75, qc 0.36; vu 0 or 1) with the oracle forecaster, ttp_mix 0, stall_weight(_after) set."""
    patch_once()
    lv = {"repl_scale": 0.0, "repl_guard": None, "qc_s": 0.36, "f1": 1, "credit": 1, "f1_price": 1, "floor_s": None, "tau": None, "switch_weight": 0.75}
    if vu:
        lv["vu"] = float(vu)
    c = C15.build15(f"ml_s{seed}", lv)
    inner = c.policy.inner
    cfg = dataclasses.replace(inner.cfg, stall_weight=float(stall_weight), stall_weight_after=float(stall_weight))
    cfg = dataclasses.replace(cfg)                                    # validated copy
    object.__setattr__(cfg, "ttp_mix", 0.0)                           # TTP mixing off (the validator demands > 0; set after validation)
    inner.cfg = cfg
    from abr.policy.rcabr6 import TAUS6
    inner._fc = OracleFc(inner._fc, inner._grid, len(TAUS6))
    return c


def oracle_session(c: Any, w: Any, o: Any = None) -> Any:
    """One sim15 session of the oracle-A candidate (svc family, SCREEN_OPTS) on window w."""
    import sim14
    import sim15
    CTX["trace"], CTX["cum"] = w, TraceCum(w)
    try:
        return sim15.run_session15(sim14._watch(c.policy), c.fetch_rule, w, c.first_rung(), False, o or R.SCREEN_OPTS)
    finally:
        CTX["cum"] = None
