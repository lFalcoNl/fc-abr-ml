"""RC-ABR v3 planner (policy/riskctl3.py): sw_w = 1 is v2 exactly; a larger sw_w never adds switches."""

from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import DEV_SEEDS, hard_suite
from abr.policy.riskctl import CUM_GRID_S, TAUS
from abr.policy.riskctl2 import CellRiskConfig, CellRiskMPC
from abr.policy.riskctl3 import PlanCellRiskMPC, PlanConfig


class _Spread:
    use_rtt = False

    def __call__(self, feats, hist, lvl):  # type: ignore[no-untyped-def]
        q = np.log(1.2) + 0.3 * (np.arange(len(TAUS)) - 7.0)
        return np.repeat(q[:, None], len(CUM_GRID_S), axis=1)


def _trace():  # type: ignore[no-untyped-def]
    return list(hard_suite(DEV_SEEDS[:1]))[0][1]


def test_unit_switch_weight_reproduces_v2() -> None:
    c = Config()
    tr = _trace()
    v2 = CellRiskMPC(_Spread(), c.ladder, CellRiskConfig(mode="chance", recal_eta=0.05, recal_gate=0.05))
    v3 = PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(mode="chance", recal_eta=0.05, recal_gate=0.05))
    s2 = simulate(v2, tr, c.ladder, SimConfig(policy=c.policy))
    s3 = simulate(v3, tr, c.ladder, SimConfig(policy=c.policy))
    assert s2.rungs == s3.rungs


def test_heavier_switch_weight_switches_no_more() -> None:
    c = Config()
    tr = _trace()
    n = []
    for w in (1.0, 8.0):
        pol = PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(mode="chance", sw_w=w))
        s = simulate(pol, tr, c.ladder, SimConfig(policy=c.policy))
        n.append(sum(1 for a, b in zip(s.rungs, s.rungs[1:], strict=False) if a != b))
    assert n[1] <= n[0]
