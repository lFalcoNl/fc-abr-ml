"""Unit tests for the causal feature schema and pipeline.

The load-bearing property is CAUSALITY: a feature row at time t must depend only on ticks up to t. We test
it by extending the stream and asserting earlier rows are byte-identical.
"""

from __future__ import annotations

import numpy as np

from abr.config import FeatureConfig
from abr.features.pipeline import FeatureExtractor, normalize_row
from abr.features.schema import (
    FEATURE_NAMES,
    FEATURE_SCALES,
    N_FEATURES,
    RawTick,
    assert_no_duplicate_names,
)


def _tick(tp: float = 8000, buf: float = 10.0, rtt: float = 60.0, **kw: float) -> RawTick:
    base = dict(
        throughput_kbps=tp, buffer_s=buf, rtt_ms=rtt, queue_delay_ms=40.0, jitter_ms=5.0,
        packet_loss=0.0, cross_traffic=0.0, bitrate_kbps=6000.0, download_time_s=2.0,
        stall_events=0.0, stall_duration_s=0.0, switch_count=0.0, time_since_switch_s=5.0,
        time_since_stall_s=30.0,
    )
    base.update(kw)
    return RawTick(**base)  # type: ignore[arg-type]


def test_schema_wellformed() -> None:
    assert_no_duplicate_names()
    assert len(FEATURE_NAMES) == N_FEATURES == len(FEATURE_SCALES)
    assert all(s > 0 for s in FEATURE_SCALES)


def test_window_tensor_shape_and_padding() -> None:
    fx = FeatureExtractor(FeatureConfig(window=10))
    assert fx.window_tensor().shape == (10, N_FEATURES)  # zeros before any tick
    fx.update(_tick())
    t = fx.window_tensor()
    assert t.shape == (10, N_FEATURES)
    # left-pad replicates the first row, so all 10 rows equal the single real row
    assert np.allclose(t[0], t[-1])


def test_causality_future_tick_does_not_change_past_rows() -> None:
    fx = FeatureExtractor(FeatureConfig(window=10))
    seq = [_tick(tp=t) for t in (5000, 6000, 7000, 8000)]
    for tk in seq:
        fx.update(tk)
    tensor_before = fx.window_tensor().copy()
    # append a very different future tick
    fx.update(_tick(tp=200, buf=1.0, rtt=800.0, packet_loss=0.04))
    tensor_after = fx.window_tensor()
    # the rows corresponding to the first 4 ticks (now shifted) must be unchanged in value:
    # compare the last-4-before vs the middle rows of after
    assert np.allclose(tensor_before[-4:], tensor_after[-5:-1]), "a future tick changed a past feature row"


def test_normalization_clips_to_sigma() -> None:
    # a throughput far above its scale must clip to +clip_sigma
    fx = FeatureExtractor(FeatureConfig(window=5, clip_sigma=3.0))
    fx.update(_tick(tp=1e9))
    row = fx.current_row()
    assert row.max() <= 3.0 + 1e-6 and row.min() >= -3.0 - 1e-6


def test_normalize_row_math() -> None:
    raw = np.array(FEATURE_SCALES, dtype=np.float64)  # each equals its own scale -> normalized to 1.0
    out = normalize_row(raw, clip_sigma=3.0)
    assert np.allclose(out, 1.0)


def test_harmonic_and_slope_features_track_signal() -> None:
    fx = FeatureExtractor(FeatureConfig(window=6))
    for t in (2000, 3000, 4000, 5000, 6000, 7000):  # rising throughput
        fx.update(_tick(tp=t))
    names = list(FEATURE_NAMES)
    row = fx.current_row()
    slope_idx = names.index("throughput_slope_kbps")
    assert row[slope_idx] > 0, "rising throughput must yield a positive slope feature"
    harm_idx = names.index("throughput_harmonic_kbps")
    assert 0 < row[harm_idx] < 1.0  # harmonic mean below the max, normalized
