"""Split-conformal throughput lower-confidence bound (the certificate's input).

The safety certificate needs a throughput value it can trust as a worst case. This is a one-sided
split-conformal lower bound at level ``1 - delta``: a discounted-harmonic-mean point predictor (the
RobustMPC estimator) minus the ``1 - delta`` empirical quantile of recent over-prediction residuals. Under
exchangeability of residuals the realized throughput stays at or above this bound with probability about
``1 - delta``, which is exactly the premise the safety lemma assumes. It is causal (only past downloads),
self-calibrating (no per-trace tuning), and conservative before enough residuals accumulate.
"""

from __future__ import annotations

import math
from collections import deque


class ConformalLCB:
    """Causal one-sided lower-confidence bound on the next segment's throughput."""

    def __init__(self, delta: float, tp_window: int = 10, calib_window: int = 50, min_calib: int = 3) -> None:
        """Configure the miscoverage ``delta`` and the predictor/calibration window sizes."""
        if not 0.0 < delta < 1.0:
            raise ValueError("delta must be in (0, 1)")
        self._delta = delta
        self._min_calib = min_calib
        self._tp: deque[float] = deque(maxlen=tp_window)
        self._resid: deque[float] = deque(maxlen=calib_window)
        self._last_pred: float | None = None

    def reset(self) -> None:
        """Clear all history (call at the start of each session)."""
        self._tp.clear()
        self._resid.clear()
        self._last_pred = None

    def clone(self) -> ConformalLCB:
        """Deep copy of the estimator state (for offline lookahead rollouts)."""
        c = ConformalLCB(self._delta, self._tp.maxlen or 10, self._resid.maxlen or 50, self._min_calib)
        c._tp.extend(self._tp)
        c._resid.extend(self._resid)
        c._last_pred = self._last_pred
        return c

    def _point(self) -> float:
        """Discounted harmonic-mean throughput predictor over the recent window (RobustMPC style)."""
        vals = [x for x in self._tp if x > 0]
        if not vals:
            return 0.0
        return len(vals) / sum(1.0 / x for x in vals)

    def update(self, measured_kbps: float) -> None:
        """Ingest one measured segment throughput and refresh the calibration residuals."""
        if self._last_pred is not None:
            # positive residual == the predictor over-estimated the realized throughput
            self._resid.append(self._last_pred - measured_kbps)
        self._tp.append(max(0.0, measured_kbps))
        self._last_pred = self._point()

    def lcb(self) -> float:
        """Current lower-confidence bound (kbps) on the next segment's throughput."""
        point = self._point()
        if len(self._resid) < self._min_calib:
            # not yet calibrated: fall back to a plain delta-fraction discount of the point estimate
            return max(0.0, point * (1.0 - self._delta))
        resid = sorted(self._resid)
        # (1 - delta) empirical quantile of the over-prediction residual (conservative index)
        k = min(len(resid) - 1, int(math.ceil((1.0 - self._delta) * len(resid))) - 1)
        margin = max(0.0, resid[k])
        return max(0.0, point - margin)
