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


def _parity_policy(theta=None, first_rule=None):  # type: ignore[no-untyped-def]
    lad = Config().ladder
    shape = MLPShape((feature_dim(lad.n_rungs, "parity"), 16, lad.n_rungs))
    th = shape.init(np.random.default_rng(0)) if theta is None else theta
    return NeuralABRPolicy("p", th, shape, _Flat(), lad, feature_set="parity", first_rule=first_rule), shape


def test_parity_features_carry_no_segment_size_or_position() -> None:
    lad = Config().ladder
    assert feature_dim(lad.n_rungs, "parity") == feature_dim(lad.n_rungs) - lad.n_rungs - 1
    pol, _ = _parity_policy()
    x0 = pol.observe(_state())
    for _ in range(20):                      # same state later in the session: identical input
        x = pol.observe(_state())
    assert x0 is not None and x is not None and np.array_equal(x0, x)
    assert x.shape == (feature_dim(lad.n_rungs, "parity"),)


def test_first_decision_is_delegated_until_a_download_is_measured() -> None:
    lad = Config().ladder
    shape = MLPShape((feature_dim(lad.n_rungs, "parity"), 16, lad.n_rungs))
    theta = np.zeros(shape.n_params)
    theta[-lad.n_rungs + 5] = 1.0            # the network alone would pick rung 5
    calls = []
    pol, _ = _parity_policy(theta, first_rule=lambda s: calls.append(s) or 2)
    first = State(buffer_s=0.0, last_rung=0, throughput_kbps=8000.0, throughput_history_kbps=(), rtt_ms=45.0,
                  lcb_kbps=0.0, playing=False)
    assert pol.delegates(first) and pol.decide(first) == 2 and len(calls) == 1
    assert not pol.delegates(_state()) and pol.decide(_state()) == 5 and len(calls) == 1


def test_mpc_first_rule_matches_a_fresh_robust_mpc() -> None:
    from abr.policy.classics import RobustMPCPolicy
    from abr.policy.mlp_policy import mpc_first_rule
    lad = Config().ladder
    rule = mpc_first_rule(lad, 5, 16.0)
    for c0 in (300.0, 3000.0, 30000.0, 90000.0):
        st = State(buffer_s=0.0, last_rung=0, throughput_kbps=c0, throughput_history_kbps=(), rtt_ms=45.0,
                   lcb_kbps=0.0, playing=False)
        assert rule(st) == RobustMPCPolicy(lad, horizon=5, mu=16.0).decide(st)


def test_spec_round_trip_builds_the_parity_policy() -> None:
    from abr.policy.mlp_policy import from_spec
    lad = Config().ladder
    shape = MLPShape((feature_dim(lad.n_rungs, "parity"), 16, lad.n_rungs))
    spec = {"shape": list(shape.sizes), "theta": list(np.zeros(shape.n_params)), "features": "parity",
            "first_decision": {"rule": "mpc", "horizon": 5, "mu": 16.0}}
    pol = from_spec("x", spec, _Flat(), lad)
    assert pol.feature_set == "parity" and pol.first_rule is not None


def test_parity_dl_uses_nominal_sizes_only() -> None:
    lad = Config().ladder
    shape = MLPShape((feature_dim(lad.n_rungs, "parity_dl"), 16, lad.n_rungs))
    pol = NeuralABRPolicy("d", shape.init(np.random.default_rng(0)), shape, _Flat(), lad, feature_set="parity_dl")
    x0 = pol.observe(_state())
    for _ in range(7):
        x = pol.observe(_state())
    assert x0 is not None and x is not None and np.array_equal(x0, x)      # no per-segment size or position
    dl = x[-lad.n_rungs:]
    assert np.allclose(dl, np.log(np.asarray(lad.bitrates_kbps) * lad.segment_duration_s / 3000.0), atol=1e-6)


def test_first_decision_delegate_wraps_any_controller() -> None:
    from abr.policy.mlp_policy import FirstDecisionDelegate

    class _Inner:
        name = "inner"
        calls = 0

        def reset(self) -> None:
            pass

        def decide(self, state):  # type: ignore[no-untyped-def]
            _Inner.calls += 1
            return 6
    d = FirstDecisionDelegate(_Inner(), lambda s: 1)
    first = State(buffer_s=0.0, last_rung=0, throughput_kbps=8000.0, throughput_history_kbps=(), rtt_ms=45.0,
                  lcb_kbps=0.0, playing=False)
    assert d.decide(first) == 1 and _Inner.calls == 0
    assert d.decide(_state()) == 6 and _Inner.calls == 1 and d.name == "inner"


def test_dwell_guard_holds_up_switches_only() -> None:
    from abr.policy.mlp_policy import DwellGuard

    class _Seq:
        name = "seq"

        def __init__(self, rungs):  # type: ignore[no-untyped-def]
            self.rungs, self.i = list(rungs), 0

        def reset(self) -> None:
            self.i = 0

        def decide(self, state):  # type: ignore[no-untyped-def]
            r = self.rungs[self.i]
            self.i += 1
            return r

    def st(last, playing=True):  # type: ignore[no-untyped-def]
        return State(buffer_s=8.0, last_rung=last, throughput_kbps=3000.0, throughput_history_kbps=(3000.0,),
                     rtt_ms=45.0, lcb_kbps=2000.0, playing=playing)
    g = DwellGuard(_Seq([3, 4, 2, 3, 3, 3, 3]), dwell=3)
    out, last = [], 2
    for _ in range(7):
        last = g.decide(st(last))
        out.append(last)
    # up to 3 is allowed (nothing changed recently), 4 is held (just changed), the down move to 2 is free,
    # the up moves to 3 are held for the next three segments and then allowed
    assert out == [3, 3, 2, 2, 2, 2, 3]
    g2 = DwellGuard(_Seq([5, 6]), dwell=4)             # the startup climb (not playing) is never held
    assert g2.decide(st(0, playing=False)) == 5 and g2.decide(st(5, playing=False)) == 6
    g3 = DwellGuard(_Seq([5, 6]), dwell=0)
    assert g3.decide(st(0)) == 5 and g3.decide(st(5)) == 6


def test_osc_hold_only_acts_on_oscillating_sessions() -> None:
    from abr.policy.mlp_policy import DwellGuard

    class _Seq:
        name = "seq"

        def __init__(self, rungs):  # type: ignore[no-untyped-def]
            self.rungs, self.i = list(rungs), 0

        def reset(self) -> None:
            self.i = 0

        def decide(self, state):  # type: ignore[no-untyped-def]
            r = self.rungs[self.i]
            self.i += 1
            return r

    def st(last):  # type: ignore[no-untyped-def]
        return State(buffer_s=8.0, last_rung=last, throughput_kbps=3000.0, throughput_history_kbps=(3000.0,),
                     rtt_ms=45.0, lcb_kbps=2000.0, playing=True)

    def play(rungs, osc):  # type: ignore[no-untyped-def]
        g, last, out = DwellGuard(_Seq(rungs), dwell=0, osc_hold=osc), 2, []
        for _ in rungs:
            last = g.decide(st(last))
            out.append(last)
        return out
    calm = [3, 3, 3, 4, 4, 4, 5]
    assert play(calm, 3) == calm                                  # two changes in eight segments: untouched
    flip = [3, 2, 3, 2, 3, 2, 3, 3, 3]
    out = play(flip, 2)
    assert out[:3] == [3, 2, 2] and sum(a != b for a, b in zip(out, out[1:])) < sum(a != b for a, b in zip(flip, flip[1:]))
    assert play(flip, 0) == flip


def test_osc_window_sets_the_lookback() -> None:
    from abr.policy.mlp_policy import DwellGuard
    assert DwellGuard(object(), 0, 2).osc_window == DwellGuard.OSC_WINDOW
    assert DwellGuard(object(), 0, 2, 5).osc_window == 5


def test_safe_buf_holds_only_small_down_steps_with_ample_buffer() -> None:
    from abr.policy.mlp_policy import DwellGuard

    class _One:
        name = "one"

        def __init__(self, r):  # type: ignore[no-untyped-def]
            self.r = r

        def reset(self) -> None:
            pass

        def decide(self, state):  # type: ignore[no-untyped-def]
            return self.r

    def st(last, buf, playing=True):  # type: ignore[no-untyped-def]
        return State(buffer_s=buf, last_rung=last, throughput_kbps=3000.0, throughput_history_kbps=(3000.0,),
                     rtt_ms=45.0, lcb_kbps=2000.0, playing=playing)
    g = DwellGuard(_One(3), 0, safe_buf=12.0)
    assert g.decide(st(4, 15.0)) == 4            # one step down, ample buffer: held
    assert g.decide(st(4, 8.0)) == 3             # buffer below the threshold: allowed
    assert DwellGuard(_One(2), 0, safe_buf=12.0).decide(st(4, 15.0)) == 2   # two steps down: never held
    assert DwellGuard(_One(3), 0, safe_buf=0.0).decide(st(4, 15.0)) == 3    # off
    assert DwellGuard(_One(3), 0, safe_buf=12.0).decide(st(4, 15.0, playing=False)) == 3
