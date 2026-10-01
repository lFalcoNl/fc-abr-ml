"""A clairvoyant reference that causal policies do not beat.

Why this exists. ``eval/oracle.py`` rolls the imitation teacher's decision, which
is a 5-segment lookahead with a myopic tail. That is a receding-horizon
heuristic, not a ceiling, and it shows: on the ``cable`` scenario a causal
imitation baseline scored 15.28 and the certificate-only ablation 14.41 against
an oracle of 14.37. A reference a causal policy beats cannot bound what a causal
policy could have achieved, so every "share of the winnable gap" computed
against it understated the real headroom.

What this computes. A beam search over the whole session with full knowledge of
the trace. Every surviving path is simulated through the environment's own
``player_step``, so there is no discretisation error and **every reported value
is achieved by a real schedule**. Widening the beam can only improve the result,
and the width is recorded with the number so the reference is reproducible.

What this is and is not. It is a lower bound on the true optimum, and an
achievable reference: no causal policy should beat it, and if one does the beam
was too narrow, which is a checkable condition rather than a silent flaw. It is
NOT a proven supremum. The exact supremum needs dynamic programming over
(segment, wall time, buffer, last rung); wall time enters because the
simulator's download time is drawn from the trace at the current time and there
is no sleep, so time cannot be recovered from the segment index. That state is
four-dimensional and continuous, and discretising it would reintroduce exactly
the approximation this module avoids.
"""

from __future__ import annotations

from dataclasses import dataclass

from abr.config import LadderConfig, PolicyConfig
from abr.data.traces import Trace
from abr.eval.metrics import Session
from abr.eval.simulator import PlayerState, n_segments_for, player_step
from abr.policy.lcb import ConformalLCB

DEFAULT_BEAM = 256


@dataclass
class _Path:
    """One candidate schedule: the player state it reached and the history that got it there."""

    state: PlayerState
    rungs: list[int]
    rebuffers: list[float]
    score: float          # running linear-QoE numerator (quality - mu*stall - smoothness)


def _clone(ps: PlayerState) -> PlayerState:
    """Deep enough copy to roll a candidate forward without touching its parent."""
    c = PlayerState(lcb=ps.lcb.clone())
    c.t_s, c.buffer_s, c.playing = ps.t_s, ps.buffer_s, ps.playing
    c.last_rung, c.cum_switches = ps.last_rung, ps.cum_switches
    c.cum_stall_events, c.cum_stall_s = ps.cum_stall_events, ps.cum_stall_s
    c.time_since_switch_s, c.time_since_stall_s = ps.time_since_switch_s, ps.time_since_stall_s
    c.tp_history = list(ps.tp_history)
    return c


def best_schedule(
    trace: Trace,
    ladder: LadderConfig,
    policy: PolicyConfig,
    mu: float,
    beam: int = DEFAULT_BEAM,
) -> Session:
    """Best schedule found by clairvoyant beam search, as a scorable Session.

    The score accumulated during the search is the un-normalised linear QoE, so
    ranking by it ranks by the metric the evaluation reports.
    """
    n_seg = n_segments_for(trace, ladder)
    rates_mbps = [b / 1000.0 for b in ladder.bitrates_kbps]
    start = PlayerState(lcb=ConformalLCB(policy.delta))
    paths = [_Path(start, [], [], 0.0)]

    for _ in range(n_seg):
        nxt: list[_Path] = []
        for p in paths:
            for rung in range(ladder.n_rungs):
                ps = _clone(p.state)
                prev = ps.last_rung
                step = player_step(ps, trace, ladder, rung)
                gain = (rates_mbps[rung]
                        - mu * step.rebuffer_s
                        - (abs(rates_mbps[rung] - rates_mbps[prev]) if p.rungs else 0.0))
                nxt.append(_Path(ps, [*p.rungs, rung], [*p.rebuffers, step.rebuffer_s],
                                 p.score + gain))
        # keep the widest frontier the budget allows, best score first
        nxt.sort(key=lambda q: q.score, reverse=True)
        paths = nxt[:beam]

    best = max(paths, key=lambda q: q.score)
    return Session(tuple(best.rungs), tuple(best.rebuffers), ladder, trace.name, trace.seed)


def ceiling_sessions(
    traces: list[Trace],
    ladder: LadderConfig,
    policy: PolicyConfig,
    mu: float,
    beam: int = DEFAULT_BEAM,
) -> list[Session]:
    """Clairvoyant reference sessions for a whole suite."""
    return [best_schedule(t, ladder, policy, mu, beam) for t in traces]
