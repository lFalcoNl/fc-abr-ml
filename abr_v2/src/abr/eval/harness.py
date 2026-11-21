"""Evaluation harness: run a controller roster over identical episodes and produce the paired-stats report.

Every controller runs on the SAME traces (scenario x seed), through the one simulator, so comparisons are
strictly paired per episode. The report gives each controller its aggregate linear QoE (at mu16 and mu4.3)
with absolute rebuffer and stall figures, and the paired comparisons of a designated method against every
baseline, corrected across the full family with BH-FDR. This is the deliverable Phase-3 consumes; it makes
no claim itself, it just produces honest numbers.
"""

from __future__ import annotations

from dataclasses import dataclass

from abr.config import LadderConfig
from abr.data.traces import Trace
from abr.eval.metrics import Session, aggregate_qoe, linear_qoe, rebuffer_ratio
from abr.eval.simulator import SimConfig, simulate
from abr.eval.stats import Comparison, bh_fdr, compare
from abr.policy.base import Policy


@dataclass(frozen=True)
class ControllerSummary:
    """Per-controller aggregate over the whole suite (absolute quantities, no comparison)."""

    name: str
    n_sessions: int
    qoe_mu16: float
    qoe_mu4_3: float
    mean_bitrate_mbps: float
    total_rebuffer_s: float
    mean_rebuffer_s: float
    stall_sessions: int          # sessions with any rebuffer
    rebuffer_ratio: float


@dataclass(frozen=True)
class HarnessReport:
    """The full report: per-controller summaries and the method-vs-baselines paired comparisons."""

    method: str
    mu_primary: float
    summaries: tuple[ControllerSummary, ...]
    comparisons_mu16: tuple[Comparison, ...]   # method vs each baseline at mu16, BH-FDR corrected
    comparisons_mu4_3: tuple[Comparison, ...]  # ditto at mu4.3
    sessions: dict[str, tuple[Session, ...]]

    def summary(self, name: str) -> ControllerSummary:
        """Look up one controller's aggregate summary by name."""
        for s in self.summaries:
            if s.name == name:
                return s
        raise KeyError(name)


def run_controller(policy: Policy, traces: list[Trace], ladder: LadderConfig,
                   cfg: SimConfig | None = None) -> list[Session]:
    """Run one controller over every trace and return the per-episode sessions (in trace order)."""
    return [simulate(policy, tr, ladder, cfg) for tr in traces]


def _summarize(name: str, sessions: list[Session], mu_primary: float, mu_sens: float) -> ControllerSummary:
    n = len(sessions)
    breakdowns = [linear_qoe(s, mu_primary) for s in sessions]
    total_rebuf = sum(b.total_rebuffer_s for b in breakdowns)
    return ControllerSummary(
        name=name,
        n_sessions=n,
        qoe_mu16=aggregate_qoe(sessions, mu_primary),
        qoe_mu4_3=aggregate_qoe(sessions, mu_sens),
        mean_bitrate_mbps=sum(b.mean_bitrate_mbps for b in breakdowns) / n if n else 0.0,
        total_rebuffer_s=total_rebuf,
        mean_rebuffer_s=total_rebuf / n if n else 0.0,
        stall_sessions=sum(1 for b in breakdowns if b.total_rebuffer_s > 1e-6),
        rebuffer_ratio=sum(rebuffer_ratio(s) for s in sessions) / n if n else 0.0,
    )


def _paired_qoe(sessions: list[Session], mu: float) -> list[float]:
    return [linear_qoe(s, mu).qoe for s in sessions]


def evaluate(
    roster: dict[str, Policy],
    method: str,
    traces: list[Trace],
    ladder: LadderConfig,
    cfg: SimConfig | None = None,
    mu_primary: float = 16.0,
    mu_sens: float = 4.3,
) -> HarnessReport:
    """Run the whole roster on identical episodes and build the paired-stats report.

    ``method`` names the controller under test; every other controller is a baseline it is compared
    against. Comparisons are paired per episode and BH-FDR corrected across the baseline family, at both
    the primary and the sensitivity mu.
    """
    if method not in roster:
        raise KeyError(f"method {method!r} not in roster {sorted(roster)}")
    sessions = {name: run_controller(pol, traces, ladder, cfg) for name, pol in roster.items()}
    summaries = tuple(
        _summarize(name, sess, mu_primary, mu_sens) for name, sess in sessions.items()
    )
    method_16 = _paired_qoe(sessions[method], mu_primary)
    method_43 = _paired_qoe(sessions[method], mu_sens)
    baselines = [n for n in roster if n != method]
    comps_16 = bh_fdr([compare(method_16, _paired_qoe(sessions[b], mu_primary), b) for b in baselines])
    comps_43 = bh_fdr([compare(method_43, _paired_qoe(sessions[b], mu_sens), b) for b in baselines])
    return HarnessReport(
        method=method,
        mu_primary=mu_primary,
        summaries=summaries,
        comparisons_mu16=tuple(comps_16),
        comparisons_mu4_3=tuple(comps_43),
        sessions={k: tuple(v) for k, v in sessions.items()},
    )


def format_report(report: HarnessReport) -> str:
    """Render the report as a plain-text table (for the CLI and the run log)."""
    lines: list[str] = []
    lines.append(f"Controller summaries (n={report.summaries[0].n_sessions} sessions each):")
    lines.append(f"  {'controller':<20} {'QoE@16':>8} {'QoE@4.3':>8} {'Mbps':>7} "
                 f"{'rebuf_s':>8} {'stalls':>7} {'rebuf%':>7}")
    for s in sorted(report.summaries, key=lambda x: x.qoe_mu16, reverse=True):
        lines.append(f"  {s.name:<20} {s.qoe_mu16:>8.3f} {s.qoe_mu4_3:>8.3f} {s.mean_bitrate_mbps:>7.2f} "
                     f"{s.total_rebuffer_s:>8.2f} {s.stall_sessions:>7d} {100 * s.rebuffer_ratio:>6.2f}%")
    for label, comps in (("mu=16 (primary)", report.comparisons_mu16),
                         ("mu=4.3 (sensitivity)", report.comparisons_mu4_3)):
        lines.append(f"\n{report.method} vs baselines, paired Wilcoxon + BH-FDR [{label}]:")
        lines.append(f"  {'baseline':<20} {'mean_dq':>9} {'95% CI':>18} {'p_adj':>9} "
                     f"{'effect':>7} {'wins':>6} {'sig':>4}")
        for c in comps:
            ci = f"[{c.ci_low:+.3f},{c.ci_high:+.3f}]"
            lines.append(f"  {c.baseline:<20} {c.mean_diff:>+9.3f} {ci:>18} {c.p_adjusted:>9.4f} "
                         f"{c.rank_biserial:>+7.2f} {c.wins:>3d}/{c.n:<2d} {'YES' if c.significant else 'no':>4}")
    return "\n".join(lines)
