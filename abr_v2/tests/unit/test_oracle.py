"""Oracle-ceiling tests: the true-future teacher is near-stall-free and bounds a causal baseline."""

from __future__ import annotations

from abr.config import LadderConfig, PolicyConfig
from abr.data.scenarios import build_suite
from abr.eval.metrics import aggregate_qoe, rebuffer_ratio
from abr.eval.oracle import oracle_session, oracle_sessions
from abr.eval.simulator import SimConfig, simulate
from abr.policy.classics import EWMAPolicy

_LAD = LadderConfig()
_POL = PolicyConfig()


def test_oracle_session_is_wellformed() -> None:
    trace = build_suite((8,), duration_s=120)[0]
    sess = oracle_session(trace, _LAD, _POL)
    assert sess.n_segments > 10
    assert len(sess.rungs) == len(sess.rebuffer_s)
    assert all(0 <= r < _LAD.n_rungs for r in sess.rungs)


def test_oracle_is_near_stall_free() -> None:
    # the true-future teacher should almost never stall (it banks buffer before the fades it can see)
    suite = build_suite((8, 29), duration_s=180)
    sess = oracle_sessions(suite, _LAD, _POL)
    mean_rr = sum(rebuffer_ratio(s) for s in sess) / len(sess)
    assert mean_rr < 0.01  # under 1% rebuffer time across the suite


def test_oracle_qoe_ceiling_dominates_a_blind_baseline_at_mu16() -> None:
    suite = build_suite((8, 29, 47), duration_s=180)
    oracle = oracle_sessions(suite, _LAD, _POL)
    ewma = [simulate(EWMAPolicy(_LAD), t, _LAD, SimConfig(policy=_POL)) for t in suite]
    assert aggregate_qoe(oracle, 16.0) > aggregate_qoe(ewma, 16.0)
