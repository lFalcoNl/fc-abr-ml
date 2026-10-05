"""RL fine-tuning of the decision head against the causal objective itself.

Why imitation stops short on real traces. On the bandwidth-only real recordings, a deep fade
that starts from a healthy level carries no causal warning beyond the throughput level: on
the training and validation recordings, grouped by recording, a classifier on every causal
feature predicts a collapse from >= 2 Mb/s with AUC 0.58 to 0.63, BELOW the level alone (about
0.72; scripts_fade_predictability.py). A clairvoyant teacher never banks buffer "just in case";
it banks only when it sees the fade. A student without that sight learns the average of the
teacher's actions, which is not the optimal decision under uncertainty. The optimal causal
policy hedges, paying some bitrate for buffer in risky regimes even when no fade comes.
Pensieve learns that because its RL reward is the expected QoE under the information the player
actually has.

What this does. Advantage actor-critic on the decision head ONLY. The LSTM, pooling, trunk,
stall head and predictor head are frozen, so the learned throughput bound the certificate
consumes, and the stall-risk head, are bit-for-bit those of the imitation model. Actions are
sampled from the head's softmax restricted to the CERTIFIED set, then pass the same veto and
up-cap the deployed policy applies; at deployment the policy takes the argmax as before. The
reward per segment is the corrected linear-QoE term, startup wait priced like a stall, so an
episode's mean reward is exactly its faithful QoE. Training traces only; selection on
validation.
"""
from __future__ import annotations

import copy
import random
import statistics
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, cast

import numpy as np
import numpy.typing as npt
import torch
from torch import nn

from abr.config import Config, ModelConfig, PolicyConfig
from abr.data.traces import Trace
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import PlayerState, SimConfig, _index, build_state, n_segments_for, player_step, simulate
from abr.features.pipeline import FeatureExtractor
from abr.model.network import ABRNetwork, ModelOutput
from abr.policy.base import State
from abr.policy.lcb import ConformalLCB
from abr.policy.neural import NeuralPolicy
from abr.training.dataset import _emit_rawtick


class TapNet(ABRNetwork):
    """The same network; remembers the trunk embedding of its last forward pass."""

    last_h: torch.Tensor | None = None

    def forward(self, x: torch.Tensor) -> ModelOutput:  # noqa: D102
        seq, _ = self.lstm(x)
        h = self.trunk(self.pool(seq))
        self.last_h = h.detach()
        logits = self.actor_head(h)
        stall = torch.sigmoid(self.stall_head(h))
        pred = self.predictor_head(h)
        if self._predictor_dims >= 2:
            pred = torch.cat([pred[:, :-2], torch.sigmoid(pred[:, -2:])], dim=1)
        return ModelOutput(actor_logits=logits, stall_risk=stall, predictor=pred)


class SamplingPolicy(NeuralPolicy):
    """The deployed decision path, except that the in-set choice is SAMPLED and recorded."""

    def __init__(self, *a: Any, rng: random.Random, **k: Any) -> None:
        super().__init__(*a, **k)
        self.rng = rng
        self.samples: list[tuple[torch.Tensor, list[int], int]] = []
        self.sampled_this_step = False

    def _argmax_in_set(  # type: ignore[override]
        self, logits: npt.NDArray[np.float32], safe: list[int]
    ) -> int:
        """Sample a rung from the softmax over the safe set and record the sample."""
        z = np.asarray([logits[r] for r in safe], dtype=np.float64)
        p = np.exp(z - z.max())
        p /= p.sum()
        i = self.rng.choices(range(len(safe)), weights=p)[0]
        last_h = cast(torch.Tensor, cast(TapNet, self._model).last_h)
        self.samples.append((last_h.clone(), list(safe), int(i)))
        self.sampled_this_step = True
        return safe[i]

    def decide(self, state: State) -> int:
        """Decide as the deployed policy does, noting whether this step was sampled."""
        self.sampled_this_step = False
        return super().decide(state)


@dataclass
class RLConfig:
    """Hyperparameters of the decision-head actor-critic fine-tuning."""

    updates: int = 1500
    episodes_per_update: int = 8
    lr: float = 1e-4
    entropy_coef: float = 0.01
    value_coef: float = 0.5
    val_every: int = 50
    seed: int = 7


def _episode(policy: SamplingPolicy, trace: Trace, cfg: Config, pol: PolicyConfig,
             mu: float) -> tuple[list[int], list[float]]:
    """Roll one session; return (per-decision sample index or -1, per-decision reward)."""
    policy.reset()
    policy.samples.clear()
    ps = PlayerState(lcb=ConformalLCB(pol.step_delta))
    fx = FeatureExtractor(cfg.features)
    marks: list[int] = []
    rewards: list[float] = []
    prev_q: float | None = None
    for _ in range(n_segments_for(trace, cfg.ladder)):
        idx = _index(trace, ps.t_s)
        state = build_state(ps, trace.samples[idx], cfg.features.window, fx.window_tensor())
        act = policy.decide(state)
        marks.append(len(policy.samples) - 1 if policy.sampled_this_step else -1)
        was_playing = ps.playing
        step = player_step(ps, trace, cfg.ladder, act)
        q = cfg.ladder.bitrates_kbps[act] / 1000.0
        wait = step.rebuffer_s + (0.0 if was_playing else step.download_time_s)
        rewards.append(q - mu * wait - (abs(q - prev_q) if prev_q is not None else 0.0))
        prev_q = q
        fx.update(_emit_rawtick(ps, step.sample, step.measured_tp_kbps, step.bitrate_kbps,
                                step.download_time_s, cfg.ladder, act))
    return marks, rewards


def val_qoe(net: ABRNetwork, val: list[Trace], cfg: Config, pol: PolicyConfig) -> tuple[float, dict[str, float]]:
    """Mean validation QoE of the argmax policy, and the QoE of each validation trace."""
    per: dict[str, float] = {}
    for t in val:
        s = simulate(NeuralPolicy(net, cfg.ladder, pol, "v"), t, cfg.ladder, SimConfig(policy=cfg.policy))
        per[f"{t.name}#{t.seed}"] = linear_qoe(s, cfg.eval.mu_primary).qoe
    return statistics.fmean(per.values()), per


def finetune(base_sd: dict[str, torch.Tensor], model_cfg: ModelConfig, n_features: int, n_rungs: int,
             pol: PolicyConfig, train: list[Trace], val: list[Trace], rl: RLConfig,
             log: Callable[[str], None] = print) -> dict[str, Any]:
    """Fine-tune the decision head by actor-critic; return the best-on-validation state dict and history."""
    cfg = Config()
    mu = cfg.eval.mu_primary
    torch.manual_seed(rl.seed)
    rng = random.Random(rl.seed)
    net = TapNet(model_cfg, n_features, n_rungs)
    net.load_state_dict(base_sd)
    net.eval()
    for name, p in net.named_parameters():
        p.requires_grad = name.startswith("actor_head.")
    value = nn.Sequential(nn.Linear(model_cfg.hidden, 64), nn.ReLU(), nn.Linear(64, 1))
    opt = torch.optim.Adam(list(net.actor_head.parameters()) + list(value.parameters()), lr=rl.lr)
    policy = SamplingPolicy(net, cfg.ladder, pol, "rl", rng=rng)

    best_q, _ = val_qoe(net, val, cfg, pol)
    best: dict[str, Any] = {"update": 0, "val_qoe": best_q, "actor_head": copy.deepcopy(net.actor_head.state_dict())}
    log(f"[rl seed{rl.seed}] update 0 (imitation start) val_qoe={best_q:.3f}")
    history: list[dict[str, float]] = [{"update": 0, "val_qoe": best_q}]
    for u in range(1, rl.updates + 1):
        hs: list[torch.Tensor] = []
        ms: list[torch.Tensor] = []
        acts: list[int] = []
        rets: list[float] = []
        ep_q: list[float] = []
        for _ in range(rl.episodes_per_update):
            marks, rewards = _episode(policy, rng.choice(train), cfg, pol, mu)
            ep_q.append(sum(rewards) / len(rewards))
            # return-to-go, normalised per segment so its scale matches a session's QoE
            rtg = np.cumsum(rewards[::-1])[::-1] / len(rewards)
            for d, m in enumerate(marks):
                if m < 0:
                    continue
                h, safe, i = policy.samples[m]
                hs.append(h)
                mask = torch.full((n_rungs,), float("-inf"))
                mask[safe] = 0.0
                ms.append(mask)
                acts.append(safe[i])
                rets.append(float(rtg[d]))
        if not hs:
            continue
        h = torch.cat(hs)
        mask = torch.stack(ms)
        a = torch.tensor(acts)
        ret = torch.tensor(rets, dtype=torch.float32)
        logits = net.actor_head(h) + mask
        logp = torch.log_softmax(logits, dim=1)
        v = value(h).squeeze(1)
        adv = ret - v.detach()
        adv = (adv - adv.mean()) / (adv.std() + 1e-8)
        probs = logp.exp()
        ent = -(probs * torch.where(torch.isfinite(logp), logp, torch.zeros_like(logp))).sum(1).mean()
        loss = (-(adv * logp.gather(1, a[:, None]).squeeze(1)).mean()
                + rl.value_coef * nn.functional.mse_loss(v, ret) - rl.entropy_coef * ent)
        opt.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(list(net.actor_head.parameters()) + list(value.parameters()), 1.0)
        opt.step()
        if u % rl.val_every == 0:
            q, _ = val_qoe(net, val, cfg, pol)
            history.append({"update": u, "val_qoe": q, "train_ep_qoe": statistics.fmean(ep_q)})
            log(f"[rl seed{rl.seed}] update {u} train_ep_qoe={statistics.fmean(ep_q):.3f} "
                f"val_qoe={q:.3f} entropy={float(ent):.3f}")
            if q > best["val_qoe"] + 1e-9:
                best = {"update": u, "val_qoe": q, "actor_head": copy.deepcopy(net.actor_head.state_dict())}
    sd = {k: v.clone() for k, v in base_sd.items()}
    sd.update({f"actor_head.{k}": v.clone() for k, v in best["actor_head"].items()})
    return {"state_dict": sd, "best_update": best["update"], "best_val_qoe": best["val_qoe"],
            "history": history}
