"""R19d: ramp-up risk relaxation, off by default, applied on top of any registered variant (``under``) of the same base configuration.

For decisions k <= ``k_max`` (8) the quantile-scenario weights are ``weights`` ((0.2, 0.3, 0.5) instead of the base's (0.5, 0.3, 0.2)), but only in sessions whose first
download shows a clearly fast link: goodput of segment 0 above ``factor`` x the top rung's mean bitrate. The flag is decided once, at k = 1, from the observation alone
(``Download.goodput_kbps``), so it is identical in the simulator and the browser. Everything else (forecaster, planner, objective, stall price, abandonment) is the
``under`` variant's. Overlay: ``{"name", "base", "under", "factor", "k_max", "weights"}`` in ``configs/ramp``.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, replace
from pathlib import Path

from fcabr.state import Observation

VARIANTS = Path(__file__).resolve().parent / "configs" / "ramp"


@dataclass(frozen=True)
class Ramp:
    name: str
    base: str  # plain configuration name (the under-variant's base)
    under: str  # variant or configuration name this one is applied on
    factor: float
    k_max: int
    weights: tuple[float, ...]


def load_variant(path: Path | str) -> Ramp:
    d = json.loads(Path(path).read_text())
    return Ramp(str(d["name"]), str(d["base"]), str(d["under"]), float(d["factor"]), int(d["k_max"]), tuple(float(w) for w in d["weights"]))


class RampMixin:
    _ramp: Ramp
    _ramp_fast: bool
    _risk_cfg_base: object
    _risk_cfg_fast: object

    def reset(self) -> None:
        super().reset()  # type: ignore[misc]
        self._ramp_fast = False

    def decide(self, obs: Observation) -> int:
        r = self._ramp
        if obs.k == 1 and obs.last is not None:
            top_kbps = sum(self.media.sizes_kbit[-1]) / (len(self.media.sizes_kbit[-1]) * self.media.segment_s)  # type: ignore[attr-defined]
            self._ramp_fast = obs.last.goodput_kbps > r.factor * top_kbps
        self.risk.cfg = self._risk_cfg_fast if (self._ramp_fast and obs.k <= r.k_max) else self._risk_cfg_base  # type: ignore[attr-defined]
        return super().decide(obs)  # type: ignore[misc]


def build_controller(seed: int, variant: Path | str):  # noqa: ANN201
    from fcabr.variants.named import build_named

    v = load_variant(variant)
    c = build_named(seed, v.under)
    if len(v.weights) != len(c.risk.cfg.weights):
        raise ValueError("ramp weights must match the base's quantiles")
    c.__class__ = type("Ramp" + type(c).__name__, (RampMixin, type(c)), {})
    c._ramp, c._ramp_fast = v, False
    c._risk_cfg_base = c.risk.cfg
    c._risk_cfg_fast = replace(c.risk.cfg, weights=v.weights)
    c.cfg = replace(c.cfg, name=v.name)
    return c
