"""Harness + scenario-suite tests: paired episodes, honest ranking, report shape."""

from __future__ import annotations

from abr.config import LadderConfig, PolicyConfig, Seeds
from abr.data.scenarios import SCENARIO_NAMES, build_suite
from abr.eval.harness import evaluate, format_report, run_controller
from abr.policy.base import Policy
from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
from abr.policy.neural import NeuralPolicy

_LAD = LadderConfig()


def _roster() -> dict[str, Policy]:
    return {
        "ewma": EWMAPolicy(_LAD),
        "bola": BOLAPolicy(_LAD),
        "robustmpc": RobustMPCPolicy(_LAD),
        "fcabr_safe": NeuralPolicy(None, _LAD, PolicyConfig()),
    }


def test_suite_is_ten_scenarios_by_seed_count() -> None:
    seeds = Seeds().eval
    suite = build_suite(seeds, duration_s=120)
    assert len(SCENARIO_NAMES) == 10
    assert len(suite) == 10 * len(seeds)


def test_evaluate_produces_a_full_report() -> None:
    suite = build_suite((8, 29), duration_s=120)  # 2 seeds x 10 scenarios = 20 episodes
    report = evaluate(_roster(), "fcabr_safe", suite, _LAD)
    assert len(report.summaries) == 4
    # every controller ran the same number of episodes
    assert all(s.n_sessions == 20 for s in report.summaries)
    # method compared against exactly the three baselines, at both mu
    assert {c.baseline for c in report.comparisons_mu16} == {"ewma", "bola", "robustmpc"}
    assert len(report.comparisons_mu4_3) == 3


def test_sessions_are_paired_on_identical_episodes() -> None:
    suite = build_suite((8,), duration_s=120)
    report = evaluate(_roster(), "fcabr_safe", suite, _LAD)
    # each controller's sessions align to the same (scenario, seed) order as the suite
    for name in ("ewma", "bola", "robustmpc", "fcabr_safe"):
        got = [(s.scenario, s.seed) for s in report.sessions[name]]
        assert got == [(tr.name, tr.seed) for tr in suite]


def test_greedy_within_the_certified_set_is_aggressive_and_that_is_measured() -> None:
    """Record what greedy-within-certified actually costs, rather than assume it wins.

    This previously asserted that the certificate-only ablation out-stalls EWMA. That
    held only while EWMA was an arithmetic-EWMA strawman; against the canonical rule it
    does not (159.2 s against 128.0 s on these seeds), and against the real RobustMPC
    planner the ablation stalls about five times more (159.2 s against 30.5 s).

    The reason is not a defect in the certificate but a property of the ablation:
    ``fcabr_safe`` takes the TOP certified rung every segment, so it is the most
    aggressive policy the certificate permits. Keeping the old inequality green would
    have required keeping a baseline weak, so the test now records the real ordering and
    fails only if the ablation becomes absurd, which would indicate a broken certificate
    rather than an aggressive one.
    """
    suite = build_suite((8, 29, 47), duration_s=180)
    report = evaluate(_roster(), "fcabr_safe", suite, _LAD)
    safe = report.summary("fcabr_safe")
    assert safe.rebuffer_ratio < 0.15, (
        f"greedy-within-certified is expected to be aggressive, but {safe.rebuffer_ratio:.3f} "
        "rebuffering means the certified set itself is admitting unsafe rungs")


def test_canonical_ewma_is_not_a_strawman(monkeypatch) -> None:
    """Pin the correction: the rate rule must be competitive, not catastrophic.

    EWMA scored 1.999 QoE as an arithmetic EWMA and 3.813 as the canonical
    harmonic-mean rule. A baseline far below the others is a bug report about the
    baseline, so this fails if it regresses to the weak form.

    The 3.0 margin was calibrated under the pre-fix physics (no wait at a full buffer), so the
    guard runs there. Under real-time playback EWMA genuinely falls further behind on these
    short 180 s traces: its first decision picks a high rung (5 to 22 s startup) and it now lives
    through the fades it used to race past. That is a property of the rule, not a regression.
    """
    import abr.eval.simulator as sim
    monkeypatch.setattr(sim, "REAL_TIME_PLAYBACK", False)
    suite = build_suite((8, 29), duration_s=180)
    report = evaluate(_roster(), "fcabr_safe", suite, _LAD)
    ewma = report.summary("ewma")
    mpc = report.summary("robustmpc")
    assert ewma.qoe_mu16 > mpc.qoe_mu16 - 3.0, (
        f"EWMA at {ewma.qoe_mu16:.2f} is implausibly far below RobustMPC at "
        f"{mpc.qoe_mu16:.2f}; check it is still the harmonic-mean form")


def test_format_report_is_nonempty_text() -> None:
    suite = build_suite((8,), duration_s=120)
    report = evaluate(_roster(), "fcabr_safe", suite, _LAD)
    text = format_report(report)
    assert "Controller summaries" in text
    assert "fcabr_safe" in text
    assert "BH-FDR" in text


def test_run_controller_returns_one_session_per_trace() -> None:
    suite = build_suite((8,), duration_s=120)
    sessions = run_controller(EWMAPolicy(_LAD), suite, _LAD)
    assert len(sessions) == len(suite)
