"""RobustMPC must actually plan, and must react to the buffer.

These tests exist because the baseline was previously a 12-line rate rule that
never read ``state.buffer_s``. A comparison against that is not a comparison
against model-predictive control, so the properties that distinguish a planner
from a rate rule are pinned here.
"""

from __future__ import annotations

from abr.config import LadderConfig
from abr.policy.base import State
from abr.policy.classics import RobustMPCPolicy


def _state(buffer_s: float, tp: float, last: int = 3) -> State:
    return State(buffer_s=buffer_s, last_rung=last, throughput_kbps=tp,
                 throughput_history_kbps=(tp,) * 5, rtt_ms=40.0, lcb_kbps=tp * 0.8)


def test_decision_depends_on_the_buffer() -> None:
    """Same throughput, different buffer, different rung: the defining MPC property."""
    ladder = LadderConfig()
    pol = RobustMPCPolicy(ladder)
    low = pol.decide(_state(1.0, 3000.0))
    pol.reset()
    high = pol.decide(_state(ladder.buffer_cap_s - 1.0, 3000.0))
    assert high > low, "a planner must climb with buffer headroom; a rate rule would not"


def test_starved_buffer_forces_caution_despite_abundant_throughput() -> None:
    """With a nearly empty buffer the planner must not chase a high rung."""
    pol = RobustMPCPolicy(LadderConfig())
    assert pol.decide(_state(0.2, 40000.0)) < LadderConfig().n_rungs - 1


def test_robustness_discount_tightens_after_prediction_error() -> None:
    """A forecast that proved wrong must discount subsequent forecasts."""
    ladder = LadderConfig()
    pol = RobustMPCPolicy(ladder)
    calm = _state(10.0, 8000.0)
    first = pol.decide(calm)
    # the channel collapses: the next observation contradicts the forecast
    pol.decide(State(buffer_s=10.0, last_rung=first, throughput_kbps=800.0,
                     throughput_history_kbps=(8000.0,) * 4 + (800.0,), rtt_ms=40.0, lcb_kbps=640.0))
    after = pol.decide(_state(10.0, 8000.0, last=first))
    assert after <= first, "a large recent error must not make the planner more aggressive"


def test_horizon_and_mu_are_configurable() -> None:
    """The planner optimizes the stated objective, not a hardcoded one."""
    ladder = LadderConfig()
    greedy = RobustMPCPolicy(ladder, mu=0.0).decide(_state(6.0, 6000.0))
    cautious = RobustMPCPolicy(ladder, mu=64.0).decide(_state(6.0, 6000.0))
    assert greedy >= cautious, "a larger rebuffer weight must not increase aggressiveness"


def test_plan_is_deterministic() -> None:
    """Two identical states give the same decision (no hidden randomness)."""
    s = _state(7.0, 5000.0)
    a = RobustMPCPolicy(LadderConfig()).decide(s)
    b = RobustMPCPolicy(LadderConfig()).decide(s)
    assert a == b
