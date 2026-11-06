"""R16 C4: low-buffer refill rule (stops low-rung starvation on slow links), off by default.

Below a buffer threshold, while playing, a rung r >= 1 is admissible only if its segment would refill the buffer
under a browser-debiased P20 forecast::

    size_kbit(k, r) * (1 + margin) <= P_q(k) * segment_s

``P_q(k)`` is the calibrated forecast's ``quantile`` (default 0.2) of the mean capacity over the ``horizon_s``
grid horizon (default 2 s = one segment), i.e. the very forecast the planner acts on at that decision, and
``size_kbit(k, r)`` the media table's size of segment k. Rung 0 is always admissible. The planner's own values
(fastSwitch on/off and switch cost included) choose among the admissible rungs: inadmissible rungs get the value
``-1e12`` in the risk model's ``combine``, before ``planner.choose``, so the controller's record (fastSwitch
replacement, ABANDON_LOAD mirror, decision log) follows the rung actually chosen.

Evidence and the two parameter values (``buffer_s`` = 4.0, ``margin`` = 0.20) are registered in
``pipeline/r16/c4/LEDGER_C4.jsonl`` (calib300 burned windows; margin fitted on half A only).

A variant is a JSON overlay ``{"name", "base", "buffer_s", "margin", "quantile", "horizon_s"}`` on a base
configuration in ``fcabr/configs``. ``buffer_s <= 0`` is off: ``build_controller`` returns the plain base
controller (bit-identical by construction; tests/test_refill.py also checks the wrapped path with the rule unable
to fire).

    ctl = build_controller(seed, "fcabr/variants/configs/c4_c15_rfB4_m0.2.json")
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
from fcabr.forecaster import TAUS, Forecast
from fcabr.risk import RiskModel
from fcabr.state import Observation

VARIANTS = Path(__file__).resolve().parent / "configs" / "refill"  # own subdirectory (configs/*.json are browser_risk overlays)
MASKED = -1e12


@dataclass(frozen=True)
class Refill:
    name: str
    base: str  # configuration name in fcabr/configs
    buffer_s: float = 0.0  # B: the rule acts only while playing with buffer < B (<= 0: off)
    margin: float = 0.0  # m
    quantile: float = 0.2
    horizon_s: float = 2.0

    @property
    def off(self) -> bool:
        return self.buffer_s <= 0.0


def load_variant(path: Path | str) -> Refill:
    d = json.loads(Path(path).read_text())
    v = Refill(
        str(d["name"]),
        str(d["base"]),
        float(d.get("buffer_s", 0.0)),
        float(d.get("margin", 0.0)),
        float(d.get("quantile", 0.2)),
        float(d.get("horizon_s", 2.0)),
    )
    if v.margin < 0 or not np.any(np.isclose(TAUS, v.quantile)):
        raise ValueError(f"{path}: margin >= 0 and a quantile among the forecaster's TAUS required")
    return v


class RefillMask:
    """A risk model whose combined values mask the rungs the refill rule forbids at the current decision."""

    def __init__(self, inner: RiskModel, ctl: Controller, v: Refill) -> None:
        self.inner, self.v = inner, v
        self.sizes, self.seg = ctl.media.size_row, float(ctl.media.segment_s)
        self.row = int(np.flatnonzero(np.isclose(TAUS, v.quantile))[0])
        self.state: tuple[int, float, bool] | None = None  # (k, buffer_s, playing) of the decision in progress
        self.forecast: Forecast | None = None
        self.fired: list[tuple[int, list[int]]] = []  # (k, masked rungs) per decision where the rule masked any

    def rate_kbps(self, f: Forecast) -> float:
        j = int(np.argmin(np.abs(np.asarray(f.grid_s, float) - self.v.horizon_s)))
        return float(f.rates[self.row, j])

    def admissible(self, k: int, buf: float, playing: bool, f: Forecast) -> NDArray[np.bool_]:
        sizes = np.asarray(self.sizes(k), float)
        ok = np.ones(len(sizes), bool)
        if playing and buf < self.v.buffer_s:
            ok[1:] = sizes[1:] * (1.0 + self.v.margin) <= self.rate_kbps(f) * self.seg
        return ok

    def scenarios(self, forecast: Forecast) -> list[NDArray[np.float64]]:
        self.forecast = forecast
        return self.inner.scenarios(forecast)

    def combine(self, values: NDArray[np.float64]) -> NDArray[np.float64]:
        comb = self.inner.combine(values)
        if self.state is None or self.forecast is None:
            return comb
        ok = self.admissible(*self.state, self.forecast)
        if ok.all():
            return comb
        if not self.fired or self.fired[-1][0] != self.state[0]:
            self.fired.append((self.state[0], [int(r) for r in np.flatnonzero(~ok)]))
        return np.where(ok, comb, MASKED)


def apply(ctl: Controller, v: Refill, force_wrap: bool = False) -> Controller:
    """Install the rule on a built controller (no-op when off, unless ``force_wrap`` for tests)."""
    if v.off and not force_wrap:
        return ctl
    mask = RefillMask(ctl.risk, ctl, v)
    ctl.risk = mask
    plain = ctl.decide

    def decide(obs: Observation) -> int:
        mask.state, mask.forecast = (int(obs.k), float(obs.buffer_s), bool(obs.playing)), None
        try:
            return plain(obs)
        finally:
            mask.state = None

    ctl.decide = decide  # type: ignore[method-assign]
    return ctl


def build_controller(seed: int, variant: Path | str) -> Controller:
    v = load_variant(variant)
    return apply(Controller.build(seed, CONFIGS / f"{v.base}.json"), v)
