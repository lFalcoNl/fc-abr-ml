"""Causal feature pipeline: a stream of :class:`RawTick` becomes a normalized (W, F) model input.

The extractor is stateful and strictly causal: ``update(tick)`` appends one measurement, and the model
input at any point is a function only of the ticks seen so far. A future tick cannot change a past row
(tested). This is the single runtime feature builder; the browser port is generated from the same schema.
"""

from __future__ import annotations

from collections import deque

import numpy as np
import numpy.typing as npt

from abr.config import FeatureConfig
from abr.features.schema import FEATURE_SCALES, FEATURES, N_FEATURES, RawTick

FloatArray = npt.NDArray[np.float64]
F32Array = npt.NDArray[np.float32]


def normalize_row(raw_values: FloatArray, clip_sigma: float) -> FloatArray:
    """Normalize a raw feature row: ``clip(raw / scale, -sigma, +sigma)``."""
    scales = np.asarray(FEATURE_SCALES, dtype=np.float64)
    out = raw_values / scales
    return np.clip(out, -clip_sigma, clip_sigma)


class FeatureExtractor:
    """Maintains the causal window and emits the normalized (W, F) model input.

    Two rolling buffers: the raw-tick history (used to compute a row's derived statistics: harmonic mean,
    coefficient of variation, slope) and the computed feature rows (the model's time sequence). Both are
    length ``window``. Before ``window`` ticks accumulate, the sequence is left-padded with the earliest
    available row so the model always receives a fixed (W, F) tensor.
    """

    def __init__(self, cfg: FeatureConfig | None = None) -> None:
        """Create the extractor with a feature config (defaults if None)."""
        self.cfg = cfg or FeatureConfig()
        self._w = int(self.cfg.window)
        self._raw: deque[RawTick] = deque(maxlen=self._w)
        self._rows: deque[F32Array] = deque(maxlen=self._w)

    def reset(self) -> None:
        """Clear all history (call at the start of each session)."""
        self._raw.clear()
        self._rows.clear()

    def update(self, tick: RawTick) -> None:
        """Ingest one causal measurement and compute its normalized feature row."""
        self._raw.append(tick)
        window = list(self._raw)
        raw_values = np.array([spec.fn(window) for spec in FEATURES], dtype=np.float64)
        row = normalize_row(raw_values, self.cfg.clip_sigma).astype(np.float32)
        self._rows.append(row)

    @property
    def ready(self) -> bool:
        """True once at least one tick has been ingested."""
        return len(self._rows) > 0

    def window_tensor(self) -> F32Array:
        """The (window, n_features) float32 model input, left-padded before the window fills."""
        if not self._rows:
            return np.zeros((self._w, N_FEATURES), dtype=np.float32)
        rows = list(self._rows)
        if len(rows) < self._w:
            pad = [rows[0]] * (self._w - len(rows))
            rows = pad + rows
        return np.stack(rows, axis=0)

    def current_row(self) -> F32Array:
        """The most recent normalized feature row (n_features,), or zeros if empty."""
        return self._rows[-1] if self._rows else np.zeros(N_FEATURES, dtype=np.float32)
