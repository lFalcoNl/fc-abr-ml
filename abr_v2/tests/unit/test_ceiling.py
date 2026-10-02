"""The clairvoyant reference must not be beatable by a causal policy.

The previous reference (``eval/oracle.py``, a 5-segment-lookahead teacher
rollout) was beaten on the ``cable`` scenario by a causal imitation baseline,
which means it could not bound what a causal policy could achieve. Every
"share of the winnable gap" computed against it understated the headroom.
"""

from __future__ import annotations

from abr.config import Config
from abr.data.scenarios import build_suite
from abr.eval.ceiling import best_schedule
from abr.eval.metrics import linear_qoe
from abr.eval.oracle import oracle_session
from abr.eval.simulator import SimConfig, simulate
from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy


def _qoe(session) -> float:
    return linear_qoe(session, 16.0).qoe


def test_ceiling_dominates_every_classical_controller() -> None:
    """No causal baseline may exceed the clairvoyant reference on any trace."""
    cfg = Config()
    traces = [t for t in build_suite((8,), duration_s=120)][:3]
    for trace in traces:
        ceiling = _qoe(best_schedule(trace, cfg.ladder, cfg.policy, 16.0, beam=32))
        for policy in (EWMAPolicy(cfg.ladder), BOLAPolicy(cfg.ladder), RobustMPCPolicy(cfg.ladder)):
            got = _qoe(simulate(policy, trace, cfg.ladder, SimConfig(policy=cfg.policy)))
            assert got <= ceiling + 1e-6, (
                f"{policy.name} beat the ceiling on {trace.name}: {got:.3f} > {ceiling:.3f}; "
                "widen the beam or the reference is not a ceiling")


def test_ceiling_is_at_least_the_old_receding_horizon_oracle() -> None:
    """The new reference must never be worse than the heuristic it replaces."""
    cfg = Config()
    for trace in list(build_suite((8,), duration_s=120))[:3]:
        new = _qoe(best_schedule(trace, cfg.ladder, cfg.policy, 16.0, beam=32))
        old = _qoe(oracle_session(trace, cfg.ladder, cfg.policy))
        assert new >= old - 1e-6


def test_widening_the_beam_never_hurts() -> None:
    """Beam search is monotone in width, which makes the width a reproducible knob."""
    cfg = Config()
    trace = list(build_suite((8,), duration_s=120))[0]
    narrow = _qoe(best_schedule(trace, cfg.ladder, cfg.policy, 16.0, beam=4))
    wide = _qoe(best_schedule(trace, cfg.ladder, cfg.policy, 16.0, beam=64))
    assert wide >= narrow - 1e-6


def test_schedule_is_executable() -> None:
    """Every reported value comes from a real schedule, not a relaxation."""
    cfg = Config()
    trace = list(build_suite((8,), duration_s=120))[0]
    s = best_schedule(trace, cfg.ladder, cfg.policy, 16.0, beam=16)
    assert len(s.rungs) == len(s.rebuffer_s) > 0
    assert all(0 <= r < cfg.ladder.n_rungs for r in s.rungs)
    assert all(x >= 0.0 for x in s.rebuffer_s)


def test_reference_dominates_when_given_the_controller_schedule() -> None:
    """The contract: supply a controller's schedule and the reference cannot be beaten.

    ``best_schedule`` searches, and search is not optimality. With a strong candidate
    set (beam, every fixed-rung schedule, a real planner) it dominates on 42 of 43 real
    episodes, and on the 43rd a certificate-confined controller edges it by 0.02 QoE
    through a slightly better quality-smoothness trade, with both at zero stalls.
    Widening the beam from 16 to 1024 does not close that gap: the search converges,
    so the shortfall is a property of the method rather than of the budget.

    Rather than claim an optimality the search does not deliver, the reference accepts
    the schedules it will be compared against and returns the best of everything. That
    makes domination a property of the construction, and it is what the reporting
    harness does.
    """
    from pathlib import Path

    from abr.data.real_traces import eval_suite
    from abr.policy.neural import NeuralPolicy

    cfg = Config()
    suite = eval_suite(Path(__file__).resolve().parents[3])[:8]
    policy = NeuralPolicy(None, cfg.ladder, cfg.policy, name="fcabr_safe")
    for trace in suite:
        mine = simulate(policy, trace, cfg.ladder, SimConfig(policy=cfg.policy))
        ceiling = _qoe(best_schedule(trace, cfg.ladder, cfg.policy, 16.0, beam=16,
                                     also=[mine]))
        assert _qoe(mine) <= ceiling + 1e-9, (
            f"reference beaten on {trace.name} despite being given the schedule")


def test_bare_search_is_strong_but_not_guaranteed_on_real_traces() -> None:
    """Record the honest limit of the search, so nobody later assumes optimality.

    Previously this file only checked synthetic traces and so missed a real failure:
    on Norway recordings where nearly half the samples fall below the lowest rung,
    score-ranked beam search returned a reference 74 QoE WORSE than a causal
    controller, because every survivor was aggressive and the conservative path had
    been pruned before the outage. Holding rung 1 beat it. That is why fixed-rung
    schedules and a planner are now always in the candidate set.
    """
    from pathlib import Path

    from abr.data.real_traces import eval_suite
    from abr.policy.neural import NeuralPolicy

    cfg = Config()
    suite = eval_suite(Path(__file__).resolve().parents[3])
    policy = NeuralPolicy(None, cfg.ladder, cfg.policy, name="fcabr_safe")
    beaten = 0
    for trace in suite[:12]:
        mine = _qoe(simulate(policy, trace, cfg.ladder, SimConfig(policy=cfg.policy)))
        if mine > _qoe(best_schedule(trace, cfg.ladder, cfg.policy, 16.0, beam=16)) + 1e-6:
            beaten += 1
    assert beaten <= 1, (
        f"the bare search was beaten on {beaten} of 12 episodes; the candidate set "
        "regressed")


def test_fixed_rung_schedules_are_always_considered() -> None:
    """Holding one rung is a real schedule, so the reference must never be worse than it."""
    from pathlib import Path

    from abr.data.real_traces import eval_suite
    from abr.eval.ceiling import _fixed_rung_schedule
    from abr.eval.simulator import n_segments_for

    cfg = Config()
    suite = eval_suite(Path(__file__).resolve().parents[3])
    trace = next((t for t in suite if "metro" in t.name), suite[0])
    n = n_segments_for(trace, cfg.ladder)
    held = max(_qoe(_fixed_rung_schedule(trace, cfg.ladder, cfg.policy, r, n))
               for r in range(cfg.ladder.n_rungs))
    assert _qoe(best_schedule(trace, cfg.ladder, cfg.policy, 16.0, beam=16)) >= held - 1e-6
