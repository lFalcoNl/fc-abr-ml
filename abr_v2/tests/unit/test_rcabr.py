"""RC-ABR 5 (PREREG4 Phase 2): no train/eval skew, and the risk control does what it claims."""
from __future__ import annotations

from dataclasses import replace

import numpy as np
import pytest

from abr.config import Config
from abr.data.traces import synth_trace
from abr.eval.simulator import SimConfig, simulate
from abr.policy.classics import RobustMPCPolicy
from abr.policy.rcabr import RCABR, RCABRConfig, sequences
from abr.policy.riskctl import EmpiricalPredictor
from abr.training.rcabr_train import bank_v4, rollout_v4


def _lad():                                       # the real-size ladder every PREREG4 run uses
    return Config().ladder


@pytest.mark.parametrize("make", [lambda lad: RobustMPCPolicy(lad),
                                  lambda lad: RCABR(EmpiricalPredictor(), lad, RCABRConfig())])
def test_training_rollout_equals_simulate(make) -> None:
    lad = _lad()
    for seed in (1, 2):
        tr = synth_trace(f"t{seed}", seed, duration_s=240)
        s = simulate(make(lad), tr, lad, SimConfig(physics="v4"))
        rungs, rebuf = rollout_v4(make(lad), tr, lad)
        assert tuple(rungs) == s.rungs
        assert np.allclose(rebuf, s.rebuffer_s)


def test_bank_groups_and_shapes() -> None:
    lad = _lad()
    trs = [synth_trace(f"t{i}", i, duration_s=240) for i in range(3)]
    b = bank_v4(trs, lad, [RobustMPCPolicy(lad)], first_group=10)
    assert len(b.x) == len(b.fut) == len(b.group)
    assert set(b.group.tolist()) == {10, 11, 12}
    assert np.all(b.fut > 0)


def test_lower_alpha_is_more_cautious() -> None:
    lad = _lad()
    trs = [synth_trace(f"v{i}", 100 + i, duration_s=240, mean_kbps=4000.0) for i in range(4)]

    def run(alpha: float) -> tuple[float, float]:
        ss = [simulate(RCABR(EmpiricalPredictor(), lad, RCABRConfig(alpha=alpha)), t, lad, SimConfig(physics="v4"))
              for t in trs]
        return float(np.mean([np.mean(s.rungs) for s in ss])), float(sum(sum(s.rebuffer_s) for s in ss))

    bold, careful = run(0.2), run(0.005)
    assert careful[0] <= bold[0] and careful[1] <= bold[1] + 1e-9


def test_v3_states_are_refused() -> None:
    lad = _lad()
    with pytest.raises(ValueError):
        simulate(RCABR(EmpiricalPredictor(), lad, RCABRConfig()), synth_trace("x", 3, duration_s=60), lad, SimConfig())


def test_sequences_respect_max_step_and_config_validation() -> None:
    s = sequences(8, 3)
    assert np.all(np.abs(np.diff(s, axis=1)) <= 2)
    with pytest.raises(ValueError):
        RCABRConfig(alpha=0.0)
    assert replace(RCABRConfig(), horizon=3).horizon == 3
