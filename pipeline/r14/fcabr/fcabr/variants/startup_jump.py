"""R19i: a larger continuation jump limit for the first decision, off by default, applied on top of any registered variant (``under``).

In the rollouts of a decision the continuation steps change the rung by at most ``planner.jump`` (2). For decision k = 1 (``k_max``), in a session whose segment-0 goodput exceeds
``fast_factor`` x the top rung's mean bitrate and while the player is still on the start rung, the batch search is run with continuation steps of at most ``jump`` (4), so the
rollout can climb to the top rung in two steps instead of three. The first action itself (any rung) is unchanged. Everything else is the ``under`` variant's.
Overlay: ``{"name", "base", "under", "jump", "k_max", "fast_factor"}`` in ``configs/startjump``.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np

from fcabr.state import Observation

VARIANTS = Path(__file__).resolve().parent / "configs" / "startjump"


@dataclass(frozen=True)
class StartJump:
    name: str
    base: str
    under: str
    jump: int
    k_max: int
    fast_factor: float


def load_variant(path: Path | str) -> StartJump:
    d = json.loads(Path(path).read_text())
    return StartJump(str(d["name"]), str(d["base"]), str(d["under"]), int(d["jump"]), int(d["k_max"]), float(d["fast_factor"]))


class StartJumpMixin:
    _sj: StartJump
    _sj_fast: bool

    def reset(self) -> None:
        super().reset()  # type: ignore[misc]
        self._sj_fast = False

    def decide(self, obs: Observation) -> int:
        v = self._sj
        if obs.k == 1 and obs.last is not None:
            top_kbps = sum(self.media.sizes_kbit[-1]) / (len(self.media.sizes_kbit[-1]) * self.media.segment_s)  # type: ignore[attr-defined]
            self._sj_fast = obs.last.goodput_kbps > v.fast_factor * top_kbps
        batch = self.batch  # type: ignore[attr-defined]
        if not (self._sj_fast and obs.k <= v.k_max and obs.last_rung == self.first_rung() and batch is not None):  # type: ignore[attr-defined]
            return super().decide(obs)  # type: ignore[misc]
        old = batch.offsets
        steps = [d for a in range(1, v.jump + 1) for d in (-a, a)]
        batch.offsets = np.asarray([0, *steps], np.int64)
        try:
            return super().decide(obs)  # type: ignore[misc]
        finally:
            batch.offsets = old


def build_controller(seed: int, variant: Path | str):  # noqa: ANN201
    from fcabr.variants.named import build_named

    v = load_variant(variant)
    c = build_named(seed, v.under)
    c.__class__ = type("StartJump" + type(c).__name__, (StartJumpMixin, type(c)), {})
    c._sj, c._sj_fast = v, False
    c.cfg = replace(c.cfg, name=v.name)
    return c
