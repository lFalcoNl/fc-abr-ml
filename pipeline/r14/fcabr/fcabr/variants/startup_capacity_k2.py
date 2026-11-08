"""R19n: the R19m_c3 levers with the trigger evaluated at k = 2 on the segment-1 download (a warm connection in the browser), acting for 2 <= k <= 8 while the player is still on
the start rung (both levers). Flag at k = 2: ``goodput(segment 1) > fast_factor x top`` OR (``cap > cap_factor x top`` AND ``goodput(segment 1) >= regime_slow_median_kbps``), where cap is the
mean of the q50 scenario path over its first 6 s from the forecaster fed with BOTH downloads. Copied from startup_capacity_guard (that module's tree hashes stay unchanged). Original text:

R19m / R19l: R19k (startup_capacity) with a regime guard: the capacity trigger counts only when the first-download goodput is at least the forecaster's own slow/normal boundary
``forecast.regime_slow_median_kbps`` of the configuration (6000 kbit/s), so the levers do not act in slow-regime sessions. Everything else as in startup_capacity (copied so that module's tree hashes
stay unchanged). Original text:

R19k / R19l: the start-up ramp levers of r19g (relaxed risk weights and the first-step switch cost waived while on the start rung) triggered by the forecaster's own capacity read as
well as by the first-download goodput. Off by default; applied on top of any registered variant (``under``).

Flag (set once at decision k = 1, from the observation alone): ``goodput > fast_factor x top`` (r19g's flag) OR ``cap > cap_factor x top``, where ``cap`` is the mean of the q50
scenario path over its first 6 s from the real forecaster fed with the first download (the same forecast the decision uses). ``top`` = the top rung's mean bitrate.
When flagged, for decisions k <= ``k_max``: scenario weights ``weights`` and, while ``last == first_rung``, the first-step switch cost multiplied by ``multiplier``.
For an abandoned segment 0 the first download is taken as the delivered refetch alone (size / goodput), as fix C does. With ``cap_factor`` = inf the decisions equal r19g_m0's.
Overlay: ``{"name", "base", "under", "fast_factor", "cap_factor", "k_max", "weights", "multiplier"}`` in ``configs/startcap``.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np

from fcabr.state import Download, History, Observation

VARIANTS = Path(__file__).resolve().parent / "configs" / "startcapk2"
K_EVAL = 2
HORIZON_S = 6


@dataclass(frozen=True)
class StartCap:
    name: str
    base: str
    under: str
    fast_factor: float
    cap_factor: float
    k_max: int
    weights: tuple[float, ...]
    multiplier: float


def load_variant(path: Path | str) -> StartCap:
    d = json.loads(Path(path).read_text())
    cf = d["cap_factor"]
    return StartCap(str(d["name"]), str(d["base"]), str(d["under"]), float(d["fast_factor"]), float("inf") if cf is None else float(cf), int(d["k_max"]),
                    tuple(float(w) for w in d["weights"]), float(d["multiplier"]))


class StartCapMixin:
    _cp: StartCap
    _cp_fast: bool
    _cp_risk_base: object
    _cp_risk_fast: object
    cap_read: float | None

    def reset(self) -> None:
        super().reset()  # type: ignore[misc]
        self._cp_fast, self.cap_read = False, None

    def _capacity(self, d: Download) -> float:
        h = History()
        for sz, tm, rt, gp in zip(self.history.sizes_kbit, self.history.times_s, self.history.rtts_ms, self.history.goodputs_kbps):  # type: ignore[attr-defined]
            h.add(Download(sz, tm, rt, gp))
        h.add(d)
        paths = self.risk.scenarios(self.forecaster.forecast(h))  # type: ignore[attr-defined]
        return float(np.mean(paths[-1][:HORIZON_S]))

    def decide(self, obs: Observation) -> int:
        v = self._cp
        if obs.k == K_EVAL and obs.last is not None:
            m = self.media  # type: ignore[attr-defined]
            top = sum(m.sizes_kbit[-1]) / (len(m.sizes_kbit[-1]) * m.segment_s)
            d = obs.last
            if obs.last_rung < self.first_rung() and d.goodput_kbps > 0.0:  # type: ignore[attr-defined]
                d = Download(d.size_kbit, d.size_kbit / d.goodput_kbps, d.rtt_ms, d.goodput_kbps)
            self.cap_read = self._capacity(d) / top if v.cap_factor != float("inf") else None
            guard = self.cfg.forecast.regime_slow_median_kbps  # type: ignore[attr-defined]
            self._cp_fast = obs.last.goodput_kbps > v.fast_factor * top or (
                self.cap_read is not None and self.cap_read > v.cap_factor and obs.last.goodput_kbps >= guard
            )
        on = self._cp_fast and K_EVAL <= obs.k <= v.k_max and obs.last_rung == self.first_rung()  # type: ignore[attr-defined]
        self.risk.cfg = self._cp_risk_fast if on else self._cp_risk_base  # type: ignore[attr-defined]
        if not (on and obs.last_rung == self.first_rung()):  # type: ignore[attr-defined]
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
    if len(v.weights) != len(c.risk.cfg.weights):
        raise ValueError("weights must match the base's quantiles")
    c.__class__ = type("StartCapK2" + type(c).__name__, (StartCapMixin, type(c)), {})
    c._cp, c._cp_fast, c.cap_read = v, False, None
    c._cp_risk_base = c.risk.cfg
    c._cp_risk_fast = replace(c.risk.cfg, weights=v.weights)
    c.cfg = replace(c.cfg, name=v.name)
    return c
