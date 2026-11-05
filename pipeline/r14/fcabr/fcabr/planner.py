"""Receding-horizon search over calibrated capacity scenarios.

Scenarios. Each configured quantile ``q`` of the calibrated forecast gives a cumulative-capacity curve
``c(t) = g * rate_q(g)`` on the forecast horizons ``g`` (running maximum, linear between horizons, the last rate
beyond them); its per-second increments, floored at ``min_scenario_kbps``, form a :class:`~fcabr.ttp.CapacityPath`
with the last measured RTT. Time 0 is the decision.

Objective. For a first rung ``r`` the player model (:mod:`fcabr.rollout`) delivers the next segment, then the
continuation is chosen greedily (beam ``beam``) for ``horizon`` more segments among hold and every change of at
most ``jump`` rungs (clamped to the ladder), each step maximising

    J = sum of VMAF shown for the not yet played segments - stall_price x (stall + startup seconds)
        + terminal_value_per_s x min(buffer at the end, terminal_cap_s)        (not at the end of the video)

The scenario values are combined with the configured weights; the first rung with the highest value is played
(ties to the lower rung).
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

from fcabr.config import PlannerConfig
from fcabr.forecaster import TAUS, Forecast
from fcabr.rollout import ModelState, PlayerModel, Step

TIE_EPS = 1e-12


def scenario_kbps(
    grid_s: NDArray[np.float64], rate: NDArray[np.float32], n_s: int, floor: float
) -> NDArray[np.float64]:
    """Per-second capacity of the cumulative curve ``grid * rate`` over ``n_s`` seconds."""
    s = np.concatenate([[0.0], grid_s])
    c = np.concatenate([[0.0], np.maximum.accumulate(grid_s * rate)])
    tail = max(float(rate[-1]), 1.0)
    t = np.arange(n_s + 1, dtype=np.float64)
    ct = np.where(t > s[-1], c[-1] + (t - s[-1]) * tail, np.interp(t, s, c))
    return np.maximum(np.diff(ct), floor)


def scenario_rows(quantiles: Sequence[float]) -> list[int]:
    """Row of each scenario quantile in the forecast table."""
    return [int(np.flatnonzero(np.isclose(TAUS, q))[0]) for q in quantiles]


def combine(values: NDArray[np.float64], weights: Sequence[float]) -> NDArray[np.float64]:
    """(scenarios, rungs) -> (rungs,): weighted mean over scenarios."""
    w = np.asarray(weights, float)
    return (w / w.sum()) @ values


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


class Search:
    """The search on one scenario (one player model), memoising the model's transitions."""

    def __init__(self, model: PlayerModel, cfg: PlannerConfig) -> None:
        self.model, self.cfg = model, cfg
        self._memo: dict[tuple[object, ...], tuple[ModelState, Step]] = {}

    def _advance(self, s: ModelState, r: int) -> tuple[ModelState, Step]:
        key = (s.key(), r)
        v = self._memo.get(key)
        if v is None:
            v = self._memo[key] = self.model.advance(s, r)
        return v

    def terminal_value(self, s: ModelState) -> float:
        cfg = self.cfg
        if cfg.terminal_value_per_s == 0.0 or s.nmax >= self.model.n_segments - 1:
            return 0.0
        return cfg.terminal_value_per_s * min(max(s.buf, 0.0), cfg.terminal_cap_s)

    def _score(self, n: _Node) -> float:
        return n.value + self.terminal_value(n.state) if self.cfg.terminal_value_per_s else n.value

    def values(self, s: ModelState) -> list[float]:
        """Objective of every first rung from decision state ``s``."""
        m, cfg, lam = self.model, self.cfg, self.cfg.stall_price
        lo = max(0, int((m.seg * (s.nmax + 1) - s.buf) // m.seg)) if s.playing else 0
        out = []
        for r in range(m.n):
            s1, st1 = self._advance(s, r)
            cost1 = st1.stall_s + st1.startup_s
            nodes = [_Node(m.shown_vmaf(s1, lo) - lam * cost1, s1, cost1)]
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
                        cand.append(_Node(m.shown_vmaf(s2, lo) - lam * cost, s2, cost))
                cand.sort(key=lambda x: -self._score(x))
                nodes = cand[: cfg.beam]
            out.append(self._score(nodes[0]))
        return out


@dataclass(frozen=True)
class Plan:
    """The planner's output: the rung and the values it was chosen from."""

    rung: int
    values: list[list[float]]  # per scenario, per first rung
    combined: list[float]


def plan(models: Sequence[PlayerModel], s: ModelState, cfg: PlannerConfig) -> Plan:
    """Search every scenario from ``s`` and pick the first rung."""
    j = np.asarray([Search(m, cfg).values(s) for m in models], float)
    comb = combine(j, cfg.weights)
    return Plan(pick(comb), j.tolist(), comb.tolist())


def scenario_paths_kbps(fc: Forecast, cfg: PlannerConfig) -> list[NDArray[np.float64]]:
    """The per-second capacity of every scenario path of a forecast."""
    return [
        scenario_kbps(fc.grid_s, fc.rates[i], cfg.scenario_s, cfg.min_scenario_kbps)
        for i in scenario_rows(cfg.quantiles)
    ]
