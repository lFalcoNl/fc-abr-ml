"""The planner's objective: the value of a rollout state.

An objective is selected by ``ObjectiveConfig.model`` from :data:`OBJECTIVES` and provides

* ``path_value(model, state, lo, stall_s)``: value accumulated by the rollout so far, and
* ``score(model, state, value)``: the value used to rank rollouts and to report a first rung (adds a terminal
  value of the state, if any).

``vmaf_stall`` (R14): ``J = sum of VMAF shown for segments lo..nmax - stall_price x (stall + startup seconds)``,
less optional prices per re-downloaded and per downloaded kbit along the rollout (R15 N3c-B/B2, ``charge_kbit``),
scored with ``terminal_value_per_s x min(buffer, terminal_cap_s)`` unless the rollout reached the end of the video.
New objectives (e.g. a switch-smoothness term) are new classes registered here and selected by config.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Protocol

from fcabr.config import ObjectiveConfig
from fcabr.player_model import ModelState, PlayerModel


class Objective(Protocol):
    def path_value(self, model: PlayerModel, s: ModelState, lo: int, stall_s: float) -> float: ...

    def charge_kbit(self, value: float, redo_kbit: float, total_kbit: float) -> float: ...

    def score(self, model: PlayerModel, s: ModelState, value: float) -> float: ...


class VmafStall:
    """R14: shown VMAF minus a price per stall/startup second, plus a capped buffer terminal value."""

    def __init__(self, cfg: ObjectiveConfig) -> None:
        self.cfg = cfg

    def path_value(self, model: PlayerModel, s: ModelState, lo: int, stall_s: float) -> float:
        return model.shown_vmaf(s, lo) - self.cfg.stall_price * stall_s

    def charge_kbit(self, value: float, redo_kbit: float, total_kbit: float) -> float:
        """``value`` less the kbit prices of the rollout so far (R15 N3c-B: re-download kbit; N3c-B2: all kbit)."""
        rk, tk = self.cfg.redownload_price_per_kbit, self.cfg.total_kbit_price
        if rk:
            value = value - rk * redo_kbit
        if tk:
            value = value - tk * total_kbit
        return value

    def terminal_value(self, model: PlayerModel, s: ModelState) -> float:
        cfg = self.cfg
        if cfg.terminal_value_per_s == 0.0 or s.nmax >= model.n_segments - 1:
            return 0.0
        return cfg.terminal_value_per_s * min(max(s.buf, 0.0), cfg.terminal_cap_s)

    def score(self, model: PlayerModel, s: ModelState, value: float) -> float:
        return value + self.terminal_value(model, s) if self.cfg.terminal_value_per_s else value


OBJECTIVES: dict[str, Callable[[ObjectiveConfig], Objective]] = {"vmaf_stall": VmafStall}


def build_objective(cfg: ObjectiveConfig) -> Objective:
    if cfg.model not in OBJECTIVES:
        raise ValueError(f"objective.model {cfg.model!r}, expected one of {sorted(OBJECTIVES)}")
    return OBJECTIVES[cfg.model](cfg)
