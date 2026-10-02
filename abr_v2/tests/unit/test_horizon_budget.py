"""The horizon budget: that it corrects the level, and that it is inert when off.

The second half matters as much as the first. Every result up to and including v6 was
produced with a per-step level, so if the flag's off-path moved by one float the whole
committed series would stop being reproducible from this code.
"""

from __future__ import annotations

from dataclasses import replace

import pytest

from abr.config import Config, PolicyConfig
from abr.data.traces import synth_trace
from abr.eval.simulator import SimConfig, simulate
from abr.policy.classics import EWMAPolicy
from abr.policy.conformal import horizon_step_delta, min_calibration
from abr.training.select import _feasible_windows


def test_off_path_is_the_identical_float() -> None:
    """With the flag off the accessor returns delta itself, not a recomputed equal value."""
    cfg = PolicyConfig()
    assert cfg.horizon_budget is False, "the default must stay off; v1..v6 were run on it"
    assert cfg.step_delta is cfg.delta


def test_off_path_leaves_a_session_bit_identical() -> None:
    """A full session under the default config is unchanged by the routing."""
    cfg = Config()
    trace = synth_trace("wifi_home", 7)
    pol = replace(cfg.policy, horizon_budget=False)
    a = simulate(EWMAPolicy(cfg.ladder), trace, cfg.ladder, SimConfig(policy=pol))
    b = simulate(EWMAPolicy(cfg.ladder), trace, cfg.ladder, SimConfig(policy=cfg.policy))
    assert a.rungs == b.rungs
    assert a.rebuffer_s == b.rebuffer_s


def test_budget_is_split_across_the_horizon() -> None:
    """On, the deployed level is the Bonferroni share, so H steps cost at most delta."""
    cfg = replace(PolicyConfig(), horizon_budget=True, delta=0.20, horizon=5)
    assert cfg.step_delta == pytest.approx(0.04)
    # the point of the correction: H steps at the per-step level spend the stated budget
    assert cfg.horizon * cfg.step_delta == pytest.approx(cfg.delta)
    # and it is strictly stronger than what the per-step reading delivered
    assert cfg.step_delta < cfg.delta


def test_horizon_of_one_is_a_no_op() -> None:
    """With a single-step horizon there is nothing to split."""
    assert horizon_step_delta(0.2, 1) == 0.2
    assert replace(PolicyConfig(), horizon_budget=True, horizon=1).step_delta == 0.2


def test_sweep_refuses_a_window_that_cannot_represent_the_quantile() -> None:
    """An unrepresentable window is refused, not silently scored on the fallback bound."""
    on = replace(PolicyConfig(), horizon_budget=True, delta=0.20)
    assert min_calibration(on.step_delta) == 24
    assert _feasible_windows((6, 10, 20, 50), on) == (50,)
    with pytest.raises(ValueError, match="conformal quantile"):
        _feasible_windows((6, 10), on)
    # the default path keeps the whole grid, so v6's selection is untouched
    assert _feasible_windows((6, 10, 20, 50), PolicyConfig()) == (6, 10, 20, 50)


def test_contract_carries_the_deployed_level() -> None:
    """The player must be told the level the bound runs at, not just the published budget."""
    from abr.export.contract import feature_contract_dict

    cfg = Config()
    pol = replace(cfg.policy, horizon_budget=True, delta=0.20, horizon=5)
    c = feature_contract_dict(ladder=cfg.ladder, policy=pol, feature=cfg.features,
                              model=cfg.model)
    assert c["safety"]["delta"] == pytest.approx(0.20)
    assert c["safety"]["step_delta"] == pytest.approx(0.04)
    assert c["safety"]["horizon_budget"] is True
