"""Risk-controlled ABR (policy/riskctl.py): forecaster targets, planner sanity, and the online bound."""

from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.policy.base import State
from abr.policy.riskctl import (
    CUM_GRID_S,
    TAUS,
    Z_MIN,
    EmpiricalPredictor,
    RiskConfig,
    RiskControlledMPC,
    capacity_targets,
)


class _Flat:
    """A forecaster that predicts a constant capacity (relative level ``ratio``) at every quantile."""

    use_rtt = False

    def __init__(self, ratio: float) -> None:
        self.ratio = ratio

    def __call__(self, feats, hist, lvl):  # type: ignore[no-untyped-def]
        return np.full((len(TAUS), len(CUM_GRID_S)), np.log(self.ratio))


def _state(buf: float, tp: float) -> State:
    return State(buffer_s=buf, last_rung=3, throughput_kbps=tp, throughput_history_kbps=(tp,) * 8,
                 rtt_ms=50.0, lcb_kbps=tp, playing=True)


def test_capacity_targets_constant_future() -> None:
    y = capacity_targets(np.full((2, 64), 2.0))
    assert y.shape == (2, len(CUM_GRID_S))
    assert np.allclose(y, np.log(2.0))


def test_planner_follows_capacity() -> None:
    lad = Config().ladder
    rich = RiskControlledMPC(_Flat(1.0), lad, RiskConfig(online=False)).decide(_state(15.0, 40000.0))
    poor = RiskControlledMPC(_Flat(1.0), lad, RiskConfig(online=False)).decide(_state(2.0, 300.0))
    assert rich == lad.n_rungs - 1
    assert poor == 0


def test_lower_level_is_more_cautious() -> None:
    lad = Config().ladder
    st = _state(6.0, 3000.0)
    picks = [RiskControlledMPC(EmpiricalPredictor(), lad, RiskConfig(online=False, z0=z)).decide(st)
             for z in (Z_MIN, 0.0, 10.0)]
    assert picks[0] <= picks[1] <= picks[2]


def test_online_update_bound() -> None:
    """The deterministic long-run bound holds for an adversarial loss sequence."""
    cfg = RiskConfig(alpha=0.05, eta=0.5, z0=6.0)
    rng = np.random.default_rng(0)
    z, losses = cfg.z0, []
    for _ in range(5000):
        loss = 1.0 if (z > 3 or rng.random() < 0.02) else 0.0   # stalls whenever the level is bold
        losses.append(loss)
        z = min(len(TAUS) - 1.0, max(Z_MIN, z + cfg.eta * (cfg.alpha - loss)))
    assert np.mean(losses) <= cfg.alpha + (cfg.z0 - Z_MIN) / (cfg.eta * len(losses)) + 1e-9


def test_regime_bounds_hold_on_a_stream() -> None:
    """Per-regime bound with its floor-stall residual, for an over-optimistic forecaster carried across sessions."""
    from abr.eval.simulator import SimConfig, simulate
    from abr.hard_suite import DEV_SEEDS, hard_suite
    from abr.policy.riskctl import REGIME_NAMES

    c = Config()
    rc = RiskConfig(mode="chance", alpha=0.03, eta=0.5, z0=6.0, regimes=True, carry_z=True)
    pol = RiskControlledMPC(_Flat(3.0), c.ladder, rc)
    losses: dict[str, list[float]] = {g: [] for g in ("global", *REGIME_NAMES)}
    floor = {g: 0 for g in losses}
    for _, tr in list(hard_suite(DEV_SEEDS[:1]))[:3]:
        simulate(pol, tr, c.ladder, SimConfig(policy=c.policy))
        losses["global"] += pol.losses
        for g in REGIME_NAMES:
            losses[g] += pol.regime_losses[g]
        for g in floor:
            floor[g] += pol.floor_stalls[g]
    assert sum(losses["global"]) > 0
    for g, ls in losses.items():
        if ls:
            bound = rc.alpha + (rc.z0 - Z_MIN) / (rc.eta * len(ls)) + floor[g] / len(ls)
            assert np.mean(ls) <= bound + 1e-9, g
