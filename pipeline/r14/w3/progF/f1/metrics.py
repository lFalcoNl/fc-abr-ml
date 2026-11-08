"""Program F1 metrics: pinball, coverage, dip-onset lead time, split-conformal recalibration.  Development only.

Tables are (N, 15, 12) log relative capacity (rows = TAUS, columns = GRID), targets y (N, 12), optional valid (N, 12) bool (False = wrapped
future; excluded when given).  Coverage of level tau = P(y < table quantile at tau); target = tau.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fcommon as F  # noqa: E402

COV_LEVELS = ("P05", "P10", "P20", "P50")
H4 = int(np.flatnonzero(F.GRID == 4)[0])


def _w(valid, shape):
    return np.ones(shape, bool) if valid is None else np.asarray(valid, bool)


def pinball(tables: np.ndarray, y: np.ndarray, valid: np.ndarray | None = None, sel: np.ndarray | None = None) -> np.ndarray:
    """Mean pinball loss per (quantile, horizon): (15, 12).  `sel` = optional row mask."""
    T, Y, V = np.asarray(tables, np.float64), np.asarray(y, np.float64), _w(valid, np.shape(y))
    if sel is not None:
        T, Y, V = T[sel], Y[sel], V[sel]
    e = Y[:, None, :] - T                                       # (N, 15, 12)
    L = np.maximum(F.TAUS[None, :, None] * e, (F.TAUS[None, :, None] - 1) * e)
    w = V[:, None, :].astype(float)
    return (L * w).sum(0) / np.maximum(w.sum(0), 1.0)


def coverage(tables: np.ndarray, y: np.ndarray, valid: np.ndarray | None = None, sel: np.ndarray | None = None) -> np.ndarray:
    """Empirical P(y < quantile) per (quantile, horizon): (15, 12)."""
    T, Y, V = np.asarray(tables), np.asarray(y), _w(valid, np.shape(y))
    if sel is not None:
        T, Y, V = T[sel], Y[sel], V[sel]
    below = (Y[:, None, :] < T) & V[:, None, :]
    return below.sum(0) / np.maximum(V.sum(0)[None, :], 1)


def summarise(tables: np.ndarray, y: np.ndarray, valid: np.ndarray | None, slow: np.ndarray | None) -> dict[str, Any]:
    """Scalar report: mean pinball (over all 15x12 cells) and at horizons 4 / 16 s, coverage of P05/P10/P20/P50 (mean over horizons, and at 4 / 16 s),
    for all examples and for the slow / normal subsets (`slow` bool)."""
    subsets = {"all": None}
    if slow is not None:
        subsets["slow"] = np.asarray(slow, bool)
        subsets["normal"] = ~np.asarray(slow, bool)
    h16 = int(np.flatnonzero(F.GRID == 16)[0])
    out: dict[str, Any] = {}
    for name, sel in subsets.items():
        n = int(len(y) if sel is None else sel.sum())
        if n == 0:
            continue
        pb, cv = pinball(tables, y, valid, sel), coverage(tables, y, valid, sel)
        out[name] = {"n": n, "pinball": float(pb.mean()), "pinball_h4": float(pb[:, H4].mean()), "pinball_h16": float(pb[:, h16].mean()),
                     "cov": {q: {"mean": float(cv[F.Q[q]].mean()), "h4": float(cv[F.Q[q], H4]), "h16": float(cv[F.Q[q], h16])} for q in COV_LEVELS},
                     "cov_abs_err": float(np.abs(cv - F.TAUS[:, None]).mean())}
    return out


# ------------------------------------------------------------------------------------------------ dip onset lead time
def _Cn(cap: np.ndarray, tick: float = 1.0):
    cs = np.concatenate([[0.0], np.cumsum(np.asarray(cap, float) * tick)])
    n = len(cap)

    def C(t):
        t = np.clip(np.asarray(t, float) / tick, 0.0, n)
        i = np.minimum(t.astype(int), n - 1)
        return cs[i] + np.asarray(cap, float)[i] * (t - i) * tick
    return C


def dip_onsets(cap: np.ndarray, horizon: float = 4.0, ratio: float = 0.6, trail: float = 10.0) -> np.ndarray:
    """Integer-second onsets tau of dips: mean capacity over [tau, tau + horizon] < ratio x mean over [tau - trail, tau], and the same condition false at tau - 1."""
    n = len(cap)
    C = _Cn(cap)
    taus = np.arange(int(trail), n - int(horizon) + 1)
    cond = (C(taus + horizon) - C(taus)) / horizon < ratio * (C(taus) - C(taus - trail)) / trail
    prev = np.concatenate([[False], cond[:-1]])
    return taus[cond & ~prev]


def dip_lead(tables: np.ndarray, lvl: np.ndarray, t0: np.ndarray, roll: np.ndarray, pos: np.ndarray, caps: dict[int, np.ndarray],
             lmax: float = 12.0, ratio: float = 0.6, horizon: float = 4.0, trail: float = 10.0, slow: np.ndarray | None = None) -> dict[str, Any]:
    """Dip-onset lead time of the forecast's P20 at horizon 4 s.

    Per decision d (at decision origin t0_d on the trace): flag_d = exp(P20[h = 4 s]) * lvl < ratio x (trailing `trail`-s mean capacity at t0_d).
    Per dip onset tau (see dip_onsets) of a rollout's window: among that rollout's decisions with tau - lmax <= t0_d <= tau, the lead time is
    tau - t0 of the EARLIEST flagged decision; none flagged = a miss; no decision in the range = not counted.
    False alarm rate = flagged decisions (t0 >= trail, t0 + horizon inside the window) whose realised next-`horizon`-s mean is NOT below the same threshold.
    Returns counts, miss rate, mean / median lead of the hits, share of hits with lead >= 2 s, the false-alarm rate, and the same restricted to onsets whose
    window decision had slow flag (if `slow` given, by the first in-range decision's flag)."""
    p20 = np.exp(np.asarray(tables)[:, F.Q["P20"], H4]) * np.asarray(lvl, float)
    order = np.lexsort((t0, roll))
    leads, hits, n_ons, fa, n_flag = [], 0, 0, 0, 0
    slow_leads: list[float] = []
    slow_n = slow_hit = 0
    bounds = np.flatnonzero(np.diff(roll[order])) + 1
    for g in np.split(order, bounds):
        if not len(g):
            continue
        cap = caps[int(pos[g[0]])]
        C = _Cn(cap)
        t = np.asarray(t0, float)[g]
        ok = (t >= trail) & (t + horizon <= len(cap))
        thr = ratio * (C(t) - C(t - trail)) / trail
        real = (C(t + horizon) - C(t)) / horizon
        flag = (p20[g] < thr) & ok
        n_flag += int(flag.sum())
        fa += int((flag & ~(real < thr)).sum())
        for tau in dip_onsets(cap, horizon, ratio, trail):
            inr = np.flatnonzero((t >= tau - lmax) & (t <= tau) & ok)
            if not len(inr):
                continue
            n_ons += 1
            f = inr[flag[inr]]
            sl = bool(slow[g][inr[0]]) if slow is not None else False
            slow_n += sl
            if len(f):
                hits += 1
                leads.append(float(tau - t[f[0]]))
                if sl:
                    slow_hit += 1
                    slow_leads.append(leads[-1])
    out = {"n_onsets": n_ons, "miss_rate": (1 - hits / n_ons) if n_ons else float("nan"),
           "lead_mean_s": float(np.mean(leads)) if leads else float("nan"), "lead_median_s": float(np.median(leads)) if leads else float("nan"),
           "share_lead_ge2s": float(np.mean(np.asarray(leads) >= 2.0)) if leads else float("nan"),
           "false_alarm_rate": fa / n_flag if n_flag else float("nan"), "n_flagged": n_flag}
    if slow is not None:
        out["slow"] = {"n_onsets": slow_n, "miss_rate": (1 - slow_hit / slow_n) if slow_n else float("nan"),
                       "lead_mean_s": float(np.mean(slow_leads)) if slow_leads else float("nan")}
    return out


# ------------------------------------------------------------------------------------------------ split conformal
class ConformalRecal:
    """Split-conformal recalibration per quantile level and horizon (one-sided / quantile form).

    fit on a calibration set: offset[i, j] = the (finite-sample corrected) tau_i-quantile of the residuals y_j - table[i, j]; apply: table + offset, then
    sorted over the quantile axis (monotone).  With by_slow=True the offsets are fitted separately for slow / normal calibration decisions (a group with
    fewer than `min_n` calibration points falls back to the pooled offset).  Fit on calibration folds ONLY (never on the training or test folds)."""

    def __init__(self, by_slow: bool = False, min_n: int = 200):
        self.by_slow, self.min_n = by_slow, min_n
        self.off: dict[str, np.ndarray] = {}

    @staticmethod
    def _fit_one(tables, y, valid):
        T, Y, V = np.asarray(tables, np.float64), np.asarray(y, np.float64), _w(valid, np.shape(y))
        off = np.zeros((F.NQ, F.NH))
        for j in range(F.NH):
            r = (Y[V[:, j], j][:, None] - T[V[:, j], :, j])         # (n, 15)
            n = len(r)
            if n == 0:
                continue
            for i, tau in enumerate(F.TAUS):
                lev = min(1.0, np.ceil((n + 1) * tau) / n)
                off[i, j] = np.quantile(r[:, i], lev, method="higher")
        return off

    def fit(self, tables, y, valid=None, slow=None) -> "ConformalRecal":
        self.off = {"all": self._fit_one(tables, y, valid)}
        if self.by_slow:
            if slow is None:
                raise ValueError("by_slow needs the slow flag")
            s = np.asarray(slow, bool)
            for name, m in (("slow", s), ("normal", ~s)):
                v = None if valid is None else np.asarray(valid)[m]
                self.off[name] = self._fit_one(np.asarray(tables)[m], np.asarray(y)[m], v) if m.sum() >= self.min_n else self.off["all"]
        return self

    def apply(self, tables, slow=None) -> np.ndarray:
        T = np.asarray(tables, np.float64)
        if self.by_slow:
            s = np.asarray(slow, bool)
            out = T + np.where(s[:, None, None], self.off["slow"][None], self.off["normal"][None])
        else:
            out = T + self.off["all"][None]
        return np.sort(out, axis=1).astype(np.asarray(tables).dtype)

    def to_json(self) -> dict[str, Any]:
        return {"by_slow": self.by_slow, "off": {k: v.tolist() for k, v in self.off.items()}}

    @classmethod
    def from_json(cls, d: dict[str, Any]) -> "ConformalRecal":
        c = cls(d["by_slow"])
        c.off = {k: np.asarray(v) for k, v in d["off"].items()}
        return c
