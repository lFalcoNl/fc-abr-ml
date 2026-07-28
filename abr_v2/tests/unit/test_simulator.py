"""End-to-end simulator tests: traces, conformal LCB, and a full policy run producing a scorable Session."""

from __future__ import annotations

import numpy as np

from abr.config import LadderConfig, PolicyConfig
from abr.data.traces import synth_trace
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.policy.classics import EWMAPolicy
from abr.policy.lcb import ConformalLCB

_LAD = LadderConfig()


# --------------------------- conformal LCB --------------------------- #

def test_lcb_is_never_above_the_point_estimate_and_nonnegative() -> None:
    est = ConformalLCB(delta=0.2)
    rng = np.random.default_rng(0)
    for _ in range(60):
        est.update(float(6000 + rng.normal(0, 800)))
        assert 0.0 <= est.lcb() <= est._point() + 1e-6  # noqa: SLF001 (white-box invariant)


def test_lcb_tracks_a_stable_channel_from_below() -> None:
    est = ConformalLCB(delta=0.1)
    for _ in range(50):
        est.update(8000.0)
    # a perfectly stable channel: LCB converges up toward the true rate but never exceeds it
    assert 6000.0 < est.lcb() <= 8000.0 + 1e-6


def test_lower_delta_gives_a_more_conservative_bound() -> None:
    def final_lcb(delta: float) -> float:
        est = ConformalLCB(delta=delta)
        rng = np.random.default_rng(7)
        for _ in range(80):
            est.update(float(5000 + rng.normal(0, 1200)))
        return est.lcb()

    assert final_lcb(0.02) <= final_lcb(0.30) + 1e-6  # stricter coverage -> lower bound


# --------------------------- traces --------------------------- #

def test_synth_trace_is_deterministic_in_seed() -> None:
    a = synth_trace("wifi", 8)
    b = synth_trace("wifi", 8)
    c = synth_trace("wifi", 29)
    assert [s.bandwidth_kbps for s in a.samples] == [s.bandwidth_kbps for s in b.samples]
    assert [s.bandwidth_kbps for s in a.samples] != [s.bandwidth_kbps for s in c.samples]


def test_synth_trace_is_stable_across_processes() -> None:
    # regression: the RNG must NOT be seeded from the salted builtin hash(). Pin the first samples to
    # fixed values (a subprocess with a different PYTHONHASHSEED must produce the same numbers).
    from abr.data.traces import _stable_name_hash
    assert _stable_name_hash("wifi") == 506767498  # process-stable blake2b, not hash()
    first = round(synth_trace("wifi", 8, duration_s=20).samples[0].bandwidth_kbps, 4)
    assert first == 6984.6981  # golden value; changes here mean the generator drifted


def test_synth_trace_bandwidth_stays_positive() -> None:
    t = synth_trace("lte", 47, duration_s=200)
    assert all(s.bandwidth_kbps >= 150.0 for s in t.samples)
    assert len(t.samples) == 200


# --------------------------- end-to-end simulate --------------------------- #

def test_simulate_produces_a_wellformed_session() -> None:
    trace = synth_trace("wifi", 8, duration_s=120, mean_kbps=6000.0)
    sess = simulate(EWMAPolicy(_LAD), trace, _LAD)
    assert sess.n_segments > 10
    assert len(sess.rungs) == len(sess.rebuffer_s)
    assert all(0 <= r < _LAD.n_rungs for r in sess.rungs)
    assert all(x >= 0.0 for x in sess.rebuffer_s)
    assert sess.scenario == "wifi" and sess.seed == 8


def test_first_segment_is_startup_not_a_rebuffer() -> None:
    trace = synth_trace("slow", 8, duration_s=60, mean_kbps=1000.0)
    sess = simulate(EWMAPolicy(_LAD), trace, _LAD)
    assert sess.rebuffer_s[0] == 0.0


def test_abundant_bandwidth_yields_high_rungs_and_no_stalls() -> None:
    trace = synth_trace("fiber", 29, duration_s=120, mean_kbps=40000.0, volatility=0.05, fade_prob=0.0)
    sess = simulate(EWMAPolicy(_LAD, alpha=0.3, safety=0.9), trace, _LAD)
    assert sum(sess.rebuffer_s) < 1.0            # abundant capacity -> no meaningful stalls
    assert max(sess.rungs) >= _LAD.n_rungs - 2   # should climb near the top of the ladder


def test_scarce_bandwidth_scores_below_abundant() -> None:
    rich = simulate(EWMAPolicy(_LAD), synth_trace("rich", 8, mean_kbps=20000.0, fade_prob=0.0), _LAD)
    poor = simulate(EWMAPolicy(_LAD), synth_trace("poor", 8, mean_kbps=1200.0, fade_prob=0.0), _LAD)
    assert linear_qoe(rich, 16.0).qoe > linear_qoe(poor, 16.0).qoe


def test_soft_budget_config_threads_through_the_simulator() -> None:
    # exercising the SimConfig path (tau > 0) must not change well-formedness
    cfg = SimConfig(policy=PolicyConfig(tau_s=1.0))
    sess = simulate(EWMAPolicy(_LAD), synth_trace("v", 47), _LAD, cfg)
    assert sess.n_segments > 5
