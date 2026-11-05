"""rq: monotone recalibration of the capacity forecaster's quantile table.  Development only (R14 W3, lever L2).

The planner's forecaster returns, per decision, ``table[i, j]`` = log relative capacity quantile at level TAUS6[i] of the mean link capacity over the next
GRID[j] seconds (rcabr9.scores: ``table = np.sort(self._fc(feats), axis=0)``; rates = exp(table) * level).

Recalibration (probability-integral-transform / "level map", per horizon column j and per slow-history flag):
  quantile curve  Q_j(u)  = the forecast's quantile at an arbitrary level u: linear interpolation in u between the 15 rows; below 0.01 and above 0.99 the
                           curve is continued linearly in probit(u) through the two outermost rows (so the tails extend smoothly).
  PIT             p      = Q_j^{-1}(z),  z = log(realised mean capacity over [t0, t0 + GRID[j]] / level)  (clamped to [1e-4, 1 - 1e-4]).
  level map       h_j(tau) = the tau-quantile of the calibration PITs (empirical, per column and flag): the forecast's h-quantile is the actually-tau one.
  recalibrated    table'[i, j] = Q_j(h_j(TAUS6[i]))      (monotone in i because h is monotone in tau and Q_j is).
A map entry set is stored as ``h[flag]`` = array (15, 12);  flags "slow" / "normal" (the online W4b rule on the measured goodputs so far) and "all".
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np
from scipy.special import ndtri

HERE = Path(__file__).resolve().parent
RQ_MAP = HERE / "rq_map.json"
TAUS = np.array([0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99])
GRID = np.array([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48], dtype=float)
U_MIN, U_MAX = 1e-4, 1.0 - 1e-4
_P = ndtri(TAUS)


def qcurve(table: np.ndarray, u: np.ndarray) -> np.ndarray:
    """table (15, C), u (n, C) or (C,) levels -> forecast quantile at the levels u, same shape as u."""
    table = np.asarray(table, float)
    u = np.clip(np.asarray(u, float), U_MIN, U_MAX)
    out = np.empty_like(u)
    for j in range(table.shape[1]):
        uj = u[..., j]
        v = np.interp(uj, TAUS, table[:, j])
        lo = uj < TAUS[0]
        hi = uj > TAUS[-1]
        if lo.any():
            b = max(table[1, j] - table[0, j], 0.0) / (_P[1] - _P[0])
            v = np.where(lo, table[0, j] + b * (ndtri(uj) - _P[0]), v)
        if hi.any():
            b = max(table[-1, j] - table[-2, j], 0.0) / (_P[-1] - _P[-2])
            v = np.where(hi, table[-1, j] + b * (ndtri(uj) - _P[-1]), v)
        out[..., j] = v
    return out


_FINE = np.unique(np.concatenate([np.geomspace(U_MIN, 0.01, 24), TAUS, 1.0 - np.geomspace(U_MIN, 0.01, 24), np.linspace(0.01, 0.99, 197)]))


def pit(table: np.ndarray, z: np.ndarray) -> np.ndarray:
    """PIT of the realised log relative capacities z (C,) in the forecast table (15, C) -> (C,) in [U_MIN, U_MAX]; ties resolved to the middle of the tie."""
    v = qcurve(table, np.broadcast_to(_FINE[:, None], (len(_FINE), table.shape[1])))
    v = np.maximum.accumulate(v, axis=0)
    out = np.empty(table.shape[1])
    for j in range(table.shape[1]):
        lo, hi = np.searchsorted(v[:, j], z[j], "left"), np.searchsorted(v[:, j], z[j], "right")
        if hi > lo:
            out[j] = 0.5 * (_FINE[lo] + _FINE[hi - 1])
        else:
            out[j] = U_MIN if hi == 0 else (U_MAX if lo >= len(_FINE) else np.interp(z[j], v[lo - 1:lo + 1, j], _FINE[lo - 1:lo + 1]))
    return out


def fit_level_map(pits: np.ndarray) -> np.ndarray:
    """pits (n, C) -> h (15, C): the empirical TAUS-quantiles of the PITs per column."""
    return np.quantile(pits, TAUS, axis=0)


def apply_map(table: np.ndarray, h: np.ndarray) -> np.ndarray:
    """table (15, C) log relative capacity quantiles, h (15, C) -> recalibrated table (15, C)."""
    return qcurve(table, h)


def load_map(path: Path | str = RQ_MAP) -> dict[str, Any]:
    d = json.loads(Path(path).read_text())
    d["h"] = {k: np.asarray(v, float) for k, v in d["h"].items()}
    assert all(v.shape == (len(TAUS), len(GRID)) for v in d["h"].values())
    return d


def map_sha256(path: Path | str = RQ_MAP) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class RQForecaster:
    """Wraps the planner's forecaster callable (feats -> (taus, horizons) log relative capacity).  ``flag`` ("slow" / "normal") is set by the policy before each
    decision.  mode "cond": the map of the flag; "slowonly": the slow map when flag == "slow", identity otherwise.
    Audit-1 V3 (the slow/normal flag copies the W4b stratum thresholds): mode "all" = the single map "all" (no flag); mode "bins" = the map "b<i>" of the bin
    of the forecaster's own level (lvl, kbit/s): i = number of thresholds ``bins`` (fitted on the calibration decisions, fit_bins.py) that lvl reaches.
    The level is set by the policy before each decision (``lvl``)."""

    def __init__(self, fc: Any, maps: dict[str, np.ndarray], mode: str, bins: list[float] | None = None) -> None:
        if mode not in ("cond", "slowonly", "all", "bins"):
            raise ValueError(mode)
        if mode == "bins" and not bins:
            raise ValueError("mode bins needs the bin thresholds")
        self.fc, self.maps, self.mode = fc, maps, mode
        self.bins = list(bins or [])
        self.flag = "normal"
        self.lvl: float | None = None

    def __call__(self, feats: Any) -> Any:
        t0 = self.fc(feats)
        key = self.flag
        if self.mode == "all":
            key = "all"
        elif self.mode == "bins":
            assert self.lvl is not None, "mode bins: the policy sets lvl before each decision"
            key = f"b{int(np.searchsorted(self.bins, self.lvl, side='right'))}"
        if self.mode == "slowonly" and key != "slow":
            return t0                                # untouched: bit-identical to the unwrapped forecaster
        t = np.asarray(t0)
        h = self.maps[key]
        s = np.sort(t.astype(float), axis=0)         # the planner sorts anyway; the level map needs sorted rows
        assert s.shape == h.shape, (s.shape, h.shape)
        return apply_map(s, h).astype(t.dtype)
