"""R17 buffer floor (pre-registration main 9d5265d0, pipeline/r17/R17_PREREG.md section 3), off by default.

Rule. At a decision where the forecaster's low quantile of throughput is below ``g`` times the bitrate of rung 1,
the planner counts every predicted second of buffer below the floor ``b_f`` as stall time: in each rollout request
the stall terms use ``max(0, buffer - b_f)`` in place of the buffer (the predicted buffer itself, the fastSwitch
replacement rule and every other part of the player model are unchanged). When the condition is false the decision
is the base configuration's, bit for bit.

* Low quantile: the calibrated forecast's ``quantile`` (0.2 = P20) of the mean capacity over the ``horizon_s`` grid
  horizon (2 s = one segment): the forecast the planner acts on at that decision (as fcabr.variants.refill).
* Bitrate of rung 1: the ladder's nominal ``ladder_kbps[1]`` of ``fcabr/data/media.json`` (365 kb/s).
* Lowest rung: the base planner searches every first rung, rung 0 included, at every decision; it has no
  minimum-rung hold, so "may choose the lowest rung at the next decision" needs no change (the floored values
  steer it there).

Variants F1 (``b_f`` 0.15 s, ``g`` 1.5) and F2 (0.30 s, 2.0) are JSON overlays in ``configs/floor/``:
``{"name", "base", "floor_s", "gain", "quantile", "horizon_s"}`` on a base configuration in ``fcabr/configs``
(batch engine). ``floor_s <= 0`` is off: ``build_controller`` returns the plain base controller.

    ctl = build_controller(seed, "fcabr/variants/configs/floor/r17_f1_bf0.15_g1.5.json")
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

from fcabr.batch_search import B8, F64, I64, BatchSearch, _Batch, _transfer
from fcabr.config import CONFIGS
from fcabr.controller import Controller
from fcabr.forecaster import TAUS, Forecast
from fcabr.media import MEDIA_FILE
from fcabr.risk import RiskModel

VARIANTS = Path(__file__).resolve().parent / "configs" / "floor"


@dataclass(frozen=True)
class BufferFloor:
    name: str
    base: str  # configuration name in fcabr/configs
    floor_s: float = 0.0  # b_f (<= 0: off)
    gain: float = 0.0  # g: active when P_q < g * bitrate(rung 1)
    quantile: float = 0.2
    horizon_s: float = 2.0

    @property
    def off(self) -> bool:
        return self.floor_s <= 0.0


def load_variant(path: Path | str) -> BufferFloor:
    d = json.loads(Path(path).read_text())
    v = BufferFloor(
        str(d["name"]),
        str(d["base"]),
        float(d.get("floor_s", 0.0)),
        float(d.get("gain", 0.0)),
        float(d.get("quantile", 0.2)),
        float(d.get("horizon_s", 2.0)),
    )
    if v.gain < 0 or not np.any(np.isclose(TAUS, v.quantile)):
        raise ValueError(f"{path}: gain >= 0 and a quantile among the forecaster's TAUS required")
    return v


def rung1_kbps() -> float:
    return float(json.loads(MEDIA_FILE.read_text())["ladder_kbps"][1])


class FlooredBatchSearch(BatchSearch):
    """The batch search with the floored stall terms (``floor_s`` = 0 is the base search, bit for bit)."""

    def __init__(self, base: BatchSearch, floor_s: float) -> None:
        self.__dict__.update(base.__dict__)
        self.floor_s = float(floor_s)

    def _above(self, buf: F64) -> F64:
        return np.maximum(0.0, buf - self.floor_s)

    def _request(
        self, b: _Batch, a: I64, choice: I64, kbps: F64, rtt_s: float, fast_switch: bool
    ) -> tuple[B8, F64, F64, F64]:
        p, seg, n = self.player, self.seg, self.n
        t, buf, playing, last = b.t[a], b.buf[a], b.playing[a], b.last[a]
        nmax, lock, pending = b.nmax[a], b.lock[a], b.pending[a]
        rung = np.clip(choice, 0, n - 1)
        cap = np.where(last == n - 1, p.top_buffer_target_s, p.buffer_target_s) + seg
        wait = playing & (buf + seg > cap)
        w = buf + seg - cap
        t = np.where(wait, t + w, t)
        buf = np.where(wait, buf - w, buf)
        rung = np.where((rung > last) & (t < lock), last, rung)
        idx = b.ptr[a].copy()
        up = (rung > last) & playing
        if fast_switch and up.any():
            pos = seg * (nmax + 1) - buf
            safe = p.safe_factor * seg
            cov = np.floor_divide(pos + safe, seg).astype(np.int64)
            inside = (cov >= 0) & (cov <= nmax)
            dl_cov = b.last_dl[a, np.clip(cov, 0, self.k_max - 1)]
            fs = up & inside & (dl_cov < rung) & (buf >= safe)
            idx = np.where(fs, cov, idx)
        if (idx >= self.k_max).any():
            raise AssertionError("request index beyond the session")
        is_new = idx == nmax + 1
        change = rung != last
        t = np.where(change, t + p.quality_change_s, t)
        # buffer-floor: buffer below the floor counts as empty for the stall terms (the buffer itself is unchanged)
        qc_stall = np.where(change & playing, np.maximum(0.0, p.quality_change_s - self._above(buf)), 0.0)
        buf = np.where(change & playing, np.maximum(0.0, buf - p.quality_change_s), buf)
        size = self.sizes[idx, rung]
        dl = np.empty_like(t)
        if is_new.any():
            dl[is_new] = _transfer(kbps, b.pidx[a][is_new], t[is_new], size[is_new], rtt_s, True)
        if (~is_new).any():
            dl[~is_new] = _transfer(kbps, b.pidx[a][~is_new], t[~is_new], size[~is_new], rtt_s, False)
        t = t + dl
        was_playing = playing
        # new segment
        reb_new = np.where(playing, np.maximum(0.0, dl - self._above(buf)) + qc_stall, 0.0)
        buf_new = np.where(playing, np.minimum(cap, np.maximum(0.0, buf - dl) + seg), np.minimum(cap, buf + seg))
        playing_new = playing | (buf_new >= p.startup_buffer_s)
        # replacement
        reb_rep = np.maximum(0.0, dl - self._above(buf)) + qc_stall
        buf_rep = np.maximum(0.0, buf - dl)
        lands = seg * (nmax + 1) - buf_rep <= seg * idx + 1e-9
        rows = a
        b.t[rows] = t
        b.buf[rows] = np.where(is_new, buf_new, buf_rep)
        b.playing[rows] = np.where(is_new, playing_new, playing)
        b.last[rows] = rung
        b.ptr[rows] = idx + 1
        b.last_dl[rows, idx] = rung
        set_final = is_new | lands
        b.final[rows[set_final], idx[set_final]] = rung[set_final]
        b.nmax[rows] = np.where(is_new, idx, nmax)
        stall = reb_new + pending
        startup = np.where(was_playing, 0.0, dl)
        b.pending[rows] = np.where(is_new, 0.0, pending + reb_rep)
        return is_new, stall, startup, size


class FloorSwitch:
    """Stands in for the controller's batch engine: the floored search at decisions where the condition holds."""

    def __init__(self, base: BatchSearch, v: BufferFloor) -> None:
        self.base, self.floored = base, FlooredBatchSearch(base, v.floor_s)
        self.active = False
        self.log: list[tuple[float, bool]] = []  # (P_q kbps, active) per decision

    def values(self, paths: Any, rtt_ms: float, state: Any, *a: Any, **kw: Any) -> NDArray[np.float64]:
        return (self.floored if self.active else self.base).values(paths, rtt_ms, state, *a, **kw)

    def __getattr__(self, a: str) -> Any:
        return getattr(self.base, a)


class FloorCondition:
    """The risk model, unchanged, that also evaluates the floor's condition on each decision's forecast."""

    def __init__(self, inner: RiskModel, switch: FloorSwitch, v: BufferFloor) -> None:
        self.inner, self.switch, self.v = inner, switch, v
        self.row = int(np.flatnonzero(np.isclose(TAUS, v.quantile))[0])
        self.threshold_kbps = v.gain * rung1_kbps()

    def low_kbps(self, f: Forecast) -> float:
        j = int(np.argmin(np.abs(np.asarray(f.grid_s, float) - self.v.horizon_s)))
        return float(f.rates[self.row, j])

    def scenarios(self, forecast: Forecast) -> list[NDArray[np.float64]]:
        q = self.low_kbps(forecast)
        self.switch.active = q < self.threshold_kbps
        self.switch.log.append((q, self.switch.active))
        return self.inner.scenarios(forecast)

    def combine(self, values: NDArray[np.float64]) -> NDArray[np.float64]:
        return self.inner.combine(values)


def apply(ctl: Controller, v: BufferFloor, force_wrap: bool = False) -> Controller:
    """Install the rule on a built controller (no-op when off, unless ``force_wrap`` for tests)."""
    if v.off and not force_wrap:
        return ctl
    if ctl.batch is None:
        raise ValueError("buffer_floor supports the batch planner")
    sw = FloorSwitch(ctl.batch, v)
    ctl.batch = sw  # type: ignore[assignment]
    ctl.risk = FloorCondition(ctl.risk, sw, v)
    return ctl


def build_controller(seed: int, variant: Path | str) -> Controller:
    v = load_variant(variant)
    return apply(Controller.build(seed, CONFIGS / f"{v.base}.json"), v)
