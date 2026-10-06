"""RC-ABR v2 (policy/riskctl2.py): the cell partition, the certified family, and the per-cell bounds."""

from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.policy.riskctl import CUM_GRID_S, TAUS, Z_MIN, RiskConfig, RiskControlledMPC
from abr.policy.riskctl2 import CELL_NAMES, Z_TOP, CellRiskConfig, CellRiskMPC, cell_bounds, cell_of, shifted


class _Spread:
    """A forecaster whose quantiles spread around ``ratio`` (so the level matters)."""

    use_rtt = False

    def __init__(self, ratio: float) -> None:
        self.ratio = ratio

    def __call__(self, feats, hist, lvl):  # type: ignore[no-untyped-def]
        q = np.log(self.ratio) + 0.3 * (np.arange(len(TAUS)) - 7.0)
        return np.repeat(q[:, None], len(CUM_GRID_S), axis=1)


def test_cells_are_a_partition_by_priority() -> None:
    assert cell_of(500.0, 0.9, 2.0, True) == "after_stall"
    assert cell_of(500.0, 0.9, 2.0, False) == "low_buffer"
    assert cell_of(500.0, 0.9, 20.0, False) == "volatile"
    assert cell_of(500.0, 0.1, 20.0, False) == "low_level"
    assert cell_of(5000.0, 0.1, 20.0, False) == "calm"
    assert set(CELL_NAMES) == {"after_stall", "low_buffer", "volatile", "low_level", "calm"}


def test_shifted_family_is_monotone_and_clipped() -> None:
    o = (-3.0, 2.0, 10.0, 14.0, 17.0)
    a, b = shifted(o, -1.0, 18.0), shifted(o, 1.0, 18.0)
    assert all(x <= y for x, y in zip(a, b, strict=True))
    assert shifted(o, 5.0, 18.0)[-1] == 18.0 and shifted(o, -40.0, 18.0)[0] == Z_MIN


def test_levels_above_the_top_quantile_extrapolate_upward() -> None:
    c = Config()
    pol = CellRiskMPC(_Spread(1.0), c.ladder, CellRiskConfig(z_max=18.0))
    table = _Spread(1.0)(None, None, None)
    rows = [float(pol._table_at(table, z)[0]) for z in (13.0, Z_TOP, 15.0, 18.0)]
    assert rows == sorted(rows) and rows[3] > rows[1]


def test_equal_cells_at_the_top_reproduce_v1_without_regimes() -> None:
    """All cells at z0 = 14 with z_max = 14 decide exactly like v1 with one level (online off)."""
    from abr.eval.simulator import SimConfig, simulate
    from abr.hard_suite import DEV_SEEDS, hard_suite

    c = Config()
    tr = list(hard_suite(DEV_SEEDS[:1]))[0][1]
    v1 = RiskControlledMPC(_Spread(1.2), c.ladder, RiskConfig(mode="chance", z0=14.0, online=False))
    v2 = CellRiskMPC(_Spread(1.2), c.ladder, CellRiskConfig(mode="chance", online=False))
    s1 = simulate(v1, tr, c.ladder, SimConfig(policy=c.policy))
    s2 = simulate(v2, tr, c.ladder, SimConfig(policy=c.policy))
    assert s1.rungs == s2.rungs


def test_cell_and_global_bounds_hold_on_a_stream() -> None:
    """Over-optimistic forecaster, levels carried across sessions: every cell's bound and the global one."""
    from abr.eval.simulator import SimConfig, simulate
    from abr.hard_suite import DEV_SEEDS, hard_suite

    c = Config()
    rc = CellRiskConfig(mode="chance", alpha=0.03, eta=0.5, eta_regime=1.0, carry_z=True, z_max=18.0,
                        z0_cells=(4.0, 8.0, 12.0, 16.0, 18.0))
    pol = CellRiskMPC(_Spread(3.0), c.ladder, rc)
    glob: list[float] = []
    floor_g = 0
    cells: dict[str, list[float]] = {k: [] for k in CELL_NAMES}
    floor = {k: 0 for k in CELL_NAMES}
    for _, tr in list(hard_suite(DEV_SEEDS[:1]))[:3]:
        simulate(pol, tr, c.ladder, SimConfig(policy=c.policy))
        glob += pol.losses
        floor_g += pol.floor_stalls["global"]
        for k in CELL_NAMES:
            cells[k] += pol.cell_losses[k]
            floor[k] += pol.cell_floor[k]
        # the per-session helper agrees with the definition
        for k, r in cell_bounds(pol).items():
            assert r["stall_share"] <= r["bound"] + 1e-9, k
    assert sum(glob) > 0
    assert sum(len(v) for v in cells.values()) == len(glob)       # a partition: every played segment once
    z0 = max(rc.z0_cells)
    assert np.mean(glob) <= rc.alpha + (z0 - Z_MIN) / (rc.eta * len(glob)) + floor_g / len(glob) + 1e-9
    for k, z0c in zip(CELL_NAMES, rc.z0_cells, strict=True):
        ls = cells[k]
        if ls:
            assert np.mean(ls) <= rc.alpha + (z0c - Z_MIN) / (1.0 * len(ls)) + floor[k] / len(ls) + 1e-9, k


def test_online_recalibration_corrects_an_over_optimistic_forecast() -> None:
    """A forecaster 3x too optimistic: the offsets go negative and coverage obeys the tracking bound.

    Each level's long-run coverage error is at most (max |theta| + eta) / (eta T).
    """
    from abr.eval.simulator import SimConfig, simulate
    from abr.hard_suite import DEV_SEEDS, hard_suite

    c = Config()
    eta = 0.05
    rc = CellRiskConfig(mode="chance", recal_eta=eta, carry_z=True, recal_carry=True)
    pol = CellRiskMPC(_Spread(3.0), c.ladder, rc)
    hits = []
    for _, tr in list(hard_suite(DEV_SEEDS[:1]))[:2]:
        simulate(pol, tr, c.ladder, SimConfig(policy=c.policy))
        hits += pol.recal_hits
    h = np.asarray(hits)
    assert len(h) > 50
    assert pol.theta[7] < -0.3                      # the median offset moved toward the truth
    slack = (np.abs(pol.theta).max() + eta) / (eta * len(h))
    assert np.all(np.abs(h.mean(axis=0) - TAUS) <= slack + 1e-9)


def test_recalibration_off_changes_nothing() -> None:
    from abr.eval.simulator import SimConfig, simulate
    from abr.hard_suite import DEV_SEEDS, hard_suite

    c = Config()
    tr = list(hard_suite(DEV_SEEDS[:1]))[0][1]
    a = simulate(CellRiskMPC(_Spread(1.2), c.ladder, CellRiskConfig(mode="chance")), tr, c.ladder,
                 SimConfig(policy=c.policy))
    b = simulate(CellRiskMPC(_Spread(1.2), c.ladder, CellRiskConfig(mode="chance", recal_eta=0.0)), tr, c.ladder,
                 SimConfig(policy=c.policy))
    assert a.rungs == b.rungs


def test_pit_is_uniform_for_a_calibrated_column() -> None:
    from abr.policy.riskctl2 import pit

    rng = np.random.default_rng(0)
    from scipy.stats import norm
    q = norm.ppf(TAUS)
    u = [pit(float(y), q) for y in rng.standard_normal(20000)]
    assert abs(np.mean(u) - 0.5) < 0.01


def test_gate_keeps_the_raw_forecast_until_miscalibration_is_detected() -> None:
    """Gated recalibration plays exactly like no recalibration until the test martingale fires."""
    from abr.eval.simulator import SimConfig, simulate
    from abr.hard_suite import DEV_SEEDS, hard_suite

    c = Config()
    tr = list(hard_suite(DEV_SEEDS[:1]))[0][1]
    off = CellRiskMPC(_Spread(3.0), c.ladder, CellRiskConfig(mode="chance"))
    gated = CellRiskMPC(_Spread(3.0), c.ladder, CellRiskConfig(mode="chance", recal_eta=0.05, recal_gate=0.05))
    a = simulate(off, tr, c.ladder, SimConfig(policy=c.policy))
    b = simulate(gated, tr, c.ladder, SimConfig(policy=c.policy))
    k = gated.recal_trigger
    assert k is not None and k < 40                  # a 3x optimistic forecaster is caught early
    # decisions before the trigger (the first decision has no forecast, then one PIT per decision)
    assert a.rungs[:k + 1] == b.rungs[:k + 1]
    assert np.mean(gated.recal_pit[:k]) < 0.4             # outcomes fall below the optimistic forecast
