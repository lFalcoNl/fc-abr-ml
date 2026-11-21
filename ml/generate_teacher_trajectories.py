#!/usr/bin/env python3
"""Generate training-only expert trajectories for QoE-aware ABR learning.

These files are intentionally compatible with dataset_builder.py result JSONs,
but they are NOT benchmark results. They are offline teacher trajectories used
to enrich decision-quality training targets without copying throughput/buffer
baseline choices.
"""

import argparse
import hashlib
import json
import math
import os
from datetime import datetime, timezone
from pathlib import Path

BITRATES = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
# Semantic rung anchors on the 8-rung 144p->4K ladder. The teacher policies were
# authored for a 4-rung ladder where index 1 was the "moderate" rung (~1390 kbps)
# and index 2 the "high quality" rung (~3937 kbps). On the 8-rung ladder these
# anchors map to index 3 (1500 kbps / 480p) and index 5 (6000 kbps / 1080p);
# floor (index 0) and top (index -1) are unchanged. The candidate set, the
# index-based climb caps (current_idx + 1/2), BITRATES.index(), and max(BITRATES)
# all operate over the full 8-rung array unchanged.
RUNG_MODERATE = 3
RUNG_HIGH = 5
# Calibrated QoE objective name — must match ml/shared/qoe.py and
# backend/experiments/qoe.js. (Audit C FIX-A: teacher trajectories are now scored
# under the same multiplicative-survival power-law metric used at runtime.)
QOE_OBJECTIVE_VERSION = "qoe_0_100_v9_survival"
# Audit C FIX-A: match the deployed testbed physics.
#   SEGMENT_DURATION_S 1.0 -> 4.0   (frontend serves 4 s segments)
# 2026-06-15 UNIFIED BUFFER CEILING = 15 s everywhere (player state.js
# hlsTargetBufferS/hlsMaxBufferS/maxForwardBufferS, this teacher MAX_BUFFER_S,
# dataset_builder HLS_BUFFER_CAP_S + feature clip, advancedPolicy.js clip, and
# the buffer_s/future_buffer_s feature SCALE). Previously these disagreed (scale
# 8, clip 15, sim 24, player 20/24), so the model normalized/trained/deployed in
# three different buffer regimes. One ceiling = train==infer for buffer.
SEGMENT_DURATION_S = 4.0
MAX_BUFFER_S = 15.0
INITIAL_BUFFER_S = 6.0
# Player forward-buffer target (frontend/public/js/core/state.js hlsTargetBufferS=15).
# hls.js fetches segments back-to-back until the forward buffer reaches this, then
# idles one-segment-per-cycle to hold it there, only draining when a segment's
# download outruns the segment duration (a genuine throughput drop).
HLS_TARGET_BUFFER_S = 15.0


def advance_buffer(buffer_s, download_time):
    """Advance the forward buffer one decision cycle, modelling HLS fetch-ahead.

    Models hls.js faithfully against the unified 15 s ceiling: when the link
    sustains the chosen bitrate (download_time < segment), spare wall-time
    fetches further segments back-to-back toward the 15 s target, then idles to
    hold it there; a genuine throughput drop (download_time >= segment) drains
    it. This keeps the teacher's recorded buffer_s in the same 0-15 s band the
    deployed player runs and the feature clip/scale use.
    """
    nxt = max(0.0, buffer_s - download_time) + SEGMENT_DURATION_S
    if download_time >= SEGMENT_DURATION_S:
        return max(0.0, min(nxt, MAX_BUFFER_S))            # genuine drop -> buffer drains
    if buffer_s >= HLS_TARGET_BUFFER_S:
        return max(0.0, min(buffer_s, MAX_BUFFER_S))       # at target -> idle-hold (no net growth)
    spare = SEGMENT_DURATION_S - download_time              # below target + sustaining -> fetch ahead
    ahead = (spare / max(download_time, 0.05)) * SEGMENT_DURATION_S
    return max(0.0, min(HLS_TARGET_BUFFER_S, nxt + ahead))


TEACHER_POLICIES = [
    "safe_max_qoe",
    "recovery_aware",
    "stall_avoidance",
    "oscillation_penalty",
    "oracle_lookahead",
    "high_capacity_climb",
    "safe_probe_climb",
    "latency_queue_guard",
    "fake_recovery_guard",
    "prefade_buffer_builder",
    "deep_reserve_recovery",
    "queue_recovery_utilization",
    "clean_easy_top_hold",
    "sustained_recovery_upgrade",
    "buffer_backed_quality_probe",
    "recovery_quality_climb",
    "clean_capacity_quality_hold",
    "stall_safe_quality_spend",
    "moderate_reserve_quality_spend",
    "high_recovery_quality_spend",
    "recovery_high_quality_hold",
]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_trace(path):
    with open(path, "r") as f:
        doc = json.load(f)
    samples = doc.get("data") or doc.get("samples") or []
    if not samples:
        raise ValueError(f"Trace has no samples: {path}")
    return doc, samples


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def bitrate_quality_score(bitrate):
    # Audit C FIX-A: calibrated power-law quality, identical to
    # ml/shared/qoe.py::bitrate_quality_score and computeQoE in
    # backend/experiments/qoe.js. Quality = (bitrate / MAX_BITRATE) ** 0.30.
    safe_bitrate = clamp(float(bitrate), BITRATES[0], BITRATES[-1])
    return clamp((safe_bitrate / BITRATES[-1]) ** 0.30, 0.0, 1.0)


def compute_qoe(
    bitrate,
    prev_bitrate,
    throughput,
    buffer,
    rtt,
    stall_time,
    tp_delta=0.0,
    buffer_delta=0.0,
    rtt_delta=0.0,
):
    # Audit C FIX-A: dependency-free mirror of the CALIBRATED ml/shared/qoe.py
    # (v9 multiplicative-survival standard). The previous body was the retired v7
    # log+linear blend with hard ceilings (min 36/68 / min 25/45/58); those are
    # removed here so teacher reward uses the same curve as the deployed metric.
    # Weights, stall decay (exp(-0.45), 5 + min(25, ...)) and the no-ceiling
    # behaviour are kept byte-for-byte in step with qoe.py / qoe.js.
    bitrate = max(1.0, float(bitrate))
    prev_bitrate = max(1.0, float(prev_bitrate))
    throughput = max(1.0, float(throughput))
    buffer = max(0.0, float(buffer))
    rtt = max(0.0, float(rtt))
    stall_time = max(0.0, float(stall_time))
    quality_score = bitrate_quality_score(bitrate)
    switch_ratio = min(1.0, abs(bitrate - prev_bitrate) / BITRATES[-1])
    smoothness_score = 1.0 - switch_ratio
    pressure = bitrate / max(throughput, 300.0)
    if pressure > 1.0:
        sustainability_score = max(
            0.0,
            1.0 - ((pressure - 1.0) ** 1.75) * 1.35
        )
    elif pressure < 0.45:
        sustainability_score = clamp(0.75 + (pressure / 0.45) * 0.25, 0.0, 1.0)
    else:
        sustainability_score = 1.0
    if buffer < 1.0:
        buffer_score = buffer * 0.05
    elif buffer < 3.0:
        buffer_score = 0.05 + ((buffer - 1.0) / 2.0) * 0.35
    elif buffer < 8.0:
        buffer_score = 0.40 + ((buffer - 3.0) / 5.0) * 0.50
    else:
        buffer_score = 1.0
    latency_score = 1.0
    if rtt > 80.0:
        latency_score = max(
            0.0,
            1.0 - min(1.0, (rtt - 80.0) / 700.0) * 0.70
        )
    qoe = (
        quality_score * 0.70 +
        sustainability_score * 0.16 +
        buffer_score * 0.06 +
        smoothness_score * 0.04 +
        latency_score * 0.04
    )
    qoe = clamp(qoe * 100.0, 0.0, 100.0)
    qoe = max(0.0, qoe - (switch_ratio ** 0.85) * 30.0)
    if stall_time > 0.05:
        # 2026-06-14 SESSION-AMORTIZED stall cost (smart-stall retrain). The old
        # per-decision penalty (qoe*exp(-0.45*Δ) - up to 30 pts) treated ANY stall
        # as catastrophic and made the teacher run flat-low / under-utilize. The
        # deployed v9 metric amortizes a stall over the whole session
        # (stallSurvival = exp(-8*rebufRatio)*exp(-0.04*stallCount), rebufRatio =
        # Δ/Tsession), so one short segment-stall costs only ~12-16% of quality —
        # a SMART stall is taken when the quality gain nets positive QoE. Long
        # stalls (>4 s) keep an extra escalating penalty so CATASTROPHIC / repeated
        # rebuffering stays strongly QoE-negative (suppressing chase-loops), and
        # multiple segment-stalls still compound (each charges its own cost).
        T_SESS = 120.0
        surv = math.exp(-8.0 * stall_time / T_SESS) * math.exp(-0.04)
        qoe = qoe * surv
        # escalating penalty for stalls beyond ~2.5 s (2026-06-14 balance pass):
        # the smart-stall oracle was over-reaching into a 3 s stall on the
        # sudden-congestion trace (competing_video_call, -43.7%); a stall > ~2.5 s
        # is net-QoE-negative, so penalize it harder/earlier to suppress it while
        # leaving the cheap sub-2 s smart stalls (e.g. stadium) intact.
        if stall_time > 2.5:
            qoe -= (stall_time - 2.5) * 8.0
        qoe = max(3.0, qoe)
    return float(round(qoe, 2))


def mean(xs, default=0.0):
    return sum(xs) / len(xs) if xs else default


def harmonic_mean(xs, default=1.0):
    xs = [max(1.0, float(x)) for x in xs if x is not None]
    if not xs:
        return default
    return len(xs) / sum(1.0 / x for x in xs)


def std(xs):
    if len(xs) < 2:
        return 0.0
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs))


def sample_value(sample, *names, default=0.0):
    for name in names:
        if name in sample and sample[name] is not None:
            return float(sample[name])
    return float(default)


def sample_bw(sample):
    return sample_value(sample, "bw", "bandwidth", "throughput", default=1000.0)


def sample_rtt(sample):
    return sample_value(sample, "rtt", "latency", "rtt_ms", "latency_ms", default=50.0)


def sample_queue(sample):
    return sample_value(sample, "queue_delay", "queueDelay", "queue_delay_ms", default=0.0)


def sample_jitter(sample):
    return sample_value(sample, "jitter", "jitter_ms", default=0.0)


def sample_loss(sample):
    loss = sample_value(sample, "packet_loss", "loss", default=0.0)
    return loss / 100.0 if loss > 1.0 else loss


def sample_cross_traffic(sample):
    return clamp(sample_value(sample, "cross_traffic", "crossTraffic", default=0.0), 0.0, 1.0)


def effective_bw(sample):
    bw = sample_bw(sample)
    queue = sample_queue(sample)
    jitter = sample_jitter(sample)
    loss = sample_loss(sample)
    cross_traffic = sample_cross_traffic(sample)
    rtt = sample_rtt(sample)
    queue_factor = 1.0 - clamp(queue / 620.0, 0.0, 0.62)
    jitter_factor = 1.0 - clamp(jitter / 620.0, 0.0, 0.34)
    loss_factor = 1.0 - clamp(loss * 8.0, 0.0, 0.72)
    cross_factor = 1.0 - clamp(cross_traffic * 0.36, 0.0, 0.38)
    rtt_factor = 1.0 - clamp((rtt - 240.0) / 1600.0, 0.0, 0.16)
    return max(60.0, bw * queue_factor * jitter_factor * loss_factor * cross_factor * rtt_factor)


def effective_rtt(sample):
    return (
        sample_rtt(sample) +
        sample_queue(sample) +
        sample_value(sample, "jitter", default=0.0) * 0.35 +
        sample_loss(sample) * 850.0
    )


def network_stats(history, samples, idx):
    window = history[-8:]
    bws = [r["throughput"] for r in window] or [
        sample_bw(samples[max(0, idx - 1)])
    ]
    rtts = [r["rtt_latency"] for r in window] or [
        sample_rtt(samples[max(0, idx - 1)])
    ]
    buffers = [r["buffer"] for r in window] or [INITIAL_BUFFER_S]
    queues = [r.get("queue_delay_ms", 0.0) for r in window] or [
        sample_queue(samples[max(0, idx - 1)])
    ]
    cross_traffic_values = [
        float(r.get("cross_traffic", 0.0) or 0.0)
        for r in window
    ] or [
        sample_value(
            samples[max(0, idx - 1)],
            "cross_traffic",
            default=0.0
        )
    ]
    recent_stall = any(
        r.get("stallDuration", 0.0) >
        (history[-2].get("stallDuration", 0.0) if len(history) > 1 else 0.0)
        for r in history[-4:]
    )
    bw_mean = mean(bws, sample_bw(samples[idx]))
    bw_std = std(bws)
    bw_cv = bw_std / max(bw_mean, 1.0)
    bw_harm = harmonic_mean(bws, bw_mean)
    rtt_trend = (mean(rtts[-3:], rtts[-1]) - mean(rtts[:3], rtts[0])) if len(rtts) >= 4 else 0.0
    queue_trend = (mean(queues[-3:], queues[-1]) - mean(queues[:3], queues[0])) if len(queues) >= 4 else 0.0
    buffer_trend = (buffers[-1] - buffers[0]) if len(buffers) >= 2 else 0.0
    recent_min_bw = min(bws)
    recent_max_bw = max(bws)
    # LOOKAHEAD (teacher-only): scan the next few samples for an INCOMING deep
    # dropout the reactive window cannot see. This is the genuine structural
    # signal the deployed model approximates via its causal predictor head — it
    # lets the teacher PRE-BUFFER before a fade (drop minimally and EARLY, build
    # reserve) instead of holding high into a sudden dropout and stalling. It is
    # NOT used at runtime (the deployed policy is causal); it only shapes the
    # training target so the model learns the pre-buffer behaviour.
    _ref_bw = max(bw_harm, recent_min_bw, 1.0)
    incoming_fade = 0.0
    ticks_to_fade = 99
    for _k in range(1, 6):
        if idx + _k >= len(samples):
            break
        _fb = effective_bw(samples[idx + _k])
        if _fb < _ref_bw * 0.55:
            _depth = clamp(1.0 - _fb / _ref_bw, 0.0, 1.0)
            if _depth > incoming_fade:
                incoming_fade = _depth
                ticks_to_fade = _k
    deep_drop = recent_min_bw < recent_max_bw * 0.48
    fake_recovery = (
        deep_drop and
        bws[-1] > recent_min_bw * 1.8 and
        (bw_cv > 0.32 or rtt_trend > 35 or queue_trend > 35)
    )
    fade_risk = clamp(
        bw_cv * 1.5 +
        (0.22 if deep_drop else 0.0) +
        clamp(rtt_trend / 220.0, 0.0, 0.30) +
        clamp(queue_trend / 220.0, 0.0, 0.30),
        0.0,
        1.0
    )
    queue_pressure = clamp(
        sample_queue(samples[idx]) / 380.0 +
        max(0.0, sample_rtt(samples[idx]) - 120.0) / 620.0 +
        max(0.0, queue_trend) / 320.0,
        0.0,
        1.0
    )
    cross_traffic = clamp(
        mean(cross_traffic_values, 0.0) / 4200.0,
        0.0,
        1.0
    )
    recovery_confidence = clamp(
        (bws[-1] / max(bw_harm, 1.0) - 0.85) * 0.7 +
        max(0.0, -rtt_trend) / 160.0 +
        max(0.0, buffer_trend) / 5.0 -
        (0.35 if fake_recovery else 0.0),
        0.0,
        1.0
    )
    # 2026-06-14 buffer-aware capacity (ride fades on a deep buffer). The harmonic
    # mean is dominated by the fade-minimum, so during a fade it crashes and the
    # teacher dives — whereas a deep buffer can absorb a short shortfall, which is
    # exactly how reactive EWMA (exp-smoothed, less min-dominated) holds a stable
    # mid rung at 0 stalls. As the CURRENT buffer fills past 8 s, blend the
    # conservative harmonic estimate toward the (less min-dominated) arithmetic
    # mean, so the teacher holds quality through short fades instead of diving to
    # the harmonic floor. The download-model stall check (estimated_rebuffer) still
    # guards every candidate, so this never bets into a real stall.
    cur_buffer = buffers[-1] if buffers else INITIAL_BUFFER_S
    # Only bet on the buffer when NO fade/dropout is foreshadowed. A deep buffer
    # absorbs a GRADUAL fade (tunnel/docsis) but NOT a SUDDEN deep dropout
    # (starlink jitter / competing-flow collapse) — over-holding into those
    # over-stalled them in the prior reteach (ML stalls 0->20%). Gate the
    # relaxation by (1 - fade_risk*1.6): hold the smoothed mean on stable links,
    # fall back to the conservative harmonic estimate the instant a fade is
    # likely. Keeps the anti-floor-camping gain without over-stalling dropouts.
    buf_relax = clamp((cur_buffer - 8.0) / 16.0, 0.0, 1.0) * clamp(1.0 - fade_risk * 0.6, 0.0, 1.0)
    cap_conservative = min(bw_harm * 0.92, bw_mean * (0.84 if bw_cv > 0.25 else 0.96))
    cap_relaxed = bw_mean * 0.95
    safe_capacity = cap_conservative * (1.0 - buf_relax) + cap_relaxed * buf_relax
    safe_capacity *= (1.0 - queue_pressure * 0.25)
    safe_capacity *= (1.0 - fade_risk * 0.18)
    stable_high_capacity = (
        safe_capacity > BITRATES[RUNG_HIGH] * 1.18 and
        bw_cv < 0.18 and
        queue_pressure < 0.25 and
        fade_risk < 0.25 and
        not recent_stall
    )
    stable_max_capacity = (
        safe_capacity > BITRATES[-1] * 1.16 and
        bw_cv < 0.13 and
        queue_pressure < 0.18 and
        fade_risk < 0.18 and
        not recent_stall
    )
    recent_good_capacity = 0
    for bw, rtt, queue in zip(bws[-5:], rtts[-5:], queues[-5:]):
        if (
            bw > BITRATES[RUNG_MODERATE] * 1.22 and
            rtt < 460.0 and
            queue < 260.0
        ):
            recent_good_capacity += 1
    sustained_recovery = (
        len(bws) >= 5 and
        recent_good_capacity >= 4 and
        buffer_trend >= -0.75 and
        rtt_trend < 35.0 and
        queue_trend < 28.0 and
        bw_cv < 0.46 and
        queue_pressure < 0.62 and
        not fake_recovery and
        not recent_stall
    )
    sustained_high_recovery = (
        sustained_recovery and
        safe_capacity > BITRATES[RUNG_HIGH] * 1.05 and
        bw_cv < 0.38 and
        queue_pressure < 0.50 and
        fade_risk < 0.62
    )
    return {
        "bw_mean": bw_mean,
        "bw_harm": bw_harm,
        "bw_cv": bw_cv,
        "safe_capacity": max(120.0, safe_capacity),
        "rtt_trend": rtt_trend,
        "queue_trend": queue_trend,
        "buffer_trend": buffer_trend,
        "recent_stall": recent_stall,
        "fade_risk": fade_risk,
        "fake_recovery": fake_recovery,
        "incoming_fade": incoming_fade,
        "ticks_to_fade": ticks_to_fade,
        "queue_pressure": queue_pressure,
        "cross_traffic": cross_traffic,
        "recovery_confidence": recovery_confidence,
        "stable_high_capacity": stable_high_capacity,
        "stable_max_capacity": stable_max_capacity,
        "sustained_recovery": sustained_recovery,
        "sustained_high_recovery": sustained_high_recovery,
    }


def candidate_qoe_score(
    bitrate,
    prev_bitrate,
    buffer_s,
    sample,
    stats,
    policy_name,
):
    bw = effective_bw(sample)
    rtt = sample_rtt(sample)
    pressure = bitrate / max(stats["safe_capacity"], 120.0)
    # Audit C FIX-A: standard segment-download buffer model (matches
    # ml/dataset_builder.py rollout sim and the deployed player). One segment is
    # SEGMENT_DURATION_S of content; downloading it costs `download_time` wall
    # seconds; the buffer drains by that and then gains one segment of content.
    download_time = SEGMENT_DURATION_S * bitrate / max(bw, 120.0) + rtt / 1000.0
    estimated_rebuffer = max(0.0, download_time - buffer_s)
    buffer_after = advance_buffer(buffer_s, download_time)
    # 2026-06-14 buffer-aware stall risk (anti floor-camping). The heuristic
    # fade/queue/fake terms were buffer-BLIND: they fired on fade traces even
    # with a deep buffer, forcing the teacher to preemptively floor-dive (49-56%
    # of fade-trace ticks at <=400 kbps, worse than reactive EWMA which holds a
    # stable mid rung at ~0% floor). A 24 s buffer EXISTS to ride short fades.
    # Gate the predictive terms by a buffer-deficit factor so they vanish once
    # the buffer is deep enough to absorb the window; the ACTUAL buffer-aware
    # download model (estimated_rebuffer, fed to compute_qoe below) still
    # penalizes any genuine stall, so this never trades quality for a real stall.
    buffer_deficit = clamp((10.0 - buffer_s) / 10.0, 0.0, 1.0)  # 1 empty -> 0 at >=10s
    stall_risk = clamp(
        (pressure - 0.78) * 1.1 +
        max(0.0, 3.2 - buffer_s) * 0.18 +
        (
            stats["fade_risk"] * 0.35 +
            stats["queue_pressure"] * 0.28 +
            (0.22 if stats["fake_recovery"] else 0.0)
        ) * buffer_deficit,
        0.0,
        1.0
    )
    qoe = compute_qoe(
        bitrate=bitrate,
        prev_bitrate=prev_bitrate,
        throughput=max(stats["safe_capacity"], 1.0),
        buffer=buffer_after,
        rtt=rtt,
        stall_time=estimated_rebuffer,
        tp_delta=0.0,
        buffer_delta=buffer_after - buffer_s,
        rtt_delta=stats["rtt_trend"],
    )
    switch_penalty = abs(bitrate - prev_bitrate) / max(BITRATES)
    # 2026-06-14 smart-stall retrain: the heuristic stall_risk penalty is cut
    # 42 -> 12. compute_qoe above now prices the ACTUAL (session-amortized)
    # estimated rebuffer, so the heavy heuristic term was double-counting and
    # was the main driver of the flat-low under-utilization. A residual *12 keeps
    # the predictive precursor caution (step down EARLY when a cliff is genuinely
    # foreshadowed) without vetoing net-QoE-positive aggressive rungs.
    qoe -= stall_risk * 12.0
    # queue-pressure caution strengthened (2026-06-14 balance pass): the
    # self-congestion trace (competing_video_call) is distinguished by RISING
    # queue delay — back off there (where running high stalls) without dulling the
    # aggression on low-queue precursor traces like stadium. Threshold 0.70->0.58,
    # weight 18->32.
    qoe -= stats["queue_pressure"] * max(0.0, pressure - 0.58) * 32.0
    qoe -= stats["fade_risk"] * max(0.0, pressure - 0.62) * 18.0
    qoe -= switch_penalty * (7.0 if policy_name != "oscillation_penalty" else 15.0)
    # 2026-06-14 ANTI-FARMING (utilization floor). The win must come from peak
    # quality + predictive stall-avoidance, NOT from camping at the lowest rung.
    # When the buffer is healthy AND the candidate rung would NOT cause a stall
    # (estimated_rebuffer ~ 0, so a higher rung is genuinely deliverable),
    # penalize sitting well below the safely-sustainable capacity. This forbids
    # QoE-farming by under-utilization while never pushing into a real stall
    # (the gate requires estimated_rebuffer ~ 0).
    # 2026-06-14 smart-stall retrain: MORE AGGRESSIVE utilization. Target raised
    # 0.60 -> 0.80 of safe capacity and the penalty strengthened, so the teacher
    # is pushed to run the highest causally-sustainable rung (buffer healthy AND
    # this rung does not stall) instead of leaving quality on the table.
    if buffer_s >= 5.0 and estimated_rebuffer <= 0.15:
        sustainable = stats["safe_capacity"]
        target = sustainable * 0.80  # push toward the safe-capacity max
        if bitrate < target:
            qoe -= min(22.0, (target - bitrate) / max(sustainable, 1.0) * 34.0)
    # 2026-06-14 PRE-FADE BUFFER BUILDING (lookahead structural advantage). When
    # a deep dropout is foreseen within a few segments and the buffer is not yet
    # deep enough to bridge it, build reserve NOW (a modest rung that GROWS the
    # buffer) instead of holding a high rung into the dropout and stalling — the
    # exact behaviour reactive EWMA/BOLA cannot do. The drop is MINIMAL (toward a
    # bridging reserve, never the floor), so it is foresight, not farming; the
    # deployed model learns it from its causal predictor head.
    incoming = stats.get("incoming_fade", 0.0)
    if incoming > 0.45 and stats.get("ticks_to_fade", 99) <= 4:
        bridge_target = clamp(8.0 + incoming * 10.0, 8.0, 18.0)  # deeper fade -> deeper reserve
        if buffer_s < bridge_target:
            qoe -= incoming * max(0.0, bitrate - BITRATES[RUNG_MODERATE]) / max(BITRATES) * 26.0
            if buffer_after > buffer_s:
                qoe += min(10.0, (buffer_after - buffer_s) * 5.0)
    if policy_name == "safe_max_qoe" and buffer_s >= 5.8 and pressure <= 0.72:
        qoe += min(8.0, math.log2(1.0 + bitrate / BITRATES[0]) * 2.2)
    if policy_name == "high_capacity_climb":
        if stats["stable_high_capacity"] and buffer_s >= 6.0:
            qoe += min(16.0, math.log2(1.0 + bitrate / BITRATES[0]) * 4.4)
            if pressure < 0.55 and bitrate < BITRATES[RUNG_HIGH]:
                qoe -= 8.0
        if stats["stable_max_capacity"] and buffer_s >= 6.8:
            qoe += min(10.0, bitrate / BITRATES[-1] * 10.0)
    if policy_name == "clean_easy_top_hold":
        if stats["stable_max_capacity"] and buffer_s >= 6.0 and pressure < 0.64:
            qoe += min(24.0, bitrate / BITRATES[-1] * 24.0)
            if bitrate < BITRATES[-1]:
                qoe -= 10.0 * (1.0 - bitrate / BITRATES[-1])
        elif bitrate >= BITRATES[RUNG_HIGH] and not stats["stable_high_capacity"]:
            qoe -= 12.0
    if policy_name == "safe_probe_climb":
        current_idx = BITRATES.index(prev_bitrate)
        target_idx = min(len(BITRATES) - 1, current_idx + 1)
        if (
            stats["stable_high_capacity"] and
            buffer_s >= 5.5 and
            bitrate == BITRATES[target_idx]
        ):
            qoe += 14.0
        if bitrate > BITRATES[target_idx]:
            qoe -= 18.0
    if policy_name == "latency_queue_guard":
        qoe -= stats["queue_pressure"] * max(0.0, pressure - 0.45) * 34.0
        qoe -= max(0.0, stats["queue_trend"]) / 180.0 * max(0.0, pressure - 0.50) * 12.0
        if stats["queue_pressure"] < 0.28 and buffer_s >= 6.0 and pressure < 0.70:
            qoe += min(7.0, bitrate / BITRATES[-1] * 7.0)
    if policy_name == "queue_recovery_utilization":
        if (
            buffer_s >= 6.5 and
            stats["queue_pressure"] < 0.78 and
            stats["queue_trend"] < 18.0 and
            pressure < 0.88 and
            buffer_after >= 4.4
        ):
            qoe += min(13.0, math.log2(1.0 + bitrate / BITRATES[0]) * 3.8)
            if bitrate <= BITRATES[0] and stats["safe_capacity"] > BITRATES[RUNG_MODERATE] * 1.18:
                qoe -= 8.0
            if bitrate >= BITRATES[RUNG_HIGH] and stats["queue_pressure"] > 0.52:
                qoe -= 10.0
        if stats["queue_pressure"] > 0.88 or stats["queue_trend"] > 42.0:
            qoe -= max(0.0, pressure - 0.50) * 28.0
        reserve_moderate_safe = (
            buffer_s >= 6.2 and
            buffer_after >= 4.0 and
            pressure < 1.08 and
            stats["safe_capacity"] > BITRATES[RUNG_MODERATE] * 0.84 and
            stats["queue_pressure"] < 0.90 and
            stats["cross_traffic"] < 0.58 and
            stats["queue_trend"] < 34.0 and
            stats["fade_risk"] < 0.86
        )
        if reserve_moderate_safe:
            if bitrate == BITRATES[RUNG_MODERATE]:
                qoe += 16.0
            elif bitrate <= BITRATES[0]:
                qoe -= 15.0
            elif bitrate >= BITRATES[RUNG_HIGH] and stats["queue_pressure"] > 0.44:
                qoe -= 9.0
    if policy_name == "sustained_recovery_upgrade":
        moderate_safe = (
            stats["sustained_recovery"] and
            buffer_s >= 6.5 and
            buffer_after >= 4.8 and
            pressure < 0.92 and
            stats["queue_pressure"] < 0.62 and
            stats["fade_risk"] < 0.70
        )
        reserve_moderate_safe = (
            buffer_s >= 6.3 and
            buffer_after >= 4.0 and
            pressure < 1.10 and
            stats["safe_capacity"] > BITRATES[RUNG_MODERATE] * 0.86 and
            stats["queue_pressure"] < 0.88 and
            stats["cross_traffic"] < 0.58 and
            stats["fade_risk"] < 0.84 and
            not stats["fake_recovery"]
        )
        high_safe = (
            stats["sustained_high_recovery"] and
            buffer_s >= 6.6 and
            buffer_after >= 4.5 and
            pressure < 0.96 and
            stats["queue_pressure"] < 0.52 and
            stats["fade_risk"] < 0.60
        )
        if moderate_safe or reserve_moderate_safe:
            if bitrate == BITRATES[RUNG_MODERATE]:
                qoe += 18.0
            elif bitrate == BITRATES[RUNG_HIGH] and high_safe:
                qoe += 17.0
            elif bitrate <= BITRATES[0]:
                qoe -= 16.0
            elif bitrate > BITRATES[RUNG_HIGH] and not stats["stable_max_capacity"]:
                qoe -= 12.0
        if high_safe:
            if bitrate == BITRATES[RUNG_HIGH]:
                qoe += 18.0
            elif bitrate <= BITRATES[RUNG_MODERATE]:
                qoe -= 9.0
        if stats["fake_recovery"] or stats["queue_trend"] > 32.0 or stats["rtt_trend"] > 42.0:
            if bitrate > prev_bitrate:
                qoe -= 30.0
            if bitrate <= prev_bitrate and buffer_after >= 3.5:
                qoe += 5.0
    if policy_name == "buffer_backed_quality_probe":
        moderate_safe = (
            buffer_s >= 6.3 and
            buffer_after >= 4.2 and
            pressure < 1.08 and
            stats["safe_capacity"] > BITRATES[RUNG_MODERATE] * 0.88 and
            stats["queue_pressure"] < 0.84 and
            stats["cross_traffic"] < 0.66 and
            stats["fade_risk"] < 0.82 and
            not stats["fake_recovery"]
        )
        high_safe = (
            moderate_safe and
            buffer_s >= 6.8 and
            buffer_after >= 4.5 and
            stats["safe_capacity"] > BITRATES[RUNG_HIGH] * 0.96 and
            pressure < 1.02 and
            stats["queue_pressure"] < 0.50 and
            stats["fade_risk"] < 0.58
        )
        if moderate_safe:
            if bitrate == BITRATES[RUNG_MODERATE]:
                qoe += 22.0
            elif bitrate <= BITRATES[0]:
                qoe -= 22.0
            if high_safe:
                if bitrate == BITRATES[RUNG_HIGH]:
                    qoe += 15.0
                elif bitrate <= BITRATES[RUNG_MODERATE]:
                    qoe -= 7.0
            elif bitrate >= BITRATES[RUNG_HIGH]:
                qoe -= 8.0
    if policy_name == "recovery_quality_climb":
        real_recovery = (
            stats["sustained_recovery"] and
            stats["recovery_confidence"] > 0.38 and
            buffer_s >= 6.4 and
            buffer_after >= 4.8 and
            pressure < 0.98 and
            stats["queue_pressure"] < 0.68 and
            stats["fade_risk"] < 0.72
        )
        high_recovery = (
            real_recovery and
            stats["sustained_high_recovery"] and
            buffer_s >= 6.7 and
            buffer_after >= 4.5 and
            pressure < 0.96
        )
        if real_recovery:
            if bitrate == BITRATES[RUNG_MODERATE]:
                qoe += 20.0
            elif bitrate <= BITRATES[0]:
                qoe -= 20.0
            if high_recovery:
                if bitrate == BITRATES[RUNG_HIGH]:
                    qoe += 18.0
                elif bitrate <= BITRATES[RUNG_MODERATE]:
                    qoe -= 8.0
            elif bitrate >= BITRATES[RUNG_HIGH]:
                qoe -= 7.0
        if stats["fake_recovery"] or stats["queue_trend"] > 38.0:
            if bitrate > prev_bitrate:
                qoe -= 28.0
    if policy_name == "clean_capacity_quality_hold":
        clean_medium_or_better = (
            buffer_s >= 7.2 and
            buffer_after >= 4.3 and
            pressure < 0.84 and
            stats["queue_pressure"] < 0.34 and
            stats["fade_risk"] < 0.34 and
            stats["bw_cv"] < 0.22 and
            not stats["recent_stall"] and
            not stats["fake_recovery"]
        )
        if clean_medium_or_better:
            qoe += min(20.0, bitrate / BITRATES[-1] * 20.0)
            if stats["safe_capacity"] > BITRATES[RUNG_HIGH] * 1.08:
                if bitrate == BITRATES[RUNG_HIGH]:
                    qoe += 16.0
                elif bitrate <= BITRATES[RUNG_MODERATE]:
                    qoe -= 12.0
            elif stats["safe_capacity"] > BITRATES[RUNG_MODERATE] * 1.18:
                if bitrate == BITRATES[RUNG_MODERATE]:
                    qoe += 15.0
                elif bitrate <= BITRATES[0]:
                    qoe -= 14.0
            if bitrate == BITRATES[-1] and not stats["stable_max_capacity"]:
                qoe -= 10.0
    if policy_name == "stall_safe_quality_spend":
        clean_buffer_spend = (
            buffer_s >= 6.8 and
            buffer_after >= 4.4 and
            stats["safe_capacity"] > BITRATES[RUNG_HIGH] * 1.00 and
            pressure < 0.92 and
            stats["queue_pressure"] < 0.34 and
            stats["fade_risk"] < 0.48 and
            stats["bw_cv"] < 0.40 and
            not stats["fake_recovery"] and
            not stats["recent_stall"]
        )
        if clean_buffer_spend:
            if bitrate == BITRATES[RUNG_HIGH]:
                qoe += 24.0
            elif bitrate <= BITRATES[0]:
                qoe -= 20.0
            elif bitrate == BITRATES[RUNG_MODERATE]:
                qoe -= 6.0
            elif bitrate == BITRATES[-1] and not stats["stable_max_capacity"]:
                qoe -= 10.0
    if policy_name == "moderate_reserve_quality_spend":
        moderate_spend_safe = (
            buffer_s >= 6.3 and
            buffer_after >= 4.0 and
            pressure < 1.12 and
            stats["safe_capacity"] > BITRATES[RUNG_MODERATE] * 0.78 and
            stats["queue_pressure"] < 0.92 and
            stats["cross_traffic"] < 0.76 and
            stats["fade_risk"] < 0.92 and
            not stats["recent_stall"]
        )
        if moderate_spend_safe:
            if bitrate == BITRATES[RUNG_MODERATE]:
                qoe += 28.0
            elif bitrate <= BITRATES[0]:
                qoe -= 26.0
            elif bitrate >= BITRATES[RUNG_HIGH] and (
                stats["queue_pressure"] > 0.50 or
                stats["fade_risk"] > 0.58 or
                stats["fake_recovery"]
            ):
                qoe -= 12.0
    if policy_name == "high_recovery_quality_spend":
        high_spend_safe = (
            buffer_s >= 6.8 and
            buffer_after >= 4.4 and
            pressure < 1.04 and
            stats["safe_capacity"] > BITRATES[RUNG_HIGH] * 0.82 and
            stats["queue_pressure"] < 0.56 and
            stats["fade_risk"] < 0.66 and
            stats["bw_cv"] < 0.58 and
            not stats["recent_stall"]
        )
        if high_spend_safe:
            if bitrate == BITRATES[RUNG_HIGH]:
                qoe += 28.0
            elif bitrate <= BITRATES[0]:
                qoe -= 24.0
            elif bitrate == BITRATES[RUNG_MODERATE]:
                qoe -= 7.0
            elif bitrate == BITRATES[-1] and not stats["stable_max_capacity"]:
                qoe -= 12.0
    if policy_name == "recovery_high_quality_hold":
        # Training-only teacher for the publication failure mode: once the
        # player has rebuilt a real reserve and the queue/loss/fade signals are
        # quiet, 3937 should be a positive action-value target rather than an
        # underrepresented rare event. This remains offline supervision; the
        # browser runtime still receives only causal telemetry.
        high_hold_safe = (
            buffer_s >= 6.6 and
            buffer_after >= 4.2 and
            pressure < 1.08 and
            stats["safe_capacity"] > BITRATES[RUNG_HIGH] * 0.74 and
            stats["queue_pressure"] < 0.62 and
            stats["fade_risk"] < 0.70 and
            stats["bw_cv"] < 0.66 and
            stats["cross_traffic"] < 0.48 and
            not stats["recent_stall"]
        )
        if high_hold_safe:
            if bitrate == BITRATES[RUNG_HIGH]:
                qoe += 34.0
            elif bitrate <= BITRATES[0]:
                qoe -= 30.0
            elif bitrate == BITRATES[RUNG_MODERATE]:
                qoe -= 9.0
            elif bitrate == BITRATES[-1] and not stats["stable_max_capacity"]:
                qoe -= 12.0
    if policy_name == "fake_recovery_guard":
        if stats["fake_recovery"] and bitrate > prev_bitrate:
            qoe -= 34.0
        if stats["fake_recovery"] and bitrate <= prev_bitrate and buffer_after >= 3.0:
            qoe += 8.0
        if (
            not stats["fake_recovery"] and
            stats["recovery_confidence"] > 0.68 and
            buffer_s >= 5.5 and
            pressure < 0.82
        ):
            qoe += min(9.0, stats["recovery_confidence"] * 9.0)
    if policy_name == "prefade_buffer_builder":
        if stats["fade_risk"] > 0.48:
            qoe -= max(0.0, pressure - 0.50) * 30.0
            if buffer_after > buffer_s and bitrate <= prev_bitrate:
                qoe += min(9.0, (buffer_after - buffer_s) * 7.0)
            # Audit C FIX-A: under fade risk, keep building a DEEP reserve toward
            # the 24 s cap (was `< 8.0`, the old cap) so the teacher learns to
            # prebuffer before a low-bw window and bridge it from a deep buffer.
            if buffer_s < 16.0 and bitrate > BITRATES[RUNG_MODERATE]:
                qoe -= 10.0
        elif stats["recovery_confidence"] > 0.62 and buffer_s >= 6.0 and pressure < 0.82:
            qoe += min(7.0, bitrate / BITRATES[-1] * 7.0)
    if policy_name == "recovery_aware":
        if stats["fake_recovery"] and bitrate > prev_bitrate:
            qoe -= 22.0
        if stats["recovery_confidence"] > 0.55 and buffer_after >= 5.0:
            qoe += min(7.0, stats["recovery_confidence"] * 8.0)
    if policy_name == "deep_reserve_recovery":
        if (
            buffer_s >= 6.6 and
            buffer_after >= 4.4 and
            pressure < 0.92 and
            stats["queue_pressure"] < 0.82 and
            stats["fade_risk"] < 0.82 and
            not stats["recent_stall"]
        ):
            qoe += min(15.0, math.log2(1.0 + bitrate / BITRATES[0]) * 4.2)
            if bitrate <= BITRATES[0] and stats["safe_capacity"] > BITRATES[RUNG_MODERATE] * 1.15:
                qoe -= 9.0
            if bitrate <= BITRATES[RUNG_MODERATE] and stats["safe_capacity"] > BITRATES[RUNG_HIGH] * 1.02:
                qoe -= 5.0
        if stats["fake_recovery"] and stats["queue_trend"] > 18.0 and bitrate > prev_bitrate:
            qoe -= 20.0
    if policy_name == "stall_avoidance" and buffer_s < 4.0:
        qoe -= max(0.0, pressure - 0.45) * 38.0
    if policy_name == "oscillation_penalty" and bitrate != prev_bitrate:
        qoe -= 8.0
    return qoe, buffer_after, estimated_rebuffer, stall_risk


def oracle_score_candidate(candidate, prev_bitrate, buffer_s, samples, idx):
    total = 0.0
    sim_buffer = buffer_s
    sim_prev = prev_bitrate
    horizon = min(10, len(samples) - idx)
    for offset in range(horizon):
        sample = samples[idx + offset]
        if offset == 0:
            action = candidate
        else:
            # Future control is a conservative safe-max follow-up, not a
            # perfect global optimum. This keeps the teacher useful without
            # making impossible labels.
            future_stats = {
                "safe_capacity": effective_bw(sample) * 0.82,
                "fade_risk": 0.0,
                "fake_recovery": False,
                "queue_pressure": clamp(sample_queue(sample) / 380.0, 0.0, 1.0),
                "rtt_trend": 0.0,
            }
            safe = [b for b in BITRATES if b <= future_stats["safe_capacity"] * 0.92]
            action = max(safe or [BITRATES[0]])
            if sim_buffer < 4.0:
                action = min(action, BITRATES[RUNG_MODERATE])
        # Audit C FIX-A: standard segment-download buffer model (see
        # candidate_qoe_score); consistent at SEGMENT_DURATION_S = 4.0.
        ebw = effective_bw(sample)
        download_time = SEGMENT_DURATION_S * action / max(ebw, 120.0) + effective_rtt(sample) / 1000.0
        stall = max(0.0, download_time - sim_buffer)
        sim_buffer = advance_buffer(sim_buffer, download_time)
        qoe = compute_qoe(
            bitrate=action,
            prev_bitrate=sim_prev,
            throughput=ebw,
            buffer=sim_buffer,
            rtt=effective_rtt(sample),
            stall_time=stall,
        )
        total += (0.88 ** offset) * (qoe - stall * 65.0)
        sim_prev = action
    return total / max(1.0, sum(0.88 ** i for i in range(horizon)))


def choose_action(policy_name, history, samples, idx, buffer_s, prev_bitrate):
    stats = network_stats(history, samples, idx)
    if policy_name == "oracle_lookahead":
        scores = [
            (oracle_score_candidate(b, prev_bitrate, buffer_s, samples, idx), b)
            for b in BITRATES
        ]
        return max(scores)[1], stats
    scores = []
    for b in BITRATES:
        score, _, _, _ = candidate_qoe_score(
            b,
            prev_bitrate,
            buffer_s,
            samples[idx],
            stats,
            policy_name,
        )
        scores.append((score, b))
    best = max(scores)[1]
    if stats["recent_stall"] or buffer_s < 2.5:
        best = min(best, BITRATES[RUNG_MODERATE])
    if (
        stats["queue_pressure"] > 0.72 or
        stats["fade_risk"] > 0.78
    ) and not (
        policy_name in {"deep_reserve_recovery", "queue_recovery_utilization"} and
        buffer_s >= 6.6 and
        stats["queue_trend"] < 18.0 and
        stats["fade_risk"] < 0.88
    ):
        best = min(best, prev_bitrate)
    if best > prev_bitrate:
        current_idx = BITRATES.index(prev_bitrate)
        best_idx = BITRATES.index(best)
        if (
            policy_name == "safe_probe_climb" or
            policy_name == "sustained_recovery_upgrade" or
            policy_name == "buffer_backed_quality_probe" or
            policy_name == "recovery_quality_climb" or
            policy_name == "moderate_reserve_quality_spend" or
            policy_name == "high_recovery_quality_spend" or
            policy_name == "recovery_high_quality_hold" or
            stats["bw_cv"] > 0.18 or
            stats["queue_pressure"] > 0.35
        ):
            best_idx = min(best_idx, current_idx + 1)
        if (
            policy_name in {"high_recovery_quality_spend", "recovery_high_quality_hold"} and
            buffer_s >= 6.8 and
            stats["safe_capacity"] > BITRATES[RUNG_HIGH] * 0.94 and
            stats["queue_pressure"] < 0.42 and
            stats["fade_risk"] < 0.58
        ):
            best_idx = min(best_idx, current_idx + 2)
        if (
            policy_name in {"high_capacity_climb", "clean_capacity_quality_hold"} and
            stats["stable_max_capacity"] and
            buffer_s >= 6.8
        ):
            best_idx = min(len(BITRATES) - 1, current_idx + 2)
        best = BITRATES[best_idx]
    return best, stats


def simulate_policy(policy_name, trace_doc, samples, trace_path):
    results = []
    buffer_s = INITIAL_BUFFER_S
    prev_bitrate = BITRATES[0]
    total_stall_duration = 0.0
    total_stall_events = 0
    switches = 0
    stall_chain = 0.0
    qoes = []
    for idx, sample in enumerate(samples[:120]):
        bitrate, stats = choose_action(
            policy_name,
            results,
            samples,
            idx,
            buffer_s,
            prev_bitrate,
        )
        if bitrate != prev_bitrate:
            switches += 1
        effective_throughput = effective_bw(sample)
        effective_latency = effective_rtt(sample)
        # Audit C FIX-A: standard segment-download buffer model (see
        # candidate_qoe_score); consistent at SEGMENT_DURATION_S = 4.0.
        download_time = (
            SEGMENT_DURATION_S * bitrate / max(effective_throughput, 120.0)
            + effective_latency / 1000.0
        )
        stall = max(0.0, download_time - buffer_s)
        if stall > 0.001:
            total_stall_events += 1
            stall_chain += stall
        else:
            stall_chain = 0.0
        total_stall_duration += stall
        next_buffer = advance_buffer(buffer_s, download_time)
        qoe = compute_qoe(
            bitrate=bitrate,
            prev_bitrate=prev_bitrate,
            throughput=effective_throughput,
            buffer=next_buffer,
            rtt=effective_latency,
            stall_time=stall,
            buffer_delta=next_buffer - buffer_s,
            rtt_delta=stats["rtt_trend"],
        )
        qoes.append(qoe)
        record = {
            "timestamp": idx * 1000,
            "expTime": idx,
            "runnerTime": idx,
            "traceIndex": idx,
            "traceBw": sample_bw(sample),
            "traceLatency": sample_rtt(sample),
            "throughput": round(effective_throughput, 3),
            "rtt_latency": round(effective_latency, 3),
            "latency": round(effective_latency, 3),
            "queue_delay_ms": sample_queue(sample),
            "jitter_ms": sample_value(sample, "jitter", default=0.0),
            "packet_loss": sample_loss(sample),
            "cross_traffic": sample_value(sample, "cross_traffic", default=0.0),
            "bitrate": bitrate,
            "currentBitrate": bitrate,
            "targetBitrate": bitrate,
            "buffer": round(next_buffer, 3),
            "activeBuffer": round(next_buffer, 3),
            "stalls": total_stall_events,
            "stallDuration": round(total_stall_duration, 3),
            "stallChain": round(stall_chain, 3),
            "switches": switches,
            "qoe": qoe,
            "cpu": sample_value(sample, "serverCpuLoad", "cpu_load", default=35.0),
            "ram": sample_value(sample, "serverRamLoad", "ram_load", default=18.0),
            "inference": 0.0,
            "playbackState": "teacher_simulated",
            "hlsWarningCount": 0,
            "hlsFatalCount": 0,
            "hlsEmergencyRecoveryCount": 0,
            "hlsDefaultAbrOverrideCount": 0,
            "levelSwitchSource": "teacher_policy",
            "algorithmDecisionSource": policy_name,
            "teacherDecision": {
                "policy": policy_name,
                "safeCapacity": round(stats["safe_capacity"], 3),
                "throughputCv": round(stats["bw_cv"], 4),
                "fadeRisk": round(stats["fade_risk"], 4),
                "fakeRecovery": bool(stats["fake_recovery"]),
                "queuePressure": round(stats["queue_pressure"], 4),
                "recoveryConfidence": round(stats["recovery_confidence"], 4),
                "stableHighCapacity": bool(stats["stable_high_capacity"]),
                "stableMaxCapacity": bool(stats["stable_max_capacity"]),
                "sustainedRecovery": bool(stats["sustained_recovery"]),
                "sustainedHighRecovery": bool(stats["sustained_high_recovery"]),
            },
            "phase": sample.get("phase"),
        }
        results.append(record)
        buffer_s = next_buffer
        prev_bitrate = bitrate
    summary = {
        "meanQoE": round(mean(qoes), 3),
        "avgBitrate": round(mean([r["bitrate"] for r in results]), 3),
        "avgBuffer": round(mean([r["buffer"] for r in results]), 3),
        "stallCount": total_stall_events,
        "stallDuration": round(total_stall_duration, 3),
        "switchCount": switches,
        "rebufferRatio": round(total_stall_duration / max(1.0, len(results)), 5),
        "hlsWarnings": 0,
        "hlsFatalErrors": 0,
    }
    metadata = trace_doc.get("metadata", {})
    profile = metadata.get("profile") or trace_doc.get("type") or Path(trace_path).stem
    seed = metadata.get("seed") or trace_doc.get("seed")
    return {
        "metadata": {
            "schema_version": 2,
            "experiment_id": f"teacher_{policy_name}_{profile}_seed{seed}",
            "algo": policy_name,
            "algorithm": policy_name,
            "policy_family": "training_teacher",
            "teacher_policy": True,
            "training_only": True,
            "oracle_lookahead": policy_name == "oracle_lookahead",
            "profile": profile,
            "seed": seed,
            "duration": len(results),
            "trace_path": str(trace_path),
            "trace_hash": sha256_file(trace_path),
            "trace_metadata": metadata,
            "qoe_objective_version": QOE_OBJECTIVE_VERSION,
            "generated_by": "ml/generate_teacher_trajectories.py",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "warning": (
                "Training-only synthetic teacher trajectory. Do not report as "
                "runtime benchmark or baseline performance."
            ),
        },
        "summary": summary,
        "results": results,
    }


SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent


def resolve_project_path(path_value):
    path = Path(path_value)
    if path.is_absolute():
        return path
    if str(path_value).startswith("../"):
        return (SCRIPT_DIR / path).resolve()
    return (PROJECT_ROOT / path).resolve()


def iter_trace_paths(root, profiles, seeds):
    root = resolve_project_path(root)
    for profile in profiles:
        for seed in seeds:
            path = root / profile / f"{profile}_seed{seed}.json"
            if not path.exists():
                raise FileNotFoundError(path)
            yield path


def parse_csv(value):
    return [item.strip() for item in value.split(",") if item.strip()]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--traces-root", default="backend/experiments/traces/generated")
    parser.add_argument("--output-dir", default="backend/teacher_results")
    parser.add_argument(
        "--profiles",
        # Scoped predictive-advantage suite (2026-06-15): 2 easy + 4 medium +
        # 4 hard = 10 anticipatable-disruption traces. Mirrors SCENARIOS in
        # backend/experiments/traces/generate_traces.py (kept in sync after the
        # 3 throughput-trap redesigns: starlink_obstruction_cluster,
        # wifi_roam_congested_ap, dsl_crosstalk_retrain).
        default=(
            "stable_wifi_easy,office_wifi_easy,"
            "fake_recovery_mobile,home_evening_mild_congestion,"
            "lte_5g_handover,wifi_roam_congested_ap,"
            "dsl_crosstalk_retrain,starlink_obstruction_cluster,"
            "train_tunnel_fades,stadium_congestion_collapse"
        ),
    )
    parser.add_argument("--seeds", default="42,7,123,999")
    parser.add_argument("--policies", default=",".join(TEACHER_POLICIES))
    parser.add_argument("--clean", action="store_true")
    args = parser.parse_args()

    output_dir = resolve_project_path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    existing_teacher_files = list(output_dir.glob("teacher_*.json"))
    if existing_teacher_files and not args.clean:
        raise SystemExit(
            f"{output_dir} already contains {len(existing_teacher_files)} teacher files. "
            "Run with --clean to avoid mixing stale teacher trajectories with the "
            "current trace suite."
        )
    if args.clean:
        for old in output_dir.glob("teacher_*.json"):
            old.unlink()

    profiles = parse_csv(args.profiles)
    seeds = [int(seed) for seed in parse_csv(args.seeds)]
    policies = parse_csv(args.policies)
    unknown = sorted(set(policies) - set(TEACHER_POLICIES))
    if unknown:
        raise SystemExit(f"Unknown policies: {unknown}")

    written = 0
    for trace_path in iter_trace_paths(args.traces_root, profiles, seeds):
        trace_doc, samples = load_trace(trace_path)
        for policy in policies:
            payload = simulate_policy(policy, trace_doc, samples, trace_path)
            profile = payload["metadata"]["profile"]
            seed = payload["metadata"]["seed"]
            out = output_dir / f"teacher_{policy}_{profile}_seed{seed}.json"
            with open(out, "w") as f:
                json.dump(payload, f, indent=2)
            written += 1
    print(f"✅ Wrote {written} teacher trajectory files to {output_dir}")
    print("   Use only for dataset building/training, not benchmark reporting.")


if __name__ == "__main__":
    main()
