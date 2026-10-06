"""RC-ABR v3 planner settings on top of v2 (riskctl2.CellRiskMPC); v1 and v2 files stay unchanged.

The v2 test (evidence/real10/v2/VERDICTS.md) showed two weak spots of the planner, not of the risk
control: on links below 1 Mb/s the controller lost many sessions by small margins (more stalls AND lower
bitrate than BOLA), and it switched quality more often than BOLA and RobustMPC. v3 adds the planning
knobs needed to address them; each is a plain change of the MPC objective, so the stall bounds of v1
and v2 (which hold for any action sequence) are untouched:

* ``sw_w``: weight of the quality-switch term in the PLANNING objective (1 = the evaluated QoE). A larger
  weight makes the planner prefer steadier plans.
* ``terminal_w`` (inherited from v1): value of the end-of-horizon buffer, Mb/s per second of buffer, so a
  five-segment plan does not spend the buffer it will need after the horizon.
* ``mu`` (inherited): stall weight in the planning objective; the evaluation always uses mu = 16.
* the per-cell start levels ``z0_cells`` (inherited), so the low-level cell can plan more cautiously.
* ``recourse``: two-stage planning. v1/v2 score each rung SEQUENCE by its QoE averaged over the 15
  forecast quantile scenarios, i.e. one open-loop plan must serve every scenario, including the 1% fade.
  The player re-plans after every segment, so this over-prices risk: on 3G links the controller chose a
  rung below BOLA's on 58% of segments while stalling less often (evidence/real10/v3/diag). With recourse,
  only the FIRST rung is common to all scenarios (it is the only one actually committed); each scenario
  continues with its own best sequence, as in multi-stage (scenario-tree) MPC:

      V(a) = sum_i w_i max_{s: s_0 = a} QoE_i(s).

  The chance constraint is unchanged: a first rung is admissible only if some sequence starting with it
  is admissible on the risk-level curve.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.policy.base import State
from abr.policy.riskctl import CUM_GRID_S, TAUS, CapacityPredictor
from abr.policy.riskctl2 import CellRiskConfig, CellRiskMPC


@dataclass(frozen=True)
class PlanConfig(CellRiskConfig):
    """v2 settings plus the weight of the switch term in the planning objective."""

    sw_w: float = 1.0
    recourse: bool = False
    # scenario-tree branches after the first segment: the 15 quantile scenarios are cut into this many
    # contiguous groups of levels and each group picks its own continuation (1 = open loop as in v1/v2,
    # 15 = full recourse, which knows the scenario after one segment and is too optimistic)
    branches: int = 15
    # weight of a stall h segments into the plan is mu * stall_gamma**h: later segments of an open-loop
    # plan will be re-planned once the link is observed, so their risk is discounted (1 = v1/v2)
    stall_gamma: float = 1.0


class PlanCellRiskMPC(CellRiskMPC):
    """v2 with the v3 planning objective."""

    def __init__(self, predictor: CapacityPredictor, ladder: LadderConfig, cfg: PlanConfig | None = None,
                 name: str = "rcabr_v3") -> None:
        super().__init__(predictor, ladder, cfg or PlanConfig(), name=name)

    def _plan_chance(self, rates: NDArray[Any], safe_rate: NDArray[Any], state: State, seg_index: int) -> int:
        """v1's chance-constrained plan, or its two-stage version with scenario-wise recourse."""
        if not getattr(self.cfg, "recourse", False):
            return super()._plan_chance(rates, safe_rate, state, seg_index)
        w = np.diff(np.concatenate([[0.0], (TAUS[1:] + TAUS[:-1]) / 2, [1.0]]))
        first = self._seqs[:, 0]
        rungs = np.arange(self._lad.n_rungs)
        member = first[None, :] == rungs[:, None]              # (rungs, sequences)
        vals = np.asarray([self._rollout(rate, state, seg_index)[0] for rate in rates])   # (scenarios, seqs)
        k = max(1, min(len(w), int(getattr(self.cfg, "branches", len(w)))))
        value = np.zeros(len(rungs))
        for grp in np.array_split(np.arange(len(w)), k):
            gw = w[grp]
            v = (gw[:, None] * vals[grp]).sum(axis=0)          # the group's expected value of every sequence
            value += np.where(member, v[None, :], -np.inf).max(axis=1)
        _, stall = self._rollout(safe_rate, state, seg_index)
        excess = np.maximum(0.0, stall - self.cfg.stall_tol_s)
        ok = excess <= excess.min() + 1e-9
        admissible = (member & ok[None, :]).any(axis=1)
        return int(np.argmax(np.where(admissible, value, -np.inf)))

    def _rollout(self, mean_rate: NDArray[Any], state: State, seg_index: int) -> tuple[NDArray[Any], NDArray[Any]]:
        """v1's rollout (riskctl.RiskControlledMPC._rollout) with the switch term weighted by sw_w."""
        cfg = self.cfg
        sw_w = float(getattr(cfg, "sw_w", 1.0))
        gamma = float(getattr(cfg, "stall_gamma", 1.0))
        lad = self._lad
        s_grid = np.concatenate([[0.0], CUM_GRID_S])
        c_grid = np.concatenate([[0.0], np.maximum.accumulate(CUM_GRID_S * mean_rate)])
        tail_rate = max(float(mean_rate[-1]), 1.0)

        def cap(t: NDArray[Any]) -> NDArray[Any]:
            inside = np.interp(t, s_grid, c_grid)
            return np.where(t > s_grid[-1], c_grid[-1] + (t - s_grid[-1]) * tail_rate, inside)

        def inv(c: NDArray[Any]) -> NDArray[Any]:
            cg = c_grid + np.arange(len(c_grid)) * 1e-6
            inside = np.interp(c, cg, s_grid)
            return np.where(c > cg[-1], s_grid[-1] + (c - cg[-1]) / tail_rate, inside)

        seqs = self._seqs
        n = len(seqs)
        seg = lad.segment_duration_s
        rtt = state.rtt_ms / 1000.0
        t = np.zeros(n)
        buf = np.full(n, state.buffer_s)
        playing = np.full(n, state.playing)
        last_q = np.full(n, self._q[state.last_rung])
        val = np.zeros(n)
        tot_stall = np.zeros(n)
        for h in range(cfg.horizon):
            r = seqs[:, h]
            size = self._sizes[r, (seg_index + h) % self._sizes.shape[1]]
            if REAL_TIME_PLAYBACK:
                wait = np.where(playing, np.maximum(0.0, buf + seg - lad.buffer_cap_s), 0.0)
                t = t + wait
                buf = buf - wait
            start = t + rtt
            dl = inv(cap(start) + size) - t
            was_playing = playing
            stall = np.where(playing, np.maximum(0.0, dl - buf), dl)
            buf = np.where(playing, np.maximum(0.0, buf - dl) + seg, buf + seg)
            buf = np.minimum(buf, lad.buffer_cap_s)
            playing = playing | (buf >= lad.startup_buffer_s)
            q = self._q[r]
            switch = np.abs(q - last_q) if (h > 0 or seg_index > 0) else np.zeros(n)
            val += q - cfg.mu * gamma ** h * stall - sw_w * switch
            tot_stall += np.where(was_playing, stall, 0.0)
            last_q = q
            t = t + dl
        val += cfg.terminal_w * buf
        return val, tot_stall
