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

from abr.config import STARTUP_PRICED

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
    beam: int = 6              # continuation search width; 1 reproduces the old myopic tail
    # Price the startup wait like a stall. Without it the teacher's objective scored the
    # startup fill as free (nothing is playing, so the player records no stall), the teacher
    # filled it at the top certified rung, and the controller learned to wait 7.5 s to start
    # where BOLA waits 0.45 s. The published QoE, as Pensieve's released environment computes
    # it, charges that wait. False reproduces every teacher through v6.
    price_startup: bool = STARTUP_PRICED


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
    bitrates = ladder.bitrates_kbps

    # One candidate continuation: the player state it reached and the sums scored so far.
    # The tail was previously chosen myopically, one step at a time, which systematically
    # undervalues first actions whose payoff needs two or three segments to appear, such as
    # banking buffer before a fade. A beam over the remaining horizon removes that bias at a
    # cost linear in the width; beam = 1 reproduces the old behaviour exactly.
    frontier = [(ps.clone(), 0.0, 0.0, 0.0, bitrates[ps.last_rung] / 1000.0)]
    rung_choices: list[int] | None = [first_rung]
    steps = 0

    for h in range(cfg.horizon):
        nxt: list[tuple[PlayerState, float, float, float, float]] = []
        for branch, acc_q, acc_smooth, acc_stall, prev_mbps in frontier:
            if rung_choices is None:
                sample_rtt = _rtt_now(branch, trace)
                options = certified_safe_set(branch.buffer_s, branch.lcb.lcb(), sample_rtt,
                                             ladder, policy, branch.playing)
            else:
                options = rung_choices
            for r in options:
                b = branch.clone()
                was_playing = b.playing
                step = player_step(b, trace, ladder, r)
                q = bitrates[r] / 1000.0
                smooth = 0.0 if (h == 0 and first_segment) else abs(q - prev_mbps)
                wait = step.rebuffer_s + (step.download_time_s
                                          if cfg.price_startup and not was_playing else 0.0)
                nxt.append((b, acc_q + q, acc_smooth + smooth,
                            acc_stall + wait, q))
        if not nxt:
            break
        steps += 1
        rung_choices = None
        # rank partial continuations by the objective itself, keep the widest allowed frontier
        nxt.sort(key=lambda c: c[1] - cfg.mu * c[3] - (c[2] if cfg.switch_penalty else 0.0),
                 reverse=True)
        frontier = nxt[: max(1, cfg.beam)]

    if steps == 0:
        return (0.0, 0.0)
    best = max(frontier,
               key=lambda c: c[1] - cfg.mu * c[3] - (c[2] if cfg.switch_penalty else 0.0))
    _b, total_q, total_smooth, total_stall, _p = best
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
        lcb = trace.samples[idx].bandwidth_kbps * (1.0 - policy.step_delta)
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
    # The prediction targets follow the CERTIFICATE's horizon, not the teacher's planning
    # horizon. The quantile head is the bound the certificate consumes, and its premise is
    # about the next policy.horizon segments; a teacher planning further ahead to bank
    # buffer must not drag that target out to a longer minimum, which would make the bound
    # far more conservative than the premise requires and shrink every safe set. With the
    # two horizons equal (as in every run through v6) this is unchanged.
    fut = _future_bandwidths(trace, ps.t_s, ladder, policy.horizon)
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
