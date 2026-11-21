import math
import numpy as np

MIN_BITRATE = 200.0
MAX_BITRATE = 16000.0
# Canonical QoE objective name — must match backend/experiments/qoe.js.
# Settled to one honest name (multiplicative-survival standard); v6/v7/v8 remain
# backward-compatible aliases on the JS side.
QOE_OBJECTIVE_VERSION = "qoe_0_100_v9_survival"


def bitrate_quality_score(bitrate):

    safe_bitrate = float(
        np.clip(
            bitrate,
            MIN_BITRATE,
            MAX_BITRATE
        )
    )

    log_quality = (
        math.log2(
            1.0 + safe_bitrate / MIN_BITRATE
        ) /
        math.log2(
            1.0 + MAX_BITRATE / MIN_BITRATE
        )
    )

    linear_quality = np.clip(
        (
            safe_bitrate -
            MIN_BITRATE
        ) /
        (
            MAX_BITRATE -
            MIN_BITRATE
        ),
        0.0,
        1.0
    )

    return float(
        np.clip(
            (safe_bitrate / MAX_BITRATE) ** 0.30,
            0.0,
            1.0
        )
    )


def compute_qoe(
    bitrate,
    prev_bitrate,
    throughput,
    buffer,
    rtt,
    stall_time,
    tp_delta=0,
    buffer_delta=0,
    rtt_delta=0
):

    bitrate = max(
        1.0,
        float(bitrate)
    )

    prev_bitrate = max(
        1.0,
        float(prev_bitrate)
    )

    throughput = max(
        1.0,
        float(throughput)
    )

    buffer = max(
        0.0,
        float(buffer)
    )

    rtt = max(
        0.0,
        float(rtt)
    )

    stall_time = max(
        0.0,
        float(stall_time)
    )

    quality_score = bitrate_quality_score(
        bitrate
    )

    switch_ratio = min(
        1.0,
        abs(
            bitrate - prev_bitrate
        ) / MAX_BITRATE
    )

    smoothness_score = 1.0 - switch_ratio

    pressure = (
        bitrate /
        max(
            throughput,
            300.0
        )
    )

    sustainability_score = 1.0

    if pressure > 1.0:
        sustainability_score = max(
            0.0,
            1.0 -
            ((pressure - 1.0) ** 1.75) * 1.35
        )

    elif pressure < 0.45:
        sustainability_score = np.clip(
            0.75 + (pressure / 0.45) * 0.25,
            0.0,
            1.0
        )

    else:
        sustainability_score = min(
            1.0,
            sustainability_score
        )

    if buffer < 1.0:
        buffer_score = buffer * 0.05

    elif buffer < 3.0:
        buffer_score = (
            0.05 +
            ((buffer - 1.0) / 2.0) * 0.35
        )

    elif buffer < 8.0:
        buffer_score = (
            0.40 +
            ((buffer - 3.0) / 5.0) * 0.50
        )

    else:
        buffer_score = 1.0

    latency_score = 1.0

    if rtt > 80.0:
        latency_score = max(
            0.0,
            1.0 -
            min(
                1.0,
                (rtt - 80.0) / 700.0
            ) * 0.70
        )

    # v8 per-step QoE: continuous and monotone. The hard post-hoc ceilings
    # (min(qoe, 36/68) for low bitrate and min(qoe, 25/45/58) for
    # low-buffer-under-pressure) are removed because they made the objective
    # discontinuous and unpredictable. Low bitrate is already scored low by the
    # perceptual quality term and risky states are scored down continuously by
    # the sustainability and buffer terms. The quality weight is raised so low
    # bitrate still lands near the old cap, keeping training incentives stable.
    # This must stay identical to computeQoE in backend/experiments/qoe.js.
    qoe = (
        quality_score * 0.70 +
        sustainability_score * 0.16 +
        buffer_score * 0.06 +
        smoothness_score * 0.04 +
        latency_score * 0.04
    )

    qoe = float(
        np.clip(
            qoe * 100.0,
            0.0,
            100.0
        )
    )

    qoe = max(
        0.0,
        qoe -
        (switch_ratio ** 0.85) * 30.0
    )

    if stall_time > 0.05:
        # v8.1 per-step stall penalty: graduated so brief network blips do not
        # trigger the same flat punishment as a genuine 1–3 s stall.  The old
        # formula had a flat 10-pt floor that made upgrading to a high rung look
        # ~20 pts worse than staying at 707 even for a 0.1 s blip, reinforcing
        # over-conservative behaviour during training.  This version:
        #   0.1 s blip  →  small penalty (~6 pts), still near original QoE
        #   1.0 s stall →  moderate penalty (~15 pts + decay); drops below 707
        #   3.0 s stall →  large penalty (≥25 pts + decay); near floor
        # Rule: this must be kept in sync with the explanation in qoe.js for
        # per-step stall handling; the SESSION formula in qoe.js is separate.
        stall_sample_penalty = (
            5.0 +
            min(
                25.0,
                stall_time * 10.0
            )
        )

        qoe = max(
            3.0,
            qoe *
            math.exp(-0.45 * stall_time) -
            stall_sample_penalty
        )

    return float(
        round(qoe, 2)
    )
