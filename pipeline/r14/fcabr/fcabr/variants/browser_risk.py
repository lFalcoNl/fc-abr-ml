"""R16 C2: browser-aware risk calibration of the planner's inputs (forecaster weights and calibration map unchanged).

Two corrections, fitted on burned browser data (calib300 half A, ``pipeline/r16/c2``), both off by default:

* ``overhead_s``: a per-request overhead added to every request time the planner predicts. The batch search's
  transfer model starts a request's delivery one RTT after it is sent, so the overhead is added to the RTT the
  planner is given (the forecaster still sees the measured RTT: its features are unchanged).
* ``lower_rate_scale``: one multiplier on the capacity of the scenario paths of the lower quantiles
  (``lower_quantiles``, default P05 and P20); the other scenarios (P50) are untouched.

A variant is a small JSON overlay ``{"name", "base", "overhead_s", "lower_rate_scale", "lower_quantiles"}`` on a
base configuration in ``fcabr/configs``. With ``overhead_s == 0`` and ``lower_rate_scale == 1`` it builds the plain
base controller, so it is bit-identical to the base by construction (tests/test_browser_risk.py also checks the
wrapped path with neutral values).

    ctl = build_controller(seed, "fcabr/variants/configs/c2a_....json")
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

from fcabr.config import CONFIGS
from fcabr.controller import Controller
from fcabr.forecaster import Forecast
from fcabr.risk import RiskModel

VARIANTS = Path(__file__).resolve().parent / "configs"


@dataclass(frozen=True)
class BrowserRisk:
    name: str
    base: str  # configuration name in fcabr/configs
    overhead_s: float = 0.0
    lower_rate_scale: float = 1.0
    lower_quantiles: tuple[float, ...] = (0.05, 0.2)

    @property
    def off(self) -> bool:
        return self.overhead_s == 0.0 and self.lower_rate_scale == 1.0


def load_variant(path: Path | str) -> BrowserRisk:
    d = json.loads(Path(path).read_text())
    v = BrowserRisk(
        str(d["name"]),
        str(d["base"]),
        float(d.get("overhead_s", 0.0)),
        float(d.get("lower_rate_scale", 1.0)),
        tuple(float(q) for q in d.get("lower_quantiles", (0.05, 0.2))),
    )
    if v.overhead_s < 0 or not 0 < v.lower_rate_scale <= 1:
        raise ValueError(f"{path}: overhead_s >= 0 and 0 < lower_rate_scale <= 1 required")
    return v


class ScaledLowerPaths:
    """A risk model whose lower-quantile scenario paths are scaled by ``scale`` (floored as the base floors them)."""

    def __init__(self, inner: RiskModel, quantiles: list[float], lower: tuple[float, ...], scale: float, floor: float):
        self.inner, self.scale, self.floor = inner, scale, floor
        self.rows = [i for i, q in enumerate(quantiles) if any(np.isclose(q, x) for x in lower)]
        if len(self.rows) != len(lower):
            raise ValueError(f"lower_quantiles {lower} not all among the scenario quantiles {quantiles}")

    def scenarios(self, forecast: Forecast) -> list[NDArray[np.float64]]:
        out = self.inner.scenarios(forecast)
        if self.scale == 1.0:
            return out
        return [np.maximum(p * self.scale, self.floor) if i in self.rows else p for i, p in enumerate(out)]

    def combine(self, values: NDArray[np.float64]) -> NDArray[np.float64]:
        return self.inner.combine(values)


class OverheadBatch:
    """The batch search with ``overhead_s`` added to the RTT of every predicted request."""

    def __init__(self, inner: Any, overhead_s: float) -> None:
        self.inner, self.overhead_ms = inner, 1000.0 * overhead_s

    def values(self, paths_kbps: Any, rtt_ms: float, s: Any, fast_switch: bool = True) -> Any:
        if self.overhead_ms == 0.0:
            return self.inner.values(paths_kbps, rtt_ms, s, fast_switch)
        return self.inner.values(paths_kbps, rtt_ms + self.overhead_ms, s, fast_switch)

    def __getattr__(self, a: str) -> Any:
        return getattr(self.inner, a)


def apply(ctl: Controller, v: BrowserRisk, force_wrap: bool = False) -> Controller:
    """Install the corrections on a built controller (no-op when off, unless ``force_wrap`` for tests)."""
    if v.off and not force_wrap:
        return ctl
    if ctl.cfg.risk.model != "quantile_paths" or ctl.batch is None:
        raise ValueError("browser_risk supports the quantile_paths risk model with the batch planner")
    rk = ctl.cfg.risk
    ctl.risk = ScaledLowerPaths(ctl.risk, list(rk.quantiles), v.lower_quantiles, v.lower_rate_scale, rk.min_scenario_kbps)
    ctl.batch = OverheadBatch(ctl.batch, v.overhead_s)  # type: ignore[assignment]
    return ctl


def build_controller(seed: int, variant: Path | str) -> Controller:
    v = load_variant(variant)
    ctl = Controller.build(seed, CONFIGS / f"{v.base}.json")
    return apply(ctl, v)


def variant_file(name: str) -> Path | None:
    """The overlay of variant ``name`` (``fcabr/variants/configs/<name>.json``), or None for a plain configuration."""
    p = VARIANTS / f"{name}.json"
    return p if p.is_file() else None


def build_named(seed: int, name: str) -> Controller:
    """Controller of a configuration name or a variant name (the screen's ``--config``)."""
    p = variant_file(name)
    return build_controller(seed, p) if p is not None else Controller.build(seed, CONFIGS / f"{name}.json")


def tree_sha256(name: str) -> str:
    """Identity tree hash: the base's frozen-manifest tree for a plain name; for a variant, sha256 of the base tree,
    the overlay file and this module."""
    import hashlib

    from fcabr.frozen import manifest

    p = variant_file(name)
    if p is None:
        return str(manifest(name)["tree_sha256"])
    v = load_variant(p)
    h = hashlib.sha256()
    for part in (str(manifest(v.base)["tree_sha256"]).encode(), p.read_bytes(), Path(__file__).read_bytes()):
        h.update(hashlib.sha256(part).digest())
    return h.hexdigest()
