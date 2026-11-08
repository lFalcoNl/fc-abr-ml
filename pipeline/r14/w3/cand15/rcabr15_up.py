"""rcabr15_up = L3 `up`: deliberate replacement upgrade (development only; nothing in abr_v2 / sim14 / sim15 / rcabr15 / rcabr15_f3 edited).

Idea (oracle15/ORACLE.md: the search oracle gains VMAF partly by fetching low and then up-switching so dash.js re-downloads buffered segments at a higher rung):
when the planner's calibrated capacity (the tau_cal P10eff quantile path, the same path F1's backstop uses) says the WHOLE burst of an up-switch to rung q finishes with a
comfortable buffer, the up-switch is a good deal because the re-downloaded buffered segments land before playback and raise the played VMAF.

For every rung q > last that triggers a fastSwitch replacement (F1.fs_replay: n_rep > 0, cov..k-1 re-fetched at q, then segment k at q), on the P10eff capacity path (F1.Paths,
F1Mixin._f1_row, exactly the request sequence F1 prices: [dead time qc] + n_rep replacement requests of the real sizes + segment k, one RTT each, start t0 = the real-time wait):
    T_burst(q)   = end of segment k  - t0
    safe(q)      = start_buffer - T_burst(q) >= F_up + 0.15 s          (F1's floor convention: the buffer when segment k lands, before its 2 s are added; 0.15 = F1.FLOOR_MARGIN_S)
    credit_i(q)  = [replacement request i ends before the playhead reaches index cov+i on that path]  (F1's credit test)  x  (u(q, j) - u(E[j], j)),   j = cov + i
                   u = F3.util(1.0, ., j) = a_scale * VMAF[.][j]  (the DP's VMAF utility units; negative if the buffered rung was higher)
    bonus(q)     = w_up * sum_i credit_i(q)       if safe(q) else 0
Effects, only for safe rungs:  (1) bonus(q) is added to the h=0 utility of rung q (additive per-rung bonus like the `la` lever: not in the switch term, same for every capacity /
TTP atom);  (2) the planner's chance filter (`_chance_ok`) is OR-ed with safe(q), so the plain planner cannot hold the up-switch because of the risk-path rollout (the stall
classifier cap p_stall <= cap and max_dl_ratio filters of RCABR9.scores are left in place).  Non-safe rungs, rungs without replacement and decisions without any replacement
candidate (no playing / buffer < 3 s / ABANDON_LOAD mirror) are untouched.  `planner._up = None` (default) delegates everything: bit-identical (tested).
The context ``_up`` is set per decision by candidate15.ReplAwarePolicy (``_up_ctx``); F3's utility copy path (`_plan_copy`, w = 0 = the planner's own q) is forced on for `up`.
"""
from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import NDArray

import rcabr15 as F1
import rcabr15_f3 as F3

TEST_FORCE = False       # test hook: install the mixin even when the lever is off (inert while planner._up is None)


class UpMixin:
    _up: dict[str, Any] | None = None
    _up_calc: dict[str, Any] | None = None

    def _up_prepare(self, table: NDArray[Any], lvl: float, state: Any) -> None:
        from abr.config import REAL_TIME_PLAYBACK
        u = self._up
        nr = self._lad.n_rungs
        rtt = state.rtt_ms / 1000.0
        b_start = self._start(state.buffer_s)
        t0 = (state.buffer_s - b_start) if REAL_TIME_PLAYBACK else 0.0       # = max(0, buffer + seg - cap), as F1Mixin._f1_prepare
        row = self._f1_row(table, lvl, u["tau_idx"])
        safe = np.zeros(nr, dtype=bool)
        bonus = np.zeros(nr)
        t_burst = np.full(nr, np.nan)
        for q in range(nr):
            rep = u["rep_kbit"][q]
            if q <= u["last"] or not rep:
                continue
            ends = row.run(t0, rtt, rep + [u["sk"][q]], u["qc_q"][q])[0]
            t_burst[q] = ends[-1] - t0
            if b_start - t_burst[q] < u["F"] + F1.FLOOR_MARGIN_S:
                continue
            safe[q] = True
            for i in range(len(rep)):
                if (ends[i] - t0) <= (F1.SEG_S * (u["cov"] + i) - u["p"]) + 1e-9:
                    uu = F3.util(1.0, self._q, u["cov"] + i)
                    bonus[q] += u["w"] * (uu[q] - uu[u["E_rep"][i]])
        self._up_calc = {"safe": safe, "bonus": bonus, "t_burst": t_burst, "b_start": b_start}

    def _chance_ok(self, table: NDArray[Any], lvl: float, state: Any, sizes: NDArray[Any]) -> NDArray[Any]:
        self._up_calc = None
        ok = super()._chance_ok(table, lvl, state, sizes)  # type: ignore[misc]
        if self._up is None:
            return ok
        self._up_prepare(table, lvl, state)
        return ok | self._up_calc["safe"]

    def _plan(self, step_rates: NDArray[Any], state: Any, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        calc, c = self._up_calc, self._f3
        if self._up is None or calc is None or c is None or not calc["safe"].any():
            return super()._plan(step_rates, state, sizes, rtts)  # type: ignore[misc]
        c2 = dict(c)
        old = c.get("bonus")
        c2["bonus"] = calc["bonus"] if old is None else old + calc["bonus"]
        self._f3 = c2
        try:
            return super()._plan(step_rates, state, sizes, rtts)  # type: ignore[misc]
        finally:
            self._f3 = c


def install(planner: Any) -> Any:
    F3.install(planner)
    if not isinstance(planner, UpMixin):
        planner.__class__ = type("Up" + type(planner).__name__, (UpMixin, type(planner)), {})
        planner._up = None
        planner._up_calc = None
    return planner
