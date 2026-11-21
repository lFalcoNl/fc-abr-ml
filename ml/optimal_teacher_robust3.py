"""
Sticky-Context Precursor-Aware RobustMPC-Oracle ABR Teacher (robust3)
=====================================================================
A refinement of the precursor-aware robust teacher in
``ml/optimal_teacher_robust2.py``. Like robust2 (and the plain optimal teacher
``ml/optimal_teacher.py`` it ultimately copies) it is a FAITHFUL COPY of the
offline-optimal DP teacher — identical state, transition, reward, backward DP,
forward simulation, and output schema — with exactly ONE thing changed: the
per-tick usable bandwidth fed to the DP (``usable_robust[t]``). robust3 keeps
robust2's precursor gate verbatim and adds two more terms to that one
computation to cut fake_recovery_mobile's no-precursor deep-drop stall risk
while preserving robust2's wins.

Why robust3 (the fake_recovery_mobile failure robust2 leaves on the table)
--------------------------------------------------------------------------
robust2 applies the lookahead-min margin
(``usable_robust[t] = min(usable[t..t+robust_k])``) ONLY where the coming deep
drop has a CAUSAL PRECURSOR (rtt / loss / queue ramp) within the horizon. That
is correct for Starlink (its obstruction is foreshadowed, so the early step-down
is learnable) and it deliberately rides the plain optimal-high on
fake_recovery_mobile, whose throughput RISES deceptively and then COLLAPSES with
no precursor — so the early step-down there would be un-learnable. Riding high
wins big on the lucky held-out seeds (+25 / +20 / +11 v9) but STALLS on the
unlucky one (seed 61: -4.5, 3.94 s rebuffer): with no buffer banked, the SECOND
silent collapse drains the player.

robust3 banks a little buffer on fake_recovery WITHOUT teaching an un-learnable
early step-down, via two additions to ``usable_robust[t]``:

  1. STICKY CONTEXTUAL CAUTION (the main fix).
     Precompute, for each tick ``t``, whether ANY deep throughput drop has
     occurred up to and including ``t``:
         deep_drop_seen[t] = OR over j <= t of ( throughput[j] < 0.5 * median_tp )
     where ``throughput`` is the SAME field ``retrospective_labeler`` reads
     (``sample['throughput']``) and ``median_tp`` is its whole-trace median over
     the positive samples. ``deep_drop_seen`` is STICKY: once true it stays true
     for the rest of the trace. While it is active, apply the lookahead-min
     margin (``usable_robust[t] = min(usable[t..t+robust_k])``) REGARDLESS of the
     precursor gate — the trace has already PROVEN itself unstable, so stay
     cautious for the remainder. This mirrors the ``obstruction_freq`` runtime
     feature (a session that has stalled once is treated as flaky thereafter) and
     is exactly what banks buffer ahead of fake_recovery's SECOND+ collapses. It
     is fully causal/retrospective at label time: it depends only on history
     (j <= t), so a student CAN learn "I have seen a deceptive collapse, ride
     lower now."

  2. MILD BUFFER-SAFETY HAIRCUT (the first-drop cushion).
     On ticks where NEITHER robust2's precursor gate NOR the sticky caution fires
     (a clean tick with no proven instability yet), shave the usable bandwidth by
     8%:  ``usable_robust[t] = 0.93 * usable[t]``. This makes the DP keep a
     slightly deeper buffer EVERYWHERE at a small, uniform quality cost, so an
     un-anticipatable FIRST silent drop is partially absorbed. When a margin IS
     active (precursor OR sticky), the lookahead-min is used instead — NOT the
     haircut (the worst-case-over-horizon view already dominates an 8% shave).

Precedence inside ``usable_robust[t]`` (per tick, in order):
    if (deep_drop within horizon) and (precursor present):  lookahead-min   (robust2)
    elif deep_drop_seen[t] (sticky):                        lookahead-min   (NEW #1)
    else:                                                   0.93 * usable[t] (NEW #2)

So on Starlink the precursor branch still fires and robust3 steps down EARLY
exactly like robust2 (its drops are foreseeable and there is rarely a sticky
throughput collapse before them). On fake_recovery robust3 rides the 0.93
haircut until the first deceptive collapse, then the sticky branch latches and
it banks lookahead-min buffer through every later drop. On a clean/easy trace no
deep drop ever occurs, so only the mild 0.93 haircut applies and the teacher
stays a notch below — never crashed — plain optimal.

With ``robust_k = 0`` the lookahead window is a single tick, condition (1)'s and
the sticky branch's ``min`` both reduce to ``usable[t]``, and only the 0.93
haircut on clean ticks distinguishes robust3 from the plain optimal teacher.

Drop-in compatibility
----------------------
``optimal_labels`` returns the SAME parallel list of per-tick dicts with the SAME
keys/shapes as ``optimal_teacher`` / ``optimal_teacher_robust`` /
``optimal_teacher_robust2`` (and therefore
``retrospective_labeler.label_episode``):
    optimal_bitrate     int       — DP policy action at the realized (b, prev)
    stall_risk          list[8]   — graded [0,1] per rung
    action_scores       list[8]   — 0-100, min-max normalized Q (best = 100)
    counterfactual_qoe  list[8]   — per-action Q = reward + V[t+1][next_b][a]
    traceBw_available   bool      — False when traceBw is missing for that tick

so it is a true drop-in for the ``USE_ROBUST3_TEACHER`` path. Everything that is
not the bandwidth-horizon transform is copied verbatim from ``optimal_teacher``
and shares its constants / primitives directly, so the teachers stay in lock-step
and never drift.
"""

import os
import json
import math
from typing import List, Dict, Optional

# Reuse the realistic-goodput model from the retrospective labeler — the SAME
# usable-capacity definition the plain optimal teacher consumes (the only thing
# shared with the labeler; the decision logic is fully replaced by DP).
from retrospective_labeler import _usable_capacity

# Share the plain optimal teacher's constants and primitives DIRECTLY so the
# teachers can never drift. Only the per-tick usable bandwidth differs (a
# precursor-gated + sticky-context + mild-haircut lookahead-min); state,
# transition, reward, DP, forward sim and output schema are identical because
# they ARE the same code paths.
from optimal_teacher import (
    BITRATES,
    SEG_DUR,
    MAX_BUF,
    BUCKET,
    N_BUCKETS,
    MIN_USABLE,
    N_ACT,
    _Q,
    _transition,
    _reward,
    _graded_stall_risk,
)

# Reuse robust2's precursor-detection thresholds and median helper VERBATIM so
# the precursor gate stays byte-identical between robust2 and robust3 and never
# drifts. robust3 adds the sticky-context + haircut terms ON TOP of this gate.
from optimal_teacher_robust2 import (
    PRECURSOR_RTT_MULT,
    PRECURSOR_LOSS_MULT,
    PRECURSOR_LOSS_FLOOR,
    PRECURSOR_QUEUE_MULT,
    DEEP_DROP_FRAC,
    _median,
)


# ── robust3-specific knobs ───────────────────────────────────────────────────────
# A throughput sample is a "deep throughput drop" (the sticky-caution trigger)
# when it falls below this fraction of the whole-trace median throughput. Mirrors
# the 0.5*median deep-drop test the task specifies and the obstruction-frequency
# intuition (a session that collapsed once is flaky thereafter).
STICKY_DROP_FRAC = 0.5     # throughput[j] < 0.5 * median_throughput  → deep drop

# Mild buffer-safety haircut applied on clean ticks (no precursor margin AND no
# sticky caution): keep the DP a notch deeper everywhere to absorb an
# un-anticipatable FIRST drop, at a small uniform quality cost.
SAFETY_HAIRCUT = 0.93      # usable_robust[t] = 0.93 * usable[t] on clean ticks


# ── sticky-context + precursor-aware + haircut usable bandwidth (the ONE diff) ───
def _robust_usable_sticky(
    usable: List[float],
    throughput: List[float],
    rtt: List[float],
    loss: List[float],
    queue: List[float],
    robust_k: int,
) -> List[float]:
    """robust3 per-tick usable view: robust2's precursor-gated lookahead-min PLUS
    a sticky deep-drop context and a mild clean-tick haircut.

    For each tick ``t`` let ``m = min(usable[t], ..., usable[t+robust_k])`` (the
    window clamped at the end of the trace), and let

        deep_drop_seen[t] = OR over j in [0, t] of
                                ( throughput[j] < STICKY_DROP_FRAC * median_tp )

    (sticky: once true it stays true). ``median_tp`` is the whole-trace median of
    the POSITIVE throughput samples (the same ``throughput`` field
    ``retrospective_labeler`` reads). Then, in order:

        (A) m < DEEP_DROP_FRAC * usable[t]   (genuine deep drop in horizon) AND
            some j in [t, t+robust_k] has a causal precursor
                rtt[j]   > PRECURSOR_RTT_MULT   * median_rtt   OR
                loss[j]  > PRECURSOR_LOSS_MULT  * median_loss + PRECURSOR_LOSS_FLOOR OR
                queue[j] > PRECURSOR_QUEUE_MULT * median_queue
            → usable_robust[t] = m                         (robust2 precursor gate)

        (B) elif deep_drop_seen[t]                          (sticky caution)
            → usable_robust[t] = m                          (NEW: lookahead-min)

        (C) else                                            (clean tick)
            → usable_robust[t] = SAFETY_HAIRCUT * usable[t] (NEW: 8% haircut)

    Medians are taken over the WHOLE trace. Branch (A) is robust2 unchanged, so on
    Starlink (foreseeable obstruction, precursor present, no prior throughput
    collapse) robust3 == robust2. Branch (B) banks buffer through fake_recovery's
    SECOND+ silent collapses once its first one has latched the sticky flag.
    Branch (C) keeps a slightly deeper buffer everywhere else to cushion an
    un-anticipatable first drop.

    With ``robust_k = 0`` the window is a single tick (m == usable[t]) so (A) and
    (B) both collapse to ``usable[t]``; only the (C) haircut then distinguishes
    robust3 from the plain optimal teacher.
    """
    n = len(usable)
    k = max(0, int(robust_k))

    # whole-trace medians → per-signal precursor thresholds (robust2-identical)
    med_rtt   = _median(rtt)
    med_loss  = _median(loss)
    med_queue = _median(queue)
    rtt_thr   = PRECURSOR_RTT_MULT   * med_rtt
    loss_thr  = PRECURSOR_LOSS_MULT  * med_loss + PRECURSOR_LOSS_FLOOR
    queue_thr = PRECURSOR_QUEUE_MULT * med_queue

    # whole-trace median THROUGHPUT over positive samples → sticky deep-drop level.
    # Use only positive throughput so warm-up/missing zeros don't drag the median
    # toward 0 (which would make the 0.5*median test never fire). If no positive
    # throughput exists, disable the sticky trigger (thr <= 0 can never trip).
    pos_tp = [x for x in throughput if x > 0.0]
    med_tp = _median(pos_tp)
    sticky_thr = STICKY_DROP_FRAC * med_tp

    # sticky deep-drop-seen flag per tick: latch on the first sub-threshold tick.
    deep_drop_seen = [False] * n
    seen = False
    for t in range(n):
        if (not seen) and sticky_thr > 0.0 and throughput[t] < sticky_thr:
            seen = True
        deep_drop_seen[t] = seen

    out = [0.0] * n
    for t in range(n):
        hi = min(n, t + k + 1)            # window [t, t+k] inclusive, clamped
        # horizon-min usable over the window
        m = usable[t]
        for j in range(t + 1, hi):
            if usable[j] < m:
                m = usable[j]

        # (A) robust2 precursor gate: genuine deep drop in horizon WITH a precursor
        deep_drop = m < (DEEP_DROP_FRAC * usable[t])
        precursor = False
        if deep_drop:
            for j in range(t, hi):
                if (rtt[j] > rtt_thr or
                        loss[j] > loss_thr or
                        queue[j] > queue_thr):
                    precursor = True
                    break

        if deep_drop and precursor:
            out[t] = m                                   # (A) robust2 margin
        elif deep_drop_seen[t]:
            out[t] = m                                   # (B) sticky lookahead-min
        else:
            out[t] = SAFETY_HAIRCUT * usable[t]          # (C) mild 8% haircut
    return out


# ── main entry point ────────────────────────────────────────────────────────────
def optimal_labels(
    results: List[Dict],
    mu: float = 200.0,
    lam: float = 2.5,
    robust_k: int = 3,
) -> List[Dict]:
    """Sticky-context precursor-aware RobustMPC-oracle DP labels for one
    teacher_results list.

    Faithful copy of ``optimal_teacher.optimal_labels`` EXCEPT that the per-tick
    usable bandwidth fed to the DP is robust3's transform (see
    ``_robust_usable_sticky``): robust2's precursor-gated lookahead-min, PLUS a
    sticky deep-throughput-drop context that re-enables the lookahead-min for the
    rest of the trace once any deep drop has occurred, PLUS a mild 0.93 haircut on
    the clean ticks where neither margin fires.

    Parameters
    ----------
    results  : list of per-tick dicts (one teacher_results JSON's ``results``).
               Each item supplies traceBw, throughput, buffer, rtt_latency,
               packet_loss, queue_delay_ms, jitter_ms, cross_traffic.
    mu       : rebuffer penalty weight (Mb/s per stall-second). Tunable.
    lam      : smoothness penalty weight (Mb/s per Mb/s of rung jump). Tunable.
    robust_k : look-ahead horizon (ticks) for the worst-case usable-bandwidth
               minimum AND the precursor-search window. 0 reduces robust3 to the
               plain optimal teacher with only the 0.93 clean-tick haircut.

    Returns
    -------
    list parallel to ``results`` of label dicts with keys
    optimal_bitrate / action_scores / stall_risk / counterfactual_qoe
    (+ traceBw_available), matching ``retrospective_labeler.label_episode`` and
    ``optimal_teacher.optimal_labels`` exactly.
    """
    n = len(results)
    if n == 0:
        return []

    # ── precompute per-tick usable goodput + throughput + rtt + precursor + avail ─
    # usable[t] is the SAME _usable_capacity view as optimal_teacher (same
    # throughput fallback + MIN_USABLE floor). throughput[t] is the RAW measured
    # goodput (the same 'throughput' field retrospective_labeler reads) and feeds
    # ONLY the sticky deep-drop context. rtt / loss / queue are read with the SAME
    # field names retrospective_labeler uses and feed both the transition model
    # (rtt) and the precursor gate.
    usable     = [0.0] * n
    throughput = [0.0] * n
    rtt        = [0.0] * n
    loss       = [0.0] * n
    queue      = [0.0] * n
    traceBw_available = [False] * n
    for t, s in enumerate(results):
        raw_bw = float(s.get('traceBw', 0) or 0)
        traceBw_available[t] = raw_bw > 0
        u = _usable_capacity(raw_bw, s)
        tp = float(s.get('throughput', 0) or 0)
        if u <= 0.0:
            # No trace line rate (or fully discounted): fall back to measured
            # throughput so the DP still has a finite, physically-grounded rate.
            u = tp * 0.65 if tp > 0 else MIN_USABLE
        usable[t]     = max(u, MIN_USABLE)
        throughput[t] = tp                          # raw measured tp for sticky gate
        rtt[t]        = float(s.get('rtt_latency', 50) or 50)
        # same field names / fallbacks retrospective_labeler._usable_capacity uses
        loss[t]       = float(s.get('packet_loss', s.get('packetLoss', 0)) or 0)
        queue[t]      = float(s.get('queue_delay_ms', s.get('queueDelay', 0)) or 0)

    # ── THE ONE DIFFERENCE: robust3 sticky-context lookahead-min + haircut ───────
    # Replace the per-tick usable view with robust2's precursor-gated worst-case
    # min, extended by a sticky deep-drop context (re-arm the margin for the rest
    # of the trace once a deep throughput drop has been seen) and a mild 0.93
    # haircut on otherwise-clean ticks. Every entry is either usable[t]
    # (>= MIN_USABLE), 0.93 * usable[t] (>= 0.93 * MIN_USABLE), or a min of such
    # usable values (>= MIN_USABLE) — all strictly positive, so _transition's
    # max(usable, MIN_USABLE) floor keeps the model well-defined. From here the
    # DP / forward sim consume usable_robust EXACTLY where the plain optimal
    # teacher consumes usable — nothing else changes.
    usable_robust = _robust_usable_sticky(
        usable, throughput, rtt, loss, queue, robust_k
    )
    usable = usable_robust

    # ── backward DP ──────────────────────────────────────────────────────────────
    # V_layers[t][b][prev] = optimal value-to-go from state (t, b, prev).
    # policy[t][b][prev]   = argmax action at (t, b, prev).
    # A single backward pass both rolls the value-to-go and STORES every layer, so
    # the forward pass can read V[t+1] directly.
    NB1 = N_BUCKETS + 1                            # 241 buffer indices (0..240)
    policy   = [None] * n                          # per-tick 2D argmax tables
    V_layers = [None] * (n + 1)
    V_layers[n] = [[0.0] * N_ACT for _ in range(NB1)]   # V[T][*][*] = 0

    # Precompute, for each tick, the (stall, nb_idx) for every (b_idx, action)
    # pair once. Buffer-bucket -> continuous buffer is b_idx * BUCKET.
    for t in range(n - 1, -1, -1):
        u_t   = usable[t]
        rtt_t = rtt[t]
        V_next = V_layers[t + 1]

        # transition cache for this tick: trans[b][a] = (stall, nb_idx)
        trans_t = [[None] * N_ACT for _ in range(NB1)]
        for b in range(NB1):
            buf_b = b * BUCKET
            row = trans_t[b]
            for a in range(N_ACT):
                stall, _nb, nb_idx = _transition(a, buf_b, u_t, rtt_t)
                row[a] = (stall, nb_idx)

        V_cur    = [[0.0] * N_ACT for _ in range(NB1)]
        pol_t    = [[0] * N_ACT for _ in range(NB1)]
        for b in range(NB1):
            trow = trans_t[b]
            vrow = V_cur[b]
            prow = pol_t[b]
            for prev in range(N_ACT):
                best_v = -1e18
                best_a = 0
                qprev  = _Q[prev]
                for a in range(N_ACT):
                    stall, nb_idx = trow[a]
                    # faithful reward: the EXACT continuous stall is penalized by mu
                    # and propagated through V_next so higher mu binds the optimum.
                    r = _Q[a] - mu * stall - lam * (abs(_Q[a] - qprev))
                    val = r + V_next[nb_idx][a]
                    if val > best_v:
                        best_v = val
                        best_a = a
                vrow[prev] = best_v
                prow[prev] = best_a
        policy[t]   = pol_t
        V_layers[t] = V_cur

    # ── forward simulation from the realized initial state ───────────────────────
    init_buf = float(results[0].get('buffer', 0) or 0)
    init_buf = max(0.0, min(MAX_BUF, init_buf))
    cur_b_idx = int(init_buf / BUCKET)         # FLOOR — match the DP's conservative state buffer
    cur_b_idx = max(0, min(N_BUCKETS, cur_b_idx))
    prev_idx  = 0                              # start at the floor rung (200 kbps)

    labels: List[Dict] = []
    realized_traj = []                         # (t, opt_bitrate) for diagnostics
    realized_qoe  = 0.0                         # optimal trajectory total linear QoE

    for t in range(n):
        u_t      = usable[t]
        rtt_t    = rtt[t]
        buf_cont = cur_b_idx * BUCKET          # realized continuous buffer (bucketed)
        Vn       = V_layers[t + 1]
        qprev    = _Q[prev_idx]

        # Per-action Q at the realized (b, prev): Q[a] = reward + V[t+1][nb][a].
        q_actions   = [0.0] * N_ACT
        stall_each  = [0.0] * N_ACT
        for a in range(N_ACT):
            stall, _nb, nb_idx = _transition(a, buf_cont, u_t, rtt_t)
            stall_each[a] = stall
            r = _Q[a] - mu * stall - lam * (abs(_Q[a] - qprev))
            q_actions[a] = r + Vn[nb_idx][a]

        # Optimal action from the stored policy (identical to argmax of q_actions).
        opt_a       = policy[t][cur_b_idx][prev_idx]
        opt_bitrate = BITRATES[opt_a]

        # action_scores: min-max normalize Q across actions so best = 100, worst = 0.
        qmax = max(q_actions)
        qmin = min(q_actions)
        span = qmax - qmin
        if span <= 1e-9:
            action_scores = [100.0] * N_ACT     # all actions tie
        else:
            action_scores = [round((q_actions[a] - qmin) / span * 100.0, 2)
                             for a in range(N_ACT)]

        # stall_risk: graded [0,1] per rung from this tick's one-segment stall.
        stall_risk = [round(_graded_stall_risk(stall_each[a]), 6) for a in range(N_ACT)]

        # counterfactual_qoe: the per-action Q (reward-to-go), rounded.
        counterfactual_qoe = [round(q_actions[a], 4) for a in range(N_ACT)]

        labels.append({
            'optimal_bitrate':    int(opt_bitrate),
            'stall_risk':         stall_risk,
            'action_scores':      action_scores,
            'counterfactual_qoe': counterfactual_qoe,
            'traceBw_available':  traceBw_available[t],
        })

        # advance the realized state along the optimal policy
        stall_opt, new_buf, new_b_idx = _transition(opt_a, buf_cont, u_t, rtt_t)
        realized_qoe += _reward(opt_a, prev_idx, stall_opt, mu, lam)
        realized_traj.append((t, opt_bitrate))
        cur_b_idx = new_b_idx
        prev_idx  = opt_a

    # Stash diagnostics on a module-level side channel keyed by id() so the public
    # return type stays a plain ``list`` (drop-in), matching optimal_teacher.
    labels_meta = {
        'optimal_total_linear_qoe': realized_qoe,
        'optimal_trajectory':       realized_traj,
        'usable':                   usable,          # the robust3 (sticky) usable view
        'rtt':                      rtt,
        'robust_k':                 int(robust_k),
    }
    _LAST_META[id(labels)] = labels_meta
    return labels


# Side channel so the public return type stays a plain ``list`` (drop-in), while
# validation/diagnostics can still retrieve the optimal trajectory + QoE.
_LAST_META: Dict[int, Dict] = {}


def last_meta(labels: List[Dict]) -> Optional[Dict]:
    """Return the diagnostics dict for the most recent ``optimal_labels`` call
    that produced ``labels`` (optimal total QoE, trajectory, usable, rtt, k)."""
    return _LAST_META.get(id(labels))


def _load_results(path: str) -> List[Dict]:
    with open(path) as f:
        return json.load(f).get('results', [])
