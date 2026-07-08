"""
Offline-Optimal (Dynamic-Programming) ABR Teacher / Oracle
==========================================================
Gold-standard label source that replaces the heuristic + greedy retrospective
labeler (``ml/retrospective_labeler.py``) with a provably-optimal,
finite-horizon dynamic-programming solution.

Why DP instead of the greedy "highest safe rung" rule
-----------------------------------------------------
``retrospective_labeler.label_episode`` picks, at each tick *independently*, the
highest bitrate whose buffer-trajectory rollout would not stall. That is a
greedy, myopic heuristic: it cannot trade a slightly lower rung *now* to bank
buffer that prevents a stall (or an expensive down-switch) two segments later,
and it cannot reason about the smoothness penalty across the whole session.

This module instead computes the **globally optimal** bitrate trajectory for the
realized bandwidth trace by exact backward dynamic programming over the buffer
and previous-rung state, under the cited linear QoE objective (Yin/Pensieve
units, Mb/s). The forward-simulated optimal trajectory is, by construction, a
true upper bound on the achievable linear QoE under this transition model — so
its total QoE is provably >= the recorded teacher trajectory's QoE under the
same model (used as a correctness check in ``__main__``).

Objective (per downloaded segment)
----------------------------------
    reward(a | prev, buffer, usable) =
          q(BITRATES[a])                          # quality, Mb/s
        - mu  * stall(a)                          # rebuffer penalty
        - lam * | q(BITRATES[a]) - q(BITRATES[prev]) |   # smoothness penalty

with ``q(B) = B / 1000.0`` (Mb/s) — the linear QoE used in the paper
(Yin 2015 / Pensieve), NOT the perceptual log/linear blend in
``retrospective_labeler._quality``. ``mu`` and ``lam`` are free parameters
(defaults mu=16.0, lam=2.5) left exposed for v9-alignment tuning.

Transition model (exact, per the design spec)
---------------------------------------------
    dl_time    = BITRATES[a] * SEG_DUR / max(usable[t], 200.0) + rtt[t] / 1000
    stall      = max(0, dl_time - buffer)
    new_buffer = min(MAX_BUF, max(0, buffer - dl_time) + SEG_DUR)
    next b_idx = floor(new_buffer / 0.1)        # FLOOR, fine 0.1 s bucket

The buffer is discretized with FLOOR rounding at a fine 0.1 s bucket (NOT round-to-
nearest at 0.5 s). Round-to-nearest credited the state buffer up to half a bucket of
un-accumulated time, so the per-transition stall = max(0, dl_time - buffer) measured
against an OPTIMISTIC buffer and every sub-0.5 s stall dropped out of the reward — mu
stopped binding (mu=16 and mu=8000 gave identical trajectories). Floor makes the state
buffer a conservative LOWER bound on the true continuous buffer, so the DP over-counts
but never hides a stall, and the 0.1 s bucket keeps the residue < 0.1 s. ``stall`` is
the exact continuous quantity, multiplied by mu in the reward and propagated through
the backward recursion, so higher mu now correctly shifts the optimum conservative.

State        = (t, b_idx in 0..240, prev_idx in 0..7).
Backward DP  : V[T][*][*] = 0;  V[t][b][prev] = max_a (reward + V[t+1][nb][a]).
Forward sim  : start at (results[0].buffer, prev = floor rung) and follow the
               stored argmax policy to recover the realized optimal trajectory
               and the realized (b, prev) visited at every tick.

Output schema (drop-in for retrospective_labeler.label_episode)
---------------------------------------------------------------
``optimal_labels`` returns a parallel list of per-tick dicts whose keys/shapes
mirror ``retrospective_labeler``:
    optimal_bitrate     int       — DP policy action at the realized (b, prev)
    stall_risk          list[8]   — graded [0,1] per rung
    action_scores       list[8]   — 0-100, min-max normalized Q (best = 100)
    counterfactual_qoe  list[8]   — per-action Q = reward + V[t+1][next_b][a]
    traceBw_available   bool      — False when traceBw is missing for that tick
"""

import os
import json
import glob
import math
from typing import List, Dict, Optional

# Reuse the realistic-goodput model and rung ladder from the retrospective
# labeler so the oracle consumes the SAME usable-capacity definition (the only
# thing it shares — the decision logic is fully replaced by DP).
from retrospective_labeler import _usable_capacity, BITRATES as _RL_BITRATES

# ── constants (exact, per the design spec) ──────────────────────────────────────
BITRATES   = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]  # kbps, 8 rungs
SEG_DUR    = 4.0          # seconds of media per downloaded segment
# Buffer ceiling. MUST match the DEPLOYED player's buffer cap (15 s) so the DP
# never banks buffer the runtime can't hold. With MAX_BUF=24 the oracle credited
# up to 9 s of buffer that the 15 s-capped player would have discarded, making
# its labels OPTIMISTIC on fades (it "knew" it had reserve the student never gets)
# and biasing the optimum toward higher rungs only because an unreachable cushion
# absorbed the stall. Tightening to 15 makes the labels honest about fade risk.
# Imported (not redefined) by optimal_teacher_robust{,2,3}, so this single edit
# propagates to every DP teacher variant.
MAX_BUF    = float(os.environ.get("TEACHER_MAX_BUF", "15.0"))  # seconds, = deployed player cap
# Buffer discretization. FINE (0.1 s) + FLOOR rounding (see _transition) so the
# DP's stall accounting is FAITHFUL: the old 0.5 s bucket with round()-to-nearest
# rounded the buffer UP, letting the per-transition stall = max(0, dl - buffer)
# evaluate against an OPTIMISTIC (un-accumulated) buffer — every sub-0.5 s stall
# vanished from the reward, so mu never bound (mu=16 and mu=8000 returned identical
# trajectories). With floor rounding the discretized buffer is a LOWER bound on the
# true continuous buffer, so the DP can only OVER-count (never hide) a stall, and a
# 0.1 s bucket keeps the hidden residue < 0.1 s. State space still covers [0, 24] s.
BUCKET     = 0.1          # seconds, buffer discretization (fine; was 0.5)
N_BUCKETS  = int(round(MAX_BUF / BUCKET))          # 240 → indices 0..240 (241 states)
MIN_USABLE = 200.0        # kbps floor, never divide by ~zero
N_ACT      = len(BITRATES)

# Sanity: the rung ladder must match the labeler we are a drop-in for.
assert BITRATES == list(_RL_BITRATES), "rung ladder drift vs retrospective_labeler"


# ── linear QoE quality (Yin/Pensieve units, Mb/s) ───────────────────────────────
def _q(bitrate_kbps: float) -> float:
    """Linear QoE quality term: bitrate in Mb/s (the cited Yin/Pensieve metric)."""
    return bitrate_kbps / 1000.0


# Precomputed per-rung quality (Mb/s) — constant, hoisted out of the DP loops.
_Q = [_q(b) for b in BITRATES]


# ── core transition primitive ───────────────────────────────────────────────────
def _transition(a: int, buffer: float, usable: float, rtt_ms: float):
    """One-segment transition for action ``a`` from a continuous ``buffer``.

    Returns (stall_seconds, new_buffer, next_b_idx) using the exact spec model.
    Bandwidth is the precomputed congestion-discounted goodput ``usable`` (kbps),
    floored at MIN_USABLE.

    The next buffer index uses FLOOR (``int(new_buffer / BUCKET)``), NOT round-to-
    nearest: the discretized buffer must never be CREDITED un-accumulated seconds.
    Rounding to nearest could push next-step states up by half a bucket, so the
    downstream per-transition ``stall = max(0, dl_time - buffer)`` would be measured
    against an optimistic buffer and a real (sub-bucket) stall would silently drop
    out of the reward — which is exactly why mu stopped binding. Floor makes the
    state buffer a conservative LOWER bound on the true continuous buffer, so the
    DP can over-count a stall but never hide one; with the fine 0.1 s bucket the
    residue is < 0.1 s. ``stall`` itself is the EXACT continuous quantity (computed
    against the incoming continuous ``buffer``), so the reward sees the true stall.
    """
    dl_time    = BITRATES[a] * SEG_DUR / max(usable, MIN_USABLE) + rtt_ms / 1000.0
    stall      = dl_time - buffer
    if stall < 0.0:
        stall = 0.0
    new_buffer = max(0.0, buffer - dl_time) + SEG_DUR
    if new_buffer > MAX_BUF:
        new_buffer = MAX_BUF
    nb_idx = int(new_buffer / BUCKET)          # FLOOR — never credit un-accumulated buffer
    if nb_idx < 0:
        nb_idx = 0
    elif nb_idx > N_BUCKETS:
        nb_idx = N_BUCKETS
    return stall, new_buffer, nb_idx


def _reward(a: int, prev: int, stall: float, mu: float, lam: float) -> float:
    """Per-segment linear-QoE reward (Mb/s units)."""
    return _Q[a] - mu * stall - lam * abs(_Q[a] - _Q[prev])


# ── graded stall-risk label (mirrors retrospective_labeler shape: list[8] [0,1]) ─
def _graded_stall_risk(stall: float) -> float:
    """Graded rebuffer-risk in [0,1]: stall / (stall + SEG_DUR).

    0 when the segment downloads within the buffer; → 1 as the stall grows large
    relative to a segment duration. Monotone, smooth, and unit-free, matching the
    [0,1] graded-risk semantics of the retrospective labeler's stall_risk head.
    """
    if stall <= 0.0:
        return 0.0
    r = stall / (stall + SEG_DUR)
    return 0.0 if r < 0.0 else (1.0 if r > 1.0 else r)


# ── main entry point ────────────────────────────────────────────────────────────
def optimal_labels(results: List[Dict], mu: float = 16.0, lam: float = 2.5) -> List[Dict]:
    """Offline-optimal DP labels for one teacher_results ``results`` list.

    Parameters
    ----------
    results : list of per-tick dicts (one teacher_results JSON's ``results``).
              Each item supplies traceBw, throughput, buffer, rtt_latency,
              packet_loss, queue_delay_ms, jitter_ms, cross_traffic.
    mu      : rebuffer penalty weight (Mb/s per stall-second). Tunable.
    lam     : smoothness penalty weight (Mb/s per Mb/s of rung jump). Tunable.

    Returns
    -------
    list parallel to ``results`` of label dicts with keys
    optimal_bitrate / action_scores / stall_risk / counterfactual_qoe
    (+ traceBw_available), matching ``retrospective_labeler.label_episode``.
    """
    n = len(results)
    if n == 0:
        return []

    # ── precompute per-tick usable goodput + rtt + availability ──────────────────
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

    # ── backward DP ──────────────────────────────────────────────────────────────
    # V_layers[t][b][prev] = optimal value-to-go from state (t, b, prev).
    # policy[t][b][prev]   = argmax action at (t, b, prev).
    # A single backward pass both rolls the value-to-go and STORES every layer, so
    # the forward pass can read V[t+1] directly. (The previous code ran the backward
    # recursion twice — once for the policy, once just to keep the value layers; the
    # second sweep was redundant and, at the fine bucket, the dominant cost. Folding
    # them removes the duplicated DP/transition logic and halves the heavy work.)
    NB1 = N_BUCKETS + 1                            # 241 buffer indices (0..240)
    policy   = [None] * n                          # per-tick 2D argmax tables
    V_layers = [None] * (n + 1)
    V_layers[n] = [[0.0] * N_ACT for _ in range(NB1)]   # V[T][*][*] = 0

    # Precompute, for each tick, the (stall, nb_idx) for every (b_idx, action)
    # pair once. Buffer-bucket -> continuous buffer is b_idx * BUCKET. Doing this
    # once per tick (241*8 transitions) and reusing it for value+policy keeps a
    # 120-tick file well under the runtime budget.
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

    # Stash diagnostics on the list object (used only by __main__ validation;
    # ignored by any consumer that just iterates the per-tick dicts).
    labels_meta = {
        'optimal_total_linear_qoe': realized_qoe,
        'optimal_trajectory':       realized_traj,
        'usable':                   usable,
        'rtt':                      rtt,
    }
    try:
        labels.__dict__  # lists have no __dict__; fall through to attribute set
    except Exception:
        pass
    # Lists can't hold attributes; return meta via a module-level side channel
    # keyed by id() so validation can fetch it without changing the return type.
    _LAST_META[id(labels)] = labels_meta
    return labels


# Side channel so the public return type stays a plain ``list`` (drop-in), while
# validation/diagnostics can still retrieve the optimal trajectory + QoE.
_LAST_META: Dict[int, Dict] = {}


def last_meta(labels: List[Dict]) -> Optional[Dict]:
    """Return the diagnostics dict for the most recent ``optimal_labels`` call
    that produced ``labels`` (optimal total QoE, trajectory, usable, rtt)."""
    return _LAST_META.get(id(labels))


# ── validation / self-test helpers ──────────────────────────────────────────────
def _recorded_trajectory_qoe(results: List[Dict], usable: List[float],
                             rtt: List[float], mu: float, lam: float) -> float:
    """Linear-QoE of the ACTUAL recorded teacher trajectory under the SAME
    transition model, so the optimal DP value is a provable upper bound on it.

    Uses each tick's recorded ``bitrate`` choice, the realized initial buffer,
    and the identical (usable, rtt) transition — the only fair apples-to-apples
    baseline for "is the DP actually optimal?".
    """
    n = len(results)
    init_buf = float(results[0].get('buffer', 0) or 0)
    buf_cont = max(0.0, min(MAX_BUF, init_buf))
    prev_idx = 0
    total = 0.0
    for t in range(n):
        br = float(results[t].get('bitrate', BITRATES[0]) or BITRATES[0])
        # snap recorded bitrate to the nearest rung index
        a = min(range(N_ACT), key=lambda i: abs(BITRATES[i] - br))
        stall, new_buf, _nb = _transition(a, buf_cont, usable[t], rtt[t])
        total += _reward(a, prev_idx, stall, mu, lam)
        buf_cont = new_buf
        prev_idx = a
    return total


def _load_results(path: str) -> List[Dict]:
    with open(path) as f:
        return json.load(f).get('results', [])


if __name__ == "__main__":
    import time

    base = os.path.join(os.path.dirname(__file__), "..", "backend", "teacher_results")
    base = os.path.normpath(base)

    # Three regimes: starlink (deceptive obstruction), fake_recovery (trap),
    # office_wifi_easy (benign high-capacity).
    targets = [
        ("starlink_obstruction_cluster",
         "teacher_buffer_backed_quality_probe_starlink_obstruction_cluster_seed42.json"),
        ("fake_recovery_mobile",
         "teacher_buffer_backed_quality_probe_fake_recovery_mobile_seed42.json"),
        ("office_wifi_easy",
         "teacher_buffer_backed_quality_probe_office_wifi_easy_seed42.json"),
    ]

    MU, LAM = 16.0, 2.5
    print(f"=== Offline-Optimal DP Teacher validation  (mu={MU}, lam={LAM}) ===\n")

    # Reference keys/shapes from the retrospective labeler for the schema assert.
    import retrospective_labeler as RL
    ref_keys = {'optimal_bitrate', 'stall_risk', 'action_scores',
                'counterfactual_qoe', 'traceBw_available'}

    for regime, fname in targets:
        path = os.path.join(base, fname)
        if not os.path.isfile(path):
            print(f"[skip] {regime}: file not found -> {path}\n")
            continue
        results = _load_results(path)

        t0 = time.perf_counter()
        labels = optimal_labels(results, mu=MU, lam=LAM)
        dt = time.perf_counter() - t0
        meta = last_meta(labels)

        # (a) provable-optimality check
        rec_qoe = _recorded_trajectory_qoe(results, meta['usable'], meta['rtt'], MU, LAM)
        opt_qoe = meta['optimal_total_linear_qoe']
        ok_opt  = opt_qoe >= rec_qoe - 1e-6

        # (c) schema/shape assertions (drop-in compatibility)
        ref = RL.label_episode(results)                  # heuristic labeler output
        assert len(labels) == len(results) == len(ref), "length mismatch"
        for L in labels:
            assert set(L.keys()) == ref_keys, f"key mismatch: {set(L.keys())}"
            assert isinstance(L['optimal_bitrate'], int) and L['optimal_bitrate'] in BITRATES
            assert len(L['stall_risk']) == 8 and all(0.0 <= x <= 1.0 for x in L['stall_risk'])
            assert len(L['action_scores']) == 8 and all(0.0 <= x <= 100.0 for x in L['action_scores'])
            assert len(L['counterfactual_qoe']) == 8
        # cross-check shapes line up with the labeler we replace
        assert set(ref[0].keys()) == ref_keys
        assert len(ref[0]['action_scores']) == len(labels[0]['action_scores'])

        print(f"--- {regime}  ({fname}) ---")
        print(f"  ticks                 : {len(results)}")
        print(f"  runtime               : {dt*1000:7.1f} ms  ({'OK <2s' if dt < 2.0 else 'SLOW'})")
        print(f"  recorded teacher QoE  : {rec_qoe:10.3f}  (linear, summed Mb/s units)")
        print(f"  OPTIMAL DP   QoE      : {opt_qoe:10.3f}")
        print(f"  optimal >= recorded   : {ok_opt}   (gain {opt_qoe - rec_qoe:+.3f})")
        print(f"  schema/shape match    : PASS")

        # (b) starlink: show the optimal trajectory in/around a good window
        if regime == "starlink_obstruction_cluster":
            traj = meta['optimal_trajectory']
            usable = meta['usable']
            # locate a "good window" = a high-usable run, then print +/- around it
            best_t = max(range(len(usable)), key=lambda i: usable[i])
            lo = max(0, best_t - 4)
            hi = min(len(traj), best_t + 6)
            print(f"\n  [starlink good-window sample]  peak usable at t={best_t} "
                  f"({usable[best_t]:.0f} kbps); optimal_bitrate around it:")
            print(f"    {'t':>4} {'usable_kbps':>12} {'opt_bitrate':>12} {'recBitrate':>11}")
            for tt in range(lo, hi):
                rec_br = results[tt].get('bitrate', 0)
                print(f"    {tt:>4} {usable[tt]:>12.0f} {traj[tt][1]:>12} {rec_br:>11}")
        print()

    print("All schema asserts passed. Optimal-vs-recorded printed above.")
