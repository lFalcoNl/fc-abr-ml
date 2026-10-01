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
