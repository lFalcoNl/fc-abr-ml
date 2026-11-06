"""Risk and uncertainty: how a calibrated forecast becomes weighted capacity scenarios, and how the planner's value
per scenario is aggregated into one value per rung.

A risk model is selected by ``RiskConfig.model`` from :data:`RISK_MODELS`. It provides

* ``scenarios(forecast)`` -> per-second capacity paths (kbit/s, time 0 = the decision), and
* ``combine(values)`` -> one value per first rung from the (scenarios x rungs) value matrix.

``quantile_paths`` (R14): each configured quantile ``q`` of the calibrated forecast gives a cumulative-capacity
curve ``c(t) = g * rate_q(g)`` on the forecast horizons ``g`` (running maximum, linear between horizons, the last
rate beyond them). Its per-second increments, floored at ``min_scenario_kbps``, form a scenario path. The values
are combined by the configured weights.

``trajectory_paths`` (R15 N1'): see :class:`TrajectoryPaths`.

New risk levers (e.g. a confidence-aware fallback) are new classes with the same two methods, registered here and
selected by config; the default stays ``quantile_paths``.
"""

from __future__ import annotations

import hashlib
from collections.abc import Callable, Sequence
from typing import Any, Protocol

import numpy as np
from numpy.typing import NDArray

from fcabr.config import PACKAGE, RiskConfig
from fcabr.forecaster import TAUS, Forecast

DATA = PACKAGE / "data"


class RiskModel(Protocol):
    def scenarios(self, forecast: Forecast) -> list[NDArray[np.float64]]: ...

    def combine(self, values: NDArray[np.float64]) -> NDArray[np.float64]: ...


def scenario_kbps(
    grid_s: NDArray[np.float64], rate: NDArray[np.floating[Any]], n_s: int, floor: float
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


def weighted_mean(values: NDArray[np.float64], weights: Sequence[float]) -> NDArray[np.float64]:
    """(scenarios, rungs) -> (rungs,): weighted mean over scenarios."""
    w = np.asarray(weights, float)
    return (w / w.sum()) @ values


class QuantilePaths:
    """R14: fixed quantile paths of the calibrated forecast, weighted mean of their values."""

    def __init__(self, cfg: RiskConfig) -> None:
        if len(cfg.quantiles) != len(cfg.weights) or not cfg.quantiles:
            raise ValueError("risk.quantiles and risk.weights must have the same nonzero length")
        self.cfg = cfg
        self._rows = scenario_rows(cfg.quantiles)

    def scenarios(self, forecast: Forecast) -> list[NDArray[np.float64]]:
        c = self.cfg
        return [
            scenario_kbps(forecast.grid_s, forecast.rates[i], c.scenario_s, c.min_scenario_kbps) for i in self._rows
        ]

    def combine(self, values: NDArray[np.float64]) -> NDArray[np.float64]:
        return weighted_mean(values, self.cfg.weights)


class TrajectoryPaths:
    """R15 N1': ``n_paths`` capacity paths whose quantile ranks follow empirical rank trajectories.

    A pool row is the rank (PIT) of the realised mean capacity at each of ``pool_horizons_s`` for one training
    decision, so a row carries the joint dynamics of a real path across horizons (a dip at 2 s that recovers by 8 s,
    say), which fixed quantile paths cannot express. Per decision, ``n_paths`` rows are drawn with a generator seeded by
    the sha256 of the forecast table (reproducible, and independent of the session's history beyond the forecast); a
    row's ranks are interpolated to the forecast horizons (held beyond the pool's range) and mapped through each
    horizon's calibrated quantile curve (linear in the rank between the forecast quantiles). The scenario values are
    averaged with equal weights.
    """

    def __init__(self, cfg: RiskConfig) -> None:
        if cfg.n_paths < 1 or not cfg.pool or not cfg.pool_horizons_s:
            raise ValueError("trajectory_paths needs risk.n_paths >= 1, risk.pool and risk.pool_horizons_s")
        self.cfg = cfg
        with np.load(DATA / cfg.pool) as z:
            self.pool = z["u"]
        self.horizons = np.asarray(cfg.pool_horizons_s, float)
        if self.pool.ndim != 2 or self.pool.shape[1] != len(self.horizons):
            raise ValueError(f"pool {self.pool.shape} vs {len(self.horizons)} horizons")

    def draw(self, forecast: Forecast) -> NDArray[np.int64]:
        """Pool rows used for this forecast."""
        digest = hashlib.sha256(np.ascontiguousarray(forecast.rates, dtype=np.float64).tobytes()).digest()
        rng = np.random.default_rng(int.from_bytes(digest[:8], "little"))
        return rng.integers(0, len(self.pool), self.cfg.n_paths)

    def scenarios(self, forecast: Forecast) -> list[NDArray[np.float64]]:
        c, g = self.cfg, np.asarray(forecast.grid_s, float)
        srt = np.sort(np.asarray(forecast.rates, float), axis=0)
        out = []
        for p in self.draw(forecast):
            ranks = np.interp(g, self.horizons, self.pool[p])
            rate = np.array([np.interp(ranks[j], TAUS, srt[:, j]) for j in range(len(g))])
            out.append(scenario_kbps(g, rate, c.scenario_s, c.min_scenario_kbps))
        return out

    def combine(self, values: NDArray[np.float64]) -> NDArray[np.float64]:
        return values.mean(axis=0)


RISK_MODELS: dict[str, Callable[[RiskConfig], RiskModel]] = {
    "quantile_paths": QuantilePaths,
    "trajectory_paths": TrajectoryPaths,
}


def build_risk(cfg: RiskConfig) -> RiskModel:
    if cfg.model not in RISK_MODELS:
        raise ValueError(f"risk.model {cfg.model!r}, expected one of {sorted(RISK_MODELS)}")
    return RISK_MODELS[cfg.model](cfg)
