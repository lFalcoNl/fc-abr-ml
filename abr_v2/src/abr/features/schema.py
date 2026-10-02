"""The causal feature contract: the single source of truth for what the model sees.

Every feature is a pure function of the causally-available telemetry history up to the current decision
(no future, no oracle, no trace identity). This module is the ONE place features are defined; the training
pipeline and the browser runtime both derive from it (see ``codegen_js.py``), which removes the
train/serve-skew risk of hand-kept duplicate feature builders flagged in the audit.

Design choices versus the v1 54-feature set:
- Kept: channel throughput statistics, buffer dynamics, RTT dynamics, the cross-layer precursors
  (queue delay, jitter, loss, cross traffic), download time, bitrate, and stall/switch history. These are
  channel- and buffer-causal and portable across machines.
- Dropped: cpu_percent, ram_percent, inference_latency_ms (machine-load, not channel-causal, a
  generalization-noise source), qoe_sample / qoe_rolling / qoe_trend (fed by a stale QoE objective and
  circular with the label), and browser-implementation counters (hls warnings, ready-state). This yields a
  smaller, portable, defensible feature set.

A feature is normalized as ``clip(raw / scale, -clip_sigma, +clip_sigma)``.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class RawTick:
    """Causally-available telemetry at one decision point (all measured, none from the future)."""

    throughput_kbps: float      # measured goodput of the last download
    buffer_s: float             # playback buffer occupancy
    rtt_ms: float               # round-trip time estimate
    queue_delay_ms: float       # cross-layer: bufferbloat / queueing delay
    jitter_ms: float            # cross-layer: delay variation
    packet_loss: float          # cross-layer: loss fraction [0,1]
    cross_traffic: float        # cross-layer: contending-traffic indicator [0,1]
    bitrate_kbps: float         # bitrate of the last fetched segment (chosen rung)
    download_time_s: float      # wall time of the last segment download
    stall_events: float         # cumulative rebuffer events so far
    stall_duration_s: float     # cumulative rebuffer seconds so far
    switch_count: float         # cumulative quality switches so far
    time_since_switch_s: float  # seconds since the last quality switch
    time_since_stall_s: float   # seconds since the last rebuffer
    # Size of the NEXT segment at the rung just fetched, and that size relative to the
    # nominal bitrate * duration. Download time is size over throughput and the model
    # previously saw only the throughput half; Pensieve's canonical input includes the
    # size half. Both default to the nominal model so an older RawTick still constructs.
    next_size_kbit: float = 0.0
    next_size_ratio: float = 1.0


# ----------------------------- pure statistical helpers ----------------------------- #

def _last(w: Sequence[RawTick], attr: str) -> float:
    return float(getattr(w[-1], attr))


def _series(w: Sequence[RawTick], attr: str) -> list[float]:
    return [float(getattr(t, attr)) for t in w]


def _harmonic_mean(xs: Sequence[float]) -> float:
    vals = [x for x in xs if x > 1e-9]
    if not vals:
        return 0.0
    return len(vals) / sum(1.0 / x for x in vals)


def _median(xs: Sequence[float]) -> float:
    s = sorted(xs)
    n = len(s)
    if n == 0:
        return 0.0
    mid = n // 2
    return s[mid] if n % 2 else 0.5 * (s[mid - 1] + s[mid])


def _cv(xs: Sequence[float]) -> float:
    """Coefficient of variation (std/mean), a scale-free volatility measure."""
    if len(xs) < 2:
        return 0.0
    mean = sum(xs) / len(xs)
    if abs(mean) < 1e-9:
        return 0.0
    var = sum((x - mean) ** 2 for x in xs) / (len(xs) - 1)
    return math.sqrt(var) / abs(mean)


def _slope(xs: Sequence[float]) -> float:
    """Least-squares slope per step over the window (a trend estimator)."""
    n = len(xs)
    if n < 2:
        return 0.0
    mean_x = (n - 1) / 2.0
    mean_y = sum(xs) / n
    num = sum((i - mean_x) * (xs[i] - mean_y) for i in range(n))
    den = sum((i - mean_x) ** 2 for i in range(n))
    return num / den if den > 1e-9 else 0.0


def _delta(w: Sequence[RawTick], attr: str) -> float:
    if len(w) < 2:
        return 0.0
    return float(getattr(w[-1], attr)) - float(getattr(w[-2], attr))


def _accel(w: Sequence[RawTick], attr: str) -> float:
    if len(w) < 3:
        return 0.0
    a = float(getattr(w[-1], attr))
    b = float(getattr(w[-2], attr))
    c = float(getattr(w[-3], attr))
    return (a - b) - (b - c)


@dataclass(frozen=True)
class FeatureSpec:
    """One causal feature: how to extract it, how to normalize it, and what it means."""

    name: str
    scale: float
    unit: str
    doc: str
    fn: Callable[[Sequence[RawTick]], float]


# ----------------------------- the curated causal feature set ----------------------------- #
# Order is the model input order and is FROZEN once trained. Append-only.

FEATURES: tuple[FeatureSpec, ...] = (
    FeatureSpec("throughput_kbps", 18000.0, "kbps", "last measured goodput",
                lambda w: _last(w, "throughput_kbps")),
    FeatureSpec("throughput_harmonic_kbps", 18000.0, "kbps", "harmonic mean goodput over the window (MPC-style)",
                lambda w: _harmonic_mean(_series(w, "throughput_kbps"))),
    FeatureSpec("throughput_median_kbps", 18000.0, "kbps", "median goodput over the window",
                lambda w: _median(_series(w, "throughput_kbps"))),
    FeatureSpec("throughput_min_kbps", 18000.0, "kbps", "worst goodput in the window (tail risk)",
                lambda w: min(_series(w, "throughput_kbps"))),
    FeatureSpec("throughput_delta_kbps", 1800.0, "kbps", "one-step goodput change",
                lambda w: _delta(w, "throughput_kbps")),
    FeatureSpec("throughput_accel_kbps", 1200.0, "kbps", "goodput acceleration (second difference)",
                lambda w: _accel(w, "throughput_kbps")),
    FeatureSpec("throughput_cv", 1.0, "ratio", "goodput coefficient of variation (volatility)",
                lambda w: _cv(_series(w, "throughput_kbps"))),
    FeatureSpec("throughput_slope_kbps", 1800.0, "kbps", "least-squares goodput trend over the window",
                lambda w: _slope(_series(w, "throughput_kbps"))),
    FeatureSpec("buffer_s", 15.0, "s", "playback buffer occupancy",
                lambda w: _last(w, "buffer_s")),
    FeatureSpec("buffer_delta_s", 4.0, "s", "one-step buffer change",
                lambda w: _delta(w, "buffer_s")),
    FeatureSpec("buffer_slope_s", 4.0, "s", "buffer trend over the window (draining vs filling)",
                lambda w: _slope(_series(w, "buffer_s"))),
    FeatureSpec("rtt_ms", 1200.0, "ms", "round-trip time",
                lambda w: _last(w, "rtt_ms")),
    FeatureSpec("rtt_delta_ms", 250.0, "ms", "one-step RTT change (congestion onset)",
                lambda w: _delta(w, "rtt_ms")),
    FeatureSpec("rtt_slope_ms", 250.0, "ms", "RTT trend over the window",
                lambda w: _slope(_series(w, "rtt_ms"))),
    FeatureSpec("rtt_cv", 1.0, "ratio", "RTT coefficient of variation",
                lambda w: _cv(_series(w, "rtt_ms"))),
    FeatureSpec("queue_delay_ms", 700.0, "ms", "cross-layer queueing delay (bufferbloat precursor)",
                lambda w: _last(w, "queue_delay_ms")),
    FeatureSpec("queue_delay_slope_ms", 250.0, "ms", "queue-delay trend (a fade precursor ramp)",
                lambda w: _slope(_series(w, "queue_delay_ms"))),
    FeatureSpec("jitter_ms", 300.0, "ms", "cross-layer delay variation",
                lambda w: _last(w, "jitter_ms")),
    FeatureSpec("packet_loss", 0.05, "frac", "cross-layer loss fraction",
                lambda w: _last(w, "packet_loss")),
    FeatureSpec("loss_slope", 0.05, "frac", "loss trend (degradation onset)",
                lambda w: _slope(_series(w, "packet_loss"))),
    FeatureSpec("cross_traffic", 1.0, "ratio", "cross-layer contending-traffic indicator",
                lambda w: _last(w, "cross_traffic")),
    FeatureSpec("bitrate_kbps", 16000.0, "kbps", "last chosen rung bitrate",
                lambda w: _last(w, "bitrate_kbps")),
    FeatureSpec("download_time_s", 8.0, "s", "last segment download time",
                lambda w: _last(w, "download_time_s")),
    FeatureSpec("buffer_to_download_ratio", 6.0, "ratio", "buffer seconds per download second (runway)",
                lambda w: _last(w, "buffer_s") / max(1e-3, _last(w, "download_time_s"))),
    FeatureSpec("stall_events_total", 8.0, "count", "cumulative rebuffer events",
                lambda w: _last(w, "stall_events")),
    FeatureSpec("stall_duration_total_s", 30.0, "s", "cumulative rebuffer seconds",
                lambda w: _last(w, "stall_duration_s")),
    FeatureSpec("switch_count_total", 30.0, "count", "cumulative quality switches",
                lambda w: _last(w, "switch_count")),
    FeatureSpec("time_since_switch_s", 30.0, "s", "seconds since last switch (stability)",
                lambda w: _last(w, "time_since_switch_s")),
    FeatureSpec("time_since_stall_s", 60.0, "s", "seconds since last rebuffer",
                lambda w: _last(w, "time_since_stall_s")),
    FeatureSpec("buffer_drain_rate_s", 4.0, "s", "recent buffer drain per step (negative slope, clamped)",
                lambda w: max(0.0, -_slope(_series(w, "buffer_s")))),
    FeatureSpec("time_to_empty_s", 30.0, "s", "buffer / drain-rate, the projected runway to a stall",
                lambda w: _last(w, "buffer_s") / max(1e-3, max(0.0, -_slope(_series(w, "buffer_s"))))),
    FeatureSpec("next_size_kbit", 64000.0, "kbit", "size of the next segment at the last rung",
                lambda w: _last(w, "next_size_kbit")),
    FeatureSpec("next_size_ratio", 1.5, "ratio", "next segment size over its nominal bitrate*duration",
                lambda w: _last(w, "next_size_ratio")),
    FeatureSpec("headroom_ratio", 4.0, "ratio", "harmonic goodput / last bitrate (sustainability margin)",
                lambda w: _harmonic_mean(_series(w, "throughput_kbps")) / max(1e-3, _last(w, "bitrate_kbps"))),
)

FEATURE_NAMES: tuple[str, ...] = tuple(f.name for f in FEATURES)
FEATURE_SCALES: tuple[float, ...] = tuple(f.scale for f in FEATURES)
N_FEATURES: int = len(FEATURES)


def assert_no_duplicate_names() -> None:
    """Guard: feature names must be unique (the order is the model contract)."""
    if len(set(FEATURE_NAMES)) != len(FEATURE_NAMES):
        raise ValueError("duplicate feature names in schema")
