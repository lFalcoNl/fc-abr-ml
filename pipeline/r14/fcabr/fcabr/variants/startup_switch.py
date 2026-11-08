"""R19g: relaxed first-step switch cost while the session is still on the forced start rung, off by default, applied on top of any registered variant (``under``).

The probe of the real early decisions (pipeline/r19/PROBE_RAMP.json) shows that in fast sessions the value of the top rung exceeds the alternatives by 61 to 70 in every
scenario at k = 1, 2, but the first-step switch cost ``switch_cost_per_db`` x |ssim_db[r][k] - ssim_db[last][k-1]| (78.9 at k = 1, 72.4 at k = 2 for rung 2 -> 7) outweighs it,
so the controller holds the start rung and re-downloads later. The start rung is imposed by the harness, not chosen, so leaving it is not a quality oscillation.

For decisions k <= ``k_max`` with ``last == first_rung`` in sessions whose segment-0 goodput exceeds ``fast_factor`` x the top rung's mean bitrate (flag set once at k = 1 from the
observation alone), the first-step switch cost is multiplied by ``multiplier``. Rollout switch costs, forecaster, risk weights, objective, stall price and abandonment are the
``under`` variant's. Overlay: ``{"name", "base", "under", "multiplier", "k_max", "fast_factor"}`` in ``configs/startsw``.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, replace
from pathlib import Path

from fcabr.state import Observation

VARIANTS = Path(__file__).resolve().parent / "configs" / "startsw"


@dataclass(frozen=True)
class StartSwitch:
    name: str
    base: str
    under: str
    multiplier: float
    k_max: int
    fast_factor: float


def load_variant(path: Path | str) -> StartSwitch:
    d = json.loads(Path(path).read_text())
    return StartSwitch(str(d["name"]), str(d["base"]), str(d["under"]), float(d["multiplier"]), int(d["k_max"]), float(d["fast_factor"]))


class StartSwitchMixin:
    _sw: StartSwitch
    _sw_fast: bool

    def reset(self) -> None:
        super().reset()  # type: ignore[misc]
        self._sw_fast = False

    def decide(self, obs: Observation) -> int:
        v = self._sw
        if obs.k == 1 and obs.last is not None:
            top_kbps = sum(self.media.sizes_kbit[-1]) / (len(self.media.sizes_kbit[-1]) * self.media.segment_s)  # type: ignore[attr-defined]
            self._sw_fast = obs.last.goodput_kbps > v.fast_factor * top_kbps
        if not (self._sw_fast and obs.k <= v.k_max and obs.last_rung == self.first_rung()):  # type: ignore[attr-defined]
            return super().decide(obs)  # type: ignore[misc]
        cfg = self.cfg  # type: ignore[attr-defined]
        self.cfg = replace(cfg, planner=replace(cfg.planner, switch_cost_per_db=cfg.planner.switch_cost_per_db * v.multiplier))
        try:
            return super().decide(obs)  # type: ignore[misc]
        finally:
            self.cfg = cfg


def build_controller(seed: int, variant: Path | str):  # noqa: ANN201
    from fcabr.variants.named import build_named

    v = load_variant(variant)
    c = build_named(seed, v.under)
    c.__class__ = type("StartSwitch" + type(c).__name__, (StartSwitchMixin, type(c)), {})
    c._sw, c._sw_fast = v, False
    c.cfg = replace(c.cfg, name=v.name)
    return c
