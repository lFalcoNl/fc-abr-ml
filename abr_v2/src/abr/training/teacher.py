"""The offline teacher: a true-future, receding-horizon, in-set optimal labeler.

The model learns by imitation. At each decision the teacher, which may look at the true future of the
trace (it runs offline), scores every certified-safe rung by branching the real simulator forward H
segments and taking the linear-QoE-best first action with a myopic QoE tail. This is exactly the target a
perfect-predictor MPC would choose, constrained to the safety layer, so distilling it into a causal network
is honest supervised learning: the network reproduces the oracle's choice from causal features alone, and
the runtime safety layer guarantees no catastrophic stall regardless of what the network outputs.

Because the teacher branches the SAME :func:`player_step` the harness uses, there is zero train/eval
simulator skew. Labels produced here are what training/dataset.py records against the causal feature window.
"""

from __future__ import annotations

from dataclasses import dataclass

from abr.config import LadderConfig, PolicyConfig
from abr.data.traces import Trace
from abr.eval.simulator import PlayerState, player_step
from abr.policy.safety import certified_safe_set


@dataclass(frozen=True)
class TeacherConfig:
    """Teacher lookahead settings."""

    horizon: int = 5           # segments of true-future lookahead
    mu: float = 16.0           # rebuffer weight the teacher optimizes (primary linear QoE)
    switch_penalty: bool = True  # include the |dq| smoothness term in the lookahead score


@dataclass(frozen=True)
class TeacherLabel:
    """The supervision at one decision point (paired with the causal feature window by the dataset builder)."""

    safe_set: tuple[int, ...]
    teacher_rung: int
    per_rung_stall: tuple[float, ...]   # 1.0 if choosing that rung stalls within the horizon, else 0.0
    next_tp_kbps: float                 # true throughput of the next segment (predictor target)
    horizon_min_tp_kbps: float          # true MINIMUM goodput over the horizon the policy commits to
    next_buffer_s: float                # buffer after the teacher action (predictor target)
    next_rtt_ms: float                  # rtt at the next segment (predictor target)
    drop_soon: float                    # 1.0 if a deep throughput drop begins within the horizon
    recover_soon: float                 # 1.0 if throughput recovers above the current level within horizon


def _lookahead_value(
    ps: PlayerState, trace: Trace, ladder: LadderConfig, policy: PolicyConfig,
    first_rung: int, cfg: TeacherConfig, first_segment: bool = False,
) -> tuple[float, float]:
    """Linear-QoE of the H-segment window if we take ``first_rung`` now then a myopic QoE tail.

    Returns ``(qoe, stall_s)``: the window's linear QoE and the accumulated rebuffer. Uses a cloned player
    so the caller's state is untouched; the continuation greedily maximizes single-step QoE within the safe
    set (a strong, cheap tail that already accounts for the near-future channel). When the decision is the
    session's FIRST segment, no smoothness penalty applies to it (the committed scorer sums |dq| from the
    second segment on, so the teacher objective must match or it would wrongly punish the startup jump).
    """
    branch = ps.clone()
    bitrates = ladder.bitrates_kbps
    prev_mbps = bitrates[ps.last_rung] / 1000.0
    total_q = 0.0
    total_smooth = 0.0
    total_stall = 0.0
    steps = 0
    rung = first_rung
    for h in range(cfg.horizon):
        step = player_step(branch, trace, ladder, rung)
        q = bitrates[rung] / 1000.0
        total_q += q
        if not (h == 0 and first_segment):
            total_smooth += abs(q - prev_mbps)
        total_stall += step.rebuffer_s
        prev_mbps = q
        steps += 1
        # choose the continuation action for the next step: myopic QoE-best within the safe set
        if h + 1 < cfg.horizon:
            safe = certified_safe_set(branch.buffer_s, branch.lcb.lcb(), step.sample.rtt_ms, ladder,
                                      policy, branch.playing)
            rung = _myopic_best(branch, trace, ladder, safe, prev_mbps, cfg)
    if steps == 0:
        return (0.0, 0.0)
    smooth = total_smooth / steps if cfg.switch_penalty else 0.0
    qoe = total_q / steps - cfg.mu * total_stall / steps - smooth
    return (qoe, total_stall)


def _myopic_best(
    ps: PlayerState, trace: Trace, ladder: LadderConfig, safe: list[int], prev_mbps: float, cfg: TeacherConfig,
) -> int:
    """The single-step QoE-best safe rung from ``ps`` (one-segment branch each, cloned)."""
    best_r, best_v = safe[0], float("-inf")
    for r in safe:
        b = ps.clone()
        step = player_step(b, trace, ladder, r)
        q = ladder.bitrates_kbps[r] / 1000.0
        smooth = abs(q - prev_mbps) if cfg.switch_penalty else 0.0
        v = q - cfg.mu * step.rebuffer_s - smooth
        if v > best_v:
            best_v, best_r = v, r
    return best_r


def label_decision(
    ps: PlayerState, trace: Trace, ladder: LadderConfig, policy: PolicyConfig, cfg: TeacherConfig,
) -> TeacherLabel:
    """Produce the teacher label at the current decision point (does not mutate ``ps``)."""
    first_segment = not ps.tp_history
    lcb = ps.lcb.lcb()
    if lcb <= 0.0 and first_segment:
        # manifest prior: mirror the runtime policy's cold-start bound (parity with the classics'
        # first-decision bandwidth estimate)
        idx = min(len(trace.samples) - 1, int(ps.t_s / trace.tick_s))
        lcb = trace.samples[idx].bandwidth_kbps * (1.0 - policy.delta)
    safe = certified_safe_set(ps.buffer_s, lcb, _rtt_now(ps, trace), ladder, policy, ps.playing)
    values: list[float] = []
    stalls: list[float] = []
    for r in safe:
        q, stall = _lookahead_value(ps, trace, ladder, policy, r, cfg, first_segment)
        values.append(q)
        stalls.append(stall)
    best_idx = max(range(len(safe)), key=lambda i: values[i])
    teacher_rung = safe[best_idx]

    # per-rung stall indicator over the ladder (0 for rungs outside the safe set == treated as risky)
    per_rung_stall = [1.0] * ladder.n_rungs
    for i, r in enumerate(safe):
        per_rung_stall[r] = 1.0 if stalls[i] > 1e-6 else 0.0

    # predictor targets from the true near future (segment-indexed)
    nxt = ps.clone()
    step = player_step(nxt, trace, ladder, teacher_rung)
    cur_tp = ps.tp_history[-1] if ps.tp_history else step.measured_tp_kbps
    fut = _future_bandwidths(trace, ps.t_s, ladder, cfg.horizon)
    drop_soon = 1.0 if any(bw < 0.5 * max(1.0, cur_tp) for bw in fut) else 0.0
    recover_soon = 1.0 if any(bw > 1.2 * max(1.0, cur_tp) for bw in fut) else 0.0
    # The certificate holds a rung for `horizon` segments, so its bound must lower-bound the
    # MINIMUM goodput over that horizon, not the next segment's. Training the quantile head on
    # the next segment made Theorem 1's premise (g_n >= lcb for ALL n < H) hold with far lower
    # probability than the stated delta: under rough independence the horizon premise fails at
    # about 1 - (1 - delta)^H, which at delta = 0.2 and H = 5 is ~0.67, not 0.2.
    horizon_min = min([step.measured_tp_kbps, *fut]) if fut else step.measured_tp_kbps
    return TeacherLabel(
        safe_set=tuple(safe),
        teacher_rung=teacher_rung,
        per_rung_stall=tuple(per_rung_stall),
        next_tp_kbps=step.measured_tp_kbps,
        horizon_min_tp_kbps=float(horizon_min),
        next_buffer_s=nxt.buffer_s,
        next_rtt_ms=step.sample.rtt_ms,
        drop_soon=drop_soon,
        recover_soon=recover_soon,
    )


def _rtt_now(ps: PlayerState, trace: Trace) -> float:
    idx = min(len(trace.samples) - 1, int(ps.t_s / trace.tick_s))
    return trace.samples[idx].rtt_ms


def _future_bandwidths(trace: Trace, t_s: float, ladder: LadderConfig, horizon: int) -> list[float]:
    seg_s = ladder.segment_duration_s
    out = []
    for k in range(1, horizon + 1):
        idx = min(len(trace.samples) - 1, int((t_s + k * seg_s) / trace.tick_s))
        out.append(trace.samples[idx].bandwidth_kbps)
    return out
