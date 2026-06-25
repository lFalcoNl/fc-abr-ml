"""
RobustMPC-Oracle (Lookahead-Min) ABR Teacher
=============================================
A robust variant of the offline-optimal dynamic-programming teacher in
``ml/optimal_teacher.py``. It is a FAITHFUL COPY of
``optimal_teacher.optimal_labels`` — identical state, transition, reward,
backward DP, forward simulation, and output schema — with exactly ONE change:

    The per-tick usable bandwidth fed to the DP is replaced by a
    worst-case-over-horizon (RobustMPC) view:

        usable_robust[t] = min(usable[t], usable[t+1], ..., usable[t+robust_k])

    where ``usable[t]`` itself is computed EXACTLY as in
    ``optimal_teacher`` (the shared ``retrospective_labeler._usable_capacity``
    goodput model, with the same throughput fallback + MIN_USABLE floor).

Why a robust teacher
--------------------
The plain optimal teacher, knowing the realized trace perfectly, will ride the
high good-window rungs right up to the edge of a Starlink obstruction and bank
only *just enough* buffer to survive the gap it can see exactly. A trained model
that cannot perfectly time the pre-obstruction step-down then carries a high
rung one tick too long into the gap and STALLS.

By feeding the DP a look-ahead minimum of usable bandwidth, the obstruction's
low capacity is "pulled forward" by up to ``robust_k`` ticks: the DP sees the
coming collapse earlier, so its optimal policy steps down to the floor SOONER
and banks EXTRA buffer before the gap. An imperfectly-timed student then still
survives the obstruction with 0 stalls. This is precisely the RobustMPC
philosophy (optimize against the worst case over a short prediction horizon),
applied as an offline label source.

Drop-in compatibility
----------------------
``optimal_labels`` returns the SAME parallel list of per-tick dicts with the
SAME keys/shapes as ``optimal_teacher`` (and therefore
``retrospective_labeler.label_episode``):
    optimal_bitrate     int       — DP policy action at the realized (b, prev)
    stall_risk          list[8]   — graded [0,1] per rung
    action_scores       list[8]   — 0-100, min-max normalized Q (best = 100)
    counterfactual_qoe  list[8]   — per-action Q = reward + V[t+1][next_b][a]
    traceBw_available   bool      — False when traceBw is missing for that tick

so it is a true drop-in for the ``USE_OPTIMAL_TEACHER`` path. Everything that is
not the bandwidth-horizon transform is copied verbatim from
``optimal_teacher`` and shares its constants / primitives directly, so the two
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

# Share the plain optimal teacher's constants and primitives DIRECTLY so the two
# teachers can never drift. Only the per-tick usable bandwidth differs (a
# lookahead-min / RobustMPC view); state, transition, reward, DP, forward sim and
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


# ── lookahead-min usable bandwidth (the ONE difference vs optimal_teacher) ───────
def _robust_usable(usable: List[float], robust_k: int) -> List[float]:
    """Worst-case-over-horizon (RobustMPC) view of the per-tick usable goodput.

        usable_robust[t] = min(usable[t], usable[t+1], ..., usable[t+robust_k])

    i.e. the minimum usable bandwidth over the next ``robust_k`` ticks (inclusive
    of ``t``), clamped at the end of the trace. With ``robust_k = 0`` this is the
    identity and the robust teacher reduces EXACTLY to the plain optimal teacher.

    Pulling the coming obstruction's low capacity forward by up to ``robust_k``
    ticks makes the DP step down earlier and bank extra buffer, so an imperfectly
    timed student still survives the gap with 0 stalls.
    """
    n = len(usable)
    k = max(0, int(robust_k))
    out = [0.0] * n
    for t in range(n):
        hi = min(n, t + k + 1)            # window [t, t+k] inclusive, clamped
        m = usable[t]
        for j in range(t + 1, hi):
            if usable[j] < m:
                m = usable[j]
        out[t] = m
    return out


# ── main entry point ────────────────────────────────────────────────────────────
def optimal_labels(
    results: List[Dict],
    mu: float = 200.0,
    lam: float = 2.5,
    robust_k: int = 3,
) -> List[Dict]:
    """RobustMPC-oracle DP labels for one teacher_results ``results`` list.

    Faithful copy of ``optimal_teacher.optimal_labels`` EXCEPT that the per-tick
    usable bandwidth fed to the DP is the lookahead-min
    ``usable_robust[t] = min(usable[t..t+robust_k])`` instead of ``usable[t]``.

    Parameters
    ----------
    results  : list of per-tick dicts (one teacher_results JSON's ``results``).
               Each item supplies traceBw, throughput, buffer, rtt_latency,
               packet_loss, queue_delay_ms, jitter_ms, cross_traffic.
    mu       : rebuffer penalty weight (Mb/s per stall-second). Tunable.
    lam      : smoothness penalty weight (Mb/s per Mb/s of rung jump). Tunable.
    robust_k : look-ahead horizon (ticks) for the worst-case usable-bandwidth
               minimum. 0 reduces to the plain optimal teacher; larger values
               step the DP down earlier (more conservative buffer banking).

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

    # ── precompute per-tick usable goodput + rtt + availability ──────────────────
    # IDENTICAL to optimal_teacher: usable[t] is the SAME _usable_capacity view
    # (with the same throughput fallback + MIN_USABLE floor).
    usable = [0.0] * n
    rtt    = [0.0] * n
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

    # ── THE ONE DIFFERENCE: RobustMPC lookahead-min usable bandwidth ─────────────
    # Replace the per-tick usable view with the worst case over the next
    # robust_k ticks. usable_robust[t] >= MIN_USABLE still holds (the min of
    # values each >= MIN_USABLE), so _transition's floor is unaffected. From here
    # on the DP / forward sim consume usable_robust EXACTLY where the plain
    # optimal teacher consumes usable — nothing else changes.
    usable_robust = _robust_usable(usable, robust_k)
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
        'usable':                   usable,          # the ROBUST (lookahead-min) view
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
