"""Pensieve for PREREG8: the locked A2C trainer (``abr.training.pensieve_rl``) with the audit's fixes (finding A6).

PREREG4-7's Pensieve-Puffer rolled out and was validated without abandonment rule A1, while every evaluation applies
it, and its reward priced the requested rung even when A1 delivered a lower one. Here, unchanged otherwise
(network, A2C, entropy schedule, budget, startup priced, greedy validation):
- every training rollout and every validation session runs under rule A1;
- the reward of a decision is the linear-QoE term of the rung actually delivered (and the switch it made).
The locked module is not edited: ``train`` runs its loop with this module's episode and validation functions.
"""
from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any

import numpy as np
import torch

import abr.training.pensieve_rl as rl
from abr.data.traces import Trace
from abr.eval.metrics import aggregate_qoe
from abr.eval.simulator import PlayerState, _index, build_state, n_segments_for, player_step
from abr.policy.lcb import ConformalLCB
from abr.policy.pensieve import PensieveNet, PensieveObs, PensievePolicy


def episode_a1(net: PensieveNet, trace: Trace, ladder: Any, cfg: rl.PensieveTrainConfig, rng: np.random.Generator,
               extra_factory: Any = None) -> tuple[list[tuple[torch.Tensor, ...]], list[int], list[float]]:
    """One physics-v4 rollout under rule A1: (observations, sampled actions, rewards of the delivered rungs)."""
    obs = PensieveObs(ladder, extra_factory() if extra_factory else None)
    ps = PlayerState(lcb=ConformalLCB(0.2))
    observations, actions, rewards = [], [], []
    prev_q = ladder.bitrates_kbps[0] / 1000.0
    player_step(ps, trace, ladder, 0, abandon=True)          # the simulator's own first chunk: not an action
    for _ in range(1, n_segments_for(trace, ladder)):
        state = build_state(ps, trace.samples[_index(trace, ps.t_s)], 8, None, "v4", ladder)
        tensors = obs.tensors(state)
        with torch.no_grad():
            probs = torch.softmax(net(*tensors)[0], dim=1).squeeze(0).numpy()
        action = int(rng.choice(len(probs), p=probs / probs.sum()))
        was_playing = ps.playing
        step = player_step(ps, trace, ladder, action, abandon=True)
        q = ladder.bitrates_kbps[step.rung] / 1000.0
        wait = step.rebuffer_s + (step.download_time_s if cfg.price_startup and not was_playing else 0.0)
        rewards.append(q - cfg.mu * wait - abs(q - prev_q))
        prev_q = q
        observations.append(tensors)
        actions.append(action)
    return observations, actions, rewards


def greedy_val_qoe_a1(net: PensieveNet, val_traces: list[Trace], ladder: Any, mu: float, extra_factory: Any = None,
                      physics: str = "v4") -> float:
    """Mean linear QoE of the greedy policy on the validation windows, under physics v4 with rule A1."""
    from abr.eval.simulator import SimConfig, simulate
    pol = PensievePolicy(net, ladder, extra_fn=extra_factory() if extra_factory else None)
    return aggregate_qoe([simulate(pol, tr, ladder, SimConfig(physics="v4", abandon=True)) for tr in val_traces], mu)


@contextmanager
def _a1_loop() -> Iterator[None]:
    saved = rl._episode, rl._greedy_val_qoe
    rl._episode, rl._greedy_val_qoe = episode_a1, greedy_val_qoe_a1      # type: ignore[assignment]
    try:
        yield
    finally:
        rl._episode, rl._greedy_val_qoe = saved


def train(train_traces: list[Trace], val_traces: list[Trace], ladder: Any, seed: int
          ) -> tuple[dict[str, torch.Tensor], dict[str, Any]]:
    """The locked A2C recipe (physics v4, startup priced, mu 16) with the A1 episode and validation."""
    with _a1_loop():
        return rl.train_pensieve(train_traces, val_traces, ladder, rl.PensieveTrainConfig(physics="v4"), seed=seed)
