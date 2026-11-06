"""R16 C1: planner buffer margin, off by default.

While playing, the planner's rollout starts from the playing buffer minus a margin ``margin_s`` (floored at 0):
the batch search values every rung as if ``margin_s`` seconds less media were buffered, so it prices the stall risk
the browser shows beyond the simulator's buffer (dash.js stalls with ~0.1 s still buffered; the per-request gaps the
player loses between requests). Only the planner's model state changes: the controller's record, the fastSwitch
replacement rule, the ABANDON_LOAD mirror and the decision log use the measured buffer unchanged. Port of W3's
``srch_bm`` lever (pipeline/r14/w3/cand15/candidate15.py: ``rebuild_state(..., max(0, buf - bm) if playing ...)``),
registered in pipeline/LEDGER.jsonl ('R16 SEL re-rank', cells c09/c10, δ = 0.3 / 0.6 s).

A variant is a JSON overlay ``{"name", "base", "margin_s"}`` on a base configuration in ``fcabr/configs``.
``margin_s <= 0`` is off: ``build_controller`` returns the plain base controller (bit-identical by construction;
tests/test_buffer_margin.py also checks the wrapped path with a zero margin).

    ctl = build_controller(seed, "fcabr/variants/configs/margin/c1_bm0.3.json")
"""

from __future__ import annotations

import dataclasses
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

from fcabr.config import CONFIGS
from fcabr.controller import Controller

VARIANTS = Path(__file__).resolve().parent / "configs" / "margin"


@dataclass(frozen=True)
class BufferMargin:
    name: str
    base: str  # configuration name in fcabr/configs
    margin_s: float = 0.0

    @property
    def off(self) -> bool:
        return self.margin_s <= 0.0


def load_variant(path: Path | str) -> BufferMargin:
    d = json.loads(Path(path).read_text())
    return BufferMargin(str(d["name"]), str(d["base"]), float(d.get("margin_s", 0.0)))


class MarginBatch:
    """The batch search with the rollout's start buffer reduced by the margin while playing."""

    def __init__(self, inner: Any, margin_s: float) -> None:
        self.inner, self.margin_s = inner, float(margin_s)
        self.seen: list[tuple[float, float]] = []  # (measured buffer, planner buffer) per values() call while playing

    def values(self, paths: Any, rtt_ms: float, state: Any, *a: Any, **kw: Any) -> NDArray[np.float64]:
        if state.playing and self.margin_s > 0:
            b = max(0.0, float(state.buf) - self.margin_s)
            self.seen.append((float(state.buf), b))
            state = dataclasses.replace(state, buf=b)
        return self.inner.values(paths, rtt_ms, state, *a, **kw)

    def __getattr__(self, a: str) -> Any:
        return getattr(self.inner, a)


def apply(ctl: Controller, v: BufferMargin, force_wrap: bool = False) -> Controller:
    """Install the margin on a built controller (no-op when off, unless ``force_wrap`` for tests)."""
    if v.off and not force_wrap:
        return ctl
    if ctl.batch is None:
        raise ValueError("buffer_margin supports the batch planner")
    ctl.batch = MarginBatch(ctl.batch, v.margin_s)  # type: ignore[assignment]
    return ctl


def build_controller(seed: int, variant: Path | str) -> Controller:
    v = load_variant(variant)
    return apply(Controller.build(seed, CONFIGS / f"{v.base}.json"), v)
