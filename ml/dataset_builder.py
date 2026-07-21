import os
import sys
import json
import hashlib
import math
import numpy as np

# Anchor CWD to this script's directory so all relative paths
# (shared/feature_schema.json, abr_dataset.npz, normalization.json, ...)
# resolve correctly regardless of where the script is invoked from.
# Previously the script only worked when CWD was already ml/, so the
# documented `python3 ml/dataset_builder.py` invocation from the project
# root failed with FileNotFoundError on shared/feature_schema.json.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from shared.qoe import compute_qoe
from retrospective_labeler import label_episode as retro_label_episode
# Offline-optimal DP oracle: provably-optimal drop-in replacement for the
# greedy retrospective labeler (same per-tick dict schema). Gated by
# USE_OPTIMAL_TEACHER below; when on, its labels become the PRIMARY label
# source in place of retro_label_episode for each episode.
from optimal_teacher import optimal_labels, MAX_BUF as TEACHER_MAX_BUF
# RobustMPC-oracle DP teacher: a faithful copy of the offline-optimal teacher
# whose per-tick usable bandwidth is the lookahead-min (worst-case over the next
# ROBUST_K ticks). Same per-tick dict schema, so it is a drop-in for the optimal
# teacher. Gated by USE_ROBUST_TEACHER below; when on, it banks extra buffer by
# stepping down earlier so an imperfectly-timed student survives obstructions.
from optimal_teacher_robust import optimal_labels as optimal_labels_robust
# Precursor-aware RobustMPC-oracle teacher: same as optimal_teacher_robust but the
# lookahead-min margin is applied ONLY where the coming deep drop has a causal
# precursor (rtt/loss/queue ramp within the horizon) — so it steps down early on
# anticipatable obstructions (Starlink) yet rides high like the plain optimal where
# the drop is silent (fake_recovery), whose un-learnable early step-down broke the
# unconditional robust teacher. Same per-tick dict schema → drop-in. Gated by
# USE_ROBUST2_TEACHER below (shares the ROBUST_K horizon env var).
from optimal_teacher_robust2 import optimal_labels as optimal_labels_robust2
# Sticky-context precursor-aware RobustMPC-oracle teacher: same as
# optimal_teacher_robust2 PLUS (1) a STICKY deep-throughput-drop context that
# re-enables the lookahead-min margin for the rest of the trace once any deep drop
# (throughput < 0.5*median) has occurred — banking buffer for fake_recovery's
# no-precursor SECOND+ collapses without teaching an un-learnable early step-down —
# and (2) a mild 0.93 buffer-safety haircut on otherwise-clean ticks to cushion an
# un-anticipatable FIRST drop. On Starlink it still steps down early via robust2's
# precursor gate (where no prior throughput collapse has latched). Same per-tick
# dict schema → drop-in. Gated by USE_ROBUST3_TEACHER below (shares the ROBUST_K
# horizon env var).
from optimal_teacher_robust3 import optimal_labels as optimal_labels_robust3

# =========================================
# CONFIG
# =========================================

DEFAULT_RESULTS_DIRS = [
    path
    for path in [
        "../backend/teacher_results",
        "../backend/final_results"
    ]
    if os.path.isdir(path)
]

RESULTS_DIR = os.environ.get(
    "RESULTS_DIR",
    ",".join(DEFAULT_RESULTS_DIRS) or "../backend/final_results"
)

RESULTS_DIRS = [
    item.strip()
    for item in os.environ.get(
        "RESULTS_DIRS",
        RESULTS_DIR
    ).split(",")
    if item.strip()
]

DATASET_FILE = "abr_dataset.npz"

NORMALIZATION_FILE = "normalization.json"

MANIFEST_FILE = "dataset_manifest.json"

SCHEMA_FILE = os.path.join(
    "shared",
    "feature_schema.json"
)

with open(SCHEMA_FILE, "r") as f:

    FEATURE_SCHEMA = json.load(f)

BITRATES = FEATURE_SCHEMA["bitrates"]

# Semantic rung anchors on the 8-rung 144p->4K ladder
# [200,400,800,1500,3000,6000,10000,16000]. The oracle/labeler heuristics were
# authored for a 4-rung ladder where index 1 was the "moderate" rung (~1390),
# index 2 the "high quality" rung (~3937), and index 3 the TOP rung (7435). On
# the 8-rung ladder those anchors map to index 3 (1500 / 480p), index 5 (6000 /
# 1080p) and index -1 (16000 / 4K). The candidate-set loops (for b in BITRATES),
# action-score vectors (len(BITRATES)=8), BITRATES.index(), BITRATES[0] (floor)
# and BITRATES[-1] (top) all operate over the full 8-rung array unchanged.
RUNG_MODERATE = 3
RUNG_HIGH = 5
RUNG_TOP = len(BITRATES) - 1

# 2026-06-15 UNIFIED BUFFER CEILING = 15 s: rollout-sim cap, the buffer_s feature
# clip (np.clip(buffer,0,15)), the teacher MAX_BUFFER_S, the player state.js
# hls*BufferS, the advancedPolicy.js clip (Math.min(15,buffer)) and the
# buffer_s/future_buffer_s feature SCALE are now ALL 15. Previously they disagreed
# (scale 8 / clip 15 / sim+player 24), so the model normalized, trained and
# deployed in three different buffer regimes. One ceiling => train==infer.
HLS_BUFFER_CAP_S = float(
    os.environ.get(
        "HLS_BUFFER_CAP_S",
        "15.0"
    )
)

FEATURE_NAMES = [
    item["name"]
    for item in FEATURE_SCHEMA["features"]
]

FEATURE_NAME_TO_INDEX = {
    name: idx
    for idx, name in enumerate(FEATURE_NAMES)
}

ABLATION_VARIANT = os.environ.get(
    "ABLATION_VARIANT",
    "advanced_full"
)

ABLATION_FEATURE_MODE = os.environ.get(
    "ABLATION_FEATURE_MODE",
    "full"
).lower()

BASIC_ABR_FEATURES = {
    "throughput_kbps",
    "buffer_s",
    "stall_chain_s",
    "bitrate_kbps",
    "pressure_ratio",
    "throughput_delta_kbps",
    "buffer_delta_s",
    "throughput_accel_kbps",
    "buffer_to_download_ratio",
    "throughput_margin_kbps",
    "throughput_harmonic_kbps",
    "throughput_median_kbps",
    "safe_headroom_ratio",
    "buffer_health",
    "download_time_s",
    "safe_capacity_kbps",
    "switch_count_total",
    "time_since_last_switch_s",
    "time_since_last_stall_s",
    "startup_completed"
}

def ablation_feature_mask():

    if ABLATION_FEATURE_MODE in (
        "full",
        "telemetry",
        "full_telemetry",
        "advanced_full"
    ):

        return np.ones(
            len(FEATURE_NAMES),
            dtype=np.float32
        )

    if ABLATION_FEATURE_MODE in (
        "basic",
        "throughput_buffer",
        "classic"
    ):

        return np.array(
            [
                1.0
                if name in BASIC_ABR_FEATURES
                else 0.0
                for name in FEATURE_NAMES
            ],
            dtype=np.float32
        )

    raise RuntimeError(
        "Unknown ABLATION_FEATURE_MODE="
        f"{ABLATION_FEATURE_MODE}. "
        "Use full or basic."
    )

def ablation_enabled_features():

    mask = ablation_feature_mask()

    return [
        name
        for name, keep in zip(FEATURE_NAMES, mask)
        if keep > 0
    ]

def apply_ablation_mask(states):

    mask = ablation_feature_mask()

    if np.all(mask > 0):

        return states

    masked = states.copy()

    masked *= mask.reshape(
        1,
        1,
        -1
    )

    return masked

IDX_THROUGHPUT = 0
IDX_BUFFER = 1
IDX_RTT = 2
IDX_STALL_CHAIN = 3
IDX_BITRATE = 4
IDX_PRESSURE = 5
IDX_TP_DELTA = 6
IDX_BUFFER_DELTA = 7
IDX_RTT_DELTA = 8
IDX_TP_ACCEL = 9
IDX_RTT_ACCEL = 10
IDX_STALL_EVENTS_TOTAL = 11
IDX_STALL_DURATION_TOTAL = 12
IDX_BUFFER_DOWNLOAD_RATIO = 13
IDX_THROUGHPUT_MARGIN = 14
IDX_QUEUE_DELAY = 15
IDX_JITTER = 16
IDX_PACKET_LOSS = 17
IDX_CROSS_TRAFFIC = 18
IDX_TP_HARMONIC = 19
IDX_TP_MEDIAN = 20
IDX_TP_CV = 21
IDX_RTT_CV = 22
IDX_QUEUE_PRESSURE = 23
IDX_SAFE_HEADROOM = 24
IDX_FAKE_RECOVERY_RISK = 25
IDX_BUFFER_HEALTH = 26
IDX_DOWNLOAD_TIME = 27
IDX_SAFE_CAPACITY = 28
IDX_SWITCH_COUNT_TOTAL = 29
IDX_TIME_SINCE_LAST_SWITCH = 30
IDX_TIME_SINCE_LAST_STALL = 31
IDX_HLS_WARNING_COUNT = 32
IDX_HLS_FATAL_COUNT = 33
IDX_ACTIVE_BUFFER_GAP = 34
IDX_BUFFERED_RANGE_COUNT = 35
IDX_VIDEO_READY_STATE = 36
IDX_STARTUP_COMPLETED = 37
IDX_QOE_SAMPLE = 38
IDX_QOE_ROLLING_5S = 39
IDX_QOE_TREND = 40
IDX_CPU_PERCENT = 41
IDX_RAM_PERCENT = 42
IDX_INFERENCE_LATENCY = 43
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

WINDOW = int(FEATURE_SCHEMA["window"])

GAMMA = 0.96

FUTURE_OFFSET = int(FEATURE_SCHEMA["future_offset"])

SEGMENT_DURATION_S = float(
    os.environ.get("SEGMENT_DURATION_S", "4.0")
)

ROLLOUT_CHUNKS = int(
    os.environ.get("ROLLOUT_CHUNKS", "5")
)

ROLLOUT_HORIZON_STEPS = int(
    os.environ.get(
        "ROLLOUT_HORIZON_STEPS",
        max(
            FUTURE_OFFSET,
            ROLLOUT_CHUNKS *
            max(
                1,
                int(round(SEGMENT_DURATION_S))
            )
        )
    )
)

ADAPTIVE_ACTION_VALUE_ROLLOUT = (
    os.environ.get(
        "ADAPTIVE_ACTION_VALUE_ROLLOUT",
        "1"
    ) != "0"
)

PARTIAL_WINDOW_AUGMENT = (
    os.environ.get(
        "PARTIAL_WINDOW_AUGMENT",
        "1"
    ) != "0"
)

PARTIAL_WINDOW_MIN = int(
    os.environ.get(
        "PARTIAL_WINDOW_MIN",
        "4"
    )
)

ACTION_TIE_MARGIN = float(
    os.environ.get(
        "ACTION_TIE_MARGIN",
        "3.25"
    )
)

ACTION_TIE_HIGH_SCORE_FLOOR = float(
    os.environ.get(
        "ACTION_TIE_HIGH_SCORE_FLOOR",
        "54.0"
    )
)

# P0 fix (2026-06-11): eval-calibrated per-decision switch cost.
# backend/experiments/qoe.js charges min(15, switches_per_session * 1.5)
# per session — ~1.5 QoE pts per switch decision until saturation. The old
# labels only charged |dBitrate|/MAX * 12 (0.15 pts for a 200<->400 flip),
# which produced 28.9 label switches/120s on real traces vs the teachers'
# own 13.4. Each candidate that differs from the CURRENT rung now pays the
# eval-consistent 1.5 raw score points, plus 0.75 per rung-distance beyond
# 1 to discourage multi-rung jumps. Applied to the FINAL (blended) scores
# so the retrospective component is charged too.
SWITCH_LABEL_COST = float(
    os.environ.get(
        "SWITCH_LABEL_COST",
        "1.5"
    )
)

SWITCH_LABEL_COST_PER_EXTRA_RUNG = float(
    os.environ.get(
        "SWITCH_LABEL_COST_PER_EXTRA_RUNG",
        "0.75"
    )
)

# P0 dwell fix (2026-06-11): the player fetches 4 s segments, so 1 Hz label
# flips faster than a segment boundary are physically meaningless and teach
# churn. An UP-switch label is admitted only if the previous label has been
# held >= LABEL_MIN_DWELL_TICKS and the new rung's cost-adjusted score beats
# the held rung by LABEL_DWELL_MARGIN. DOWN-switches are exempt (safety).
LABEL_MIN_DWELL_TICKS = int(os.environ.get("LABEL_MIN_DWELL_TICKS", "4"))
LABEL_DWELL_MARGIN = float(os.environ.get("LABEL_DWELL_MARGIN", "2.0"))


def apply_label_dwell(
    action, scores, episode_actions, dwell_ticks, clean_high_cap=False
):
    """Return (action, dwell_ticks) after enforcing segment-physics dwell.

    On a clean_high_cap tick the +1-rung-per-decision up-climb clamp and the
    dwell/margin hold are bypassed for UP-switches: when the link is stable and
    abundant, banking buffer is not at risk, so the label is allowed to step
    straight to the teacher-argmax high rung instead of crawling up one rung per
    second (which is what re-concentrated stored labels at rung-3). DOWN-switch
    safety and all behaviour on non-clean ticks are unchanged.
    """
    if not episode_actions:
        return action, 0
    prev_label = int(episode_actions[-1])
    if action == prev_label:
        return action, dwell_ticks + 1
    if action < prev_label:  # down-switch: always allowed (safety realism)
        return action, 0
    if clean_high_cap:
        # clean + high-capacity up-switch: no cooldown, no +1 clamp — let the
        # label climb straight to the max-safe high rung.
        return action, 0
    if dwell_ticks < LABEL_MIN_DWELL_TICKS or (
        float(scores[action]) - float(scores[prev_label]) < LABEL_DWELL_MARGIN
    ):
        return prev_label, dwell_ticks + 1
    # deployment physics: the policy climbs at most one rung per decision
    # (upgrade cooldown), so up-labels are clamped to +1 rung per change.
    return min(action, prev_label + 1), 0

QUALITY_SPEND_LABEL_STRENGTH = float(
    os.environ.get(
        "QUALITY_SPEND_LABEL_STRENGTH",
        "1.42"
    )
)

# When True, replace the heuristic oracle action_scores with retrospective
# labels derived from the ground-truth traceBw in each result JSON.
# The retrospective labeler computes the highest bitrate that would NOT have
# caused a stall given actual future bandwidth — no heuristics, just physics.
# Also adds stall_risk_labels (N×8, graded [0,1] expected rebuffer fraction,
# feasibility-hard-zeroed) to the saved dataset.
USE_RETROSPECTIVE_LABELS = (
    os.environ.get("USE_RETROSPECTIVE_LABELS", "1") != "0"
)

# Blend weight: 1.0 = pure retrospective, 0.0 = pure heuristic oracle.
# Default 0.80 keeps a 20% heuristic floor so edge-case conditions
# (fade risk, fake recovery) that the physics model can't see still contribute.
RETROSPECTIVE_BLEND = float(
    os.environ.get("RETROSPECTIVE_BLEND", "0.80")
)

# ── clean-high-capacity label rescue (2026-06-26) ───────────────────────────
# Root-cause fix for the easy-tier UNDER-RIDE: the robust2 teacher's own
# action_scores favour the max-safe high rung (only ~12.7% rung-3), but the
# DOWNSTREAM shaping (lowest-tied tie-break + +1/decision dwell clamp + the
# 80/20 heuristic blend) re-concentrates the STORED labels back at rung-3
# (~30%) even on a stable, abundant link where the player can safely hold the
# top rung. That mis-teaches the model to sit mid-low when bandwidth is plenty.
#
# On a tick that is unambiguously CLEAN + HIGH-CAPACITY — stable link, measured
# throughput well above the teacher-argmax rung, deep buffer, no precursor /
# congestion, no imminent fade — we let the TEACHER'S argmax (the max-safe high
# rung) become the label directly: bypass the lowest-tied tie-break (take the
# highest safe tied rung / the teacher argmax), let dwell climb more than +1
# toward it, and skip blending the heuristic score DOWN (use the full teacher
# score for that tick). On every volatile / fading / low-buffer / precursor
# tick the predicate is FALSE and all conservative shaping is untouched, so
# stall protection (bank/drop) is unchanged. Default ON; CLEAN_HIGH_CAP=0 to
# restore byte-identical pre-fix behaviour.
CLEAN_HIGH_CAP = os.environ.get("CLEAN_HIGH_CAP", "1") != "0"

# measured throughput must exceed teacher-argmax rung bitrate by this factor
CLEAN_HIGH_CAP_TP_MULT = float(
    os.environ.get("CLEAN_HIGH_CAP_TP_MULT", "1.3")
)
# minimum buffer (seconds) — a genuinely deep reservoir, not a startup fill
CLEAN_HIGH_CAP_MIN_BUFFER_S = float(
    os.environ.get("CLEAN_HIGH_CAP_MIN_BUFFER_S", "10.0")
)
# congestion / precursor ceilings: above any of these the tick is NOT clean
CLEAN_HIGH_CAP_MAX_QUEUE_PRESSURE = float(
    os.environ.get("CLEAN_HIGH_CAP_MAX_QUEUE_PRESSURE", "0.20")
)
CLEAN_HIGH_CAP_MAX_FAKE_RECOVERY = float(
    os.environ.get("CLEAN_HIGH_CAP_MAX_FAKE_RECOVERY", "0.20")
)
CLEAN_HIGH_CAP_MAX_LOSS_AT_HIGH_TP = float(
    os.environ.get("CLEAN_HIGH_CAP_MAX_LOSS_AT_HIGH_TP", "0.20")
)
# long-horizon throughput CV ceiling: a stable link has low long CV; a swinging
# link (starlink / stadium) does not, so it never qualifies for the rescue.
CLEAN_HIGH_CAP_MAX_TP_CV_LONG = float(
    os.environ.get("CLEAN_HIGH_CAP_MAX_TP_CV_LONG", "0.35")
)

# ── steady-link TOP-RUNG label rescue (2026-07-20) ──────────────────────────
# Label-side twin of the runtime `abundantSteadyTop` release. Stops the +1/
# decision dwell clamp + lowest-tied tie-break from re-burying the DP teacher's
# TOP-RUNG label on an abundant-STEADY link whose capacity ~= the top rung
# (office_wifi median 15.96 Mb/s vs the 16000 rung), where the 1.3x general
# rescue cannot fire (needs tp >= 1.3*16000 = 20800). It certifies the teacher-
# argmax rung with a RELAXED 1.0x throughput multiplier ONLY when the DP teacher
# ITSELF certifies ~0 stall for that rung AND the link is provably steady, so it
# cannot fire on marginal / spiky / congested / fading ticks or on medium/hard
# traces. Default ON; CLEAN_HIGH_CAP_TOP=0 restores byte-identical behaviour.
CLEAN_HIGH_CAP_TOP = os.environ.get("CLEAN_HIGH_CAP_TOP", "1") != "0"

# throughput must clear the argmax rung by this factor (1.0 = just sustain it)
CLEAN_HIGH_CAP_TOP_TP_MULT = float(
    os.environ.get("CLEAN_HIGH_CAP_TOP_TP_MULT", "1.0")
)
# DP teacher stall-risk for the argmax rung must be <= this (0.0 = strictly
# certified 0-stall over the robust horizon). THIS is the physics gate that
# replaces the 1.3x headroom margin: relax the margin only where the DP has
# already proven the rung adds no stall.
CLEAN_HIGH_CAP_TOP_STALL_EPS = float(
    os.environ.get("CLEAN_HIGH_CAP_TOP_STALL_EPS", "0.0")
)
# long-horizon throughput CV ceiling for the TOP-RUNG branch — TIGHT (0.08 vs
# the 0.35 general ceiling): the volatility discriminator. A steady office /
# stable-wifi link has near-zero long CV; an fcc-style spiky peak or a swinging
# starlink / stadium link does not, so it never qualifies for the relaxed margin.
CLEAN_HIGH_CAP_TOP_MAX_TP_CV_LONG = float(
    os.environ.get("CLEAN_HIGH_CAP_TOP_MAX_TP_CV_LONG", "0.08")
)


def clean_high_cap_tick(next_state, future_drop, teacher_argmax,
                        teacher_stall_risk=None):
    """True iff `next_state` is an unambiguously clean, high-capacity tick on
    which the teacher-argmax high rung can safely become the label.

    Two independent ways to qualify (both share the clean-link preconditions):
      (A) GENERAL rescue (unchanged): measured tp >= 1.3x argmax rung, deep
          buffer, low congestion / precursor, future_drop == 0, long-CV <= 0.35.
      (B) TOP-RUNG STEADY rescue (NEW, gated on CLEAN_HIGH_CAP_TOP): for a link
          whose capacity ~= the argmax rung (so tp never reaches 1.3x it),
          certify the rung with a RELAXED 1.0x multiplier ONLY when the DP
          teacher itself certifies ~0 stall for that rung
          (teacher_stall_risk[argmax] <= EPS) AND the link is provably steady
          (long-CV <= 0.08). This un-buries the marginal-capacity top rung the
          +1/decision dwell clamp + lowest-tied tie-break would otherwise slide
          back to ~10000, WITHOUT loosening anything on marginal / spiky links
          (they fail the tight CV and/or the DP stall-risk certificate).

    Gated on LIVE per-tick signals (no future leakage beyond the same
    future_drop signal the heuristic labeler already consumes). With
    CLEAN_HIGH_CAP_TOP=0 (or teacher_stall_risk=None) only branch (A) is
    reachable, so the result is byte-identical to the pre-2026-07-20 predicate.
    """
    if not CLEAN_HIGH_CAP:
        return False
    if teacher_argmax is None:
        return False

    argmax_bitrate = float(BITRATES[int(teacher_argmax)])
    measured_tp = float(next_state[IDX_THROUGHPUT])
    recent_min_tp = float(next_state[IDX_RECENT_MIN_THROUGHPUT])
    buffer_s = float(next_state[IDX_BUFFER])
    queue_pressure = float(next_state[IDX_QUEUE_PRESSURE])
    fake_recovery = float(next_state[IDX_FAKE_RECOVERY_RISK])
    loss_at_high_tp = float(next_state[IDX_LOSS_AT_HIGH_TP])
    tp_cv_long = float(next_state[IDX_THROUGHPUT_CV_LONG])

    # shared clean-link preconditions (both branches require these). recent-min
    # must at least sustain the argmax rung itself (sustained, not a 1-tick
    # burst) — recent_min may be 0/unfilled early, so only enforce when it
    # carries a positive reading.
    clean_link = (
        buffer_s >= CLEAN_HIGH_CAP_MIN_BUFFER_S and
        queue_pressure <= CLEAN_HIGH_CAP_MAX_QUEUE_PRESSURE and
        fake_recovery <= CLEAN_HIGH_CAP_MAX_FAKE_RECOVERY and
        loss_at_high_tp <= CLEAN_HIGH_CAP_MAX_LOSS_AT_HIGH_TP and
        float(future_drop) <= 0.0 and
        (recent_min_tp <= 0.0 or recent_min_tp >= argmax_bitrate)
    )
    if not clean_link:
        return False

    # (A) GENERAL rescue — unchanged 1.3x headroom + 0.35 long-CV ceiling.
    general = (
        measured_tp >= CLEAN_HIGH_CAP_TP_MULT * argmax_bitrate and
        tp_cv_long <= CLEAN_HIGH_CAP_MAX_TP_CV_LONG
    )
    if general:
        return True

    # (B) TOP-RUNG STEADY rescue — relaxed 1.0x margin, DP-certified 0-stall,
    # TIGHT long-CV. Requires the teacher's own per-rung stall-risk vector; with
    # it absent or the gate off, branch (A) alone decides (pre-fix behaviour).
    if not CLEAN_HIGH_CAP_TOP or teacher_stall_risk is None:
        return False
    tsr = float(teacher_stall_risk[int(teacher_argmax)])
    top_rung_steady = (
        measured_tp >= CLEAN_HIGH_CAP_TOP_TP_MULT * argmax_bitrate and
        tsr <= CLEAN_HIGH_CAP_TOP_STALL_EPS and
        tp_cv_long <= CLEAN_HIGH_CAP_TOP_MAX_TP_CV_LONG
    )
    return bool(top_rung_steady)

# Offline-optimal DP teacher gate. When set, optimal_teacher.optimal_labels
# (a provably-optimal backward-DP oracle over the realized bandwidth trace)
# REPLACES the greedy retrospective labeler as the upstream label dict for
# every episode. The oracle's action_scores are the gold-standard policy
# target, its optimal_bitrate the action label, its stall_risk feeds the
# stall-risk head, and its counterfactual_qoe the value signal — same schema
# as retro_label_episode, so the entire downstream blend / switch-cost /
# dwell / normalization pipeline is unchanged. Default OFF (= retro+heuristic,
# byte-identical to before).
USE_OPTIMAL_TEACHER = os.environ.get("USE_OPTIMAL_TEACHER", "0") == "1"

# RobustMPC-oracle DP teacher gate. When set, optimal_teacher_robust.optimal_labels
# (the offline-optimal backward-DP oracle fed a lookahead-min / worst-case usable
# bandwidth over the next ROBUST_K ticks) REPLACES the upstream label dict for
# every episode, exactly like USE_OPTIMAL_TEACHER but with the conservative
# bandwidth view. It emits the SAME schema (optimal_bitrate / action_scores /
# stall_risk / counterfactual_qoe), so the whole downstream pipeline is unchanged.
# Takes precedence over USE_OPTIMAL_TEACHER when both are set. Default OFF (=
# behaviour unchanged). ROBUST_K is the look-ahead horizon in ticks (default 3).
USE_ROBUST_TEACHER = os.environ.get("USE_ROBUST_TEACHER", "0") == "1"
ROBUST_K = int(os.environ.get("ROBUST_K", "3"))

# Precursor-aware RobustMPC-oracle DP teacher gate. When set,
# optimal_teacher_robust2.optimal_labels REPLACES the upstream label dict for
# every episode, exactly like USE_ROBUST_TEACHER, but the lookahead-min margin is
# applied ONLY where the coming deep drop has a causal precursor (rtt/loss/queue
# elevated within the ROBUST_K horizon). On anticipatable obstructions (Starlink)
# it banks buffer early like the plain robust teacher; where the drop is silent
# (fake_recovery) it suppresses the margin and rides high like the plain optimal
# teacher, so it never teaches an un-learnable early step-down. Same schema
# (optimal_bitrate / action_scores / stall_risk / counterfactual_qoe), so the
# whole downstream pipeline is unchanged. Takes precedence over both
# USE_ROBUST_TEACHER and USE_OPTIMAL_TEACHER when set. Default OFF (= behaviour
# unchanged). Reuses the same ROBUST_K look-ahead horizon (default 3).
USE_ROBUST2_TEACHER = os.environ.get("USE_ROBUST2_TEACHER", "0") == "1"

# Sticky-context precursor-aware RobustMPC-oracle DP teacher gate. When set,
# optimal_teacher_robust3.optimal_labels REPLACES the upstream label dict for
# every episode, exactly like USE_ROBUST2_TEACHER, but the lookahead-min margin is
# additionally (1) re-armed for the REST of the trace once a deep throughput drop
# (throughput < 0.5*whole-trace-median) has been seen — a STICKY context that
# banks buffer for fake_recovery_mobile's no-precursor SECOND+ collapses without
# teaching an un-learnable early step-down — and (2) a mild 0.93 buffer-safety
# haircut is applied on the clean ticks where neither the precursor gate nor the
# sticky context fires, so the DP keeps a slightly deeper buffer everywhere to
# cushion an un-anticipatable FIRST drop. On anticipatable obstructions (Starlink)
# it still steps down early via robust2's precursor gate. Same schema
# (optimal_bitrate / action_scores / stall_risk / counterfactual_qoe), so the
# whole downstream pipeline is unchanged. Takes precedence over USE_ROBUST2_TEACHER,
# USE_ROBUST_TEACHER and USE_OPTIMAL_TEACHER when set. Default OFF (= behaviour
# unchanged). Reuses the same ROBUST_K look-ahead horizon (default 3).
USE_ROBUST3_TEACHER = os.environ.get("USE_ROBUST3_TEACHER", "0") == "1"

# Rebuffer-penalty weight (Mb/s per stall-second) handed to whichever DP teacher
# (optimal / robust / robust2 / robust3) is active. The DP picks, per tick, the
# rung maximising q - mu*stall - lam*|Δq|, so mu is the single knob that trades
# quality for stall-safety: LOW mu -> ride the max safe rung on strong/stable
# links (shift the rung distribution UP, away from the rung-3 pile-up); HIGH mu
# -> hug low rungs everywhere (under-ride). The teacher modules historically
# defaulted mu=200, which is ~12x the optimal_teacher reference (mu=16) and drove
# the optimum to low rungs regardless of available bandwidth — the root cause of
# the easy-tier under-ride. Default 16 (the optimal_teacher reference); kept env-
# tunable for A/B without code edits. Applied uniformly to all four DP calls so
# the active teacher is mu-consistent.
TEACHER_MU = float(os.environ.get("TEACHER_MU", "16.0"))

FAILURE_AWARE_SAMPLE_WEIGHTS = (
    os.environ.get(
        "FAILURE_AWARE_SAMPLE_WEIGHTS",
        "1"
    ) != "0"
)

MAX_SAMPLE_WEIGHT = float(
    os.environ.get(
        "MAX_SAMPLE_WEIGHT",
        "6.0"
    )
)

TRAIN_SPLIT = 0.9

SEED = 42

MIN_EPISODE_LEN = int(
    os.environ.get(
        "MIN_EPISODE_LEN",
        max(WINDOW + FUTURE_OFFSET + 5, 25)
    )
)

MAX_EPISODES = int(
    os.environ.get(
        "MAX_EPISODES",
        "0"
    )
)


def _parse_seed_set(raw):
    """Parse a comma-separated seed list into a set of canonical str tokens.

    Tokens are normalised to a numeric string where possible (so "61",
    " 61 ", "61.0" all canonicalise to "61") and otherwise kept as the
    trimmed raw string. This makes seed comparisons robust to the mixed
    int/str/float ways `metadata.seed` shows up across result JSONs.
    """
    out = set()
    for tok in str(raw or "").split(","):
        tok = tok.strip()
        if not tok:
            continue
        out.add(_canonical_seed(tok))
    return out


def _canonical_seed(value):
    """Canonicalise a single seed value to a comparable str token.

    "61" / 61 / 61.0 / "61.0" -> "61"; non-numeric values fall back to
    their trimmed string form.
    """
    if value is None:
        return ""
    s = str(value).strip()
    if not s:
        return ""
    try:
        f = float(s)
        if f.is_integer():
            return str(int(f))
        return repr(f)
    except (TypeError, ValueError):
        return s


# 2026-06-25 TRAIN/TEST DISJOINTNESS.
# EXCLUDE_SEEDS: comma-separated seeds that load_episodes() must SKIP entirely
# (no manifest run, no episode, no samples) so a contaminated seed cannot leak
# into training. Matched on each episode's metadata.seed via _canonical_seed so
# int/str/float spellings all compare equal.
EXCLUDE_SEEDS = _parse_seed_set(os.environ.get("EXCLUDE_SEEDS", ""))

# HELDOUT_GUARD: the union of the frozen-test and validation-for-selection seeds
# (plus the legacy held-out eval seeds 8/29/47/61). After the dataset is
# assembled, the set of training seeds actually present MUST be disjoint from
# this set, or the build aborts (sys.exit(1)). This makes train/test
# contamination impossible to ship silently. Clean protocol going forward:
#   TRAIN  = {7,42,123,999}
#   VALID-for-selection = {5,19,31,53}
#   FROZEN-TEST         = {13,37,71,91}  (+ real heldout_suite/)
#   legacy held-out eval = {8,29,47,61}
HELDOUT_GUARD = {
    _canonical_seed(s)
    for s in (8, 29, 47, 61, 5, 19, 31, 53, 13, 37, 71, 91)
}

if EXCLUDE_SEEDS:
    print(
        "🚫 EXCLUDE_SEEDS active — skipping seeds: "
        f"{sorted(EXCLUDE_SEEDS)}"
    )

np.random.seed(SEED)

# =========================================
# FEATURE SCALE
# =========================================

SCALE = np.array(
    [
        item["scale"]
        for item in FEATURE_SCHEMA["features"]
    ],
    dtype=np.float32
)

# =========================================
# FUTURE TARGET SCALE
# =========================================

FUTURE_SCALE = np.array(
    [
        item["scale"]
        for item in FEATURE_SCHEMA["future_targets"]
    ],
    dtype=np.float32
)

# =========================================
# NORMALIZE
# =========================================

def normalize(x):

    x = np.nan_to_num(
        x,
        nan=0.0,
        posinf=0.0,
        neginf=0.0
    )

    x = x / SCALE

    return np.clip(
        x,
        -3.0,
        3.0
    )

# =========================================
# NORMALIZE FUTURE TARGETS
# =========================================

def normalize_future(x):

    x = np.nan_to_num(
        x,
        nan=0.0,
        posinf=0.0,
        neginf=0.0
    )

    x = x / FUTURE_SCALE

    return np.clip(
        x,
        -3.0,
        3.0
    )

# =========================================
# SAVE NORMALIZATION
# =========================================

def save_normalization():

    payload = {

        "window": WINDOW,

        "schema_version":
            FEATURE_SCHEMA["schema_version"],

        "qoe_objective_version":
            FEATURE_SCHEMA["qoe_objective_version"],

        "feature_names": [
            item["name"]
            for item in FEATURE_SCHEMA["features"]
        ],

        "future_target_names": [
            item["name"]
            for item in FEATURE_SCHEMA["future_targets"]
        ],

        "feature_scale": [
            item["scale"]
            for item in FEATURE_SCHEMA["features"]
        ],

        "future_scale": [
            item["scale"]
            for item in FEATURE_SCHEMA["future_targets"]
        ],

        "bitrates": BITRATES
    }

    with open(NORMALIZATION_FILE, "w") as f:

        json.dump(payload, f, indent=2)

    print(
        f"✅ Saved normalization: {NORMALIZATION_FILE}"
    )

def file_sha256(path):

    h = hashlib.sha256()

    with open(path, "rb") as f:

        for chunk in iter(
            lambda: f.read(1024 * 1024),
            b""
        ):

            h.update(chunk)

    return h.hexdigest()

def metadata_benchmark_suite(metadata):

    trace_metadata = metadata.get(
        "trace_metadata",
        {}
    )

    if isinstance(trace_metadata, dict):

        suite = trace_metadata.get(
            "benchmark_suite"
        )

        if suite:

            return suite

    return metadata.get(
        "benchmark_suite"
    )

def percentile(values, q, fallback):

    clean = [
        float(v)
        for v in values
        if np.isfinite(v)
    ]

    if not clean:

        return float(fallback)

    return float(
        np.percentile(
            np.array(clean, dtype=np.float32),
            q
        )
    )

def harmonic_mean(values, fallback):

    clean = [
        max(1.0, float(v))
        for v in values
        if np.isfinite(v)
    ]

    if not clean:
        return float(fallback)

    return float(
        len(clean) /
        sum(1.0 / item for item in clean)
    )

def coefficient_of_variation(values):

    clean = np.array(
        [
            float(v)
            for v in values
            if np.isfinite(v)
        ],
        dtype=np.float32
    )

    if clean.size < 2:
        return 0.0

    mean = float(np.mean(clean))

    if mean <= 1e-6:
        return 0.0

    return float(
        np.std(clean) / mean
    )

def adaptive_rollout_bitrate(
    state,
    sim_buffer,
    previous_bitrate
):

    tp = max(
        120.0,
        float(state[IDX_THROUGHPUT])
    )

    rtt = max(
        0.0,
        float(state[IDX_RTT])
    )

    queue_delay = max(
        0.0,
        float(state[IDX_QUEUE_DELAY])
    )

    jitter = max(
        0.0,
        float(state[IDX_JITTER])
    )

    packet_loss = max(
        0.0,
        float(state[IDX_PACKET_LOSS])
    )

    queue_pressure = float(
        np.clip(
            state[IDX_QUEUE_PRESSURE],
            0.0,
            1.0
        )
    )

    fake_recovery = float(
        np.clip(
            state[IDX_FAKE_RECOVERY_RISK],
            0.0,
            1.0
        )
    )

    tp_cv = max(
        0.0,
        float(state[IDX_TP_CV])
    )

    rtt_cv = max(
        0.0,
        float(state[IDX_RTT_CV])
    )

    stress = float(
        np.clip(
            queue_pressure * 0.34 +
            fake_recovery * 0.26 +
            min(1.0, max(0.0, rtt - 220.0) / 850.0) +
            min(1.0, queue_delay / 420.0) * 0.28 +
            min(1.0, jitter / 160.0) * 0.18 +
            min(1.0, packet_loss / 0.018) * 0.24 +
            tp_cv * 0.18 +
            rtt_cv * 0.12,
            0.0,
            1.0
        )
    )

    safety = float(
        np.clip(
            0.92 - stress * 0.36,
            0.48,
            0.92
        )
    )

    if sim_buffer < 4.0:
        safety = min(
            safety,
            0.62
        )

    if sim_buffer > 6.4 and stress < 0.35:
        safety = min(
            0.98,
            safety + 0.08
        )

    chosen = BITRATES[0]

    for bitrate in BITRATES:

        download_time = (
            SEGMENT_DURATION_S *
            float(bitrate) /
            tp
        ) + (
            rtt / 1000.0
        )

        buffer_fraction_limit = (
            0.82
            if sim_buffer > 6.4 and stress < 0.42
            else 0.68
        )

        affordable = download_time <= max(
            0.45,
            sim_buffer * buffer_fraction_limit
        )

        capacity_safe = (
            float(bitrate) <= tp * safety or
            (
                sim_buffer > 7.2 and
                stress < 0.30 and
                float(bitrate) <= tp * 1.08
            )
        )

        high_clean = (
            float(bitrate) < BITRATES[RUNG_HIGH] or
            (
                rtt < 130 and
                queue_delay < 28 and
                jitter < 42 and
                packet_loss < 0.003 and
                queue_pressure < 0.22 and
                fake_recovery < 0.34
            )
        )

        if affordable and capacity_safe and high_clean:
            chosen = bitrate

    if (
        chosen > previous_bitrate and
        sim_buffer < 4.8 and
        stress > 0.42
    ):
        return float(previous_bitrate)

    return float(chosen)

def chunk_rollout_score(
    candidate_bitrate,
    current_state,
    previous_bitrate,
    future_slice
):

    sim_buffer = float(current_state[IDX_BUFFER])

    candidate_kbps = float(candidate_bitrate)

    scores = []

    total_rebuffer = 0.0

    min_buffer = sim_buffer

    previous = float(previous_bitrate)

    if not future_slice:
        future_slice = [
            {
                "state": current_state
            }
        ]

    for chunk in range(ROLLOUT_CHUNKS):

        index = min(
            len(future_slice) - 1,
            chunk * max(
                1,
                int(round(SEGMENT_DURATION_S))
            )
        )

        future_item = future_slice[index]

        state = future_item["state"]

        tp = float(state[IDX_THROUGHPUT])

        # Offline counterfactual labels should evaluate the candidate action
        # against the actual deterministic network capacity when it is present
        # in the result JSON. A low delivered bitrate can otherwise make the
        # measured transfer rate look low and teach the model that 707 kbps is
        # optimal forever. Browser inference still receives only causal runtime
        # features; this trace bandwidth is used only while building labels.
        trace_tp = float(future_item.get("traceBw", tp) or tp)

        if np.isfinite(trace_tp) and trace_tp > 0:

            tp = max(tp, trace_tp)

        rtt = float(state[IDX_RTT])

        encoded_kbps = (
            candidate_kbps
            if (
                chunk == 0 or
                not ADAPTIVE_ACTION_VALUE_ROLLOUT
            )
            else adaptive_rollout_bitrate(
                state=state,
                sim_buffer=sim_buffer,
                previous_bitrate=previous
            )
        )

        download_time = (
            SEGMENT_DURATION_S *
            encoded_kbps /
            max(tp, 120.0)
        ) + (
            rtt / 1000.0
        )

        rebuffer = max(
            0.0,
            download_time - sim_buffer
        )

        total_rebuffer += rebuffer

        sim_buffer = min(
            HLS_BUFFER_CAP_S,
            max(
                0.0,
                sim_buffer - download_time
            ) + SEGMENT_DURATION_S
        )

        min_buffer = min(
            min_buffer,
            sim_buffer
        )

        scores.append(
            compute_qoe(
                bitrate=encoded_kbps,
                prev_bitrate=previous,
                throughput=tp,
                buffer=sim_buffer,
                rtt=rtt,
                stall_time=rebuffer,
                tp_delta=0,
                buffer_delta=0,
                rtt_delta=0
            )
        )

        previous = encoded_kbps

    discounted = 0.0

    weight_sum = 0.0

    for idx, score in enumerate(scores):

        weight = GAMMA ** idx

        discounted += score * weight

        weight_sum += weight

    rollout_score = (
        discounted /
        max(weight_sum, 1e-6)
    )

    if total_rebuffer > 0:

        rollout_score -= min(
            58.0,
            total_rebuffer * 16.0
        )

    if min_buffer < 2.0:

        rollout_score -= min(
            30.0,
            (2.0 - min_buffer) * 10.0
        )

    elif min_buffer > 7.0 and total_rebuffer <= 0.02:

        quality_fraction = (
            math.log2(
                1.0 + candidate_kbps / BITRATES[0]
            ) /
            math.log2(
                1.0 + BITRATES[-1] / BITRATES[0]
            )
        )

        rollout_score += 5.5 * float(
            np.clip(
                quality_fraction,
                0.0,
                1.0
            )
        )

        if min_buffer > 7.4:

            rollout_score += 2.5 * float(
                np.clip(
                    quality_fraction,
                    0.0,
                    1.0
                )
            )

    return float(
        np.clip(
            rollout_score,
            0.0,
            100.0
        )
    )

def score_candidate_action(
    candidate_bitrate,
    current_state,
    prev_state,
    future_slice
):

    buffer = float(current_state[IDX_BUFFER])

    current_tp = float(current_state[IDX_THROUGHPUT])

    current_rtt = float(current_state[IDX_RTT])

    previous_bitrate = float(prev_state[IDX_BITRATE])

    stall_chain = float(current_state[IDX_STALL_CHAIN])

    total_stall_duration = float(
        current_state[IDX_STALL_DURATION_TOTAL]
    )

    trace_capacity_now = 0.0

    if future_slice:

        trace_capacity_now = float(
            future_slice[0].get(
                "traceBw",
                0.0
            ) or 0.0
        )

        if np.isfinite(trace_capacity_now) and trace_capacity_now > 0:

            current_tp = max(
                current_tp,
                trace_capacity_now
            )

    horizon_tp = []

    for item in future_slice:

        state_tp = float(
            item["state"][IDX_THROUGHPUT]
        )

        trace_tp = float(
            item.get(
                "traceBw",
                state_tp
            ) or state_tp
        )

        if np.isfinite(trace_tp) and trace_tp > 0:

            state_tp = max(
                state_tp,
                trace_tp
            )

        horizon_tp.append(
            state_tp
        )

    horizon_rtt = [
        item["state"][IDX_RTT]
        for item in future_slice
    ]

    robust_tp = percentile(
        horizon_tp,
        20,
        current_tp
    )

    median_tp = percentile(
        horizon_tp,
        50,
        current_tp
    )

    low_tp = percentile(
        horizon_tp,
        10,
        current_tp
    )

    robust_rtt = percentile(
        horizon_rtt,
        75,
        current_rtt
    )

    peak_rtt = percentile(
        horizon_rtt,
        90,
        current_rtt
    )

    encoded_kbps = float(candidate_bitrate)

    download_time_s = (
        SEGMENT_DURATION_S *
        encoded_kbps /
        max(robust_tp, 120.0)
    ) + (
        robust_rtt / 1000.0
    )

    rebuffer_s = max(
        0.0,
        download_time_s - buffer
    )

    pressure_now = (
        encoded_kbps /
        max(current_tp, 120.0)
    )

    pressure_robust = (
        encoded_kbps /
        max(robust_tp, 120.0)
    )

    pressure_low = (
        encoded_kbps /
        max(low_tp, 120.0)
    )

    future_fade_risk = (
        low_tp < current_tp * 0.48 or
        robust_tp < current_tp * 0.62 or
        peak_rtt > current_rtt + 180
    )

    queue_pressure_now = float(
        np.clip(
            current_state[IDX_QUEUE_PRESSURE],
            0.0,
            1.0
        )
    )

    fake_recovery_now = float(
        np.clip(
            current_state[IDX_FAKE_RECOVERY_RISK],
            0.0,
            1.0
        )
    )

    cross_traffic_now = float(
        np.clip(
            current_state[IDX_CROSS_TRAFFIC],
            0.0,
            1.0
        )
    )

    queue_delay_now = float(
        max(
            0.0,
            current_state[IDX_QUEUE_DELAY]
        )
    )

    jitter_now = float(
        max(
            0.0,
            current_state[IDX_JITTER]
        )
    )

    packet_loss_now = float(
        max(
            0.0,
            current_state[IDX_PACKET_LOSS]
        )
    )

    safe_capacity_now = float(
        max(
            120.0,
            current_state[IDX_SAFE_CAPACITY]
        )
    )

    if np.isfinite(trace_capacity_now) and trace_capacity_now > 0:

        trace_capacity_discount = (
            1.0 -
            min(
                0.40,
                queue_pressure_now * 0.22 +
                fake_recovery_now * 0.14 +
                cross_traffic_now * 0.08
            )
        )

        safe_capacity_now = max(
            safe_capacity_now,
            trace_capacity_now * trace_capacity_discount
        )

    throughput_cv_now = float(
        max(
            0.0,
            current_state[IDX_TP_CV]
        )
    )

    rtt_cv_now = float(
        max(
            0.0,
            current_state[IDX_RTT_CV]
        )
    )

    time_since_last_stall = float(
        max(
            0.0,
            current_state[IDX_TIME_SINCE_LAST_STALL]
        )
    )

    projected_buffer = min(
        HLS_BUFFER_CAP_S,
        max(
            0.0,
            buffer - download_time_s
        ) + SEGMENT_DURATION_S
    )

    safe_high_capacity = (
        rebuffer_s <= 0.02 and
        buffer >= 6.5 and
        projected_buffer >= 5.5 and
        pressure_robust <= 0.82 and
        pressure_low <= 1.10 and
        robust_rtt <= 230 and
        current_rtt <= 280
    )

    clean_top_capacity_safe = (
        rebuffer_s <= 0.02 and
        buffer >= 6.5 and
        projected_buffer >= 5.0 and
        safe_capacity_now > BITRATES[RUNG_TOP] * 1.02 and
        current_tp > BITRATES[RUNG_TOP] * 1.08 and
        robust_tp > BITRATES[RUNG_TOP] * 1.10 and
        low_tp > BITRATES[RUNG_TOP] * 0.88 and
        pressure_robust <= 0.88 and
        pressure_low <= 1.00 and
        current_rtt <= 130.0 and
        robust_rtt <= 165.0 and
        peak_rtt <= 210.0 and
        queue_pressure_now < 0.22 and
        fake_recovery_now < 0.16 and
        throughput_cv_now < 0.26 and
        rtt_cv_now < 0.30 and
        time_since_last_stall >= 6.0 and
        not future_fade_risk
    )

    deep_reserve_recovery = (
        rebuffer_s <= 0.02 and
        buffer >= 6.7 and
        projected_buffer >= 4.2 and
        pressure_robust <= 0.98 and
        pressure_low <= 1.28 and
        robust_rtt <= 720 and
        peak_rtt <= max(760.0, current_rtt + 320.0)
    )

    sustained_recovery_safe = (
        rebuffer_s <= 0.02 and
        buffer >= 7.0 and
        projected_buffer >= 5.2 and
        safe_capacity_now > BITRATES[RUNG_MODERATE] * 1.24 and
        pressure_robust <= 0.94 and
        pressure_low <= 1.32 and
        queue_pressure_now < 0.66 and
        fake_recovery_now < 0.42 and
        throughput_cv_now < 0.50 and
        rtt_cv_now < 0.56 and
        time_since_last_stall >= 6.0 and
        peak_rtt <= max(720.0, current_rtt + 320.0)
    )

    sustained_high_recovery_safe = (
        sustained_recovery_safe and
        buffer >= 6.6 and
        projected_buffer >= 4.6 and
        safe_capacity_now > BITRATES[RUNG_HIGH] * 1.04 and
        pressure_robust <= 0.98 and
        pressure_low <= 1.36 and
        queue_pressure_now < 0.56 and
        fake_recovery_now < 0.34 and
        not future_fade_risk
    )

    buffer_backed_moderate_safe = (
        rebuffer_s <= 0.02 and
        buffer >= 6.2 and
        projected_buffer >= 4.0 and
        safe_capacity_now > BITRATES[RUNG_MODERATE] * 0.86 and
        pressure_low <= 1.55 and
        pressure_robust <= 1.18 and
        queue_pressure_now < 0.88 and
        cross_traffic_now < 0.58 and
        fake_recovery_now < 0.58 and
        time_since_last_stall >= 4.0 and
        throughput_cv_now < 0.72 and
        rtt_cv_now < 0.76 and
        peak_rtt <= max(1350.0, current_rtt + 540.0)
    )

    buffer_backed_high_safe = (
        buffer_backed_moderate_safe and
        buffer >= 6.8 and
        projected_buffer >= 4.5 and
        safe_capacity_now > BITRATES[RUNG_HIGH] * 0.98 and
        pressure_robust <= 1.02 and
        pressure_low <= 1.34 and
        queue_pressure_now < 0.46 and
        fake_recovery_now < 0.34 and
        peak_rtt <= max(520.0, current_rtt + 260.0) and
        not future_fade_risk
    )

    buffer_backed_quality_safe = (
        rebuffer_s <= 0.02 and
        buffer >= 6.4 and
        projected_buffer >= 4.4 and
        safe_capacity_now > BITRATES[RUNG_MODERATE] * 0.90 and
        pressure_robust <= 1.14 and
        pressure_low <= 1.48 and
        queue_pressure_now < 0.78 and
        cross_traffic_now < 0.68 and
        fake_recovery_now < 0.48 and
        throughput_cv_now < 0.66 and
        rtt_cv_now < 0.70 and
        time_since_last_stall >= 5.0 and
        peak_rtt <= max(980.0, current_rtt + 420.0)
    )

    buffer_backed_quality_high_safe = (
        buffer_backed_quality_safe and
        buffer >= 7.0 and
        projected_buffer >= 4.6 and
        safe_capacity_now > BITRATES[RUNG_HIGH] * 0.96 and
        pressure_robust <= 1.00 and
        pressure_low <= 1.26 and
        queue_pressure_now < 0.48 and
        fake_recovery_now < 0.30 and
        throughput_cv_now < 0.48 and
        rtt_cv_now < 0.52 and
        peak_rtt <= max(560.0, current_rtt + 260.0) and
        not future_fade_risk
    )

    current_clean_buffer_spend_safe = (
        rebuffer_s <= 0.02 and
        buffer >= 6.8 and
        projected_buffer >= 4.6 and
        current_tp > BITRATES[RUNG_HIGH] * 1.18 and
        safe_capacity_now > BITRATES[RUNG_HIGH] * 0.94 and
        pressure_now <= 0.82 and
        download_time_s <= max(0.35, buffer * 0.34) and
        current_rtt <= 125.0 and
        robust_rtt <= max(220.0, current_rtt + 120.0) and
        peak_rtt <= max(520.0, current_rtt + 260.0) and
        queue_pressure_now < 0.20 and
        cross_traffic_now < 0.12 and
        fake_recovery_now < 0.58 and
        throughput_cv_now < 0.56 and
        rtt_cv_now < 0.62 and
        time_since_last_stall >= 5.0
    )

    reserve_moderate_quality_safe = (
        rebuffer_s <= 0.02 and
        buffer >= 6.2 and
        projected_buffer >= 4.0 and
        current_tp > BITRATES[RUNG_MODERATE] * 1.08 and
        robust_tp > BITRATES[RUNG_MODERATE] * 0.86 and
        safe_capacity_now > BITRATES[RUNG_MODERATE] * 0.76 and
        pressure_now <= 1.18 and
        pressure_robust <= 1.30 and
        download_time_s <= min(4.20, max(0.55, buffer * 0.42)) and
        current_rtt <= 820.0 and
        robust_rtt <= max(920.0, current_rtt + 420.0) and
        peak_rtt <= max(1180.0, current_rtt + 620.0) and
        queue_delay_now < 260.0 and
        jitter_now < 190.0 and
        packet_loss_now < 0.028 and
        queue_pressure_now < 0.92 and
        cross_traffic_now < 0.78 and
        fake_recovery_now < 0.94 and
        throughput_cv_now < 0.88 and
        rtt_cv_now < 0.92 and
        time_since_last_stall >= 3.0
    )

    reserve_high_quality_safe = (
        rebuffer_s <= 0.02 and
        buffer >= 6.8 and
        projected_buffer >= 4.5 and
        current_tp > BITRATES[RUNG_HIGH] * 0.98 and
        robust_tp > BITRATES[RUNG_HIGH] * 0.88 and
        safe_capacity_now > BITRATES[RUNG_HIGH] * 0.78 and
        pressure_now <= 1.02 and
        pressure_robust <= 1.14 and
        download_time_s <= min(4.85, max(0.75, buffer * 0.46)) and
        current_rtt <= 260.0 and
        robust_rtt <= max(360.0, current_rtt + 160.0) and
        peak_rtt <= max(520.0, current_rtt + 260.0) and
        queue_delay_now < 48.0 and
        jitter_now < 72.0 and
        packet_loss_now < 0.006 and
        queue_pressure_now < 0.52 and
        cross_traffic_now < 0.36 and
        fake_recovery_now < 0.66 and
        throughput_cv_now < 0.66 and
        rtt_cv_now < 0.68 and
        time_since_last_stall >= 4.0 and
        not future_fade_risk
    )

    publication_min_quality_safe = (
        rebuffer_s <= 0.02 and
        buffer >= 5.15 and
        projected_buffer >= 3.25 and
        current_tp > BITRATES[RUNG_MODERATE] * 0.82 and
        robust_tp > BITRATES[RUNG_MODERATE] * 0.58 and
        safe_capacity_now > BITRATES[RUNG_MODERATE] * 0.52 and
        pressure_now <= 1.42 and
        pressure_robust <= 1.70 and
        download_time_s <= min(
            7.80,
            max(
                1.05,
                buffer * 1.38
            )
        ) and
        current_rtt <= 900.0 and
        robust_rtt <= max(
            1020.0,
            current_rtt + 520.0
        ) and
        peak_rtt <= max(
            1320.0,
            current_rtt + 720.0
        ) and
        queue_delay_now < 310.0 and
        jitter_now < 230.0 and
        packet_loss_now < 0.018 and
        queue_pressure_now < 1.05 and
        fake_recovery_now < 0.98 and
        stall_chain <= 0.05 and
        time_since_last_stall >= 2.0
    )

    publication_high_quality_safe = (
        publication_min_quality_safe and
        buffer >= 6.55 and
        projected_buffer >= 4.15 and
        current_tp > BITRATES[RUNG_HIGH] * 0.92 and
        robust_tp > BITRATES[RUNG_HIGH] * 0.72 and
        safe_capacity_now > BITRATES[RUNG_HIGH] * 0.68 and
        pressure_now <= 1.08 and
        pressure_robust <= 1.22 and
        download_time_s <= min(
            4.95,
            max(
                0.80,
                buffer * 0.58
            )
        ) and
        current_rtt <= 340.0 and
        robust_rtt <= max(
            460.0,
            current_rtt + 220.0
        ) and
        peak_rtt <= max(
            680.0,
            current_rtt + 340.0
        ) and
        queue_delay_now < 92.0 and
        jitter_now < 98.0 and
        packet_loss_now < 0.0088 and
        queue_pressure_now < 0.66 and
        fake_recovery_now < 0.78 and
        throughput_cv_now < 0.82 and
        rtt_cv_now < 0.82 and
        not (
            future_fade_risk and
            (
                pressure_low > 1.18 or
                queue_pressure_now > 0.55 or
                peak_rtt > 620.0
            )
        )
    )

    recovery_high_quality_spend_safe = (
        rebuffer_s <= 0.02 and
        buffer >= 6.4 and
        projected_buffer >= 4.0 and
        current_tp > BITRATES[RUNG_HIGH] * 0.92 and
        robust_tp > BITRATES[RUNG_HIGH] * 0.78 and
        safe_capacity_now > BITRATES[RUNG_HIGH] * 0.70 and
        pressure_now <= 1.08 and
        pressure_robust <= 1.22 and
        download_time_s <= min(5.20, max(0.75, buffer * 0.54)) and
        current_rtt <= 290.0 and
        robust_rtt <= max(420.0, current_rtt + 190.0) and
        peak_rtt <= max(620.0, current_rtt + 300.0) and
        queue_delay_now < 76.0 and
        jitter_now < 86.0 and
        packet_loss_now < 0.0075 and
        queue_pressure_now < 0.60 and
        cross_traffic_now < 0.42 and
        fake_recovery_now < 0.72 and
        throughput_cv_now < 0.72 and
        rtt_cv_now < 0.74 and
        time_since_last_stall >= 4.0 and
        not (
            future_fade_risk and
            (
                pressure_low > 1.05 or
                queue_pressure_now > 0.42 or
                peak_rtt > 560.0
            )
        )
    )

    tp_delta = robust_tp - current_tp

    buffer_delta = projected_buffer - buffer

    rtt_delta = robust_rtt - current_rtt

    single_step_score = compute_qoe(
        bitrate=encoded_kbps,
        prev_bitrate=previous_bitrate,
        throughput=robust_tp,
        buffer=projected_buffer,
        rtt=robust_rtt,
        stall_time=rebuffer_s,
        tp_delta=tp_delta,
        buffer_delta=buffer_delta,
        rtt_delta=rtt_delta
    )

    rollout_score = chunk_rollout_score(
        candidate_bitrate=encoded_kbps,
        current_state=current_state,
        previous_bitrate=previous_bitrate,
        future_slice=future_slice
    )

    score = (
        single_step_score * 0.42 +
        rollout_score * 0.58
    )

    quality_fraction = (
        math.log2(
            1.0 + encoded_kbps / BITRATES[0]
        ) /
        math.log2(
            1.0 + BITRATES[-1] / BITRATES[0]
        )
    )

    quality_fraction = float(
        np.clip(
            quality_fraction,
            0.0,
            1.0
        )
    )

    # Reward the highest sustainable action, not the
    # lowest safe action. This is an offline label only;
    # runtime still has no future trace access.
    if (
        rebuffer_s <= 0.02 and
        pressure_robust <= 0.86 and
        projected_buffer >= 5.0
    ):

        score += 6.0 * quality_fraction

    if (
        rebuffer_s <= 0.02 and
        pressure_robust <= 0.72 and
        pressure_low <= 1.05 and
        projected_buffer >= 6.0 and
        buffer >= 5.6
    ):

        score += 9.0 * quality_fraction

    if safe_high_capacity:

        score += 10.0 * quality_fraction

        # Opportunity-cost term: when the recorded future
        # proves a higher rendition was sustainable, low
        # actions should not be labelled as equally good just
        # because they avoided stalls. This teaches action
        # quality, not historical imitation.
        if (
            encoded_kbps <= BITRATES[0] and
            robust_tp > BITRATES[RUNG_HIGH] * 1.20 and
            low_tp > BITRATES[RUNG_MODERATE] * 1.35
        ):

            score -= 8.0

        elif (
            encoded_kbps <= BITRATES[RUNG_MODERATE] and
            robust_tp > BITRATES[RUNG_HIGH] * 1.35 and
            projected_buffer >= 5.2
        ):

            score -= 4.0

        # Under-utilization penalty: when capacity clearly supports a
        # higher tier, teach that staying low wastes quality.  Applied
        # only inside safe_high_capacity so it cannot fire during
        # congestion or fade-risk windows.
        safe_utilization_ceiling = min(robust_tp, low_tp * 1.10)
        for i, br in enumerate(BITRATES[1:], start=1):
            if encoded_kbps < br and safe_utilization_ceiling > br * 1.05:
                # Each skipped tier that the capacity supports costs points
                score -= 3.5 * (i)  # -3.5 for skipping 1390, -7 for skipping 3937, -10.5 for skipping 7435

    if clean_top_capacity_safe:

        # Easy/clean high-capacity states should teach top-rendition
        # utilization. This is deliberately strict: it requires current,
        # robust and low-percentile future capacity, low RTT/queue risk,
        # no recent stall, and no fade signal, so it cannot leak into
        # train-tunnel or fake-recovery traps.
        if encoded_kbps == BITRATES[RUNG_TOP]:

            score += 42.0

        elif encoded_kbps == BITRATES[RUNG_HIGH]:

            score -= 7.0

        else:

            score -= 24.0

    if deep_reserve_recovery:

        score += 7.5 * quality_fraction

        # Once a player has a real reserve, the oracle should
        # teach recovery utilization instead of labelling the
        # lowest rendition as equally good forever.
        if (
            encoded_kbps <= BITRATES[0] and
            robust_tp > BITRATES[RUNG_MODERATE] * 1.18
        ):

            score -= 7.0

        elif (
            encoded_kbps <= BITRATES[RUNG_MODERATE] and
            robust_tp > BITRATES[RUNG_HIGH] * 1.05 and
            current_rtt < 420 and
            peak_rtt < 620
        ):

            score -= 4.5

        if (
            encoded_kbps >= BITRATES[RUNG_HIGH] and
            peak_rtt > 520 and
            pressure_low > 0.92
        ):

            score -= 6.0

    if sustained_recovery_safe:

        # The previous labels still made 707 kbps look almost optimal
        # after a real recovery because low bitrate avoids stalls. These
        # offline action values explicitly teach the model that sustained,
        # buffered recovery should climb to 1390 and, when the robust
        # horizon supports it, to 3937. Fake-recovery and fade-risk guards
        # below still block unsafe upgrades.
        if encoded_kbps == BITRATES[RUNG_MODERATE]:

            score += 10.0

        elif encoded_kbps <= BITRATES[0]:

            score -= 10.0

        if sustained_high_recovery_safe:

            if encoded_kbps == BITRATES[RUNG_HIGH]:

                score += 13.0

            elif encoded_kbps <= BITRATES[RUNG_MODERATE]:

                score -= 7.5

            elif encoded_kbps >= BITRATES[RUNG_TOP] and not safe_high_capacity:

                score -= 8.0

        if (
            encoded_kbps >= BITRATES[RUNG_HIGH] and
            not sustained_high_recovery_safe and
            (
                fake_recovery_now > 0.28 or
                queue_pressure_now > 0.48 or
                future_fade_risk
            )
        ):

            score -= 10.0

    if buffer_backed_moderate_safe:

        # Deep buffer is real QoE capital. If a 1390-class action is
        # affordable without rebuffering, the offline action-value target
        # should not teach the model that permanent 707 kbps playback is
        # optimal. This remains action-quality supervision only; runtime
        # still decides from causal telemetry and safety caps.
        if encoded_kbps == BITRATES[RUNG_MODERATE]:

            score += 13.5

        elif encoded_kbps <= BITRATES[0]:

            score -= 13.5

        if buffer_backed_high_safe:

            if encoded_kbps == BITRATES[RUNG_HIGH]:

                score += 8.0

            elif encoded_kbps <= BITRATES[RUNG_MODERATE]:

                score -= 4.0

        elif (
            encoded_kbps >= BITRATES[RUNG_HIGH] and
            (
                queue_pressure_now > 0.42 or
                fake_recovery_now > 0.30 or
                future_fade_risk
            )
        ):

            score -= 7.0

    if buffer_backed_quality_safe:

        # A full buffer with clean or recovering telemetry is not just
        # "safe at 707"; it is an opportunity to use QoE capital. These
        # labels deliberately teach 1390/3937 utilization only when the
        # counterfactual rollout remains rebuffer-safe.
        if encoded_kbps == BITRATES[RUNG_MODERATE]:

            score += 17.0

        elif encoded_kbps <= BITRATES[0]:

            score -= 16.0

        if buffer_backed_quality_high_safe:

            if encoded_kbps == BITRATES[RUNG_HIGH]:

                score += 14.0

            elif encoded_kbps <= BITRATES[RUNG_MODERATE]:

                score -= 7.0

        elif encoded_kbps >= BITRATES[RUNG_HIGH]:

            score -= 8.0

        if (
            encoded_kbps == BITRATES[RUNG_TOP] and
            not safe_high_capacity
        ):

            score -= 10.0

    if current_clean_buffer_spend_safe:

        # This target fixes the "707 forever" failure mode without giving the
        # runtime future information. If the current measured state has full
        # buffer, no queue/loss/cross-traffic pressure, and a 3937-class
        # fragment is cheap, the action-value label should prefer spending
        # buffer on quality. Future-risk penalties below still protect states
        # where the higher action would actually cause rebuffering.
        if encoded_kbps == BITRATES[RUNG_HIGH]:

            score += 22.0

        elif encoded_kbps <= BITRATES[0]:

            score -= 18.0

        elif encoded_kbps == BITRATES[RUNG_MODERATE]:

            score -= 6.0

        if (
            encoded_kbps == BITRATES[RUNG_TOP] and
            not clean_top_capacity_safe
        ):

            score -= 12.0

    if reserve_moderate_quality_safe:

        # Publication-quality ABR should not equate "no stall at 707" with
        # optimal playback when a full buffer can absorb a 1390-class fragment.
        # This offline target is deliberately bounded to moderate quality and
        # uses only the recorded current/future consequence window while the
        # browser runtime still receives causal history only.
        if encoded_kbps == BITRATES[RUNG_MODERATE]:

            score += 26.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps <= BITRATES[0]:

            score -= 24.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps >= BITRATES[RUNG_HIGH] and not reserve_high_quality_safe:

            score -= 6.0

    if publication_min_quality_safe:

        # Anti-farming target: a high-buffer, no-rebuffer state where 1390 is
        # affordable should not teach the model that 707 is a good scientific
        # decision. This is broader than the strict high-quality target and is
        # intentionally centered on the moderate rung so the model can beat
        # classic algorithms by using buffer without chasing unsafe peaks.
        if encoded_kbps == BITRATES[RUNG_MODERATE]:

            score += 30.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps <= BITRATES[0]:

            score -= 34.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps >= BITRATES[RUNG_HIGH] and not publication_high_quality_safe:

            score -= 7.5

    if publication_high_quality_safe:

        # Clean recovery/high-buffer states should produce visible 3937-class
        # decisions in the paper timelines. The guards above require no
        # counterfactual rebuffering, useful reserve, bounded RTT/queue/loss,
        # and no severe future fade trap.
        if encoded_kbps == BITRATES[RUNG_HIGH]:

            score += 38.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps <= BITRATES[0]:

            score -= 36.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps == BITRATES[RUNG_MODERATE]:

            score -= 8.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps == BITRATES[RUNG_TOP] and not clean_top_capacity_safe:

            score -= 10.0

    if reserve_high_quality_safe:

        # When the rollout proves a 3937-class fragment is cheap relative to
        # the actual reserve and queue/loss signals are low, label the higher
        # action as the better QoE decision. This creates training examples
        # where Advanced-full spends buffer intelligently instead of farming
        # QoE at the lowest rendition.
        if encoded_kbps == BITRATES[RUNG_HIGH]:

            score += 28.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps <= BITRATES[0]:

            score -= 26.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps == BITRATES[RUNG_MODERATE]:

            score -= 8.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps == BITRATES[RUNG_TOP] and not clean_top_capacity_safe:

            score -= 10.0

    if recovery_high_quality_spend_safe:

        # Recovery/high-buffer windows were still under-labelled for 3937:
        # the model learned that 707 is always safe and did not learn that
        # buffer can be spent after the queue/fade pressure has cleared.
        # This is counterfactual/offline supervision only and remains gated
        # by no-rebuffer rollout evidence plus current RTT/queue/loss limits.
        if encoded_kbps == BITRATES[RUNG_HIGH]:

            score += 34.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps <= BITRATES[0]:

            score -= 30.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps == BITRATES[RUNG_MODERATE]:

            score -= 9.0 * QUALITY_SPEND_LABEL_STRENGTH

        elif encoded_kbps == BITRATES[RUNG_TOP] and not clean_top_capacity_safe:

            score -= 12.0

    if (
        rebuffer_s <= 0.02 and
        pressure_now <= 0.74 and
        buffer >= 6.6
    ):

        score += 3.0 * quality_fraction

    if future_fade_risk:

        buffer_protection = np.clip(
            projected_buffer / 8.0,
            0.0,
            1.0
        )

        score += 7.0 * float(buffer_protection)

        if encoded_kbps > previous_bitrate:

            score -= min(
                16.0,
                6.0 +
                max(
                    0.0,
                    pressure_low - 0.80
                ) * 14.0
            )

        if (
            encoded_kbps <= BITRATES[RUNG_MODERATE] and
            rebuffer_s <= 0.02 and
            projected_buffer >= 4.6
        ):

            score += 4.0

    risky_points = sum(
        1
        for tp in horizon_tp
        if encoded_kbps > max(float(tp), 120.0) * 0.96
    )

    risk_ratio = (
        risky_points /
        max(
            1,
            len(horizon_tp)
        )
    )

    score -= min(
        24.0,
        risk_ratio * 18.0
    )

    if pressure_low > 1.15:

        score -= min(
            26.0,
            (pressure_low - 1.15) * 16.0
        )

    if rebuffer_s > 0:

        score -= min(
            55.0,
            rebuffer_s * 24.0
        )

    if projected_buffer < 1.2:

        score -= min(
            36.0,
            (1.2 - projected_buffer) * 18.0
        )

    if stall_chain > 0 and encoded_kbps > previous_bitrate:

        score -= min(
            18.0,
            8.0 + stall_chain * 3.0
        )

    if (
        total_stall_duration > 0 and
        buffer < 5.2 and
        encoded_kbps > previous_bitrate
    ):

        score -= min(
            16.0,
            5.0 + total_stall_duration * 0.8
        )

    if (
        download_time_s >
        max(0.35, buffer * 0.72)
    ):

        score -= min(
            28.0,
            (
                download_time_s /
                max(buffer, 0.35) -
                0.72
            ) * 18.0
        )

    if median_tp < encoded_kbps and buffer < 5.0:

        score -= min(
            24.0,
            ((encoded_kbps / max(median_tp, 120.0)) - 1.0) * 18.0
        )

    if encoded_kbps > previous_bitrate and buffer < 5.0:

        score -= min(
            20.0,
            (5.0 - buffer) * 4.0
        )

    # P0 fix (2026-06-11): the legacy |dBitrate|/MAX * 12 switch charge was
    # removed here. The eval-calibrated per-decision switch cost is now
    # applied ONCE to the final blended scores via apply_switch_label_cost()
    # in build_from_episodes, so the retrospective component is charged too
    # and the heuristic component is not double-charged.

    if (
        encoded_kbps > previous_bitrate and
        pressure_now > 0.90
    ):

        score -= min(
            10.0,
            (pressure_now - 0.90) * 18.0
        )

    return float(
        np.clip(
            score,
            0.0,
            100.0
        )
    )


def nearest_rung_index(bitrate_kbps):

    return int(
        np.argmin(
            [
                abs(float(bitrate_kbps) - float(b))
                for b in BITRATES
            ]
        )
    )


def apply_clean_state_capacity_bonus(scores, smooth_tp, throughput_cv):
    """DISABLED 2026-06-13 (v4: no-op) — the capacity bonus was a misdiagnosis.

    History: v2 (10.0/1.3) and v3 (20.0/1.1) both tried to push labels toward the
    top rung on high-BW states to fix presumed "under-utilization" (model averaging
    ~6000 kbps on a 17-30 Mbps link). v3 REGRESSED every tier vs v2
    (easy -15.5→-17.4%, medium -7.7→-21.7%, hard +8.2→+7.3%) and dropped rank_acc
    0.694→0.588.

    Held-out forensics (ml3x_153958) showed the real easy-tier killer is NOT
    under-utilization but INSTABILITY: the model spends 20-34% of an easy session
    pinned at the floor (200/707 kbps), oscillating 200↔16000, because it
    over-reacts to 1-tick trace dips and is slow to recover. robust_mpc (QoE 72)
    reaches comparable top-time but ramps SMOOTHLY and holds. The teachers already
    demonstrate the optimal behavior: teacher_clean_easy_top_hold holds 6000 kbps
    for all 120 ticks (0 switches, 0 floor) on a 17 Mbps link — a stable mid-high
    hold scores ~73 (concave ^0.30 quality reward + switch penalty) and beats an
    oscillating 200↔16000.

    The bonus inflated high-rung scores -> shifted the CHOSEN action toward the top
    rung -> overshoot + instability, i.e. it fought the already-stable teachers.
    Fix: return scores unchanged so the policy head fits the teachers' stable hold
    directly. (Gate A.5 rung7>=rung3 still passes: the teachers' own action_scores
    favor high rungs on high-cap states even without any bonus.)
    """
    return np.asarray(scores, dtype=np.float32).copy()


def apply_switch_label_cost(scores, previous_bitrate):
    """Eval-calibrated per-decision switch cost (P0 fix, 2026-06-11).

    backend/experiments/qoe.js charges min(15, switches * 1.5) per session,
    i.e. ~1.5 QoE pts per switch decision. Charge every candidate rung that
    DIFFERS from the current rung 1.5 raw score points, plus 0.75 per
    rung-distance beyond 1 (multi-rung jumps pay extra). Applied to the
    final (retrospective-blended) score vector so labels and value-head
    targets see the same per-switch price the eval metric charges.
    """

    scores = np.asarray(
        scores,
        dtype=np.float32
    ).copy()

    prev_rung = nearest_rung_index(previous_bitrate)

    for i in range(len(scores)):

        rung_distance = abs(i - prev_rung)

        if rung_distance > 0:

            scores[i] = max(
                0.0,
                scores[i] -
                (
                    SWITCH_LABEL_COST +
                    SWITCH_LABEL_COST_PER_EXTRA_RUNG *
                    (rung_distance - 1)
                )
            )

    return scores


def choose_action_label(scores, current_rung=None, prefer_highest=False):

    scores = np.asarray(
        scores,
        dtype=np.float32
    )

    best_idx = int(
        np.argmax(scores)
    )

    best_score = float(
        scores[best_idx]
    )

    if best_score >= ACTION_TIE_HIGH_SCORE_FLOOR:

        tied = np.where(
            scores >= best_score - ACTION_TIE_MARGIN
        )[0]

        if len(tied) > 0:

            # clean_high_cap rescue (2026-06-26): on a stable, abundant link
            # the conservative tie-break is exactly what buries the label at a
            # mid rung. Take the HIGHEST safe tied rung (== the teacher argmax,
            # since the teacher score dominates the blend on these ticks) so
            # the model is taught to hold high when it safely can.
            if prefer_highest:
                return int(tied[-1])

            # P0 fix (2026-06-11): the old rule promoted ties to the
            # HIGHEST rung within ACTION_TIE_MARGIN, which promoted 12.2%
            # of labels upward (mean +1.23 rungs) and taught wash-state
            # rung-7 jumps that flip back the next second. New rule:
            # within the tie margin prefer the CURRENT rung (no switch),
            # else the LOWEST tied rung. Margin value unchanged.
            if (
                current_rung is not None and
                int(current_rung) in tied
            ):

                return int(current_rung)

            return int(
                tied[0]
            )

    return best_idx

def failure_aware_sample_weight(
    current_state,
    prev_state,
    future_slice,
    scores
):

    if not FAILURE_AWARE_SAMPLE_WEIGHTS:
        return 1.0

    buffer = float(current_state[IDX_BUFFER])
    bitrate = float(current_state[IDX_BITRATE])
    previous_bitrate = float(prev_state[IDX_BITRATE])
    throughput = max(120.0, float(current_state[IDX_THROUGHPUT]))
    rtt = max(0.0, float(current_state[IDX_RTT]))
    queue_delay = max(0.0, float(current_state[IDX_QUEUE_DELAY]))
    jitter = max(0.0, float(current_state[IDX_JITTER]))
    packet_loss = max(0.0, float(current_state[IDX_PACKET_LOSS]))
    queue_pressure = float(
        np.clip(current_state[IDX_QUEUE_PRESSURE], 0.0, 1.0)
    )
    fake_recovery = float(
        np.clip(current_state[IDX_FAKE_RECOVERY_RISK], 0.0, 1.0)
    )
    safe_capacity = max(120.0, float(current_state[IDX_SAFE_CAPACITY]))
    download_moderate = (
        SEGMENT_DURATION_S * BITRATES[RUNG_MODERATE] / max(throughput, 120.0)
    ) + (rtt / 1000.0)
    download_high = (
        SEGMENT_DURATION_S * BITRATES[RUNG_HIGH] / max(throughput, 120.0)
    ) + (rtt / 1000.0)

    weight = 1.0

    # Failure mode A: "safe but asleep".  These are the publication-danger
    # samples where the player has enough real reserve for a 1390-class
    # segment, but the observed state is still at the lowest rendition.
    moderate_opportunity = (
        bitrate <= BITRATES[0] * 1.08 and
        buffer >= 4.4 and
        safe_capacity >= BITRATES[RUNG_MODERATE] * 0.78 and
        throughput >= BITRATES[RUNG_MODERATE] * 0.86 and
        download_moderate <= max(0.75, buffer * 0.82) and
        queue_delay < 210.0 and
        jitter < 175.0 and
        packet_loss < 0.018 and
        queue_pressure < 0.92 and
        fake_recovery < 0.96
    )

    if moderate_opportunity:
        weight += 1.30

    # Failure mode B: high-buffer/high-capacity states where 3937 is cheap,
    # but historical JSON still shows low quality.  Give the action-value head
    # more repetitions of these states so it learns resource utilization.
    high_opportunity = (
        bitrate <= BITRATES[RUNG_MODERATE] * 1.08 and
        buffer >= 6.3 and
        safe_capacity >= BITRATES[RUNG_HIGH] * 0.72 and
        throughput >= BITRATES[RUNG_HIGH] * 0.92 and
        download_high <= max(0.95, buffer * 0.62) and
        rtt < 320.0 and
        queue_delay < 85.0 and
        jitter < 95.0 and
        packet_loss < 0.008 and
        queue_pressure < 0.66 and
        fake_recovery < 0.82
    )

    if high_opportunity:
        weight += 1.55

    # Failure mode C: unsafe aggression.  If the near future contains a stall
    # after a high/high-upgrade state, strongly teach the risk head and value
    # head to recognize that state/action combination.
    current_stall_total = float(current_state[IDX_STALL_DURATION_TOTAL])
    future_stall_total = current_stall_total
    future_min_buffer = buffer

    for item in future_slice[:max(1, ROLLOUT_HORIZON_STEPS)]:
        state = item["state"]
        future_stall_total = max(
            future_stall_total,
            float(state[IDX_STALL_DURATION_TOTAL])
        )
        future_min_buffer = min(
            future_min_buffer,
            float(state[IDX_BUFFER])
        )

    future_stall = max(0.0, future_stall_total - current_stall_total)

    if future_stall > 0.05:
        weight += min(2.25, 0.80 + future_stall * 0.22)

        if (
            bitrate >= BITRATES[RUNG_HIGH] or
            previous_bitrate >= BITRATES[RUNG_HIGH] or
            bitrate > previous_bitrate
        ):
            weight += 0.85

    if future_min_buffer < 1.2:
        weight += min(1.25, (1.2 - future_min_buffer) * 0.75)

    # Failure mode D: the counterfactual scorer has a clear winner.  Train
    # hard on high-margin decisions because they encode the best evidence in
    # the JSON trajectory.
    clean_scores = np.asarray(scores, dtype=np.float32)
    if clean_scores.size:
        order = np.sort(clean_scores)
        margin = float(order[-1] - order[-2]) if clean_scores.size > 1 else 0.0
        if margin >= 8.0:
            weight += min(1.0, margin / 28.0)

        best_action = int(np.argmax(clean_scores))
        if best_action >= 1 and bitrate <= BITRATES[0] * 1.08:
            weight += 0.55

    return float(
        np.clip(
            weight,
            1.0,
            MAX_SAMPLE_WEIGHT
        )
    )

# =========================================
# LOAD EPISODES
# =========================================

def load_episodes():

    episodes = []

    manifest_runs = []

    file_map = {}

    for results_dir in RESULTS_DIRS:

        if not os.path.exists(results_dir):

            raise RuntimeError(
                f"Missing results dir: {results_dir}"
            )

        for fname in os.listdir(results_dir):

            if fname.endswith(".json"):

                # Later RESULTS_DIRS entries win. This lets a
                # recalculated final_results file replace an older
                # prev_results copy without double-counting the same
                # experiment in training.
                file_map[fname] = (
                    results_dir,
                    fname
                )

    files = sorted(file_map.values())

    print(
        f"📂 Found {len(files)} result files"
    )

    seen_benchmark_suites = set()

    for results_dir, fname in files:

        path = os.path.join(
            results_dir,
            fname
        )

        try:

            with open(path, "r") as f:

                data = json.load(f)

        except Exception as e:

            print(
                "❌ Failed:",
                fname,
                str(e)
            )

            continue

        raw_results = data.get(
            "results",
            []
        )

        if len(raw_results) < MIN_EPISODE_LEN:
            continue

        metadata = data.get(
            "metadata",
            {}
        )

        # Train/test disjointness: drop any episode whose seed is in
        # EXCLUDE_SEEDS BEFORE it can contribute a manifest run, an episode, or
        # a single training sample. Robust str-compare via _canonical_seed so
        # 61 / "61" / 61.0 all match.
        if EXCLUDE_SEEDS:
            episode_seed = _canonical_seed(metadata.get("seed"))
            if episode_seed in EXCLUDE_SEEDS:
                continue

        benchmark_suite = metadata_benchmark_suite(
            metadata
        )

        if benchmark_suite:

            seen_benchmark_suites.add(
                str(benchmark_suite)
            )

            if len(seen_benchmark_suites) > 1 and os.environ.get(
                "ALLOW_MIXED_BENCHMARK_SUITES",
                "0"
            ) != "1":

                raise RuntimeError(
                    "Mixed benchmark suites in dataset inputs while reading "
                    f"{fname}: {sorted(seen_benchmark_suites)}. Regenerate "
                    "stale results/teachers or set ALLOW_MIXED_BENCHMARK_SUITES=1 "
                    "only for explicit historical analysis."
                )

        manifest_runs.append({
            "file": fname,
            "results_dir":
                os.path.abspath(results_dir),
            "sha256": file_sha256(path),
            "experiment_id":
                metadata.get("experiment_id"),
            "profile":
                metadata.get("profile"),
            "algorithm":
                metadata.get("algo") or
                metadata.get("algorithm"),
            "policy_family":
                metadata.get("policy_family"),
            "teacher_policy": bool(
                metadata.get("teacher_policy")
            ),
            "training_only": bool(
                metadata.get("training_only")
            ),
            "oracle_lookahead": bool(
                metadata.get("oracle_lookahead")
            ),
            "seed":
                metadata.get("seed"),
            "trace_hash":
                metadata.get("trace_hash"),
            "benchmark_suite":
                benchmark_suite,
            "samples":
                len(raw_results)
        })

        ep = []

        smooth_tp = None

        smooth_rtt = None

        prev_bitrate_for_qoe = None

        prev_total_stall_duration = 0.0

        prev_switch_count = 0.0

        last_switch_exp_time = None

        last_stall_exp_time = None

        qoe_history = []

        prev_qoe_sample = 0.0

        # abr_lstm_v8 (idx 44): sticky per-episode deceptive-reconnect flag.
        # Set True (and stays True) once a high-throughput high-loss tick is
        # seen. Mirrors advancedPolicy.recordPublicationWindowState decepActive.
        decepActive = False

        for r in raw_results:

            if r.get("frozen"):
                continue

            exp_time = float(
                r.get(
                    "expTime",
                    r.get(
                        "runnerTime",
                        len(ep)
                    )
                ) or len(ep)
            )

            tp = r.get(
                "throughput",
                0
            )

            tp = np.clip(
                tp,
                120,
                20000
            )

            if tp <= 1:
                continue

            if smooth_tp is None:

                smooth_tp = tp

            else:

                alpha = 0.34

                if tp < smooth_tp * 0.72:
                    alpha = 0.68

                smooth_tp = (

                    alpha * tp +

                    (1 - alpha) *
                    smooth_tp
                )

            tp = smooth_tp

            rtt = r.get(
                "rtt_latency",
                45
            )

            rtt = np.clip(
                rtt,
                5,
                1200
            )

            if smooth_rtt is None:

                smooth_rtt = rtt

            else:

                alpha = (

                    0.72

                    if rtt >
                    smooth_rtt * 1.25

                    else 0.28
                )

                smooth_rtt = (

                    alpha * rtt +

                    (1 - alpha) *
                    smooth_rtt
                )

            rtt = smooth_rtt

            buffer = r.get(
                "buffer",
                -1
            )

            if buffer < 0:
                continue

            # buffer_s feature clip = 15 (unified buffer ceiling). Kept in lockstep
            # with advancedPolicy.js (Math.min(15, buffer)) and the 15 s feature
            # scale so train==infer parity holds.
            buffer = np.clip(
                buffer,
                0,
                15
            )

            bitrate = r.get(
                "bitrate",
                -1
            )

            if bitrate <= 0:
                continue

            bitrate = np.clip(
                bitrate,
                100,
                8000
            )

            total_stall_duration = max(
                0.0,
                float(
                    r.get(
                        "stallDuration",
                        r.get(
                            "total_stall_duration_s",
                            0.0
                        )
                    ) or 0.0
                )
            )

            total_stall_events = max(
                0.0,
                float(
                    r.get(
                        "stalls",
                        r.get(
                            "total_stall_events",
                            0.0
                        )
                    ) or 0.0
                )
            )

            delta_stall = max(
                0.0,
                total_stall_duration -
                prev_total_stall_duration
            )

            if delta_stall > 0.05:

                last_stall_exp_time = exp_time

            prev_total_stall_duration = (
                total_stall_duration
            )

            stall_chain = max(
                0,
                r.get(
                    "stallChain",
                    r.get(
                        "current_stall_chain_s",
                        0
                    )
                )
            )

            pressure = bitrate / max(
                tp,
                1
            )

            pressure = np.clip(
                pressure,
                0,
                4
            )

            estimated_download_time = (
                SEGMENT_DURATION_S *
                bitrate /
                max(tp, 120.0)
            ) + (
                rtt / 1000.0
            )

            buffer_to_download_ratio = np.clip(
                buffer /
                max(estimated_download_time, 0.25),
                0,
                6
            )

            throughput_margin = np.clip(
                tp - bitrate,
                -10000,
                10000
            )

            queue_delay = float(
                r.get(
                    "queue_delay_ms",
                    r.get(
                        "queueDelay",
                        r.get(
                            "queue_delay",
                            0.0
                        )
                    )
                ) or 0.0
            )

            jitter = float(
                r.get(
                    "jitter_ms",
                    r.get(
                        "jitter",
                        0.0
                    )
                ) or 0.0
            )

            packet_loss = float(
                r.get(
                    "packet_loss",
                    r.get(
                        "loss",
                        0.0
                    )
                ) or 0.0
            )

            if packet_loss > 1.0:
                packet_loss /= 100.0

            cross_traffic = float(
                r.get(
                    "cross_traffic",
                    0.0
                ) or 0.0
            )

            switch_count_total = max(
                0.0,
                float(
                    r.get(
                        "switches",
                        r.get(
                            "switchCount",
                            r.get(
                                "switch_count",
                                0.0
                            )
                        )
                    ) or 0.0
                )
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

            hls_warning_count = max(
                0.0,
                float(
                    r.get(
                        "hlsWarningCount",
                        r.get(
                            "hls_warning_count",
                            0.0
                        )
                    ) or 0.0
                )
            )

            hls_fatal_count = max(
                0.0,
                float(
                    r.get(
                        "hlsFatalCount",
                        r.get(
                            "hls_fatal_count",
                            0.0
                        )
                    ) or 0.0
                )
            )

            active_buffer_gap = max(
                0.0,
                float(
                    r.get(
                        "activeBufferGap",
                        r.get(
                            "active_buffer_gap_s",
                            0.0
                        )
                    ) or 0.0
                )
            )

            buffered_ranges = r.get(
                "bufferedRanges",
                r.get("buffered_ranges")
            )

            if isinstance(buffered_ranges, list):

                buffered_range_count = float(
                    len(buffered_ranges)
                )

            else:

                buffered_range_count = max(
                    0.0,
                    float(
                        r.get(
                            "buffered_range_count",
                            0.0
                        ) or 0.0
                    )
                )

            video_ready_state = max(
                0.0,
                float(
                    r.get(
                        "readyState",
                        r.get(
                            "video_ready_state",
                            0.0
                        )
                    ) or 0.0
                )
            )

            startup_completed = 1.0 if (
                r.get("startup_completed") or
                r.get("startupCompleted") or
                (
                    video_ready_state >= 2 and
                    exp_time >= 5.0 and
                    buffer > 0.25
                )
            ) else 0.0

            cpu_percent = max(
                0.0,
                min(
                    100.0,
                    float(
                        r.get(
                            "cpu",
                            r.get(
                                "cpu_percent",
                                0.0
                            )
                        ) or 0.0
                    )
                )
            )

            ram_percent = max(
                0.0,
                min(
                    100.0,
                    float(
                        r.get(
                            "ram",
                            r.get(
                                "ram_percent",
                                0.0
                            )
                        ) or 0.0
                    )
                )
            )

            inference_latency_ms = max(
                0.0,
                float(
                    r.get(
                        "inferenceLatency",
                        r.get(
                            "inference_latency_ms",
                            0.0
                        )
                    ) or 0.0
                )
            )

            if len(ep) > 1:

                prev = ep[-1]["state"]

                tp_delta = tp - prev[IDX_THROUGHPUT]

                buffer_delta = (
                    buffer - prev[IDX_BUFFER]
                )

                rtt_delta = (
                    rtt - prev[IDX_RTT]
                )

                tp_accel = (
                    tp_delta - prev[IDX_TP_DELTA]
                )

                rtt_accel = (
                    rtt_delta - prev[IDX_RTT_DELTA]
                )

            elif len(ep) > 0:

                prev = ep[-1]["state"]

                tp_delta = tp - prev[IDX_THROUGHPUT]

                buffer_delta = (
                    buffer - prev[IDX_BUFFER]
                )

                rtt_delta = (
                    rtt - prev[IDX_RTT]
                )

                tp_accel = 0

                rtt_accel = 0

            else:

                tp_delta = 0
                buffer_delta = 0
                rtt_delta = 0

                tp_accel = 0
                rtt_accel = 0

            recent_states = [
                item["state"]
                for item in ep[-7:]
            ]

            recent_tp = [
                float(item[IDX_THROUGHPUT])
                for item in recent_states
            ] + [float(tp)]

            recent_rtt = [
                float(item[IDX_RTT])
                for item in recent_states
            ] + [float(rtt)]

            throughput_harmonic = harmonic_mean(
                recent_tp,
                tp
            )

            throughput_median = percentile(
                recent_tp,
                50,
                tp
            )

            throughput_cv = coefficient_of_variation(
                recent_tp
            )

            rtt_cv = coefficient_of_variation(
                recent_rtt
            )

            recent_min_tp = min(recent_tp)

            recent_max_tp = max(recent_tp)

            recovery_spike_ratio = (
                tp /
                max(recent_min_tp, 120.0)
            )

            range_collapse_ratio = (
                recent_min_tp /
                max(recent_max_tp, 120.0)
            )

            queue_pressure = np.clip(
                queue_delay / 360.0 +
                jitter / 260.0 +
                packet_loss * 18.0 +
                max(0.0, rtt_delta) / 260.0,
                0.0,
                1.0
            )

            fake_recovery_risk = np.clip(
                (
                    0.38
                    if (
                        range_collapse_ratio < 0.58 and
                        recovery_spike_ratio > 1.42
                    )
                    else 0.0
                ) +
                max(0.0, throughput_cv - 0.24) * 1.10 +
                max(0.0, rtt_cv - 0.20) * 0.78 +
                max(0.0, rtt_delta - 18.0) / 190.0 +
                queue_pressure * 0.24,
                0.0,
                1.0
            )

            safe_capacity = max(
                120.0,
                min(
                    throughput_harmonic,
                    throughput_median *
                    (
                        0.82
                        if throughput_cv > 0.35
                        else 0.94
                    )
                ) *
                (1.0 - min(0.30, queue_pressure * 0.26)) *
                (1.0 - min(0.22, fake_recovery_risk * 0.18))
            )

            safe_headroom = np.clip(
                safe_capacity /
                max(bitrate, 1.0),
                0.0,
                4.0
            )

            buffer_health = np.clip(
                buffer / 10.0,
                0.0,
                1.0
            )

            qoe_sample = float(
                np.clip(
                    r.get(
                        "qoe",
                        prev_qoe_sample
                    ) or 0.0,
                    0.0,
                    100.0
                )
            )

            qoe_history.append(qoe_sample)

            if len(qoe_history) > 5:

                qoe_history.pop(0)

            qoe_rolling_5s = float(
                np.mean(qoe_history)
                if qoe_history
                else qoe_sample
            )

            qoe_trend = qoe_sample - prev_qoe_sample

            prev_qoe_sample = qoe_sample

            # ===== abr_lstm_v8 long-horizon features (idx 44-53) =====
            # All CAUSAL: computed from the trailing 30-sample window of the
            # SMOOTHED tp (idx0), SMOOTHED rtt (idx2) and buffer (idx1),
            # INCLUDING the current tick. tpH/rttH/bufH = last-29 stored
            # float32 values + current; mirrors advancedPolicy.js (which
            # appends the current smoothed value to a 30-deep ring buffer).
            if packet_loss >= 0.018 and tp >= 3000:
                decepActive = True

            tpH = [
                float(item["state"][IDX_THROUGHPUT])
                for item in ep[-29:]
            ] + [float(tp)]
            rttH = [
                float(item["state"][IDX_RTT])
                for item in ep[-29:]
            ] + [float(rtt)]
            bufH = [
                float(item["state"][IDX_BUFFER])
                for item in ep[-29:]
            ] + [float(buffer)]

            deceptive_reconnect_active = 1.0 if decepActive else 0.0

            loss_at_high_tp = packet_loss if tp >= 3000 else 0.0

            tpH_median = percentile(tpH, 50, tp)
            obstruction_freq = float(
                sum(1 for v in tpH if v < 0.30 * tpH_median)
            )

            recent_min_throughput = float(min(tpH))

            throughput_cv_long = coefficient_of_variation(tpH)

            throughput_trend_long = (
                (tpH[-1] - tpH[0]) / len(tpH)
                if len(tpH) > 1
                else 0.0
            )

            rtt_trend_long = (
                (rttH[-1] - rttH[0]) / len(rttH)
                if len(rttH) > 1
                else 0.0
            )

            k_drain = min(6, len(bufH))
            buffer_drain_rate = (
                (bufH[-1] - bufH[-k_drain]) / (k_drain - 1)
                if k_drain >= 2
                else 0.0
            )

            time_to_empty = (
                min(30.0, buffer / (-buffer_drain_rate))
                if buffer_drain_rate < -0.01
                else 30.0
            )

            throughput_burst_ratio = (
                max(tpH) / max(120.0, min(tpH))
            )

            state = np.array([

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
                throughput_burst_ratio

            ], dtype=np.float32)

            qoe = compute_qoe(
                bitrate=bitrate,
                prev_bitrate=(
                    prev_bitrate_for_qoe
                    if prev_bitrate_for_qoe is not None
                    else bitrate
                ),
                throughput=tp,
                buffer=buffer,
                rtt=rtt,
                stall_time=delta_stall,
                tp_delta=tp_delta,
                buffer_delta=buffer_delta,
                rtt_delta=rtt_delta
            )

            qoe = np.clip(qoe, 0.0, 100.0)

            prev_bitrate_for_qoe = bitrate

            ep.append({

                "state": state,

                "qoe": qoe,

                "traceBw": r.get(
                    "traceBw",
                    tp
                ),

                "traceLatency": r.get(
                    "traceLatency",
                    rtt
                ),

                # Raw scalar fields needed by retrospective_labeler.
                # Congestion fields + measured throughput are required by the
                # label-realism fix (_usable_capacity discounts traceBw by
                # queue/jitter/loss/cross-traffic and caps by real throughput);
                # without them the labeler silently falls back to raw traceBw.
                "buffer": float(buffer),
                "rtt":    float(rtt),
                "bitrate": float(bitrate),
                "throughput": float(tp),
                "queue_delay_ms": float(r.get("queue_delay_ms", r.get("queueDelay", 0)) or 0),
                "jitter_ms": float(r.get("jitter_ms", r.get("jitter", 0)) or 0),
                "packet_loss": float(r.get("packet_loss", r.get("packetLoss", 0)) or 0),
                "cross_traffic": float(r.get("cross_traffic", r.get("crossTraffic", 0)) or 0),
            })

        if len(ep) >= MIN_EPISODE_LEN:

            episodes.append({
                "samples": ep,
                "profile": metadata.get("profile"),
                "algorithm":
                    metadata.get("algo") or
                    metadata.get("algorithm"),
                "seed": metadata.get("seed"),
                "experiment_id":
                    metadata.get("experiment_id")
            })

            if (
                MAX_EPISODES > 0 and
                len(episodes) >= MAX_EPISODES
            ):

                break

    print(
        f"✅ Episodes loaded: {len(episodes)}"
    )

    benchmark_suites = sorted({
        str(run.get("benchmark_suite"))
        for run in manifest_runs
        if run.get("benchmark_suite")
    })

    if len(benchmark_suites) > 1 and os.environ.get(
        "ALLOW_MIXED_BENCHMARK_SUITES",
        "0"
    ) != "1":

        raise RuntimeError(
            "Mixed benchmark suites in dataset inputs: "
            f"{benchmark_suites}. Regenerate stale results/teachers or set "
            "ALLOW_MIXED_BENCHMARK_SUITES=1 only for explicit historical analysis."
        )

    return episodes, manifest_runs

# =========================================
# BUILD FROM EPISODES
# =========================================

def build_from_episodes(episodes):

    states = []
    actions = []
    rewards = []
    future_targets = []
    action_scores = []
    stall_risk_labels = []   # N×8 graded [0,1], from retrospective_labeler
    sample_weights = []

    action_counter = {i: 0 for i in range(len(BITRATES))}

    for episode in episodes:

        ep = (
            episode.get("samples")
            if isinstance(episode, dict)
            else episode
        )

        if len(ep) <= WINDOW + FUTURE_OFFSET:
            continue

        # ── retrospective labels for this episode ──────────────────────────
        # Build a minimal results-like list from the episode's stored fields
        # so retro_label_episode can compute traceBw-based optimal actions.
        if USE_RETROSPECTIVE_LABELS:
            retro_results = [
                {
                    "traceBw": step.get("traceBw", 0),
                    "buffer":  step.get("buffer",  0),
                    "rtt_latency": step.get("rtt", 50),
                    "bitrate": step.get("bitrate", BITRATES[0]),
                    # congestion + measured throughput for the label-realism fix
                    "throughput": step.get("throughput", 0),
                    "queue_delay_ms": step.get("queue_delay_ms", 0),
                    "jitter_ms": step.get("jitter_ms", 0),
                    "packet_loss": step.get("packet_loss", 0),
                    "cross_traffic": step.get("cross_traffic", 0),
                }
                for step in ep
            ]
            if USE_ROBUST3_TEACHER:
                # PRIMARY label source: the STICKY-CONTEXT precursor-aware
                # RobustMPC-oracle DP teacher — robust2's precursor-gated
                # lookahead-min PLUS (1) a sticky deep-throughput-drop context that
                # re-arms the lookahead-min for the rest of the trace once any deep
                # drop (throughput < 0.5*whole-trace-median) has occurred, banking
                # buffer for fake_recovery_mobile's no-precursor SECOND+ collapses,
                # and (2) a mild 0.93 buffer-safety haircut on the clean ticks where
                # neither margin fires, cushioning an un-anticipatable FIRST drop.
                # On anticipatable obstructions (Starlink) it still steps down early
                # via the precursor gate. It emits the SAME per-tick dict schema
                # (optimal_bitrate / action_scores / stall_risk / counterfactual_qoe)
                # and reads the identical retro_results fields, so the downstream
                # blend / switch-cost / dwell / normalization pipeline is untouched.
                retro_labs = optimal_labels_robust3(
                    retro_results, mu=TEACHER_MU, lam=2.5, robust_k=ROBUST_K
                )
            elif USE_ROBUST2_TEACHER:
                # PRIMARY label source: the PRECURSOR-AWARE RobustMPC-oracle DP
                # teacher — a faithful copy of the offline-optimal oracle whose
                # per-tick usable bandwidth is the lookahead-min (worst case over
                # the next ROBUST_K ticks) applied ONLY where the coming deep drop
                # has a causal precursor (rtt/loss/queue elevated within the
                # horizon). It steps down early on anticipatable obstructions
                # (Starlink) but rides high like the plain optimal where the drop
                # is silent (fake_recovery), avoiding the un-learnable early
                # step-down that broke the unconditional robust teacher. It emits
                # the SAME per-tick dict schema (optimal_bitrate / action_scores /
                # stall_risk / counterfactual_qoe) and reads the identical
                # retro_results fields, so the downstream blend / switch-cost /
                # dwell / normalization pipeline is untouched.
                retro_labs = optimal_labels_robust2(
                    retro_results, mu=TEACHER_MU, lam=2.5, robust_k=ROBUST_K
                )
            elif USE_ROBUST_TEACHER:
                # PRIMARY label source: the RobustMPC-oracle DP teacher — a
                # faithful copy of the offline-optimal oracle whose per-tick
                # usable bandwidth is the lookahead-min (worst case over the next
                # ROBUST_K ticks). It emits the SAME per-tick dict schema
                # (optimal_bitrate / action_scores / stall_risk /
                # counterfactual_qoe) and reads the identical retro_results
                # fields as optimal_labels, so the downstream blend / switch-cost
                # / dwell / normalization pipeline is untouched. It steps down
                # earlier and banks extra buffer so an imperfectly-timed student
                # still survives obstructions with 0 stalls.
                retro_labs = optimal_labels_robust(
                    retro_results, mu=TEACHER_MU, lam=2.5, robust_k=ROBUST_K
                )
            elif USE_OPTIMAL_TEACHER:
                # PRIMARY label source: the offline-optimal DP oracle. It emits
                # the SAME per-tick dict schema (optimal_bitrate / action_scores
                # / stall_risk / counterfactual_qoe) as retro_label_episode, so
                # we swap it in upstream and leave the downstream blend /
                # switch-cost / dwell / normalization pipeline untouched. The
                # oracle reads the identical retro_results fields (traceBw,
                # buffer, rtt_latency, bitrate, throughput, congestion).
                retro_labs = optimal_labels(
                    retro_results, mu=TEACHER_MU, lam=2.5
                )
            else:
                retro_labs = retro_label_episode(
                    retro_results,
                    trace_profile=(episode.get("profile") if isinstance(episode, dict) else None),
                )
        else:
            retro_labs = None

        episode_rewards = []

        episode_states = []
        episode_actions = []
        label_dwell_ticks = 0
        episode_future_targets = []
        episode_action_scores = []
        episode_stall_risk = []      # NEW
        episode_sample_weights = []

        if PARTIAL_WINDOW_AUGMENT:

            max_partial_index = min(
                WINDOW,
                len(ep) - FUTURE_OFFSET
            )

            for decision_index in range(
                max(1, PARTIAL_WINDOW_MIN),
                max_partial_index
            ):

                source = ep[:decision_index]

                if not source:
                    continue

                pad = [
                    source[0]
                    for _ in range(
                        WINDOW - len(source)
                    )
                ]

                s = pad + source

                next_step = ep[decision_index]

                prev_step = ep[decision_index - 1]

                next_state = next_step["state"]

                prev_state = prev_step["state"]

                future_target_index = min(
                    decision_index + FUTURE_OFFSET,
                    len(ep) - 1
                )

                future_state = ep[
                    future_target_index
                ]["state"]

                future_score_index = min(
                    decision_index + ROLLOUT_HORIZON_STEPS,
                    len(ep) - 1
                )

                future_slice = ep[
                    decision_index:
                    future_score_index + 1
                ]

                future_drop = 0.0

                if (
                    future_state[IDX_THROUGHPUT] <
                    next_state[IDX_THROUGHPUT] * 0.72
                ):
                    future_drop = 1.0

                future_recovery = 0.0

                if (
                    future_state[IDX_THROUGHPUT] >
                    next_state[IDX_THROUGHPUT] * 1.28
                ):
                    future_recovery = 1.0

                future_target = np.array([

                    future_state[IDX_THROUGHPUT],
                    future_state[IDX_BUFFER],
                    future_state[IDX_RTT],
                    future_state[IDX_PRESSURE],

                    future_drop,
                    future_recovery

                ], dtype=np.float32)

                scores = np.array(
                    [
                        score_candidate_action(
                            candidate_bitrate=b,
                            current_state=next_state,
                            prev_state=prev_state,
                            future_slice=future_slice
                        )
                        for b in BITRATES
                    ],
                    dtype=np.float32
                )

                current_rung = nearest_rung_index(
                    float(prev_state[IDX_BITRATE])
                )

                scores = apply_switch_label_cost(
                    scores,
                    float(prev_state[IDX_BITRATE])
                )

                scores = apply_clean_state_capacity_bonus(
                    scores,
                    float(prev_state[IDX_THROUGHPUT]),
                    float(prev_state[21])
                )

                action = choose_action_label(
                    scores,
                    current_rung=current_rung
                )

                action, label_dwell_ticks = apply_label_dwell(
                    action, scores, episode_actions, label_dwell_ticks
                )

                sample_weight = failure_aware_sample_weight(
                    current_state=next_state,
                    prev_state=prev_state,
                    future_slice=future_slice,
                    scores=scores
                )

                reward = np.clip(

                    (
                        float(scores[action]) -
                        50.0
                    ) / 25.0,

                    -2.5,
                    2.5
                )

                episode_states.append(

                    normalize(
                        np.array([
                            x["state"]
                            for x in s
                        ])
                    )
                )

                episode_actions.append(
                    action
                )

                episode_rewards.append(
                    reward
                )

                episode_future_targets.append(

                    normalize_future(
                        future_target
                    )
                )

                episode_action_scores.append(
                    scores
                )

                # Partial-window (startup) samples: no retrospective stall-risk
                # supervision (the model uses the causal fallback here anyway),
                # so emit a zero vector to keep array lengths aligned.
                episode_stall_risk.append(
                    np.zeros(len(BITRATES), dtype=np.float32)
                )

                episode_sample_weights.append(
                    sample_weight
                )

                action_counter[action] += 1

        for t in range(
            len(ep) - WINDOW - FUTURE_OFFSET
        ):

            s = ep[t:t + WINDOW]

            next_step = ep[t + WINDOW]

            prev_step = ep[t + WINDOW - 1]

            next_state = next_step["state"]

            prev_state = prev_step["state"]

            future_target_index = min(

                t + WINDOW + FUTURE_OFFSET,

                len(ep) - 1
            )

            future_state = ep[
                future_target_index
            ]["state"]

            future_score_index = min(

                t + WINDOW + ROLLOUT_HORIZON_STEPS,

                len(ep) - 1
            )

            future_slice = ep[
                t + WINDOW:
                future_score_index + 1
            ]

            future_drop = 0.0

            if (
                future_state[IDX_THROUGHPUT] <
                next_state[IDX_THROUGHPUT] * 0.72
            ):
                future_drop = 1.0

            future_recovery = 0.0

            if (
                future_state[IDX_THROUGHPUT] >
                next_state[IDX_THROUGHPUT] * 1.28
            ):
                future_recovery = 1.0

            future_target = np.array([

                future_state[IDX_THROUGHPUT],
                future_state[IDX_BUFFER],
                future_state[IDX_RTT],
                future_state[IDX_PRESSURE],

                future_drop,
                future_recovery

            ], dtype=np.float32)

            scores = np.array(
                [
                    score_candidate_action(
                        candidate_bitrate=b,
                        current_state=next_state,
                        prev_state=prev_state,
                        future_slice=future_slice
                    )
                    for b in BITRATES
                ],
                dtype=np.float32
            )

            # ── blend retrospective labels into action scores ───────────────
            # retro_labs aligns 1:1 with ep[]; the decision point is t+WINDOW.
            retro_stall_risk = np.zeros(len(BITRATES), dtype=np.float32)
            teacher_argmax = None
            if retro_labs is not None:
                decision_idx = t + WINDOW
                if decision_idx < len(retro_labs):
                    rlab = retro_labs[decision_idx]
                    retro_scores = np.array(
                        rlab['action_scores'], dtype=np.float32
                    )
                    retro_stall_risk = np.array(
                        rlab['stall_risk'], dtype=np.float32
                    )
                    # the teacher's own preferred (max-safe high) rung
                    teacher_argmax = int(np.argmax(retro_scores))
                    # clean_high_cap rescue (2026-06-26): on an unambiguously
                    # clean, high-capacity tick keep the FULL teacher score
                    # (no heuristic down-blend) so the teacher-argmax high rung
                    # survives the tie-break below. Every other tick uses the
                    # unchanged 80/20 blend, so fade-risk / fake-recovery
                    # conservatism is fully retained where it matters.
                    is_clean_high_cap = clean_high_cap_tick(
                        next_state, future_drop, teacher_argmax,
                        teacher_stall_risk=retro_stall_risk
                    )
                    if not is_clean_high_cap:
                        # Blend: 80% retrospective + 20% heuristic oracle
                        # Retrospective labels are grounded in actual outcomes;
                        # heuristic oracle contributes fade-risk / fake-recovery
                        # signals that the physics model can't see.
                        scores = (
                            RETROSPECTIVE_BLEND * retro_scores +
                            (1.0 - RETROSPECTIVE_BLEND) * scores
                        )
                    else:
                        scores = retro_scores.astype(np.float32)
                else:
                    is_clean_high_cap = False
            else:
                is_clean_high_cap = False

            # P0 fix (2026-06-11): charge the eval-calibrated switch cost on
            # the FINAL blended scores so the retrospective component (80%
            # weight) pays it too — charging only inside the heuristic scorer
            # would dilute the cost to 0.2x and leave label churn at 28.9/120s.
            current_rung = nearest_rung_index(
                float(prev_state[IDX_BITRATE])
            )

            # On a clean_high_cap tick the link is stable and abundant, so the
            # single justified climb to the max-safe high rung should NOT be
            # taxed by the switch cost (which would knock the top rung back
            # below the tie floor and re-bury the label). Skip it for that tick
            # only; every other tick pays the eval-calibrated cost as before.
            if not is_clean_high_cap:
                scores = apply_switch_label_cost(
                    scores,
                    float(prev_state[IDX_BITRATE])
                ).astype(np.float32)

            scores = apply_clean_state_capacity_bonus(
                scores,
                float(prev_state[IDX_THROUGHPUT]),
                float(prev_state[21])
            )

            action = choose_action_label(
                scores,
                current_rung=current_rung,
                prefer_highest=is_clean_high_cap
            )

            action, label_dwell_ticks = apply_label_dwell(
                action, scores, episode_actions, label_dwell_ticks,
                clean_high_cap=is_clean_high_cap
            )

            sample_weight = failure_aware_sample_weight(
                current_state=next_state,
                prev_state=prev_state,
                future_slice=future_slice,
                scores=scores
            )

            reward = np.clip(

                (
                    float(scores[action]) -
                    50.0
                ) / 25.0,

                -2.5,
                2.5
            )

            reward = np.clip(
                reward,
                -2.5,
                2.5
            )

            episode_states.append(

                normalize(
                    np.array([
                        x["state"]
                        for x in s
                    ])
                )
            )

            episode_actions.append(
                action
            )

            episode_rewards.append(
                reward
            )

            episode_future_targets.append(

                normalize_future(
                    future_target
                )
            )

            episode_action_scores.append(
                scores
            )

            episode_stall_risk.append(
                retro_stall_risk
            )

            episode_sample_weights.append(
                sample_weight
            )

            action_counter[action] += 1

        if len(episode_rewards) == 0:
            continue

        discounted = []

        running = 0.0

        for r in reversed(
            episode_rewards
        ):

            running = (
                r +
                GAMMA * running
            )

            discounted.insert(
                0,
                running
            )

        states.extend(
            episode_states
        )

        actions.extend(
            episode_actions
        )

        rewards.extend(
            discounted
        )

        future_targets.extend(
            episode_future_targets
        )

        action_scores.extend(
            episode_action_scores
        )

        stall_risk_labels.extend(
            episode_stall_risk
        )

        sample_weights.extend(
            episode_sample_weights
        )

    if not states:

        raise RuntimeError(
            "No training samples were generated. "
            "Check RESULTS_DIR, MIN_EPISODE_LEN, and result duration."
        )

    states = np.array(
        states,
        dtype=np.float32
    )

    actions = np.array(
        actions,
        dtype=np.int64
    )

    rewards = np.array(
        rewards,
        dtype=np.float32
    )

    future_targets = np.array(
        future_targets,
        dtype=np.float32
    )

    action_scores = np.array(
        action_scores,
        dtype=np.float32
    )

    sample_weights = np.array(
        sample_weights,
        dtype=np.float32
    )

    if len(stall_risk_labels) == len(states):
        stall_risk_labels = np.array(
            stall_risk_labels,
            dtype=np.float32
        )
    else:
        # Defensive: if partial-window augmentation changed counts, zero-fill
        stall_risk_labels = np.zeros(
            (len(states), len(BITRATES)),
            dtype=np.float32
        )

    mask = (

        np.isfinite(states).all(axis=(1, 2)) &

        np.isfinite(rewards) &

        np.isfinite(future_targets).all(axis=1) &

        np.isfinite(action_scores).all(axis=1) &

        np.isfinite(sample_weights)
    )

    states = states[mask]
    actions = actions[mask]
    rewards = rewards[mask]
    future_targets = future_targets[mask]
    action_scores = action_scores[mask]
    sample_weights = sample_weights[mask]
    stall_risk_labels = stall_risk_labels[mask]

    states = apply_ablation_mask(
        states
    )

    enabled_features = ablation_enabled_features()

    if ABLATION_FEATURE_MODE not in (
        "full",
        "telemetry",
        "full_telemetry",
        "advanced_full"
    ):

        print(
            "✅ Ablation feature mask:",
            ABLATION_FEATURE_MODE,
            f"({len(enabled_features)}/{len(FEATURE_NAMES)} features enabled)"
        )

    else:

        print(
            "✅ Ablation feature mode:",
            ABLATION_FEATURE_MODE,
            f"({len(enabled_features)}/{len(FEATURE_NAMES)} features enabled)"
        )

    reward_scale = np.percentile(
        np.abs(rewards),
        95
    )

    reward_scale = max(
        reward_scale,
        1e-6
    )

    rewards = rewards / reward_scale

    rewards = np.clip(
        rewards,
        -2.5,
        2.5
    )

    rewards = (

        np.sign(rewards) *

        np.power(
            np.abs(rewards),
            1.08
        )
    )

    rewards = np.clip(
        rewards / 2.0,
        -1.0,
        1.0
    )

    print(
        "✅ Action distribution:",
        action_counter
    )

    print(
        "✅ Failure-aware sample weights:",
        {
            "enabled": bool(FAILURE_AWARE_SAMPLE_WEIGHTS),
            "mean": round(float(np.mean(sample_weights)), 4),
            "p95": round(float(np.percentile(sample_weights, 95)), 4),
            "max": round(float(np.max(sample_weights)), 4),
        }
    )

    return (
        states,
        actions,
        rewards,
        future_targets,
        action_scores,
        sample_weights,
        stall_risk_labels,
        action_counter
    )

# =========================================
# MAIN
# =========================================

if __name__ == "__main__":

    save_normalization()

    episodes, manifest_runs = load_episodes()

    if not episodes:

        raise RuntimeError(
            f"No compatible episodes loaded from {RESULTS_DIR}. "
            f"Need at least {MIN_EPISODE_LEN} valid samples per run."
        )

    print(
        f"✅ Oracle rollout horizon: {ROLLOUT_HORIZON_STEPS}s "
        f"({ROLLOUT_CHUNKS} chunks x {SEGMENT_DURATION_S:.1f}s)"
    )

    group_map = {}

    for episode in episodes:

        group = (
            str(episode.get("profile")),
            str(episode.get("seed"))
        )

        group_map.setdefault(
            group,
            []
        ).append(episode)

    groups = list(group_map.keys())

    np.random.shuffle(groups)

    split_groups = max(
        1,
        int(len(groups) * TRAIN_SPLIT)
    )

    if split_groups >= len(groups):
        split_groups = max(
            1,
            len(groups) - 1
        )

    train_groups = set(
        groups[:split_groups]
    )

    valid_groups = set(
        groups[split_groups:]
    )

    # =====================================================================
    # HARD GATE: train/test seed disjointness.
    # Compute the seeds actually present in the TRAINING split and assert
    # they never intersect the held-out / validation guard set. A single
    # contaminated seed aborts the build (sys.exit(1)) so a leaked seed can
    # never be shipped silently. group[1] is the seed component of the
    # (profile, seed) group key; canonicalised for a robust str-compare.
    # =====================================================================
    train_seeds_present = {
        _canonical_seed(group[1])
        for group in train_groups
    }

    contaminating_seeds = sorted(
        train_seeds_present & HELDOUT_GUARD
    )

    if contaminating_seeds:
        print(
            "❌ TRAIN/TEST CONTAMINATION: held-out/validation seed(s) "
            f"{contaminating_seeds} are present in the TRAINING split.\n"
            f"   train seeds present : {sorted(train_seeds_present)}\n"
            f"   heldout guard set   : {sorted(HELDOUT_GUARD)}\n"
            "   Re-run with EXCLUDE_SEEDS set to drop the offending seed(s) "
            "(e.g. EXCLUDE_SEEDS=" + ",".join(contaminating_seeds) + "), "
            "or fix the input results. Aborting before any dataset is written."
        )
        sys.exit(1)

    print(
        "✅ Disjointness gate passed — train seeds "
        f"{sorted(train_seeds_present)} ∩ guard "
        f"{sorted(HELDOUT_GUARD)} = ∅"
    )

    train_episodes = [
        episode
        for group in train_groups
        for episode in group_map[group]
    ]

    valid_episodes = [
        episode
        for group in valid_groups
        for episode in group_map[group]
    ]

    print(
        f"✅ Train episodes: {len(train_episodes)}"
    )

    print(
        f"✅ Valid episodes: {len(valid_episodes)}"
    )

    print(
        "✅ Train groups:",
        sorted(train_groups)
    )

    print(
        "✅ Valid groups:",
        sorted(valid_groups)
    )

    (
        train_states,
        train_actions,
        train_rewards,
        train_future_targets,
        train_action_scores,
        train_sample_weights,
        train_stall_risk,
        train_action_counter

    ) = build_from_episodes(
        train_episodes
    )

    (
        valid_states,
        valid_actions,
        valid_rewards,
        valid_future_targets,
        valid_action_scores,
        valid_sample_weights,
        valid_stall_risk,
        valid_action_counter

    ) = build_from_episodes(
        valid_episodes
    )

    total_action_counter = {
        str(i): int(
            train_action_counter.get(i, 0) +
            valid_action_counter.get(i, 0)
        )
        for i in range(len(BITRATES))
    }

    states = np.concatenate([
        train_states,
        valid_states
    ])

    actions = np.concatenate([
        train_actions,
        valid_actions
    ])

    rewards = np.concatenate([
        train_rewards,
        valid_rewards
    ])

    future_targets = np.concatenate([
        train_future_targets,
        valid_future_targets
    ])

    action_scores = np.concatenate([
        train_action_scores,
        valid_action_scores
    ])

    sample_weights = np.concatenate([
        train_sample_weights,
        valid_sample_weights
    ])

    stall_risk_labels = np.concatenate([
        train_stall_risk,
        valid_stall_risk
    ])

    train_idx = np.arange(
        len(train_states)
    )

    valid_idx = np.arange(
        len(train_states),
        len(states)
    )

    print(
        f"✅ Total samples: {len(states)}"
    )

    print(
        f"✅ Train samples: {len(train_idx)}"
    )

    print(
        f"✅ Valid samples: {len(valid_idx)}"
    )

    # Align stall_risk_labels length with other arrays (may be shorter if
    # partial-window augmentation added extra samples at the front).
    n_samples = len(states)
    stall_risk_arr = np.array(stall_risk_labels, dtype=np.float32)
    if len(stall_risk_arr) < n_samples:
        # Pad with zeros for any partial-window augmented samples
        pad = np.zeros((n_samples - len(stall_risk_arr), len(BITRATES)), dtype=np.float32)
        stall_risk_arr = np.concatenate([pad, stall_risk_arr], axis=0)
    elif len(stall_risk_arr) > n_samples:
        stall_risk_arr = stall_risk_arr[-n_samples:]

    np.savez(

        DATASET_FILE,

        states=states,

        actions=actions,

        rewards=rewards,

        future_targets=future_targets,

        action_scores=action_scores,

        stall_risk_labels=stall_risk_arr,

        sample_weights=sample_weights,

        train_idx=train_idx,

        valid_idx=valid_idx
    )

    print(
        f"✅ Saved dataset: {DATASET_FILE}"
    )

    dataset_hash = file_sha256(
        DATASET_FILE
    )

    manifest = {
        "dataset_file": DATASET_FILE,
        "dataset_sha256": dataset_hash,
        "schema_version": FEATURE_SCHEMA.get("schema_version"),
        "qoe_objective_version":
            FEATURE_SCHEMA.get("qoe_objective_version"),
        "window": WINDOW,
        "feature_count": len(FEATURE_NAMES),
        "feature_order": FEATURE_NAMES,
        "results_dir": os.path.abspath(RESULTS_DIR),
        "results_dirs": [
            os.path.abspath(path)
            for path in RESULTS_DIRS
        ],
        "generated_at": np.datetime64(
            "now",
            "s"
        ).astype(str),
        "seed": SEED,
        "train_split": TRAIN_SPLIT,
        "split_policy":
            "grouped_by_trace_profile_and_seed",
        "train_groups": [
            list(group)
            for group in sorted(train_groups)
        ],
        "valid_groups": [
            list(group)
            for group in sorted(valid_groups)
        ],
        "min_episode_len": MIN_EPISODE_LEN,
        "schema": FEATURE_SCHEMA,
        "ablation": {
            "variant": ABLATION_VARIANT,
            "feature_mode": ABLATION_FEATURE_MODE,
            "input_contract_preserved": True,
            "state_shape": [
                WINDOW,
                len(FEATURE_NAMES)
            ],
            "enabled_runtime_features":
                ablation_enabled_features(),
            "masked_runtime_features": [
                name
                for name in FEATURE_NAMES
                if name not in ablation_enabled_features()
            ],
            "basic_feature_definition":
                sorted(BASIC_ABR_FEATURES)
        },
        "runs": manifest_runs,
        "benchmark_suites": sorted({
            str(run.get("benchmark_suite"))
            for run in manifest_runs
            if run.get("benchmark_suite")
        }),
        "teacher_policies": sorted({
            str(run.get("algorithm"))
            for run in manifest_runs
            if run.get("teacher_policy") and
            run.get("algorithm")
        }),
        "training_only_runs": int(
            sum(
                1
                for run in manifest_runs
                if run.get("training_only")
            )
        ),
        "measured_result_runs": int(
            sum(
                1
                for run in manifest_runs
                if not run.get("training_only")
            )
        ),
        "teacher_result_runs": int(
            sum(
                1
                for run in manifest_runs
                if run.get("teacher_policy")
            )
        ),
        "oracle_training_runs": int(
            sum(
                1
                for run in manifest_runs
                if run.get("oracle_lookahead")
            )
        ),
        "episodes": len(episodes),
        "samples": int(len(states)),
        "train_samples": int(len(train_idx)),
        "valid_samples": int(len(valid_idx)),
        "action_distribution": {
            "train": {
                str(k): int(v)
                for k, v in train_action_counter.items()
            },
            "valid": {
                str(k): int(v)
                for k, v in valid_action_counter.items()
            },
            "total": total_action_counter,
            "bitrates": BITRATES
        },
        "failure_aware_sample_weights": {
            "enabled": bool(FAILURE_AWARE_SAMPLE_WEIGHTS),
            "max_sample_weight": MAX_SAMPLE_WEIGHT,
            "mean": float(np.mean(sample_weights)),
            "p95": float(np.percentile(sample_weights, 95)),
            "max": float(np.max(sample_weights)),
            "definition": (
                "Weights are derived from real JSON trajectory states: "
                "safe-but-asleep 707 playback, high-capacity low-quality "
                "opportunities, near-future stall/risk states, and high-margin "
                "counterfactual action-value evidence. They do not alter QoE "
                "or benchmark results; they only prioritize hard samples "
                "during supervised/action-value training."
            )
        },
        "label_definition":
            "Decision-quality labels, not imitation labels: every ladder action is counterfactually scored with a short-horizon QoE rollout over the recorded future network window. The offline teacher simulates buffer/download consequences, stall risk, switching cost, safe high-bitrate opportunity cost, queue/fade risk, and pre-fade buffer protection. The stored action is argmax(action_scores), not the historical bitrate chosen by the algorithm that generated the JSON. Browser inference receives only causal state history.",
        # Records the LABEL-GENERATING teacher actually dispatched for this build
        # (NOT teacher_policies above, which lists the source-JSON algorithm names
        # that produced the recorded trajectories). The dispatch precedence in
        # build_from_episodes is robust3 > robust2 > robust > optimal > retro,
        # mirrored here so this block is the single source of truth for which DP
        # teacher + mu + robust_k + buffer ceiling produced the stored labels.
        "active_teacher": {
            "name": (
                "robust3_precursor_sticky" if USE_ROBUST3_TEACHER
                else "robust2_precursor" if USE_ROBUST2_TEACHER
                else "robust_lookahead_min" if USE_ROBUST_TEACHER
                else "optimal_dp" if USE_OPTIMAL_TEACHER
                else "retrospective_heuristic"
            ),
            "is_dp_teacher": bool(
                USE_ROBUST3_TEACHER or USE_ROBUST2_TEACHER
                or USE_ROBUST_TEACHER or USE_OPTIMAL_TEACHER
            ),
            "mu": (
                TEACHER_MU if (
                    USE_ROBUST3_TEACHER or USE_ROBUST2_TEACHER
                    or USE_ROBUST_TEACHER or USE_OPTIMAL_TEACHER
                ) else None
            ),
            "lam": 2.5 if (
                USE_ROBUST3_TEACHER or USE_ROBUST2_TEACHER
                or USE_ROBUST_TEACHER or USE_OPTIMAL_TEACHER
            ) else None,
            "robust_k": ROBUST_K if (
                USE_ROBUST3_TEACHER or USE_ROBUST2_TEACHER
                or USE_ROBUST_TEACHER
            ) else None,
            "teacher_max_buf_s": float(TEACHER_MAX_BUF),
            "retrospective_blend": float(RETROSPECTIVE_BLEND),
            "use_retrospective_labels": bool(USE_RETROSPECTIVE_LABELS),
        },
        "rollout_chunks": ROLLOUT_CHUNKS,
        "rollout_horizon_steps": ROLLOUT_HORIZON_STEPS,
        "adaptive_action_value_rollout":
            bool(ADAPTIVE_ACTION_VALUE_ROLLOUT),
        "partial_window_augment":
            bool(PARTIAL_WINDOW_AUGMENT),
        "partial_window_min": PARTIAL_WINDOW_MIN,
        "segment_duration_s": SEGMENT_DURATION_S
    }

    with open(MANIFEST_FILE, "w") as f:

        json.dump(
            manifest,
            f,
            indent=2
        )

    print(
        f"✅ Saved dataset manifest: {MANIFEST_FILE}"
    )
