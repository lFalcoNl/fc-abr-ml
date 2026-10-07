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
from abr.policy.lookahead import causal_features
from abr.policy.riskctl import CUM_GRID_S, TAUS, CapacityPredictor
from abr.policy.riskctl2 import CellRiskConfig, CellRiskMPC, cell_of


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
    # closed-loop stochastic dynamic programming over the horizon instead of open-loop sequences: at every
    # step the link rate is one of the 15 forecast quantile scenarios OF THAT STEP, drawn independently
    # across steps (the assumption of Fugu's stochastic MPC), and the controller re-chooses its rung after
    # seeing it. Solved by backward induction on a buffer grid.
    dp: bool = False
    # cells of the player state in which the scenario-tree recourse is used (empty = every cell); in the
    # other cells (after a stall, low buffer, volatile link) the planner stays open loop, where the risk is
    recourse_cells: tuple[str, ...] = ()
    dp_grid_s: float = 0.25
    # lowest rung until playback starts (the startup fill of BOLA, BBA-0 and FESTIVE)
    startup_lowest: bool = False
    # no up-switch within this many segments after a down-switch (damps up-down oscillation; a lower rung
    # is always at least as safe, so every stall bound still holds)
    up_hold: int = 0
    # end-of-horizon buffer value RELATIVE to the link: terminal_rel x (forecast mean rate over the horizon,
    # Mb/s, capped at the top rung) per second of buffer. terminal_w (a fixed Mb/s per second) overvalues
    # buffer on slow links, where every rung is worth little, and undervalues it on fast ones.
    terminal_rel: float = 0.0
    # dead band: a plan that keeps the current rung for the next segment gains this much (Mb/s), so the
    # player changes quality only when the plan improves by more than it; a down-switch the stall
    # constraint forces still happens (it acts on the objective, not on the admissible set)
    hold_bonus: float = 0.0
    # the same dead band relative to the link: hold_rel x (forecast mean rate over the horizon, Mb/s,
    # capped at the top rung), so it is small on slow links, where every rung is worth little
    hold_rel: float = 0.0
    # cells in which the dead band applies (empty = every cell)
    hold_cells: tuple[str, ...] = ()


def _interp_cols(x: NDArray[Any], grid: NDArray[Any], y: NDArray[Any]) -> NDArray[Any]:
    """np.interp applied elementwise to an array of any shape."""
    return np.asarray(np.interp(x.ravel(), grid, y)).reshape(x.shape)


class PlanCellRiskMPC(CellRiskMPC):
    """v2 with the v3 planning objective."""

    def __init__(self, predictor: CapacityPredictor, ladder: LadderConfig, cfg: PlanConfig | None = None,
                 name: str = "rcabr_v3") -> None:
        super().__init__(predictor, ladder, cfg or PlanConfig(), name=name)

    def reset(self) -> None:
        """v2's reset plus the segments since the last down-switch."""
        super().reset()
        self._since_down = 10**9
        self._prev_rung: int | None = None

    def decide(self, state: State) -> int:
        """v2's decision; the cell of this decision is recorded first so the planner can depend on it."""
        self._observe(state)          # score the previous segment first (a second call in decide is a no-op)
        hist = [x for x in state.throughput_history_kbps if x > 0]
        self._cur_cell: str | None = None
        if hist:
            feats, lvl = causal_features(hist, self._rtts + [state.rtt_ms], self._pred.use_rtt)
            recent = any(self.losses[-3:]) if self.losses else False
            spread = float(np.std(np.log(np.maximum(hist[-5:], 1.0) / lvl)))
            self._cur_cell = cell_of(lvl, spread, state.buffer_s, bool(recent))
        rung = super().decide(state)
        if self._prev_rung is not None and rung < self._prev_rung:
            self._since_down = 0
        else:
            self._since_down += 1
        self._prev_rung = rung
        return rung

    def _step_rates(self, rates: NDArray[Any]) -> NDArray[Any]:
        """Per-step rate scenarios (scenarios, horizon) from the forecast of the MEAN rate over 1..32 s."""
        seg = self._lad.segment_duration_s
        ts = seg * np.arange(self.cfg.horizon + 1)
        cum = np.asarray([ts * np.interp(np.maximum(ts, CUM_GRID_S[0]), CUM_GRID_S, r) for r in rates])
        step = np.diff(cum, axis=1) / seg
        return np.maximum(step, 0.05 * np.maximum(rates[:, :1], 1.0))

    def _plan_dp(self, rates: NDArray[Any], state: State, seg_index: int) -> NDArray[Any]:
        """Closed-loop value of every first rung at the current state (backward induction)."""
        cfg, lad = self.cfg, self._lad
        w = np.diff(np.concatenate([[0.0], (TAUS[1:] + TAUS[:-1]) / 2, [1.0]]))
        sw_w = float(getattr(cfg, "sw_w", 1.0))
        seg, cap = lad.segment_duration_s, lad.buffer_cap_s
        rtt = state.rtt_ms / 1000.0
        step = self._step_rates(rates)                                   # (S, H) kbit/s
        grid = np.arange(0.0, cap + 1e-9, float(getattr(cfg, "dp_grid_s", 0.25)))
        q = self._q
        n_r = len(q)
        sw = np.abs(q[None, :] - q[:, None])                             # (last, next)
        allowed = np.abs(np.arange(n_r)[None, :] - np.arange(n_r)[:, None]) <= cfg.max_step

        def stage(buf: NDArray[Any], h: int, nxt: NDArray[Any] | None) -> NDArray[Any]:
            """Expected value of taking each rung at buffer levels buf in step h: (len(buf), rungs)."""
            sizes = self._sizes[:, (seg_index + h) % self._sizes.shape[1]]
            wait = np.maximum(0.0, buf + seg - cap) if REAL_TIME_PLAYBACK else np.zeros_like(buf)
            b0 = buf - wait
            out = np.zeros((len(buf), n_r))
            for r in range(n_r):
                dl = rtt + sizes[r] / step[:, h][:, None]                  # (S, 1)
                stall = np.maximum(0.0, dl - b0[None, :])                  # (S, B)
                b1 = np.minimum(cap, np.maximum(0.0, b0[None, :] - dl) + seg)
                v = q[r] - cfg.mu * stall
                if nxt is not None:
                    v = v + _interp_cols(b1, grid, nxt[:, r])
                else:
                    v = v + cfg.terminal_w * b1
                out[:, r] = (w[:, None] * v).sum(axis=0)
            return out

        nxt: NDArray[Any] | None = None                                  # value V_{h+1}(grid, last rung)
        for h in range(cfg.horizon - 1, 0, -1):
            qv = stage(grid, h, nxt)                                     # (B, next)
            cand = qv[:, None, :] - sw_w * sw[None, :, :]                # (B, last, next)
            cand = np.where(allowed[None, :, :], cand, -np.inf)
            nxt = cand.max(axis=2)                                       # (B, last)
        root = stage(np.asarray([state.buffer_s]), 0, nxt)[0]
        first_sw = sw[state.last_rung] if (seg_index > 0) else np.zeros(n_r)
        return np.asarray(root - sw_w * first_sw)

    def _plan_chance(self, rates: NDArray[Any], safe_rate: NDArray[Any], state: State, seg_index: int) -> int:
        """The planned rung, lowered by the startup and anti-oscillation rules (lowering never adds risk)."""
        rung = self._plan_core(rates, safe_rate, state, seg_index)
        if getattr(self.cfg, "startup_lowest", False) and not state.playing:
            return 0
        if self._since_down < int(getattr(self.cfg, "up_hold", 0)) and rung > state.last_rung:
            return int(state.last_rung)
        return rung

    def _plan_core(self, rates: NDArray[Any], safe_rate: NDArray[Any], state: State, seg_index: int) -> int:
        """v1's chance-constrained plan, its closed-loop DP version, or the scenario-tree version."""
        if getattr(self.cfg, "dp", False) and state.playing:
            value = self._plan_dp(rates, state, seg_index)
            _, stall = self._rollout(safe_rate, state, seg_index)
            excess = np.maximum(0.0, stall - self.cfg.stall_tol_s)
            ok = excess <= excess.min() + 1e-9
            member = self._seqs[:, 0][None, :] == np.arange(self._lad.n_rungs)[:, None]
            admissible = (member & ok[None, :]).any(axis=1)
            return int(np.argmax(np.where(admissible, value, -np.inf)))
        cells = tuple(getattr(self.cfg, "recourse_cells", ()))
        if not getattr(self.cfg, "recourse", False) or (cells and self._cur_cell not in cells):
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
        r_h = min(float(np.interp(seg * cfg.horizon, CUM_GRID_S, mean_rate)) / 1000.0, float(self._q[-1]))
        hb = float(getattr(cfg, "hold_bonus", 0.0)) + float(getattr(cfg, "hold_rel", 0.0)) * r_h
        hold_cells = tuple(getattr(cfg, "hold_cells", ()))
        if hb > 0 and seg_index > 0 and (not hold_cells or getattr(self, "_cur_cell", None) in hold_cells):
            val += hb * (seqs[:, 0] == state.last_rung)
        val += float(getattr(cfg, "terminal_rel", 0.0)) * r_h * buf
        return val, tot_stall
