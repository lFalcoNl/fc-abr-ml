"""
Precursor-Aware RobustMPC-Oracle (Conditional Lookahead-Min) ABR Teacher
========================================================================
A refinement of the lookahead-min robust teacher in
``ml/optimal_teacher_robust.py``. Like that module it is a FAITHFUL COPY of the
offline-optimal DP teacher (``ml/optimal_teacher.py``) — identical state,
transition, reward, backward DP, forward simulation, and output schema — with
exactly ONE change: the per-tick usable bandwidth fed to the DP. The difference
vs ``optimal_teacher_robust`` is purely in HOW the lookahead-min margin is
applied: here it is applied **conditionally**, only where the coming deep drop
has a causal precursor a student can actually learn.

Why a precursor-aware robust teacher
------------------------------------
The plain lookahead-min (``optimal_teacher_robust``) banks buffer ``robust_k``
ticks before EVERY deep drop, whether or not the drop is foreseeable from causal
features. That fixed the Starlink obstruction stall — Starlink's drops DO have a
causal precursor (rtt / loss / queue ramp up 1-3 ticks ahead), so the early
step-down is learnable and the margin helps. But it BROKE fake_recovery_mobile:
fake_recovery's throughput collapse has NO causal precursor (no rising rtt, loss,
or queue warns of it), so an early step-down before that drop is **un-learnable**
from causal history. A model trained on the unconditional margin sees the teacher
step down for no observable reason and behaves erratically (it stalled).

This teacher keeps the margin ONLY where it is learnable. For each tick ``t`` it
applies the lookahead-min ``usable_robust[t] = min(usable[t..t+robust_k])`` if
and only if BOTH hold:

    (1) GENUINE DEEP DROP within the horizon:
            min(usable[t..t+robust_k]) < 0.6 * usable[t]
    (2) CAUSAL PRECURSOR present within the horizon: at some tick j in
        [t, t+robust_k] at least one of
            rtt_latency[j]    > 1.35 * median_rtt
            packet_loss[j]    > 2.00 * median_loss + 0.004
            queue_delay_ms[j] > 1.40 * median_queue
        where the medians are taken over the WHOLE trace.

Otherwise ``usable_robust[t] = usable[t]`` (NO margin — ride the plain optimal).

On Starlink the precursor condition fires (rtt/loss/queue ramp ahead of the
obstruction), so the margin is applied and the DP steps down EARLY exactly like
``optimal_teacher_robust``. On fake_recovery the precursor condition never fires
(the drop is silent), so the margin is suppressed and the DP rides HIGH like the
plain ``optimal_teacher`` — teaching only the foreseeable conservatism a causal
student can reproduce.

Drop-in compatibility
----------------------
``optimal_labels`` returns the SAME parallel list of per-tick dicts with the SAME
keys/shapes as ``optimal_teacher`` / ``optimal_teacher_robust`` (and therefore
``retrospective_labeler.label_episode``):
    optimal_bitrate     int       — DP policy action at the realized (b, prev)
    stall_risk          list[8]   — graded [0,1] per rung
    action_scores       list[8]   — 0-100, min-max normalized Q (best = 100)
    counterfactual_qoe  list[8]   — per-action Q = reward + V[t+1][next_b][a]
    traceBw_available   bool      — False when traceBw is missing for that tick

so it is a true drop-in for the ``USE_ROBUST_TEACHER`` / ``USE_OPTIMAL_TEACHER``
path. Everything that is not the bandwidth-horizon transform is copied verbatim
from ``optimal_teacher`` and shares its constants / primitives directly, so the
teachers stay in lock-step and never drift.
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
# precursor-gated lookahead-min); state, transition, reward, DP, forward sim and
# output schema are identical because they ARE the same code paths.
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


# ── precursor-detection thresholds (relative to whole-trace medians) ─────────────
# A deep drop is treated as "foreseeable" iff, somewhere in the lookahead window,
# at least one telemetry signal is meaningfully elevated above the trace median.
# These mirror the rtt/loss/queue precursor ramp that precedes a Starlink
# obstruction (1-3 ticks ahead) but is absent before a fake_recovery collapse.
PRECURSOR_RTT_MULT     = 1.35    # rtt_latency[j]    > 1.35 * median_rtt
PRECURSOR_LOSS_MULT    = 2.00    # packet_loss[j]    > 2.00 * median_loss + floor
PRECURSOR_LOSS_FLOOR   = 0.004   #   additive floor so a ~0 median can't trip on noise
PRECURSOR_QUEUE_MULT   = 1.40    # queue_delay_ms[j] > 1.40 * median_queue

# A drop counts as "genuine deep drop" only if the horizon min falls below this
# fraction of the current-tick usable bandwidth.
DEEP_DROP_FRAC         = 0.6     # min(usable[t..t+k]) < 0.6 * usable[t]


def _median(xs: List[float]) -> float:
    """Plain median of a list (0.0 for empty). Used over the WHOLE trace to set
    the per-signal precursor thresholds."""
    n = len(xs)
    if n == 0:
        return 0.0
    s = sorted(xs)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return 0.5 * (s[mid - 1] + s[mid])


# ── precursor-aware lookahead-min usable bandwidth (the ONE difference) ──────────
def _robust_usable_precursor(
    usable: List[float],
    rtt: List[float],
    loss: List[float],
    queue: List[float],
    robust_k: int,
) -> List[float]:
    """Precursor-gated worst-case-over-horizon view of the per-tick usable goodput.

    For each tick ``t`` let ``m = min(usable[t], ..., usable[t+robust_k])`` (the
    window clamped at the end of the trace). The robust margin is applied
    (``usable_robust[t] = m``) ONLY IF BOTH:

        (1) m < DEEP_DROP_FRAC * usable[t]                  — a genuine deep drop
        (2) some j in [t, t+robust_k] has a causal precursor:
                rtt[j]   > PRECURSOR_RTT_MULT   * median_rtt   OR
                loss[j]  > PRECURSOR_LOSS_MULT  * median_loss + PRECURSOR_LOSS_FLOOR OR
                queue[j] > PRECURSOR_QUEUE_MULT * median_queue

    OTHERWISE ``usable_robust[t] = usable[t]`` (no margin — ride the plain
    optimal). Medians are taken over the WHOLE trace.

    With ``robust_k = 0`` the window is a single tick (m == usable[t]), condition
    (1) can never hold, so this reduces EXACTLY to the plain optimal teacher.

    Pulling a *foreseeable* obstruction's low capacity forward by up to
    ``robust_k`` ticks makes the DP step down earlier and bank extra buffer where
    a causal student can learn to do the same (Starlink). Where the drop is
    silent (fake_recovery) the margin is suppressed so the teacher rides high like
    the plain optimal and never teaches an un-learnable early step-down.
    """
    n = len(usable)
    k = max(0, int(robust_k))

    # whole-trace medians → per-signal precursor thresholds
    med_rtt   = _median(rtt)
    med_loss  = _median(loss)
    med_queue = _median(queue)
    rtt_thr   = PRECURSOR_RTT_MULT   * med_rtt
    loss_thr  = PRECURSOR_LOSS_MULT  * med_loss + PRECURSOR_LOSS_FLOOR
    queue_thr = PRECURSOR_QUEUE_MULT * med_queue

    out = [0.0] * n
    for t in range(n):
        hi = min(n, t + k + 1)            # window [t, t+k] inclusive, clamped
        # horizon-min usable over the window
        m = usable[t]
        for j in range(t + 1, hi):
            if usable[j] < m:
                m = usable[j]

        # (1) genuine deep drop within the horizon?
        deep_drop = m < (DEEP_DROP_FRAC * usable[t])

        # (2) causal precursor anywhere in the window?
        precursor = False
        if deep_drop:
            for j in range(t, hi):
                if (rtt[j] > rtt_thr or
                        loss[j] > loss_thr or
                        queue[j] > queue_thr):
                    precursor = True
                    break

        # apply the margin only when BOTH hold; else ride the plain optimal
        out[t] = m if (deep_drop and precursor) else usable[t]
    return out


# ── main entry point ────────────────────────────────────────────────────────────
def optimal_labels(
    results: List[Dict],
    mu: float = 200.0,
    lam: float = 2.5,
    robust_k: int = 3,
) -> List[Dict]:
    """Precursor-aware RobustMPC-oracle DP labels for one teacher_results list.

    Faithful copy of ``optimal_teacher.optimal_labels`` EXCEPT that the per-tick
    usable bandwidth fed to the DP is the PRECURSOR-GATED lookahead-min: the
    worst-case ``min(usable[t..t+robust_k])`` is used only where the coming deep
    drop has a causal precursor (rtt / loss / queue elevated within the horizon);
    everywhere else the plain ``usable[t]`` is used. See
    ``_robust_usable_precursor`` for the exact rule.

    Parameters
    ----------
    results  : list of per-tick dicts (one teacher_results JSON's ``results``).
               Each item supplies traceBw, throughput, buffer, rtt_latency,
               packet_loss, queue_delay_ms, jitter_ms, cross_traffic.
    mu       : rebuffer penalty weight (Mb/s per stall-second). Tunable.
    lam      : smoothness penalty weight (Mb/s per Mb/s of rung jump). Tunable.
    robust_k : look-ahead horizon (ticks) for the worst-case usable-bandwidth
               minimum AND the precursor-search window. 0 reduces to the plain
               optimal teacher.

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

    # ── precompute per-tick usable goodput + rtt + precursor signals + avail ─────
    # usable[t] is the SAME _usable_capacity view as optimal_teacher (same
    # throughput fallback + MIN_USABLE floor). rtt / loss / queue are read with
    # the SAME field names retrospective_labeler uses (with its same fallbacks),
    # and feed both the transition model (rtt) and the precursor gate.
    usable = [0.0] * n
    rtt    = [0.0] * n
    loss   = [0.0] * n
    queue  = [0.0] * n
    traceBw_available = [False] * n
    for t, s in enumerate(results):
        raw_bw = float(s.get('traceBw', 0) or 0)
        traceBw_available[t] = raw_bw > 0
        u = _usable_capacity(raw_bw, s)
        if u <= 0.0:
            # No trace line rate (or fully discounted): fall back to measured
            # throughput so the DP still has a finite, physically-grounded rate.
            tp = float(s.get('throughput', 0) or 0)
            u = tp * 0.65 if tp > 0 else MIN_USABLE
        usable[t] = max(u, MIN_USABLE)
        rtt[t]    = float(s.get('rtt_latency', 50) or 50)
        # same field names / fallbacks retrospective_labeler._usable_capacity uses
        loss[t]   = float(s.get('packet_loss', s.get('packetLoss', 0)) or 0)
        queue[t]  = float(s.get('queue_delay_ms', s.get('queueDelay', 0)) or 0)

    # ── THE ONE DIFFERENCE: precursor-gated RobustMPC lookahead-min ──────────────
    # Replace the per-tick usable view with the worst case over the next robust_k
    # ticks ONLY where a foreseeable deep drop sits in the horizon (rule in
    # _robust_usable_precursor); elsewhere keep usable[t]. Every entry is either
    # usable[t] (>= MIN_USABLE) or a min of such values (also >= MIN_USABLE), so
    # _transition's floor is unaffected. From here the DP / forward sim consume
    # usable_robust EXACTLY where the plain optimal teacher consumes usable —
    # nothing else changes.
    usable_robust = _robust_usable_precursor(usable, rtt, loss, queue, robust_k)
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
        'usable':                   usable,          # the PRECURSOR-GATED robust view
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
