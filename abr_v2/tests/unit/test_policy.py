"""Unit tests for the policy module: safety invariants, neural constraint, classics, protocol."""

from __future__ import annotations

import numpy as np

from abr.config import LadderConfig, ModelConfig, PolicyConfig
from abr.features.schema import N_FEATURES
from abr.model.network import ABRNetwork
from abr.policy.base import Policy, State
from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
from abr.policy.neural import NeuralPolicy
from abr.policy.safety import certified_safe_set, certified_stall_s, certified_top

_LAD = LadderConfig()
_POL = PolicyConfig()


def _state(buf: float = 10.0, lcb: float = 8000.0, last: int = 3, feats: bool = False) -> State:
    f = np.zeros((10, N_FEATURES), dtype=np.float32) if feats else None
    return State(
        buffer_s=buf, last_rung=last, throughput_kbps=lcb, throughput_history_kbps=(lcb,) * 5,
        rtt_ms=60.0, lcb_kbps=lcb, features=f,
    )


# --------------------------- safety layer --------------------------- #

def test_hard_certificate_never_certifies_a_stalling_rung() -> None:
    # tau = 0: every certified rung must have zero certified stall
    safe = certified_safe_set(state_buffer_s=8.0, lcb_kbps=5000.0, rtt_ms=60.0, ladder=_LAD, policy=_POL)
    for r in safe:
        assert certified_stall_s(8.0, r, 5000.0, 60.0, _LAD, _POL.horizon) <= 1e-9


def test_low_lcb_shrinks_the_safe_set_to_low_rungs() -> None:
    poor = certified_safe_set(5.0, 500.0, 200.0, _LAD, _POL)   # very low capacity
    rich = certified_safe_set(15.0, 20000.0, 20.0, _LAD, _POL)  # abundant
    assert max(poor) < max(rich)
    assert 0 in poor  # rung 0 always legal


def test_safe_set_is_monotone_in_lcb() -> None:
    prev = -1
    for lcb in (500.0, 2000.0, 6000.0, 12000.0, 20000.0):
        top = certified_top(10.0, lcb, 50.0, _LAD, _POL)
        assert top >= prev, "a higher LCB must not shrink the certified top rung"
        prev = top


def test_soft_budget_admits_at_least_as_many_rungs() -> None:
    hard = certified_safe_set(6.0, 3000.0, 80.0, _LAD, PolicyConfig(tau_s=0.0))
    soft = certified_safe_set(6.0, 3000.0, 80.0, _LAD, PolicyConfig(tau_s=1.0))
    assert set(hard).issubset(set(soft))


# --------------------------- neural policy --------------------------- #

def test_neural_never_returns_a_non_safe_rung() -> None:
    net = ABRNetwork(ModelConfig(), N_FEATURES, _LAD.n_rungs)
    pol = NeuralPolicy(net, _LAD, _POL)
    for lcb in (300.0, 1500.0, 8000.0, 20000.0):
        st = _state(buf=4.0, lcb=lcb, feats=True)
        safe = certified_safe_set(st.buffer_s, st.lcb_kbps, st.rtt_ms, _LAD, _POL)
        assert pol.decide(st) in safe


def test_neural_without_model_takes_top_safe() -> None:
    pol = NeuralPolicy(None, _LAD, _POL)
    st = _state(buf=12.0, lcb=20000.0, last=7)
    safe = certified_safe_set(st.buffer_s, st.lcb_kbps, st.rtt_ms, _LAD, _POL)
    assert pol.decide(st) == max(safe)


def test_neural_respects_up_cap() -> None:
    pol = NeuralPolicy(None, _LAD, PolicyConfig(max_up=1))
    st = _state(buf=15.0, lcb=20000.0, last=0)  # abundant, but last rung 0
    assert pol.decide(st) <= 0 + 1


def test_learned_conformal_corrects_in_both_directions() -> None:
    # split-conformal with RAW residual quantile: an over-predicting head is pulled down, an
    # under-predicting head is pushed UP (the clamp that forbade this cost -1.6 QoE on wifi_home)
    pol = NeuralPolicy(None, _LAD, PolicyConfig())
    for _ in range(10):  # head predicts 5000, channel delivers 4000: over-prediction
        over = pol._learned_lcb(5000.0, 4000.0)
    assert over is not None and over < 5000.0
    pol.reset()
    for _ in range(10):  # head predicts 5000, channel delivers 7000: under-prediction
        under = pol._learned_lcb(5000.0, 7000.0)
    assert under is not None and under > 5000.0  # correction raises the bound above the raw quantile


def test_up_cap_exempt_during_startup_fill() -> None:
    # during startup no stall is possible and the switch penalty telescopes, so the climb is uncapped
    pol = NeuralPolicy(None, _LAD, PolicyConfig(max_up=1))
    st = State(buffer_s=0.0, last_rung=0, throughput_kbps=40000.0, throughput_history_kbps=(),
               rtt_ms=20.0, lcb_kbps=32000.0, features=None, playing=False)
    assert pol.decide(st) == _LAD.n_rungs - 1  # jumps straight to the top certified rung
    st_playing = State(buffer_s=15.0, last_rung=0, throughput_kbps=40000.0,
                       throughput_history_kbps=(40000.0,), rtt_ms=20.0, lcb_kbps=32000.0,
                       features=None, playing=True)
    assert pol.decide(st_playing) <= 1  # once playing, the cap binds again


def test_neural_fallback_on_bad_features_is_safe() -> None:
    net = ABRNetwork(ModelConfig(), N_FEATURES, _LAD.n_rungs)
    pol = NeuralPolicy(net, _LAD, _POL)
    st = State(buffer_s=5.0, last_rung=2, throughput_kbps=6000.0, throughput_history_kbps=(6000.0,),
               rtt_ms=60.0, lcb_kbps=6000.0, features=np.zeros((3, N_FEATURES + 5), dtype=np.float32))
    # wrong feature width -> model raises -> must fall back to a safe rung, not crash
    safe = certified_safe_set(5.0, 6000.0, 60.0, _LAD, _POL)
    assert pol.decide(st) in safe


# --------------------------- classics + protocol --------------------------- #

def test_classics_return_valid_rungs() -> None:
    for pol in (EWMAPolicy(_LAD), BOLAPolicy(_LAD), RobustMPCPolicy(_LAD)):
        pol.reset()
        r = pol.decide(_state())
        assert 0 <= r < _LAD.n_rungs


def test_ewma_respects_budget() -> None:
    pol = EWMAPolicy(_LAD, alpha=1.0, safety=0.85)
    st = _state(lcb=3000.0)
    r = pol.decide(st)
    assert _LAD.bitrates_kbps[r] <= 0.85 * 3000.0 + 1e-6


def test_all_policies_satisfy_protocol() -> None:
    net = ABRNetwork(ModelConfig(), N_FEATURES, _LAD.n_rungs)
    for pol in (EWMAPolicy(_LAD), BOLAPolicy(_LAD), RobustMPCPolicy(_LAD), NeuralPolicy(net, _LAD, _POL)):
        assert isinstance(pol, Policy)
