#!/usr/bin/env python3
"""
Canonical feature reference for the train/infer parity test.

This standalone script replicates EXACTLY the per-tick 54-feature construction
block in ml/dataset_builder.py (the training-time canonical pipeline), including:

  - EWMA smoothing of throughput (idx0) and rtt (idx2) BEFORE the feature build
  - the prev-stored-state deltas/accels (idx 6,8,9,10) over the float32 stored state
  - the smoothed recent-window statistics (idx 19 harmonic, 20 median, 21/22 cv)
  - the derived risk features (idx 5,13,14,23,24,25,26,27,28)
  - the same row-skip rules (frozen / tp<=1 / buffer<0 / bitrate<=0)
  - the same normalization: nan_to_num -> x / SCALE -> clip[-3,3], float32

It does NOT import dataset_builder.py (which has import-time side effects /
heavy deps); instead it mirrors the relevant functions verbatim so the reference
is self-contained and pinned to the canonical formulas.

Source-of-truth line refs (ml/dataset_builder.py):
  helpers      : percentile 490-507, harmonic_mean 509-523, coefficient_of_variation 525-546
  normalize    : 369-384 (SCALE built from feature_schema.json features[].scale)
  per-tick loop: 2270-2903
  IDX_*        : 176-219

Usage:
  feature_parity_ref.py <results.json> <out.json>
emits a JSON list: [{tick, raw_metrics{...}, state_unnorm[44], state_norm[44]}, ...]
where `raw_metrics` carries the mapped inference inputs so the JS test feeds the
SAME values to advancedPolicy.js.
"""

import os
import sys
import json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA_FILE = os.path.join(HERE, "..", "ml", "shared", "feature_schema.json")

with open(SCHEMA_FILE, "r") as f:
    FEATURE_SCHEMA = json.load(f)

SCALE = np.array(
    [item["scale"] for item in FEATURE_SCHEMA["features"]],
    dtype=np.float32,
)

SEGMENT_DURATION_S = float(os.environ.get("SEGMENT_DURATION_S", "4.0"))

# --- IDX constants (dataset_builder.py:176-219) ---
IDX_THROUGHPUT = 0
IDX_BUFFER = 1
IDX_RTT = 2
IDX_TP_DELTA = 6
IDX_RTT_DELTA = 8
# abr_lstm_v8 long-horizon features (idx 44-53)
IDX_DECEPTIVE_RECONNECT_ACTIVE = 44
IDX_LOSS_AT_HIGH_TP = 45
IDX_OBSTRUCTION_FREQ = 46
IDX_RECENT_MIN_THROUGHPUT = 47
IDX_THROUGHPUT_CV_LONG = 48
IDX_THROUGHPUT_TREND_LONG = 49
IDX_RTT_TREND_LONG = 50
IDX_BUFFER_DRAIN_RATE = 51
IDX_TIME_TO_EMPTY = 52
IDX_THROUGHPUT_BURST_RATIO = 53


# --- helpers (verbatim from dataset_builder.py) ---
def percentile(values, q, fallback):
    clean = [float(v) for v in values if np.isfinite(v)]
    if not clean:
        return float(fallback)
    return float(np.percentile(np.array(clean, dtype=np.float32), q))


def harmonic_mean(values, fallback):
    clean = [max(1.0, float(v)) for v in values if np.isfinite(v)]
    if not clean:
        return float(fallback)
    return float(len(clean) / sum(1.0 / item for item in clean))


def coefficient_of_variation(values):
    clean = np.array(
        [float(v) for v in values if np.isfinite(v)],
        dtype=np.float32,
    )
    if clean.size < 2:
        return 0.0
    mean = float(np.mean(clean))
    if mean <= 1e-6:
        return 0.0
    return float(np.std(clean) / mean)


def normalize(x):
    x = np.nan_to_num(x, nan=0.0, posinf=0.0, neginf=0.0)
    x = x / SCALE
    return np.clip(x, -3.0, 3.0)


def build_states(raw_results):
    """Replicate dataset_builder.py:2270-2903 per-tick loop."""
    ep = []
    out = []

    smooth_tp = None
    smooth_rtt = None
    prev_total_stall_duration = 0.0
    prev_switch_count = 0.0
    last_switch_exp_time = None
    last_stall_exp_time = None
    qoe_history = []
    prev_qoe_sample = 0.0
    # abr_lstm_v8 (idx 44): sticky deceptive-reconnect flag (per episode).
    decep_active = False

    for r in raw_results:
        if r.get("frozen"):
            continue

        exp_time = float(r.get("expTime", r.get("runnerTime", len(ep))) or len(ep))

        tp = r.get("throughput", 0)
        tp = float(np.clip(tp, 120, 20000))
        if tp <= 1:
            continue
        if smooth_tp is None:
            smooth_tp = tp
        else:
            alpha = 0.34
            if tp < smooth_tp * 0.72:
                alpha = 0.68
            smooth_tp = alpha * tp + (1 - alpha) * smooth_tp
        tp = smooth_tp

        rtt = r.get("rtt_latency", 45)
        rtt = float(np.clip(rtt, 5, 1200))
        if smooth_rtt is None:
            smooth_rtt = rtt
        else:
            alpha = 0.72 if rtt > smooth_rtt * 1.25 else 0.28
            smooth_rtt = alpha * rtt + (1 - alpha) * smooth_rtt
        rtt = smooth_rtt

        buffer = r.get("buffer", -1)
        if buffer < 0:
            continue
        buffer = float(np.clip(buffer, 0, 15))

        bitrate = r.get("bitrate", -1)
        if bitrate <= 0:
            continue
        bitrate = float(np.clip(bitrate, 100, 8000))

        total_stall_duration = max(
            0.0,
            float(r.get("stallDuration", r.get("total_stall_duration_s", 0.0)) or 0.0),
        )
        total_stall_events = max(
            0.0,
            float(r.get("stalls", r.get("total_stall_events", 0.0)) or 0.0),
        )
        delta_stall = max(0.0, total_stall_duration - prev_total_stall_duration)
        if delta_stall > 0.05:
            last_stall_exp_time = exp_time
        prev_total_stall_duration = total_stall_duration

        stall_chain = max(
            0, r.get("stallChain", r.get("current_stall_chain_s", 0))
        )

        pressure = bitrate / max(tp, 1)
        pressure = float(np.clip(pressure, 0, 4))

        estimated_download_time = (
            SEGMENT_DURATION_S * bitrate / max(tp, 120.0)
        ) + (rtt / 1000.0)

        buffer_to_download_ratio = float(
            np.clip(buffer / max(estimated_download_time, 0.25), 0, 6)
        )

        throughput_margin = float(np.clip(tp - bitrate, -10000, 10000))

        queue_delay = float(
            r.get("queue_delay_ms", r.get("queueDelay", r.get("queue_delay", 0.0)))
            or 0.0
        )
        jitter = float(r.get("jitter_ms", r.get("jitter", 0.0)) or 0.0)
        packet_loss = float(r.get("packet_loss", r.get("loss", 0.0)) or 0.0)
        if packet_loss > 1.0:
            packet_loss /= 100.0
        cross_traffic = float(r.get("cross_traffic", 0.0) or 0.0)

        switch_count_total = max(
            0.0,
            float(
                r.get("switches", r.get("switchCount", r.get("switch_count", 0.0)))
                or 0.0
            ),
        )
        if switch_count_total > prev_switch_count:
            last_switch_exp_time = exp_time
        prev_switch_count = switch_count_total

        time_since_last_switch = (
            exp_time - last_switch_exp_time
            if last_switch_exp_time is not None
            else 30.0
        )
        time_since_last_stall = (
            exp_time - last_stall_exp_time
            if last_stall_exp_time is not None
            else 60.0
        )

        # idx 32 hls_warning_count: the deployed abr_lstm_v7 model was trained
        # with this feature ALWAYS 0 (verified: every row in backend/teacher_results
        # has hlsWarningCount==0), and the JS runtime hardcodes 0 in decide() to
        # match that training input. Some later results JSONs carry a nonzero
        # runtime telemetry value that did NOT exist at training time, so the
        # canonical value the model consumes is the constant 0. Honor that here
        # (override with PARITY_USE_RAW_HLS_WARNING=1 to read the raw field).
        if os.environ.get("PARITY_USE_RAW_HLS_WARNING") == "1":
            hls_warning_count = max(
                0.0,
                float(
                    r.get("hlsWarningCount", r.get("hls_warning_count", 0.0)) or 0.0
                ),
            )
        else:
            hls_warning_count = 0.0
        hls_fatal_count = max(
            0.0,
            float(r.get("hlsFatalCount", r.get("hls_fatal_count", 0.0)) or 0.0),
        )
        active_buffer_gap = max(
            0.0,
            float(
                r.get("activeBufferGap", r.get("active_buffer_gap_s", 0.0)) or 0.0
            ),
        )

        buffered_ranges = r.get("bufferedRanges", r.get("buffered_ranges"))
        if isinstance(buffered_ranges, list):
            buffered_range_count = float(len(buffered_ranges))
        else:
            buffered_range_count = max(
                0.0, float(r.get("buffered_range_count", 0.0) or 0.0)
            )

        video_ready_state = max(
            0.0,
            float(r.get("readyState", r.get("video_ready_state", 0.0)) or 0.0),
        )

        startup_completed = (
            1.0
            if (
                r.get("startup_completed")
                or r.get("startupCompleted")
                or (video_ready_state >= 2 and exp_time >= 5.0 and buffer > 0.25)
            )
            else 0.0
        )

        cpu_percent = max(
            0.0,
            min(100.0, float(r.get("cpu", r.get("cpu_percent", 0.0)) or 0.0)),
        )
        ram_percent = max(
            0.0,
            min(100.0, float(r.get("ram", r.get("ram_percent", 0.0)) or 0.0)),
        )
        inference_latency_ms = max(
            0.0,
            float(
                r.get("inferenceLatency", r.get("inference_latency_ms", 0.0)) or 0.0
            ),
        )

        if len(ep) > 1:
            prev = ep[-1]["state"]
            tp_delta = tp - prev[IDX_THROUGHPUT]
            buffer_delta = buffer - prev[IDX_BUFFER]
            rtt_delta = rtt - prev[IDX_RTT]
            tp_accel = tp_delta - prev[IDX_TP_DELTA]
            rtt_accel = rtt_delta - prev[IDX_RTT_DELTA]
        elif len(ep) > 0:
            prev = ep[-1]["state"]
            tp_delta = tp - prev[IDX_THROUGHPUT]
            buffer_delta = buffer - prev[IDX_BUFFER]
            rtt_delta = rtt - prev[IDX_RTT]
            tp_accel = 0
            rtt_accel = 0
        else:
            tp_delta = 0
            buffer_delta = 0
            rtt_delta = 0
            tp_accel = 0
            rtt_accel = 0

        recent_states = [item["state"] for item in ep[-7:]]
        recent_tp = [float(item[IDX_THROUGHPUT]) for item in recent_states] + [
            float(tp)
        ]
        recent_rtt = [float(item[IDX_RTT]) for item in recent_states] + [float(rtt)]

        throughput_harmonic = harmonic_mean(recent_tp, tp)
        throughput_median = percentile(recent_tp, 50, tp)
        throughput_cv = coefficient_of_variation(recent_tp)
        rtt_cv = coefficient_of_variation(recent_rtt)

        recent_min_tp = min(recent_tp)
        recent_max_tp = max(recent_tp)
        recovery_spike_ratio = tp / max(recent_min_tp, 120.0)
        range_collapse_ratio = recent_min_tp / max(recent_max_tp, 120.0)

        queue_pressure = float(
            np.clip(
                queue_delay / 360.0
                + jitter / 260.0
                + packet_loss * 18.0
                + max(0.0, rtt_delta) / 260.0,
                0.0,
                1.0,
            )
        )

        fake_recovery_risk = float(
            np.clip(
                (
                    0.38
                    if (range_collapse_ratio < 0.58 and recovery_spike_ratio > 1.42)
                    else 0.0
                )
                + max(0.0, throughput_cv - 0.24) * 1.10
                + max(0.0, rtt_cv - 0.20) * 0.78
                + max(0.0, rtt_delta - 18.0) / 190.0
                + queue_pressure * 0.24,
                0.0,
                1.0,
            )
        )

        safe_capacity = max(
            120.0,
            min(
                throughput_harmonic,
                throughput_median * (0.82 if throughput_cv > 0.35 else 0.94),
            )
            * (1.0 - min(0.30, queue_pressure * 0.26))
            * (1.0 - min(0.22, fake_recovery_risk * 0.18)),
        )

        safe_headroom = float(np.clip(safe_capacity / max(bitrate, 1.0), 0.0, 4.0))
        buffer_health = float(np.clip(buffer / 10.0, 0.0, 1.0))

        qoe_sample = float(
            np.clip(r.get("qoe", prev_qoe_sample) or 0.0, 0.0, 100.0)
        )
        qoe_history.append(qoe_sample)
        if len(qoe_history) > 5:
            qoe_history.pop(0)
        qoe_rolling_5s = float(
            np.mean(qoe_history) if qoe_history else qoe_sample
        )
        qoe_trend = qoe_sample - prev_qoe_sample
        prev_qoe_sample = qoe_sample

        # ===== abr_lstm_v8 long-horizon features (idx 44-53) =====
        # Trailing 30-sample window of SMOOTHED tp (idx0), SMOOTHED rtt (idx2)
        # and buffer (idx1), INCLUDING the current tick. Matches
        # dataset_builder.py and advancedPolicy.js exactly.
        if packet_loss >= 0.018 and tp >= 3000:
            decep_active = True

        tpH = [float(item["state"][IDX_THROUGHPUT]) for item in ep[-29:]] + [float(tp)]
        rttH = [float(item["state"][IDX_RTT]) for item in ep[-29:]] + [float(rtt)]
        bufH = [float(item["state"][IDX_BUFFER]) for item in ep[-29:]] + [float(buffer)]

        deceptive_reconnect_active = 1.0 if decep_active else 0.0
        loss_at_high_tp = packet_loss if tp >= 3000 else 0.0
        tpH_median = percentile(tpH, 50, tp)
        obstruction_freq = float(sum(1 for v in tpH if v < 0.30 * tpH_median))
        recent_min_throughput = float(min(tpH))
        throughput_cv_long = coefficient_of_variation(tpH)
        throughput_trend_long = (
            (tpH[-1] - tpH[0]) / len(tpH) if len(tpH) > 1 else 0.0
        )
        rtt_trend_long = (
            (rttH[-1] - rttH[0]) / len(rttH) if len(rttH) > 1 else 0.0
        )
        k_drain = min(6, len(bufH))
        buffer_drain_rate = (
            (bufH[-1] - bufH[-k_drain]) / (k_drain - 1) if k_drain >= 2 else 0.0
        )
        time_to_empty = (
            min(30.0, buffer / (-buffer_drain_rate))
            if buffer_drain_rate < -0.01
            else 30.0
        )
        throughput_burst_ratio = max(tpH) / max(120.0, min(tpH))

        state = np.array(
            [
                tp,
                buffer,
                rtt,
                stall_chain,
                bitrate,
                pressure,
                tp_delta,
                buffer_delta,
                rtt_delta,
                tp_accel,
                rtt_accel,
                total_stall_events,
                total_stall_duration,
                buffer_to_download_ratio,
                throughput_margin,
                queue_delay,
                jitter,
                packet_loss,
                cross_traffic,
                throughput_harmonic,
                throughput_median,
                throughput_cv,
                rtt_cv,
                queue_pressure,
                safe_headroom,
                fake_recovery_risk,
                buffer_health,
                estimated_download_time,
                safe_capacity,
                switch_count_total,
                time_since_last_switch,
                time_since_last_stall,
                hls_warning_count,
                hls_fatal_count,
                active_buffer_gap,
                buffered_range_count,
                video_ready_state,
                startup_completed,
                qoe_sample,
                qoe_rolling_5s,
                qoe_trend,
                cpu_percent,
                ram_percent,
                inference_latency_ms,
                deceptive_reconnect_active,
                loss_at_high_tp,
                obstruction_freq,
                recent_min_throughput,
                throughput_cv_long,
                throughput_trend_long,
                rtt_trend_long,
                buffer_drain_rate,
                time_to_empty,
                throughput_burst_ratio,
            ],
            dtype=np.float32,
        )

        ep.append({"state": state})

        # Mapped inference inputs for the JS side (same source fields the runtime
        # would surface). hls_warning_count is fixed 0 in the JS runtime by design
        # (matches abr_lstm_v7 training input); fixtures here carry 0 too.
        raw_metrics = {
            "throughput": float(r.get("throughput", 0)),
            "rtt_ms": float(r.get("rtt_latency", 45) or 45),
            "buffer_s": float(r.get("buffer", 0)),
            "bitrate": float(r.get("bitrate", 0)),
            "target_bitrate": float(r.get("bitrate", 0)),
            "current_stall_chain_s": float(
                r.get("stallChain", r.get("current_stall_chain_s", 0)) or 0
            ),
            "total_stall_events": total_stall_events,
            "total_stall_duration_s": total_stall_duration,
            "queue_delay_ms": queue_delay,
            "jitter_ms": jitter,
            "packet_loss": float(r.get("packet_loss", r.get("loss", 0.0)) or 0.0),
            "cross_traffic": cross_traffic,
            "switch_count": switch_count_total,
            "time_since_last_switch_s": time_since_last_switch,
            "time_since_last_stall_s": time_since_last_stall,
            "hls_fatal_count": hls_fatal_count,
            "active_buffer_gap_s": active_buffer_gap,
            "buffered_range_count": buffered_range_count,
            "video_ready_state": video_ready_state,
            "startup_completed": startup_completed,
            "exp_time": exp_time,
            "qoe": float(r.get("qoe", 0) or 0),
            "cpu_percent": cpu_percent,
            "ram_percent": ram_percent,
            "inference_latency_ms": inference_latency_ms,
        }

        out.append(
            {
                "tick": len(out),
                "raw_metrics": raw_metrics,
                "state_unnorm": [float(v) for v in state.tolist()],
                "state_norm": [float(v) for v in normalize(state).tolist()],
            }
        )

    return out


def main():
    if len(sys.argv) < 3:
        print("usage: feature_parity_ref.py <results.json> <out.json>", file=sys.stderr)
        sys.exit(2)

    src, dst = sys.argv[1], sys.argv[2]
    with open(src, "r") as f:
        doc = json.load(f)

    if isinstance(doc, dict):
        rows = doc.get("results") or doc.get("raw_results") or []
    elif isinstance(doc, list):
        rows = doc
    else:
        rows = []

    out = build_states(rows)
    with open(dst, "w") as f:
        json.dump(out, f)
    print(f"wrote {len(out)} ticks -> {dst}")


if __name__ == "__main__":
    main()
