"""abr.policy.mlp_policy: the learned policy network (shapes, determinism, causal features, argmax)."""

from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import DEV_SEEDS, hard_suite
from abr.policy.base import State
from abr.policy.mlp_policy import MLPShape, NeuralABRPolicy, feature_dim, forward
from abr.policy.riskctl import CUM_GRID_S, TAUS


class _Flat:
    """A forecaster stand-in: zero log relative capacity at every quantile and horizon."""

    use_rtt = False

    def __call__(self, feats, hist, lvl):  # type: ignore[no-untyped-def]
        return np.zeros((len(TAUS), len(CUM_GRID_S)))


def _state(hist=(3000.0,) * 5, buf=8.0, last=2):  # type: ignore[no-untyped-def]
    return State(buffer_s=buf, last_rung=last, throughput_kbps=hist[-1] if hist else 0.0,
                 throughput_history_kbps=tuple(hist), rtt_ms=45.0, lcb_kbps=2500.0, playing=True)


def _policy(theta=None, seed=0):  # type: ignore[no-untyped-def]
    lad = Config().ladder
    shape = MLPShape((feature_dim(lad.n_rungs), 16, lad.n_rungs))
    th = shape.init(np.random.default_rng(seed)) if theta is None else theta
    return NeuralABRPolicy("t", th, shape, _Flat(), lad), shape


def test_shape_counts_and_unflatten_round_trip() -> None:
    shape = MLPShape((5, 4, 3))
    assert shape.n_params == 5 * 4 + 4 + 4 * 3 + 3
    theta = np.arange(shape.n_params, dtype=float)
    (w1, b1), (w2, b2) = shape.unflatten(theta)
    assert w1.shape == (5, 4) and b1.shape == (4,) and w2.shape == (4, 3) and b2.shape == (3,)
    assert np.array_equal(np.concatenate([w1.ravel(), b1, w2.ravel(), b2]), theta)


def test_features_have_the_declared_size_and_use_the_initial_estimate_like_mpc() -> None:
    pol, _ = _policy()
    no_estimate = State(buffer_s=0.0, last_rung=0, throughput_kbps=0.0, throughput_history_kbps=(), rtt_ms=45.0,
                        lcb_kbps=0.0, playing=False)
    assert pol.features(no_estimate) is None
    first = State(buffer_s=0.0, last_rung=0, throughput_kbps=8000.0, throughput_history_kbps=(), rtt_ms=45.0,
                  lcb_kbps=0.0, playing=False)
    x0 = pol.features(first)
    assert x0 is not None and np.isclose(x0[0], np.log(8.0))      # log level = the initial estimate, Mb/s
    x = pol.features(_state())
    assert x is not None and x.shape == (feature_dim(Config().ladder.n_rungs),) and np.all(np.isfinite(x))


def test_decisions_are_deterministic_and_in_range() -> None:
    a, _ = _policy(seed=3)
    b, _ = _policy(seed=3)
    none = State(buffer_s=0.0, last_rung=0, throughput_kbps=0.0, throughput_history_kbps=(), rtt_ms=45.0,
                 lcb_kbps=0.0, playing=False)
    assert a.decide(none) == 0 and b.decide(none) == 0
    for _ in range(5):
        r = a.decide(_state())
        assert r == b.decide(_state()) and 0 <= r < Config().ladder.n_rungs


def test_argmax_follows_the_output_bias() -> None:
    lad = Config().ladder
    shape = MLPShape((feature_dim(lad.n_rungs), 16, lad.n_rungs))
    theta = np.zeros(shape.n_params)
    theta[-lad.n_rungs + 5] = 1.0           # output bias of rung 5
    pol, _ = _policy(theta)
    assert pol.decide(_state()) == 5
    assert np.argmax(forward(shape.unflatten(theta), np.zeros(shape.sizes[0]))) == 5


def test_runs_a_full_session_in_the_simulator() -> None:
    pol, _ = _policy(seed=1)
    c = Config()
    tr = [t for _, t in list(hard_suite(DEV_SEEDS[:1]))[:1]][0]
    s = simulate(pol, tr, c.ladder, SimConfig(policy=c.policy))
    assert len(s.rungs) > 0 and all(0 <= r < c.ladder.n_rungs for r in s.rungs)
