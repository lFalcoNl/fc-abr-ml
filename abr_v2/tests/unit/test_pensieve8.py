"""Pensieve for PREREG8 (audit finding A6): rollouts under rule A1, rewards on the delivered rung."""
from __future__ import annotations

import numpy as np
import torch

import abr.training.pensieve_rl as rl
from abr.config import Config
from abr.data.traces import Trace, TraceSample
from abr.eval.simulator import SimConfig, simulate
from abr.policy.pensieve import PensieveNet
from abr.training.pensieve8 import episode_a1

LAD = Config().ladder
CFG = rl.PensieveTrainConfig(physics="v4")


class _Top(PensieveNet):
    """Always the top rung (logits overwhelmingly on it)."""

    def forward(self, *x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        logits = torch.full((1, LAD.n_rungs), -50.0)
        logits[0, -1] = 50.0
        return logits, torch.zeros(1)


class _TopPolicy:
    name = "top"

    def reset(self) -> None:
        pass

    def decide(self, state: object) -> int:
        return LAD.n_rungs - 1


def _collapse() -> Trace:
    """Fast for 20 s, then a link far too slow for the top rung: rule A1 abandons and refetches lower."""
    bw = [60000.0] * 20 + [600.0] * 220
    return Trace("collapse", 0, tuple(TraceSample(b, 40.0, 0, 0, 0, 0) for b in bw))


def test_episode_rewards_are_the_delivered_rungs_qoe_under_a1() -> None:
    tr = _collapse()
    sess = simulate(_TopPolicy(), tr, LAD, SimConfig(physics="v4", abandon=True))
    assert sess.abandons > 0 and min(sess.rungs[1:]) < LAD.n_rungs - 1           # A1 does fire on this trace
    _, actions, rewards = episode_a1(_Top(LAD.n_rungs), tr, LAD, CFG, np.random.default_rng(0))
    assert all(a == LAD.n_rungs - 1 for a in actions)
    q = [LAD.bitrates_kbps[r] / 1000.0 for r in sess.rungs]
    want = sum(q[1:]) - 16.0 * (sum(sess.rebuffer_s) + sess.startup_s - sess.download_s[0]) \
        - sum(abs(q[i] - q[i - 1]) for i in range(1, len(q)))
    assert abs(sum(rewards) - want) < 1e-6


def test_the_locked_episode_prices_the_requested_rung_and_skips_a1() -> None:
    """The PREREG4-7 rollout (no A1, requested rung) gives a different return on the same trace."""
    tr = _collapse()
    _, _, old = rl._episode(_Top(LAD.n_rungs), tr, LAD, CFG, np.random.default_rng(0))
    _, _, new = episode_a1(_Top(LAD.n_rungs), tr, LAD, CFG, np.random.default_rng(0))
    assert abs(sum(old) - sum(new)) > 1.0
