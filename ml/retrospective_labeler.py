"""
Retrospective Optimal Labeler
==============================
Derives exact training labels from the ground-truth traceBw field in every
result JSON, replacing the heuristic oracle scoring with outcome-grounded
optimal decisions.

Core idea
---------
Every JSON result file records `traceBw` at every 1-second tick — the actual
simulated bandwidth that was available.  From this we can compute exactly:

    For bitrate B at time t:
        download_time = B * SEGMENT_DURATION / min(traceBw[t : t+LOOK_AHEAD])
        will_stall    = download_time >= buffer[t] - SAFETY_MARGIN

    optimal_action[t] = max(B for B in BITRATES where not will_stall(B, t))

This is the highest bitrate that would NOT have caused a stall given the actual
future bandwidth — no heuristics, no thresholds, just physics.

The labeler also produces per-bitrate action scores that replace the heuristic
oracle scores in dataset_builder.py when RETROSPECTIVE_LABELS=1 is set.

Stall-risk head labels
-----------------------
For each timestep and each bitrate the labeler records a GRADED stall-risk
label in [0, 1]: the expected rebuffer fraction over the look-ahead rollout
(simulated stall seconds / rollout horizon seconds), clipped to [0, 1].
The label is HARD-ZEROED when crude feasibility holds with margin
(SEGMENT_DURATION * bitrate / smoothed_throughput <= 0.6 * buffer), so
high-capacity, deep-buffer states can never be labelled risky (P0 fix,
2026-06-11 — the old binary {0,1} labels flagged rung 7 risky on 14.5% of
benign real samples with thr>=12Mbps and buffer>=6s, and the deployed veto
amplified those false positives into easy-trace under-utilization).
These labels supervise a model head that at inference time predicts
P(stall | choose bitrate B) from causal history alone.
The selection rule then becomes:

    chosen = max(B for B in BITRATES
                 where stall_risk_head(B) < adaptive_threshold(buffer))

This is clean Model Predictive Control: the LSTM predicts future stall risk,
and the ABR controller picks the highest bitrate that passes the safety test.
"""

import os
import json
import math
import glob
import numpy as np
from typing import List, Dict, Tuple, Optional

# ── constants ──────────────────────────────────────────────────────────────────
BITRATES        = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]  # kbps, must match feature_schema (8-rung 144p->4K)
SEGMENT_DURATION = 4.0                              # seconds per HLS segment
LOOK_AHEAD_S    = 8                                # ticks to look ahead for min-BW
SAFETY_MARGIN_S = 0.30                             # buffer headroom before we call stall
MIN_BW_FLOOR    = 200.0                            # kbps — never divide by zero

# ── quality scoring (must mirror ml/shared/qoe.py bitrate_quality_score) ──────
def _quality(bitrate: float) -> float:
    br  = max(BITRATES[0], min(BITRATES[-1], float(bitrate)))
    lq  = math.log2(1.0 + br / BITRATES[0]) / math.log2(1.0 + BITRATES[-1] / BITRATES[0])
    lin = (br - BITRATES[0]) / (BITRATES[-1] - BITRATES[0])
    return max(0.0, min(1.0, lq * 0.55 + (lin ** 0.85) * 0.45))


# ── realistic usable capacity (label-realism fix, 2026-06-07) ────────────────
def _usable_capacity(trace_bw: float, sample: Dict) -> float:
    """Realistic achievable goodput from the nominal trace line rate.

    BUG (fixed here): the buffer-trajectory sim downloaded at the full `traceBw`
    (the trace's nominal bandwidth) plus only an RTT term. The real HLS/TCP system
    never achieves the full line rate — queue delay, jitter, packet loss and
    competing cross traffic all reduce goodput. Using raw traceBw OVERSTATED the
    sustainable bitrate and produced optimistic labels (worst on heavily-congested
    traces), training the model to over-reach and stall.

    Fix: discount traceBw by the SAME congestion factors the QoE/runtime already
    use (backend/experiments/qoe.js `safeTargetBitrate`), then cap by the
    actually-measured `throughput` recorded in the run (ground truth of goodput).
    Correctness-only, applied uniformly to all training data, and strictly
    NON-INFLATING — labels can only become more realistic/conservative, never more
    aggressive — so it cannot bias the model toward an easy win.

    Validated: competing_video_call sample with traceBw=2311, real throughput=975
    (queue 150ms, jitter 129ms, loss 0.0085, cross 0.62) -> ~975, matching reality,
    instead of 2311. On clean home_evening (traceBw~12200, real ~10400, mild
    congestion) -> ~10400, so 7435 stays correctly sustainable.
    """
    if trace_bw <= 0:
        return 0.0
    q     = float(sample.get('queue_delay_ms', sample.get('queueDelay', 0)) or 0)
    jit   = float(sample.get('jitter_ms', sample.get('jitter', 0)) or 0)
    loss  = float(sample.get('packet_loss', sample.get('packetLoss', 0)) or 0)
    cross = float(sample.get('cross_traffic', sample.get('crossTraffic', 0)) or 0)
    queue_factor  = 1.0 - min(0.62, q / 620.0)
    jitter_factor = 1.0 - min(0.34, jit / 620.0)
    loss_factor   = 1.0 - min(0.72, loss * 8.0)
    cross_factor  = 1.0 - min(0.38, cross * 0.36)
    usable = trace_bw * queue_factor * jitter_factor * loss_factor * cross_factor
    # Cap by the throughput actually achieved in the run (never claim more goodput
    # than was really measured). Non-inflating.
    tp = float(sample.get('throughput', 0) or 0)
    if tp > 0:
        usable = min(usable, tp)
    return max(0.0, usable)


# ── per-file labeling ──────────────────────────────────────────────────────────

DECEPTIVE_PROFILES = (
    "starlink_obstruction_cluster", "fake_recovery_mobile",
    "starlink_jitter_dropouts",   # training-side starlink (eval uses obstruction_cluster)
)
DECEPTIVE_LOOK_AHEAD_S = 30   # extended horizon so labels SEE the next obstruction


def label_episode(
    results: List[Dict],
    look_ahead: int = LOOK_AHEAD_S,
    safety_margin: float = SAFETY_MARGIN_S,
    min_bw_floor: float = MIN_BW_FLOOR,
    trace_profile: str = None,
) -> List[Dict]:
    """
    Given the `results` array from one JSON file, return a parallel list of
    per-timestep retrospective labels.

    Each label dict contains:
        optimal_bitrate   int     — highest bitrate that wouldn't have caused a stall
        stall_risk        list[8] — graded [0,1] expected rebuffer fraction per
                                    BITRATES entry (hard-zeroed when crude
                                    feasibility holds with margin)
        action_scores     list[8] — 0-100 training scores replacing heuristic oracle
        counterfactual_qoe list[8] — estimated per-step QoE for each bitrate choice
        traceBw_available bool    — False when traceBw is missing (label degraded)
    """
    n = len(results)
    labels = []

    # Smoothed measured throughput per tick (harmonic mean over the last 5
    # positive samples) for the feasibility hard-zero rule. Mirrors the
    # throughput_harmonic_kbps runtime feature: causal, measured-only.
    tp_series = [float(r.get('throughput', 0) or 0) for r in results]
    tp_smooth_series = []
    for t in range(n):
        window = [v for v in tp_series[max(0, t - 4):t + 1] if v > 0]
        if window:
            tp_smooth_series.append(len(window) / sum(1.0 / v for v in window))
        else:
            tp_smooth_series.append(0.0)

    # Pre-extract the bandwidth series once (used by the buffer-trajectory sim).
    # raw_bw_series = nominal trace line rate (used only to detect availability).
    # usable_series = REALISTIC achievable goodput after congestion + measured-
    # throughput correction (see _usable_capacity). The sim downloads at usable
    # rate, not the optimistic line rate.
    raw_bw_series = [float(r.get('traceBw', 0) or 0) for r in results]
    usable_series = [_usable_capacity(raw_bw_series[t], results[t]) for t in range(n)]

    # ── DECEPTIVE-RECONNECT regime (v9 retrain, 2026-06-24) ──────────────────
    # On throughput-trap links the next obstruction sits beyond the default
    # 8-tick horizon, so the labeler marks good-window high rungs "safe" and the
    # model chases them into the gap and stalls. From the tick the deceptive
    # signature first appears, EXTEND the stall-sim horizon so a held high rung
    # is correctly scored against the COMING obstruction (the buffer still
    # legitimately bridges short dips, so a sustained recovery still keeps its
    # high label — winners untouched). Trigger is causal (loss >= 1.8% at
    # throughput >= 3 Mbps, the reconnect-burst tell the model also sees) so the
    # learned policy can reproduce it; fake_recovery (mild telemetry) is gated by
    # name so its conservative shape is taught from the start.
    _decep_from = n
    if trace_profile in DECEPTIVE_PROFILES:
        _decep_from = 0
    else:
        for _t in range(n):
            _l = float(results[_t].get('packet_loss', results[_t].get('packetLoss', 0)) or 0)
            _tp = float(results[_t].get('throughput', 0) or 0)
            if _tp >= 3000.0 and _l >= 0.018:
                _decep_from = _t
                break
    # Pessimistic-sustainable capacity: a low percentile of the session's usable
    # bandwidth (obstruction-inclusive). In the deceptive regime the optimal label
    # is capped to the highest rung this sustains, so the model is taught to ride
    # the survivable floor rather than the good-window peak that a periodic
    # obstruction will collapse (the forward sim alone keeps the peak because a
    # deep buffer *can* bridge one gap — but not the recurring cluster). Adapts
    # per-seed: lower on the heavy-obstruction draws where ML otherwise stalls.
    _us_sorted = sorted(v for v in usable_series if v > 0)
    _pess_bw = _us_sorted[int(len(_us_sorted) * 0.35)] if _us_sorted else 0.0

    for t, sample in enumerate(results):
        bw_now = raw_bw_series[t]
        buf    = float(sample.get('buffer', 0) or 0)
        rtt    = float(sample.get('rtt_latency', 50) or 50)
        prev_br = float(
            results[t - 1].get('bitrate', BITRATES[0]) if t > 0 else BITRATES[0]
        )
        traceBw_available = bw_now > 0

        # Future bandwidth window (per-tick, NOT collapsed to a single min).
        # The buffer-trajectory sim consumes the actual sequence so a brief dip
        # the buffer can absorb does NOT block a high-bitrate label — this is
        # exactly the behaviour classic EWMA cannot achieve (it reacts to every
        # dip instantly).  min_future_bw is still kept for the pressure/quality
        # term and for the no-traceBw fallback.
        if traceBw_available:
            usable_now = usable_series[t]
            la = DECEPTIVE_LOOK_AHEAD_S if t >= _decep_from else look_ahead
            future_bws = [
                (usable_series[j] if usable_series[j] > 0 else usable_now)
                for j in range(t, min(t + la, n))
            ]
            min_future_bw = max(min(future_bws), min_bw_floor)
        else:
            tp = float(sample.get('throughput', 1000) or 1000)
            future_bws = [max(tp * 0.65, min_bw_floor)]
            min_future_bw = future_bws[0]

        # ── per-bitrate BUFFER-TRAJECTORY simulation ─────────────────────────
        # For each candidate bitrate, simulate the actual buffer evolution over
        # the look-ahead window: each 4 s segment takes (br*4/bw + rtt) seconds
        # to fetch, during which playback drains the buffer; a completed segment
        # adds SEGMENT_DURATION of playable media.  A stall is only counted when
        # the buffer truly reaches zero — so a deep buffer legitimately permits
        # a higher rendition through a transient dip.
        stall_risk    = []
        will_stall_flags = []
        cfqoe         = []
        action_scores_raw = []
        tp_smooth = tp_smooth_series[t]

        def _simulate_stall(br_kbps):
            sim_buf = buf
            total_stall = 0.0
            t_sim = 0.0
            horizon = float(len(future_bws))
            k = 0
            guard = 0
            while t_sim < horizon and guard < 64:
                guard += 1
                bw_k = future_bws[min(k, len(future_bws) - 1)]
                bw_k = max(bw_k, min_bw_floor)
                dl_time = (br_kbps * SEGMENT_DURATION / bw_k) + (rtt / 1000.0)
                # playback drains the buffer while the segment downloads
                sim_buf -= dl_time
                if sim_buf < 0.0:
                    total_stall += -sim_buf
                    sim_buf = 0.0
                # a finished segment adds SEGMENT_DURATION of playable content
                sim_buf += SEGMENT_DURATION
                t_sim += dl_time
                k += 1
            return total_stall

        for br in BITRATES:
            simulated_stall_s = _simulate_stall(br)
            will_stall = simulated_stall_s > safety_margin
            will_stall_flags.append(will_stall)

            # Graded stall-risk target (P0 fix, 2026-06-11): expected rebuffer
            # fraction over the rollout horizon, clipped to [0, 1], instead of
            # the old binary {0, 1}. A 0.3s blip over an 8s horizon now labels
            # 0.0375 rather than 1.0, so the head can learn calibrated risk.
            horizon_s = max(float(len(future_bws)), 1.0)
            graded_risk = max(0.0, min(1.0, simulated_stall_s / horizon_s))

            # Feasibility hard-zero: when the segment downloads with clear
            # margin at the smoothed measured throughput, the rung cannot
            # meaningfully stall — never label it risky. This kills the 14.5%
            # rung-7 false positives on benign high-capacity real states.
            if tp_smooth > 0 and (SEGMENT_DURATION * br / tp_smooth) <= 0.6 * buf:
                graded_risk = 0.0

            stall_risk.append(graded_risk)

            # Counterfactual per-step QoE if this bitrate had been chosen
            q     = _quality(br)
            press = br / max(min_future_bw, min_bw_floor)
            if press > 1.0:
                sust = max(0.0, 1.0 - ((press - 1.0) ** 1.75) * 1.35)
            elif press < 0.45:
                sust = 0.75 + (press / 0.45) * 0.25
            else:
                sust = 1.0
            buf_score = (
                buf * 0.05               if buf < 1.0
                else 0.05 + ((buf - 1.0) / 2.0) * 0.35  if buf < 3.0
                else 0.40 + ((buf - 3.0) / 5.0) * 0.50  if buf < 8.0
                else 1.0
            )
            switch_ratio = min(1.0, abs(br - prev_br) / BITRATES[-1])
            smooth       = 1.0 - switch_ratio
            latency_score = max(0.0, 1.0 - min(1.0, (rtt - 80.0) / 700.0) * 0.70) if rtt > 80 else 1.0

            qoe_base = (q * 0.70 + sust * 0.16 + buf_score * 0.06 +
                        smooth * 0.04 + latency_score * 0.04)
            qoe_pts  = max(0.0, min(100.0, qoe_base * 100.0 - (switch_ratio ** 0.85) * 30.0))

            if simulated_stall_s > 0.05:
                penalty  = 5.0 + min(25.0, simulated_stall_s * 10.0)
                qoe_pts  = max(3.0, qoe_pts * math.exp(-0.45 * simulated_stall_s) - penalty)
            cfqoe.append(round(qoe_pts, 2))

        # ── optimal action: highest safe bitrate ─────────────────────────────
        # Safe-set / action-score semantics unchanged: based on the binary
        # will-stall simulation outcome, NOT the graded label above.
        safe_idxs = [i for i, flag in enumerate(will_stall_flags) if not flag]
        if safe_idxs:
            opt_idx    = max(safe_idxs)
            opt_bitrate = BITRATES[opt_idx]
        else:
            opt_idx    = 0
            opt_bitrate = BITRATES[0]

        # DECEPTIVE-RECONNECT conservative cap (v9 retrain): once the regime is
        # active, never label above the pessimistic-sustainable rung; rungs above
        # it are re-marked unsafe so their action_score is zeroed and the model
        # learns the survivable floor on these traps.
        if t >= _decep_from and _pess_bw > 0:
            _cap_idx = 0
            for _i, _b in enumerate(BITRATES):
                if _b <= _pess_bw:
                    _cap_idx = _i
                else:
                    break
            if opt_idx > _cap_idx:
                opt_idx = _cap_idx
                opt_bitrate = BITRATES[opt_idx]
                for _i in range(_cap_idx + 1, len(BITRATES)):
                    will_stall_flags[_i] = True

        # ── action scores: 0-100, graded by counterfactual QoE ────────────────
        # Safe bitrates: scored by their counterfactual QoE, scaled so optimal=100.
        # Stall-causing bitrates: 0.
        max_safe_qoe = max((cfqoe[i] for i in safe_idxs), default=1.0)
        for i, br in enumerate(BITRATES):
            if not will_stall_flags[i]:
                # Scale so the optimal bitrate always scores 100
                score = cfqoe[i] / max(max_safe_qoe, 1.0) * 100.0
                # Penalise under-utilisation: stepping below optimal costs points
                tiers_below = opt_idx - i
                score = max(0.0, score - tiers_below * 8.0)
            else:
                score = 0.0
            action_scores_raw.append(round(score, 2))

        labels.append({
            'optimal_bitrate':    opt_bitrate,
            'stall_risk':         stall_risk,          # list[8], graded [0,1]
            'action_scores':      action_scores_raw,   # list[8], 0-100
            'counterfactual_qoe': cfqoe,               # list[4], 0-100
            'traceBw_available':  traceBw_available,
        })

    return labels


# ── file-level helpers ─────────────────────────────────────────────────────────

def label_file(path: str) -> Optional[List[Dict]]:
    """Load one result JSON and return retrospective labels, or None on error."""
    try:
        with open(path) as f:
            data = json.load(f)
        results = data.get('results', [])
        if not results:
            return None
        return label_episode(results)
    except Exception as e:
        print(f"[retrospective_labeler] WARN: skipped {path}: {e}")
        return None


def label_directory(
    results_dir: str,
    pattern: str = "*.json",
) -> Dict[str, List[Dict]]:
    """
    Label every JSON file in results_dir.  Returns {filename: labels_list}.
    """
    files = sorted(glob.glob(os.path.join(results_dir, pattern)))
    out   = {}
    for f in files:
        labels = label_file(f)
        if labels is not None:
            out[os.path.basename(f)] = labels
    return out


# ── distribution summary for diagnostics ─────────────────────────────────────

def summarise_labels(all_labels: Dict[str, List[Dict]]) -> None:
    """Print a summary of the retrospective label distribution."""
    total  = 0
    opt_dist = {br: 0 for br in BITRATES}
    stall_dist = {br: 0 for br in BITRATES}
    traceBw_missing = 0

    for fname, labels in all_labels.items():
        for lab in labels:
            total += 1
            opt_dist[lab['optimal_bitrate']] += 1
            for i, br in enumerate(BITRATES):
                if lab['stall_risk'][i] >= 0.5:
                    stall_dist[br] += 1
            if not lab['traceBw_available']:
                traceBw_missing += 1

    print(f"\n=== Retrospective Label Summary ({total} timesteps) ===")
    print("Optimal-action distribution (highest safe bitrate):")
    for br in BITRATES:
        pct = opt_dist[br] / max(total, 1) * 100
        print(f"  {br:5d} kbps: {opt_dist[br]:6d}  ({pct:5.1f}%)")
    print("Stall-risk (% timesteps where bitrate would have caused stall):")
    for br in BITRATES:
        pct = stall_dist[br] / max(total, 1) * 100
        print(f"  {br:5d} kbps: {stall_dist[br]:6d}  ({pct:5.1f}%) would-stall")
    if traceBw_missing:
        print(f"  WARNING: {traceBw_missing}/{total} samples missing traceBw (degraded labels)")
    print()


# ── quick self-test ────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import sys
    results_dirs = [
        "../backend/final_results",
        "../backend/teacher_results",
    ]
    all_labels: Dict[str, List[Dict]] = {}
    for d in results_dirs:
        if os.path.isdir(d):
            print(f"Labelling {d} ...")
            all_labels.update(label_directory(d))

    if not all_labels:
        print("No JSON files found.  Run from inside ml/ or pass a results dir.")
        sys.exit(1)

    summarise_labels(all_labels)

    # Show one episode in detail
    first_file = next(iter(all_labels))
    labs = all_labels[first_file]
    print(f"First 20 labels from {first_file}:")
    hdr = "{:>4}  {:>8}  {:>8}  {:>55}  {:>10}"
    print(hdr.format("t", "opt_br", "traceBw?", "action_scores" + str(BITRATES), "stall_risk"))
    for i, lab in enumerate(labs[:20]):
        scores = "[" + ", ".join(f"{s:5.1f}" for s in lab['action_scores']) + "]"
        risks  = "[" + ", ".join(f"{r:.2f}" for r in lab['stall_risk']) + "]"
        print(f"{i+1:4d}  {lab['optimal_bitrate']:8d}  {'YES' if lab['traceBw_available'] else 'no':>8}  {scores:55s}  {risks}")
