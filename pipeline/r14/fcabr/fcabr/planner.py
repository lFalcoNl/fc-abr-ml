"""Receding-horizon search over capacity scenarios (scenarios and their aggregation: :mod:`fcabr.risk`; the value of
a rollout: :mod:`fcabr.objective`).

On each scenario, for a first rung ``r`` the player model (:mod:`fcabr.player_model`) delivers the next segment, then
the continuation is chosen greedily (beam ``beam``) for ``horizon`` more segments among hold and every change of at
most ``jump`` rungs (clamped to the ladder), each step maximising the objective's score. The values are taken over
the not yet played segments (index >= the playhead's segment at the decision).

The risk model combines the scenario values into one value per first rung; the first rung with the highest value is
played (ties to the lower rung).

Two optional decision levers (R15; off in every configuration before N3c):

* ``fast_switch_action`` (N3): during playback, the same search with dash.js fastSwitch off for the first request;
  per first rung the better combined value of the two settings (ties: on). The chosen rung's setting is played.
* ``switch_cost_in_rollout`` (N8): the same switch cost on every continuation switch inside each rollout.
* ``switch_cost_per_db`` (N3c): the combined value of every first rung ``r != last`` is lowered by
  kappa * |ssim_db[r][k] - ssim_db[last][k - 1]| (dB, :class:`SwitchTable`) before the pick.
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from numpy.typing import NDArray

from fcabr.config import PlannerConfig
from fcabr.objective import Objective
from fcabr.player_model import ModelState, PlayerModel, Step
from fcabr.risk import RiskModel

TIE_EPS = 1e-12


def pick(values: Sequence[float]) -> int:
    """First rung with the maximal value (ties within TIE_EPS go to the lower rung)."""
    best_r, best = 0, -1e300
    for r, v in enumerate(values):
        if v > best + TIE_EPS:
            best, best_r = float(v), r
    return best_r


@dataclass
class _Node:
    value: float  # J without the terminal value
    state: ModelState
    stall_s: float  # stall + startup seconds since the decision
    switch: float = 0.0  # switch cost of the continuation switches (switch_cost_in_rollout)
    redo_kbit: float = 0.0
    total_kbit: float = 0.0


class Search:
    """The search on one scenario (one player model), memoising the model's transitions."""

    def __init__(
        self,
        model: PlayerModel,
        cfg: PlannerConfig,
        objective: Objective,
        fast_switch: bool = True,
        switch_table: SwitchTable | None = None,
    ) -> None:
        self.model, self.cfg, self.objective = model, cfg, objective
        self.fast_switch = fast_switch  # dash.js fastSwitch for the first request (continuations: always on)
        # R15 N8: the switch cost on every continuation switch (needs the table)
        self.rollout_table = switch_table.db if cfg.switch_cost_in_rollout and switch_table is not None else None
        self._memo: dict[tuple[object, ...], tuple[ModelState, Step]] = {}

    def _advance(self, s: ModelState, r: int) -> tuple[ModelState, Step]:
        key = (s.key(), r)
        v = self._memo.get(key)
        if v is None:
            v = self._memo[key] = self.model.advance(s, r)
        return v

    def _score(self, n: _Node) -> float:
        return self.objective.score(self.model, n.state, n.value)

    def values(self, s: ModelState) -> list[float]:
        """Objective of every first rung from decision state ``s``."""
        m, cfg, obj = self.model, self.cfg, self.objective
        lo = max(0, int((m.seg * (s.nmax + 1) - s.buf) // m.seg)) if s.playing else 0
        tab, kappa = self.rollout_table, cfg.switch_cost_per_db
        out = []
        for r in range(m.n):
            s1, st1 = self._advance(s, r) if self.fast_switch else m.advance(s, r, fast_switch=False)
            cost1 = st1.stall_s + st1.startup_s
            v1 = obj.charge_kbit(obj.path_value(m, s1, lo, cost1), st1.redo_kbit, st1.total_kbit)
            nodes = [_Node(v1, s1, cost1, 0.0, st1.redo_kbit, st1.total_kbit)]
            for _ in range(cfg.horizon):
                if nodes[0].state.nmax >= m.n_segments - 1:
                    break
                cand: list[_Node] = []
                seen: set[tuple[object, ...]] = set()
                for nd in nodes:
                    last = nd.state.last
                    steps = [d for a in range(1, cfg.jump + 1) for d in (-a, a)]
                    for rr in dict.fromkeys([last] + [min(m.n - 1, max(0, last + d)) for d in steps]):
                        s2, st2 = self._advance(nd.state, rr)
                        key = s2.key()
                        if key in seen:
                            continue
                        seen.add(key)
                        cost = nd.stall_s + st2.stall_s + st2.startup_s
                        v = obj.path_value(m, s2, lo, cost)
                        sw = nd.switch
                        if tab is not None:  # kappa * |ssim_db[rr][i] - ssim_db[last][i - 1]|, i = the requested index
                            if rr != last:
                                i, n_idx = nd.state.ptr, tab.shape[1]
                                sw = sw + kappa * abs(tab[rr, i % n_idx] - tab[last, (i - 1) % n_idx])
                            v = v - sw
                        rd, tb = nd.redo_kbit + st2.redo_kbit, nd.total_kbit + st2.total_kbit
                        cand.append(_Node(obj.charge_kbit(v, rd, tb), s2, cost, sw, rd, tb))
                cand.sort(key=lambda x: -self._score(x))
                nodes = cand[: cfg.beam]
            out.append(self._score(nodes[0]))
        return out


class SwitchTable:
    """Per-rung, per-segment SSIM in dB (``{"ssim_db": {"0": [...], ...}}``); segment index modulo the table length."""

    def __init__(self, path: Path) -> None:
        d = json.loads(path.read_text())["ssim_db"]
        self.db = np.array([d[str(r)] for r in range(len(d))], float)

    def switch_db(self, last: int, k: int) -> NDArray[np.float64]:
        """|ssim_db[r][k] - ssim_db[last][k - 1]| per rung r; 0 for r == last."""
        n = self.db.shape[1]
        out: NDArray[np.float64] = np.abs(self.db[:, k % n] - self.db[last, (k - 1) % n])
        out[last] = 0.0
        return out


@dataclass(frozen=True)
class Plan:
    """The planner's output: the rung and the values it was chosen from."""

    rung: int
    values: list[list[float]]  # per scenario, per first rung (fastSwitch on)
    combined: list[float]  # per first rung, after the decision levers
    fast_switch: bool = True  # dash.js fastSwitch for this request


def choose(
    comb: NDArray[np.float64],
    comb_off: NDArray[np.float64] | None = None,
    switch_cost: NDArray[np.float64] | None = None,
) -> tuple[int, bool, NDArray[np.float64]]:
    """The rung, its fastSwitch setting and the final values, from the combined values with fastSwitch on, off
    (``None``: not searched) and the per-rung switch cost (``None``: none)."""
    off_better = None
    if comb_off is not None:
        off_better = comb_off > comb + TIE_EPS
        comb = np.where(off_better, comb_off, comb)
    if switch_cost is not None:
        comb = comb - switch_cost
    r = pick(comb)
    return r, off_better is None or not bool(off_better[r]), comb


def plan(
    models: Sequence[PlayerModel],
    s: ModelState,
    cfg: PlannerConfig,
    objective: Objective,
    risk: RiskModel,
    switch_cost: NDArray[np.float64] | None = None,
    switch_table: SwitchTable | None = None,
) -> Plan:
    """Search every scenario's player model from ``s``; the risk model aggregates; pick the first rung (and, with
    ``cfg.fast_switch_action`` during playback, its fastSwitch setting)."""
    j = np.asarray([Search(m, cfg, objective, True, switch_table).values(s) for m in models], float)
    comb = risk.combine(j)
    comb_off = None
    if cfg.fast_switch_action and s.playing:
        j_off = np.asarray([Search(m, cfg, objective, False, switch_table).values(s) for m in models], float)
        comb_off = risk.combine(j_off)
    r, fs, final = choose(comb, comb_off, switch_cost)
    return Plan(r, j.tolist(), final.tolist(), fs)
