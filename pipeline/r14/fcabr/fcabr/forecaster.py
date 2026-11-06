"""Quantile forecast of the link capacity, and its calibration.

Features (:func:`session_features`): the transfer goodputs of the last 8 downloads relative to the session's capacity
*level* (median of the last 8 goodputs), their sizes, RTTs and seven session-level statistics. The network
(:class:`QuantileNet`, two hidden ReLU layers) maps them to a table ``T[i, j]``: the ``TAUS[i]``-quantile of
``log(mean capacity over the next GRID[j] seconds / level)``.

Calibration (:class:`Calibration`): a monotone level map per horizon column, fitted on held-out decisions by the
probability-integral transform. ``T'[i, j] = Q_j(h_j(TAUS[i]))`` where ``Q_j`` is the forecast quantile curve
(linear in ``u`` between rows, linear in ``probit(u)`` beyond the outermost rows) and ``h_j(tau)`` the
tau-quantile of the calibration PITs. The map is chosen per decision:

* ``level_bins``: the map of the forecaster's own capacity level, binned at thresholds fitted on the calibration
  decisions (terciles; stored with the maps);
* ``all``: one map for every decision;
* ``regime``: the map of the session's online regime label (:func:`regime_label`; historical, see README).
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import torch
from numpy.typing import NDArray
from scipy.special import ndtri

from fcabr.config import PACKAGE, Config
from fcabr.state import History

TAUS = np.asarray([0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99])
N_PAST = 8  # past downloads in the feature vector
N_FEATURES = 2 * N_PAST + 5 + 7  # goodputs, sizes, 5 summary inputs, 7 session statistics
TRANSFER_FLOOR = 0.5  # a transfer takes at least half of the download time
LEVEL_FLOOR_KBPS = 50.0
U_MIN, U_MAX = 1e-4, 1.0 - 1e-4
_PROBIT = ndtri(TAUS)

type FloatArray = NDArray[np.float64]


def transfer_goodputs(h: History) -> list[float]:
    """Goodput of every download over its transfer time ``max(time - rtt, 0.5 time, 1 ms)``."""
    out = []
    for size, dl, rtt in zip(h.sizes_kbit, h.times_s, h.rtts_ms, strict=True):
        out.append(size / max(dl - rtt / 1000.0, TRANSFER_FLOOR * dl, 1e-3))
    return out


def _session_stats(gp: list[float], level: float) -> list[float]:
    """Seven session-level statistics of the goodputs (zeros before the first download)."""
    if not gp:
        return [0.0] * 7
    lg = np.log(np.maximum(np.asarray(gp), 1.0) / level)
    dips = np.flatnonzero(np.asarray(gp) < 0.5 * level)
    since = (len(gp) - 1 - dips[-1]) if len(dips) else len(gp)
    q10, q50, q90 = np.quantile(lg, [0.1, 0.5, 0.9])
    return [
        float(q10),
        float(q50),
        float(q90),
        float(np.std(lg)),
        float(len(dips) / len(gp)),
        min(since / 16.0, 1.0),
        min(len(gp) / 64.0, 1.0),
    ]


def session_features(h: History) -> tuple[NDArray[np.float32], float]:
    """(feature vector, capacity level in kbit/s) of the session so far."""
    gp = transfer_goodputs(h)
    recent = sorted(gp[-N_PAST:])
    level = max(recent[len(recent) // 2] if recent else 1000.0, LEVEL_FLOOR_KBPS)
    lr = [math.log(max(g, 1.0) / level) for g in gp[-N_PAST:]]
    ls = [math.log(max(s, 1.0) / 1000.0) for s in h.sizes_kbit[-N_PAST:]]
    pad = N_PAST - len(lr)
    lr, ls = [0.0] * pad + lr, [0.0] * pad + ls
    spread = float(np.std(lr[-5:])) if len(gp) >= 2 else 0.0
    rtt_now = h.rtts_ms[-1] if h.rtts_ms else 50.0
    rtt_min = min(h.rtts_ms) if h.rtts_ms else 50.0
    tail = [math.log(level / 1000.0), spread, rtt_now / 100.0, rtt_min / 100.0, min(len(gp), N_PAST) / N_PAST]
    tail += _session_stats(gp, level)
    return np.asarray(lr + ls + tail, dtype=np.float32), level


class QuantileNet:
    """Standardised features -> Linear-ReLU-Linear-ReLU-Linear -> quantile table (float32, evaluated with torch)."""

    def __init__(self, path: Path) -> None:
        z = np.load(path)
        if not np.array_equal(z["taus"], TAUS):
            raise ValueError(f"{path}: quantile levels differ from TAUS")
        self.tag = str(z["tag"]) if "tag" in z else None  # which forecaster (training run) the weights are
        self.grid_s = np.asarray(z["grid_s"], dtype=np.float64)
        self._mu, self._sd = torch.from_numpy(z["mu"]), torch.from_numpy(z["sd"])
        self._layers = [(torch.from_numpy(z[f"w{i}"]), torch.from_numpy(z[f"b{i}"])) for i in range(3)]

    def __call__(self, x: NDArray[np.float32]) -> NDArray[np.float32]:
        with torch.no_grad():
            h = (torch.as_tensor(x[None, :], dtype=torch.float32) - self._mu) / self._sd
            for i, (w, b) in enumerate(self._layers):
                h = torch.nn.functional.linear(h, w, b)
                if i < 2:
                    h = torch.relu(h)
            out = h[0].numpy()
        return out.reshape(len(TAUS), len(self.grid_s))


def quantile_curve(table: FloatArray, u: FloatArray) -> FloatArray:
    """``Q_j(u[..., j])`` for every column j of a sorted quantile table."""
    table = np.asarray(table, float)
    u = np.clip(np.asarray(u, float), U_MIN, U_MAX)
    out = np.empty_like(u)
    for j in range(table.shape[1]):
        uj = u[..., j]
        v = np.interp(uj, TAUS, table[:, j])
        lo, hi = uj < TAUS[0], uj > TAUS[-1]
        if lo.any():
            b = max(table[1, j] - table[0, j], 0.0) / (_PROBIT[1] - _PROBIT[0])
            v = np.where(lo, table[0, j] + b * (ndtri(uj) - _PROBIT[0]), v)
        if hi.any():
            b = max(table[-1, j] - table[-2, j], 0.0) / (_PROBIT[-1] - _PROBIT[-2])
            v = np.where(hi, table[-1, j] + b * (ndtri(uj) - _PROBIT[-1]), v)
        out[..., j] = v
    return out


def regime_label(goodputs: list[float], mean4_kbps: float, median_kbps: float) -> str:
    """``"slow"`` if the lowest mean of 4 consecutive goodputs (the mean of all, if fewer) or the median is low."""
    if not goodputs:
        return "normal"
    a = np.asarray(goodputs, float)
    m4 = np.convolve(a, np.ones(4) / 4, "valid").min() if len(a) >= 4 else a.mean()
    return "slow" if bool(m4 < mean4_kbps or np.median(a) < median_kbps) else "normal"


class Calibration:
    """Level maps ``h[key]`` (len(TAUS) x n_horizons) applied to a forecast table."""

    def __init__(self, path: Path) -> None:
        d = json.loads(path.read_text())
        self.maps = {k: np.asarray(v, float) for k, v in d["h"].items()}
        self.forecaster_tag: str | None = d.get("forecaster_tag")  # the forecaster the maps were fitted for
        self.level_bins = [float(b) for b in d.get("bins", [])]  # kbit/s thresholds of the level bins (mode level_bins)

    def level_key(self, level_kbps: float) -> str:
        """Map key of a capacity level: ``b<number of thresholds at or below it>``."""
        if not self.level_bins:
            raise ValueError("this calibration file has no level bins")
        return f"b{int(np.searchsorted(self.level_bins, level_kbps, side='right'))}"

    def apply(self, table: NDArray[np.float32], key: str) -> NDArray[np.float32]:
        h = self.maps[key]
        s = np.sort(table.astype(float), axis=0)
        if s.shape != h.shape:
            raise ValueError(f"table {s.shape} vs calibration map {h.shape}")
        return quantile_curve(s, h).astype(table.dtype)


@dataclass(frozen=True)
class Forecast:
    """A calibrated forecast: ``rates[i, j]`` = TAUS[i]-quantile of the mean capacity (kbit/s) over grid_s[j]."""

    rates: NDArray[np.float32]
    grid_s: FloatArray
    level_kbps: float
    features: NDArray[np.float32]


class Forecaster:
    """Features -> network -> calibration -> capacity quantiles."""

    def __init__(
        self, net: QuantileNet, calibration: Calibration, mode: str, slow_mean4: float, slow_median: float
    ) -> None:
        if net.tag is None or net.tag != calibration.forecaster_tag:
            raise ValueError(f"forecaster {net.tag!r} paired with a calibration map for {calibration.forecaster_tag!r}")
        self.net, self.calibration, self.mode = net, calibration, mode
        self._slow = (slow_mean4, slow_median)

    def forecast(self, h: History) -> Forecast:
        x, level = session_features(h)
        if self.mode == "level_bins":
            key = self.calibration.level_key(level)
        elif self.mode == "all":
            key = "all"
        else:
            key = regime_label(h.goodputs_kbps, *self._slow)
        table = np.sort(self.calibration.apply(self.net(x), key), axis=0)
        return Forecast(np.exp(table) * level, self.net.grid_s, level, x)


def build_forecaster(cfg: Config, seed: int) -> Forecaster:
    """The configured forecaster of one seed (weights, calibration map, map selection)."""
    fc = cfg.forecast
    return Forecaster(
        QuantileNet(cfg.model_path("forecaster", seed)),
        Calibration(PACKAGE / "data" / fc.calibration),
        fc.calibration_mode,
        fc.regime_slow_mean4_kbps,
        fc.regime_slow_median_kbps,
    )
