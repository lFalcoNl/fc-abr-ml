"""Val-based selection of the stall-risk veto threshold (a decision hyperparameter, not a weight).

The certified-safe set already guarantees stall-freedom under the LCB; the stall-risk veto is a second,
learned layer that steps down inside the safe set when the calibrated head anticipates trouble. How eagerly
it should fire is a decision-rule hyperparameter, and like any hyperparameter it is chosen on the VAL seeds,
never on eval. A miscalibrated head with an over-eager veto collapses the policy to the floor; sweeping the
threshold on val and keeping the QoE-best value prevents that, and the chosen value is reported honestly (a
high value simply means the certificate carries the safety and the model's job is rung choice within it).
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np

from abr.config import LadderConfig, PolicyConfig
from abr.data.traces import Trace
from abr.eval.metrics import aggregate_qoe, rebuffer_ratio
from abr.eval.simulator import SimConfig, simulate
from abr.model.network import ABRNetwork
from abr.policy.conformal import min_calibration
from abr.policy.neural import NeuralPolicy

# thresholds from eager (0.15) to effectively-off (0.95); the head outputs P(stall within horizon) in [0,1]
DEFAULT_VETO_GRID: tuple[float, ...] = (0.15, 0.22, 0.30, 0.40, 0.55, 0.75, 0.95)


@dataclass(frozen=True)
class VetoPoint:
    """One threshold's val performance."""

    threshold: float
    val_qoe: float
    val_rebuffer_ratio: float


def sweep_veto(
    model: ABRNetwork, val_traces: list[Trace], ladder: LadderConfig, policy_cfg: PolicyConfig,
    mu: float, grid: tuple[float, ...] = DEFAULT_VETO_GRID,
) -> list[VetoPoint]:
    """Evaluate each veto threshold on the val suite; return the (threshold, QoE, rebuffer) table."""
    table: list[VetoPoint] = []
    for thr in grid:
        pol_cfg = replace(policy_cfg, stall_veto_threshold=thr)
        pol = NeuralPolicy(model, ladder, pol_cfg, name="neural")
        sessions = [simulate(pol, tr, ladder, SimConfig(policy=pol_cfg)) for tr in val_traces]
        table.append(VetoPoint(
            threshold=thr,
            val_qoe=aggregate_qoe(sessions, mu),
            val_rebuffer_ratio=float(np.mean([rebuffer_ratio(s) for s in sessions])),
        ))
    return table


def best_veto(
    model: ABRNetwork, val_traces: list[Trace], ladder: LadderConfig, policy_cfg: PolicyConfig,
    mu: float, grid: tuple[float, ...] = DEFAULT_VETO_GRID,
) -> VetoPoint:
    """The QoE-best veto threshold on the val suite (ties broken toward the more conservative value)."""
    table = sweep_veto(model, val_traces, ladder, policy_cfg, mu, grid)
    return max(table, key=lambda p: (p.val_qoe, -p.threshold))


DEFAULT_MAX_UP_GRID: tuple[int, ...] = (3, 4, 5, 7)


def _feasible_windows(grid: tuple[int, ...], policy_cfg: PolicyConfig,
                      delta: float | None = None) -> tuple[int, ...]:
    """Windows large enough to represent the conformal quantile the bound needs.

    A split-conformal quantile at level ``1 - d`` needs at least
    ``min_calibration(d)`` residuals to exist at all. A residual window below that
    makes the learned bound return None for the entire session, so the policy runs
    on the classical fallback while the sweep records the result as if the chosen
    window had been used. That is a silent substitution, not a selection, and under
    a horizon budget it is easy to hit: at delta = 0.2 and H = 5 the per-step level
    is 0.04 and needs 24 residuals, which rules out two thirds of the default grid.
    Filtering here makes the sweep refuse an unrepresentable window instead of
    quietly scoring a different policy.
    """
    d = policy_cfg.step_delta if delta is None else (
        replace(policy_cfg, delta=delta).step_delta)
    need = min_calibration(d)
    ok = tuple(w for w in grid if w >= need)
    if not ok:
        raise ValueError(
            f"no residual window in {grid} can represent a 1-{d:.3f} conformal "
            f"quantile (needs >= {need} residuals); widen the grid")
    return ok
DEFAULT_DELTA_GRID: tuple[float, ...] = (0.15, 0.20, 0.25, 0.30)
# Grid for a HORIZON budget. Under ``horizon_budget`` the deployed level is
# ``delta / horizon``, so the per-step requirement at a given delta is five times
# stricter and the grid has to reach higher to stay feasible: at delta = 0.15 the
# per-step level is 0.03 and needs 33 residuals, which forces the longest window and
# leaves the adaptivity sweep with nothing to choose.
#
# Reaching higher is not a weaker claim. A per-step 0.20 implies a horizon coverage of
# only 0.8^5 = 0.33, so a horizon budget of 0.50 over five segments is a STRONGER
# statement than the per-step 0.20 shipped through v6, and 0.20 as a horizon budget is
# stronger still. The grid spans the range so validation can trade guarantee strength
# against the window length the real-trace fades want, rather than one being imposed.
DEFAULT_HORIZON_DELTA_GRID: tuple[float, ...] = (0.20, 0.30, 0.40, 0.50)


def best_delta(
    model: ABRNetwork, val_traces: list[Trace], ladder: LadderConfig, policy_cfg: PolicyConfig,
    mu: float, grid: tuple[float, ...] = DEFAULT_DELTA_GRID,
) -> tuple[float, float]:
    """Val-select the certificate confidence level delta (the SLO dial is a decision hyperparameter too).

    With a multi-quantile head the policy consumes the quantile matching the deployed delta, so delta
    trades guarantee strength against ride height; like the veto and the up-cap it is chosen on the
    validation suite only (ties break toward the stricter, lower delta) and frozen into the checkpoint.
    """
    admissible = tuple(d for d in grid
                       if policy_cfg.resid_window >= min_calibration(
                           replace(policy_cfg, delta=d).step_delta))
    if not admissible:
        raise ValueError(
            f"resid_window={policy_cfg.resid_window} cannot represent any delta in "
            f"{grid} at horizon_budget={policy_cfg.horizon_budget}")
    grid = admissible
    best_d, best_q = grid[0], float("-inf")
    for d in grid:
        pol_cfg = replace(policy_cfg, delta=d)
        pol = NeuralPolicy(model, ladder, pol_cfg, name="neural")
        sessions = [simulate(pol, tr, ladder, SimConfig(policy=pol_cfg)) for tr in val_traces]
        q = aggregate_qoe(sessions, mu)
        if q > best_q + 1e-9:
            best_q, best_d = q, d
    return best_d, best_q


def best_resid_window(
    model: ABRNetwork, val_traces: list[Trace], ladder: LadderConfig, policy_cfg: PolicyConfig,
    mu: float, grid: tuple[int, ...] = (6, 10, 20, 50),
) -> tuple[int, float]:
    """Val-select the online conformal residual window.

    The bound adapts to a regime change only as fast as this window turns over, and a
    session is about 59 segments, so the default 50 barely adapts within one. On a
    Norway metro recording where 47 percent of samples fall below the lowest rung, both
    the learned and the classical bound over-predicted for 28 consecutive segments and
    the certificate inherited the error. A shorter window recovers faster at the cost of
    a noisier quantile, so the trade is settled on validation like every other decision
    knob. Ties break toward the LONGER window, the better-estimated quantile.
    """
    grid = _feasible_windows(grid, policy_cfg)
    best_w, best_q = grid[-1], float("-inf")
    for w in grid:
        pol_cfg = replace(policy_cfg, resid_window=w)
        pol = NeuralPolicy(model, ladder, pol_cfg, name="neural")
        sessions = [simulate(pol, tr, ladder, SimConfig(policy=pol_cfg)) for tr in val_traces]
        q = aggregate_qoe(sessions, mu)
        if q > best_q + 1e-9:
            best_q, best_w = q, w
    return best_w, best_q


def best_max_up(
    model: ABRNetwork, val_traces: list[Trace], ladder: LadderConfig, policy_cfg: PolicyConfig,
    mu: float, grid: tuple[int, ...] = DEFAULT_MAX_UP_GRID,
) -> tuple[int, float]:
    """Val-select the smoothness up-cap (a decision hyperparameter, like the veto threshold).

    The up-cap trades startup ramp speed against switch churn; its best value depends on the trained
    model's behavior, so it is swept ONCE on the val suite after training (ties break toward the smaller,
    smoother cap) and stored in the checkpoint meta. Eval is never touched.
    """
    best_cap, best_q = grid[0], float("-inf")
    for cap in grid:
        pol_cfg = replace(policy_cfg, max_up=cap)
        pol = NeuralPolicy(model, ladder, pol_cfg, name="neural")
        sessions = [simulate(pol, tr, ladder, SimConfig(policy=pol_cfg)) for tr in val_traces]
        q = aggregate_qoe(sessions, mu)
        if q > best_q + 1e-9:
            best_q, best_cap = q, cap
    return best_cap, best_q
