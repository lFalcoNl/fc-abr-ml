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
DEFAULT_DELTA_GRID: tuple[float, ...] = (0.15, 0.20, 0.25, 0.30)


def best_delta(
    model: ABRNetwork, val_traces: list[Trace], ladder: LadderConfig, policy_cfg: PolicyConfig,
    mu: float, grid: tuple[float, ...] = DEFAULT_DELTA_GRID,
) -> tuple[float, float]:
    """Val-select the certificate confidence level delta (the SLO dial is a decision hyperparameter too).

    With a multi-quantile head the policy consumes the quantile matching the deployed delta, so delta
    trades guarantee strength against ride height; like the veto and the up-cap it is chosen on the
    validation suite only (ties break toward the stricter, lower delta) and frozen into the checkpoint.
    """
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
