"""Invariants of the RL fine-tuning: it changes the decision head and nothing else."""

from __future__ import annotations

import random
from dataclasses import replace
from pathlib import Path

import pytest
import torch

from abr.config import Config, policy_from_meta
from abr.data.traces import synth_trace
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.model.network import ABRNetwork
from abr.training.rl_finetune import RLConfig, SamplingPolicy, TapNet, _episode, finetune

ROOT = Path(__file__).resolve().parents[2]


def _net(cfg):
    torch.manual_seed(0)
    a = ABRNetwork(cfg.model, 34, cfg.ladder.n_rungs).eval()
    b = TapNet(cfg.model, 34, cfg.ladder.n_rungs).eval()
    b.load_state_dict(a.state_dict())
    return a, b


def test_tapnet_is_the_same_network() -> None:
    cfg = Config(); a, b = _net(cfg)
    x = torch.randn(3, cfg.features.window, 34)
    oa, ob = a(x), b(x)
    for u, v in zip(oa, ob):
        assert torch.allclose(u, v, atol=1e-6)


def test_episode_reward_is_the_faithful_qoe() -> None:
    """Mean per-segment reward equals the session's corrected QoE, so RL optimises the metric."""
    cfg = Config(); _, b = _net(cfg)
    pol = replace(cfg.policy, cold_start_model=True, bound_mode="own")
    t = synth_trace("wifi_roaming", 5)
    sp = SamplingPolicy(b, cfg.ladder, pol, "s", rng=random.Random(0))
    marks, rewards = _episode(sp, t, cfg, pol, cfg.eval.mu_primary)
    # replay the exact same choices through the harness and score them
    chosen = []
    sp2 = SamplingPolicy(b, cfg.ladder, pol, "s", rng=random.Random(0))
    sess = simulate(sp2, t, cfg.ladder, SimConfig(policy=cfg.policy))
    assert abs(sum(rewards) / len(rewards) - linear_qoe(sess, cfg.eval.mu_primary).qoe) < 1e-9


def test_sampled_choices_stay_certified() -> None:
    cfg = Config(); _, b = _net(cfg)
    pol = replace(cfg.policy, cold_start_model=True, bound_mode="own")
    sp = SamplingPolicy(b, cfg.ladder, pol, "s", rng=random.Random(1))
    _episode(sp, synth_trace("cellular_tunnel", 5), cfg, pol, cfg.eval.mu_primary)
    assert sp.samples, "the model never decided"
    for _, safe, i in sp.samples:
        assert 0 <= i < len(safe)


def test_only_the_decision_head_moves() -> None:
    cfg = Config(); a, _ = _net(cfg)
    pol = replace(cfg.policy, cold_start_model=True, bound_mode="own")
    tr = [synth_trace("cellular_tunnel", 5), synth_trace("wifi_roaming", 7)]
    out = finetune(a.state_dict(), cfg.model, 34, cfg.ladder.n_rungs, pol, tr, tr[:1],
                   RLConfig(updates=4, episodes_per_update=2, val_every=2, seed=3), log=lambda *_: None)
    before, after = a.state_dict(), out["state_dict"]
    for k in before:
        same = torch.equal(before[k], after[k])
        if k.startswith("actor_head."):
            continue
        assert same, f"{k} changed; only the decision head may"
