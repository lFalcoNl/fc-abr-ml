"""The oracle ceiling: the teacher's own trajectory scored as a Session.

The teacher (training/teacher.py) uses true-future lookahead, so it is not a deployable controller, but its
trajectory is the ceiling any causal policy imitating it can reach. Reporting the oracle alongside the
roster bounds the honest claim: where the oracle only ties a baseline, no causal controller can do better,
and we say so; where the oracle wins decisively, the gap to the deployed model is an imitation gap, not a
ceiling. This is the same reasoning the audit asked for (state the ceiling, do not overclaim).
"""

from __future__ import annotations

from abr.config import LadderConfig, PolicyConfig
from abr.data.traces import Trace
from abr.eval.metrics import Session
from abr.eval.simulator import PlayerState, n_segments_for, player_step
from abr.policy.lcb import ConformalLCB
from abr.training.teacher import TeacherConfig, label_decision


def oracle_session(
    trace: Trace,
    ladder: LadderConfig,
    policy: PolicyConfig,
    teacher: TeacherConfig | None = None,
) -> Session:
    """Roll the teacher's (true-future) action each segment through the simulator -> a scorable Session."""
    teacher = teacher or TeacherConfig()
    ps = PlayerState(lcb=ConformalLCB(policy.step_delta))
    rungs: list[int] = []
    rebuffers: list[float] = []
    startup = 0.0
    for _ in range(n_segments_for(trace, ladder)):
        label = label_decision(ps, trace, ladder, policy, teacher)
        was_playing = ps.playing
        step = player_step(ps, trace, ladder, label.teacher_rung)
        if not was_playing:
            startup += step.download_time_s
        rungs.append(label.teacher_rung)
        rebuffers.append(step.rebuffer_s)
    return Session(tuple(rungs), tuple(rebuffers), ladder, trace.name, trace.seed,
                   startup_s=startup)


def oracle_sessions(
    traces: list[Trace],
    ladder: LadderConfig,
    policy: PolicyConfig,
    teacher: TeacherConfig | None = None,
) -> list[Session]:
    """Oracle sessions for a whole suite (the causal-policy ceiling on those episodes)."""
    return [oracle_session(t, ladder, policy, teacher) for t in traces]
