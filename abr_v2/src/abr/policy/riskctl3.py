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
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.policy.base import State
from abr.policy.riskctl import CUM_GRID_S, CapacityPredictor
from abr.policy.riskctl2 import CellRiskConfig, CellRiskMPC


@dataclass(frozen=True)
class PlanConfig(CellRiskConfig):
    """v2 settings plus the weight of the switch term in the planning objective."""

    sw_w: float = 1.0


class PlanCellRiskMPC(CellRiskMPC):
    """v2 with the v3 planning objective."""

    def __init__(self, predictor: CapacityPredictor, ladder: LadderConfig, cfg: PlanConfig | None = None,
                 name: str = "rcabr_v3") -> None:
        super().__init__(predictor, ladder, cfg or PlanConfig(), name=name)

    def _rollout(self, mean_rate: NDArray[Any], state: State, seg_index: int) -> tuple[NDArray[Any], NDArray[Any]]:
        """v1's rollout (riskctl.RiskControlledMPC._rollout) with the switch term weighted by sw_w."""
        cfg = self.cfg
        sw_w = float(getattr(cfg, "sw_w", 1.0))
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
            val += q - cfg.mu * stall - sw_w * switch
            tot_stall += np.where(was_playing, stall, 0.0)
            last_q = q
            t = t + dl
        val += cfg.terminal_w * buf
        return val, tot_stall
