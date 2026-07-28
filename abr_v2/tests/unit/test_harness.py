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


def test_certified_controller_never_stalls_more_than_a_blind_baseline_on_fades() -> None:
    # on the deep-fade scenarios, the certified controller must not have MORE stall sessions than
    # the throughput-chasing EWMA baseline (the safety layer is the whole point)
    suite = build_suite((8, 29, 47), duration_s=180)
    report = evaluate(_roster(), "fcabr_safe", suite, _LAD)
    safe = report.summary("fcabr_safe")
    ewma = report.summary("ewma")
    assert safe.total_rebuffer_s <= ewma.total_rebuffer_s + 1e-6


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
