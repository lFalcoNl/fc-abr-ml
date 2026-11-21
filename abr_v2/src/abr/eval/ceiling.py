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

from collections.abc import Sequence
from dataclasses import dataclass

from abr.config import LadderConfig, PolicyConfig
from abr.data.traces import Trace
from abr.eval.metrics import Session
from abr.eval.simulator import PlayerState, _index, n_segments_for, player_step
from abr.policy.lcb import ConformalLCB

DEFAULT_BEAM = 256
# Buffer resolution for de-duplicating beam states. Fine enough that two paths in
# the same bucket really are interchangeable, coarse enough to deduplicate.
_BUFFER_BUCKET_S = 0.5
# Wall-clock resolution for the same purpose: the trace is sampled per second, so
# paths within a second of each other see the same bandwidth.
_TIME_BUCKET_S = 1.0


@dataclass
class _Path:
    """One candidate schedule: the player state it reached and the history that got it there."""

    state: PlayerState
    rungs: list[int]
    rebuffers: list[float]
    score: float          # running linear-QoE numerator (quality - mu*stall - smoothness)


def _clone(ps: PlayerState) -> PlayerState:
    """Deep enough copy to roll a candidate forward without touching its parent.

    Delegates to PlayerState.clone so a field added there (such as the segment
    index the real-size lookup needs) cannot be silently dropped here.
    """
    return ps.clone()


def best_schedule(
    trace: Trace,
    ladder: LadderConfig,
    policy: PolicyConfig,
    mu: float,
    beam: int = DEFAULT_BEAM,
    also: Sequence[Session] = (),
    certified_only: bool = False,
    startup_mu: float | None = None,
) -> Session:
    """Best schedule found by clairvoyant beam search, as a scorable Session.

    The score accumulated during the search is the un-normalised linear QoE, so
    ranking by it ranks by the metric the evaluation reports.
    """
    if startup_mu is None:
        # follow the scorer, or the search optimises a different objective from the one it
        # is checked against and a compared controller can beat the 'ceiling'
        from abr.config import STARTUP_PRICED
        startup_mu = mu if STARTUP_PRICED else 0.0
    n_seg = n_segments_for(trace, ladder)
    rates_mbps = [b / 1000.0 for b in ladder.bitrates_kbps]
    start = PlayerState(lcb=ConformalLCB(policy.step_delta))
    paths = [_Path(start, [], [], 0.0)]

    for _ in range(n_seg):
        nxt: list[_Path] = []
        for p in paths:
            # certified_only restricts every action to the set the CAUSAL certificate allows
            # at that state, which is the action space the deployed controller actually has.
            # The result is the best any certificate-obeying policy could do with perfect
            # knowledge of the future: if a target lies above it, the certificate, not the
            # learning, is what stands in the way.
            options: Sequence[int]
            if certified_only:
                from abr.policy.safety import certified_safe_set
                idx = _index(trace, p.state.t_s)
                lcb = p.state.lcb.lcb()
                if lcb <= 0.0:
                    lcb = trace.samples[idx].bandwidth_kbps * (1.0 - policy.step_delta)
                options = certified_safe_set(p.state.buffer_s, lcb, trace.samples[idx].rtt_ms,
                                             ladder, policy, p.state.playing)
            else:
                options = range(ladder.n_rungs)
            for rung in options:
                ps = _clone(p.state)
                prev = ps.last_rung
                was_playing = ps.playing
                step = player_step(ps, trace, ladder, rung)
                gain = (rates_mbps[rung]
                        - mu * step.rebuffer_s
                        - (startup_mu * step.download_time_s if not was_playing else 0.0)
                        - (abs(rates_mbps[rung] - rates_mbps[prev]) if p.rungs else 0.0))
                nxt.append(_Path(ps, [*p.rungs, rung], [*p.rebuffers, step.rebuffer_s],
                                 p.score + gain))
        # Prune with state diversity, not by score alone. Ranking purely by score so
        # far keeps the paths that look best BEFORE a deep fade, which are exactly the
        # ones that stall through it, and discards the paths that banked buffer. On two
        # Norway traces with long outages that pathology made the "ceiling" worse than a
        # causal controller by 74 and 55 QoE, which is not a ceiling at all. Keeping the
        # best path per (buffer bucket, last rung) guarantees buffer-diverse survivors,
        # so a path that paid quality to bank buffer is still there when the fade lands.
        best_by_state: dict[tuple[int, int, int], _Path] = {}
        for cand in nxt:
            # The wall clock belongs in the key. Download time is drawn from the trace
            # AT THE CURRENT TIME and the simulator never sleeps, so two paths with the
            # same buffer and rung but different clocks face different futures and are
            # NOT interchangeable. Merging them discarded the path that was behind but
            # better positioned, which is why widening the beam changed nothing: the
            # search was converging to the wrong answer rather than failing to explore.
            key = (int(cand.state.buffer_s / _BUFFER_BUCKET_S),
                   cand.state.last_rung,
                   int(cand.state.t_s / _TIME_BUCKET_S))
            held = best_by_state.get(key)
            if held is None or cand.score > held.score:
                best_by_state[key] = cand
        pool = sorted(best_by_state.values(), key=lambda q: q.score, reverse=True)
        paths = pool[:beam]

    best = max(paths, key=lambda q: q.score)
    candidates = [_replay(trace, ladder, policy, best.rungs)]

    # Beam search ranked by score-so-far is not reliable on traces with long outages:
    # the paths that look best BEFORE the outage are the ones that stall through it, so
    # the survivors are uniformly aggressive and the low-rung path that would have coped
    # was pruned early. Measured on a Norway metro trace where 47 percent of samples sit
    # below the lowest rung: beam width 128 returned -116.81 while simply holding rung 1
    # for the whole session returns +0.40.
    #
    # A reference must dominate every schedule it is compared against, so the simple
    # schedules are evaluated outright and the best of all of them is returned. Each is
    # a real schedule rolled through the environment, so the result is still achievable
    # by construction, and the reference can no longer be beaten by a policy whose
    # behaviour is inside this set.
    if certified_only:
        # the fixed-rung, planner and caller schedules need not obey the certificate
        return max(candidates, key=lambda sess: _score(sess, ladder, mu, startup_mu))
    for rung in range(ladder.n_rungs):
        candidates.append(_fixed_rung_schedule(trace, ladder, policy, rung, n_seg))
    # A real planner's own trajectory, so the reference is never worse than a
    # controller that is allowed to plan. Running it here rather than leaving it to
    # the caller means domination does not depend on anyone remembering to supply it.
    candidates.append(_planner_schedule(trace, ladder, policy, mu))
    # Any schedule the caller already has, typically the roster controllers' own
    # trajectories on this trace. Including them makes domination a property of the
    # construction rather than something to be checked and hoped for: a reference a
    # compared controller can beat is not a reference.
    candidates.extend(s for s in also if s.rungs)
    return max(candidates, key=lambda sess: _score(sess, ladder, mu, startup_mu))


def _score(session: Session, ladder: LadderConfig, mu: float, startup_mu: float = 0.0) -> float:
    """Linear QoE of a finished schedule, the quantity the reference maximises."""
    from abr.eval.metrics import linear_qoe

    return linear_qoe(session, mu, startup_mu).qoe


def _replay(trace: Trace, ladder: LadderConfig, policy: PolicyConfig, rungs: list[int]) -> Session:
    """Roll a fixed rung schedule through the real dynamics, recording its startup wait."""
    ps = PlayerState(lcb=ConformalLCB(policy.step_delta))
    reb: list[float] = []
    startup = 0.0
    for r in rungs:
        was = ps.playing
        st = player_step(ps, trace, ladder, r)
        reb.append(st.rebuffer_s)
        if not was:
            startup += st.download_time_s
    return Session(tuple(rungs), tuple(reb), ladder, trace.name, trace.seed, startup_s=startup)


def _planner_schedule(trace: Trace, ladder: LadderConfig, policy: PolicyConfig,
                      mu: float) -> Session:
    """RobustMPC's own schedule on this trace, as a strong causal floor for the reference."""
    from abr.eval.simulator import SimConfig, simulate
    from abr.policy.classics import RobustMPCPolicy

    return simulate(RobustMPCPolicy(ladder, horizon=policy.horizon, mu=mu), trace, ladder,
                    SimConfig(policy=policy))


def _fixed_rung_schedule(trace: Trace, ladder: LadderConfig, policy: PolicyConfig,
                         rung: int, n_seg: int) -> Session:
    """Hold one rung for the whole session, rolled through the real dynamics."""
    return _replay(trace, ladder, policy, [rung] * n_seg)


def ceiling_sessions(
    traces: list[Trace],
    ladder: LadderConfig,
    policy: PolicyConfig,
    mu: float,
    beam: int = DEFAULT_BEAM,
    also: dict[str, Session] | None = None,
) -> list[Session]:
    """Clairvoyant reference sessions for a whole suite.

    ``also`` maps a trace name to a schedule already computed for it, so the
    reference can be made to dominate the controllers it will be compared with.
    """
    extra = also or {}
    return [best_schedule(t, ladder, policy, mu, beam,
                          also=[extra[t.name]] if t.name in extra else ())
            for t in traces]
