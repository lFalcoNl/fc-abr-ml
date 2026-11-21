"""Train the Pensieve baseline fairly in this substrate (advantage actor-critic).

Fairness protocol (the P7 parity bar from the earlier study): the SAME augmented training traces FC-ABR's
teacher saw, the per-chunk linear-QoE reward at the primary mu = 16, a full 5000-update budget at lr 3e-4
with entropy annealing, greedy-policy selection on the canonical VAL suite during training, and best-of-3
training seeds selected on val by the caller. Eval seeds are never touched. The trained policy is
evaluated exactly as published (argmax, no safety layer).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import torch
from torch import nn

from abr.config import STARTUP_PRICED, Config, LadderConfig
from abr.data.traces import Trace
from abr.eval.metrics import Session, aggregate_qoe
from abr.eval.simulator import PlayerState, _index, build_state, n_segments_for, player_step
from abr.policy.lcb import ConformalLCB
from abr.policy.pensieve import PensieveNet, PensieveObs, PensievePolicy


@dataclass(frozen=True)
class PensieveTrainConfig:
    """A2C hyperparameters (the fair-budget bar)."""

    updates: int = 5000
    episodes_per_update: int = 4
    lr: float = 3e-4
    gamma: float = 0.99
    value_coef: float = 0.5
    # canonical Pensieve exploration weight is 0.5 (Mao et al. reference code), annealed late; a low
    # start collapses the policy within ~1000 updates (measured: val 0.655 with dead entropy)
    entropy_start: float = 0.5
    entropy_end: float = 0.05
    mu: float = 16.0
    # Price the startup wait like a stall, as the published QoE and Pensieve's released
    # environment do (empty initial buffer). False reproduces every model through v6.
    price_startup: bool = STARTUP_PRICED
    eval_every: int = 250
    grad_clip: float = 5.0
    # Updates AFTER the annealing schedule, at the floor weight entropy_end. The anneal lets the
    # policy leave near-uniform only in its last third, so on a harder training set it can end
    # still climbing (v11: best validation at the very last update). The tail trains it on to a
    # plateau without changing the canonical schedule; 0 reproduces every earlier model.
    tail_updates: int = 0
    # simulator physics of the rollouts and of the validation selection ("v3" reproduces every earlier
    # model; "v4" is PREREG4 section 3: forced lowest first chunk, state-derived inputs, real sizes)
    physics: str = "v3"


def _episode(net: PensieveNet, trace: Trace, ladder: LadderConfig, cfg: PensieveTrainConfig,
             rng: np.random.Generator, extra_factory: Any = None,
             ) -> tuple[list[tuple[torch.Tensor, ...]], list[int], list[float]]:
    """One stochastic rollout; returns (observations, actions, per-step rewards)."""
    obs = PensieveObs(ladder, extra_factory() if extra_factory else None)
    ps = PlayerState(lcb=ConformalLCB(0.2))
    observations: list[tuple[torch.Tensor, ...]] = []
    actions: list[int] = []
    rewards: list[float] = []
    prev_q: float | None = None
    v4 = cfg.physics == "v4"
    for k in range(n_segments_for(trace, ladder)):
        sample = trace.samples[_index(trace, ps.t_s)]
        if v4 and k == 0:
            # the simulator's own first chunk (lowest rung): not an action, so not a training example
            player_step(ps, trace, ladder, 0)
            prev_q = ladder.bitrates_kbps[0] / 1000.0
            continue
        state = build_state(ps, sample, 8, None, cfg.physics, ladder)
        tensors = obs.tensors(state)
        with torch.no_grad():
            logits, _ = net(*tensors)
            probs = torch.softmax(logits, dim=1).squeeze(0).numpy()
        action = int(rng.choice(len(probs), p=probs / probs.sum()))
        was_playing = ps.playing
        step = player_step(ps, trace, ladder, action)
        if not v4:
            obs.update_after_download(action, step.measured_tp_kbps)
        q = ladder.bitrates_kbps[action] / 1000.0
        smooth = 0.0 if prev_q is None else abs(q - prev_q)
        wait = step.rebuffer_s + (step.download_time_s if cfg.price_startup and not was_playing else 0.0)
        rewards.append(q - cfg.mu * wait - smooth)
        prev_q = q
        observations.append(tensors)
        actions.append(action)
    return observations, actions, rewards


def _greedy_val_qoe(net: PensieveNet, val_traces: list[Trace], ladder: LadderConfig, mu: float,
                    extra_factory: Any = None, physics: str = "v3") -> float:
    """Mean linear QoE of the greedy policy over the val suite (the selection metric)."""
    from abr.eval.simulator import SimConfig, simulate

    pol = PensievePolicy(net, ladder, extra_fn=extra_factory() if extra_factory else None)
    sessions: list[Session] = [simulate(pol, tr, ladder, SimConfig(physics=physics)) for tr in val_traces]
    return aggregate_qoe(sessions, mu)


def train_pensieve(
    train_traces: list[Trace],
    val_traces: list[Trace],
    ladder: LadderConfig | None = None,
    cfg: PensieveTrainConfig | None = None,
    seed: int = 42,
    extra_factory: Any = None,
) -> tuple[dict[str, torch.Tensor], dict[str, float]]:
    """A2C-train Pensieve; return (best-on-val state_dict, meta with selection stats)."""
    ladder = ladder or LadderConfig()
    cfg = cfg or PensieveTrainConfig()
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    # extra_factory() -> callable(state) with ``n`` extra scalar inputs (and optional reset());
    # None trains the published network
    net = PensieveNet(ladder.n_rungs, n_extra=extra_factory.n if extra_factory else 0)
    opt = torch.optim.Adam(net.parameters(), lr=cfg.lr)

    best_val = float("-inf")
    best_state = {k: v.detach().clone() for k, v in net.state_dict().items()}
    best_update = -1
    history: list[tuple[int, float, float]] = []
    total = cfg.updates + cfg.tail_updates
    for update in range(total):
        frac = min(1.0, update / max(1, cfg.updates - 1))
        entropy_coef = cfg.entropy_start + (cfg.entropy_end - cfg.entropy_start) * frac
        batch_obs: list[tuple[torch.Tensor, ...]] = []
        batch_act: list[int] = []
        batch_ret: list[float] = []
        for _ in range(cfg.episodes_per_update):
            tr = train_traces[int(rng.integers(len(train_traces)))]
            observations, actions, rewards = _episode(net, tr, ladder, cfg, rng, extra_factory)
            ret = 0.0
            returns = [0.0] * len(rewards)
            for i in range(len(rewards) - 1, -1, -1):
                ret = rewards[i] + cfg.gamma * ret
                returns[i] = ret
            batch_obs.extend(observations)
            batch_act.extend(actions)
            batch_ret.extend(returns)

        tp = torch.cat([o[0] for o in batch_obs])
        dl = torch.cat([o[1] for o in batch_obs])
        sz = torch.cat([o[2] for o in batch_obs])
        sc = torch.cat([o[3] for o in batch_obs])
        act = torch.tensor(batch_act, dtype=torch.long)
        ret_t = torch.tensor(batch_ret, dtype=torch.float32)
        ret_norm = (ret_t - ret_t.mean()) / (ret_t.std() + 1e-6)

        logits, value = net(tp, dl, sz, sc)
        log_probs = torch.log_softmax(logits, dim=1)
        probs = torch.softmax(logits, dim=1)
        adv = (ret_norm - value).detach()
        policy_loss = -(log_probs[torch.arange(len(act)), act] * adv).mean()
        value_loss = nn.functional.mse_loss(value, ret_norm)
        entropy = -(probs * log_probs).sum(dim=1).mean()
        loss = policy_loss + cfg.value_coef * value_loss - entropy_coef * entropy
        opt.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(net.parameters(), cfg.grad_clip)
        opt.step()

        if (update + 1) % cfg.eval_every == 0 or update == total - 1:
            vq = _greedy_val_qoe(net, val_traces, ladder, cfg.mu, extra_factory, cfg.physics)
            history.append((update + 1, float(entropy), vq))
            print(f"[pensieve seed{seed}] update {update + 1}/{total} "
                  f"entropy={float(entropy):.3f} val_qoe={vq:.3f}", flush=True)
            if vq > best_val:
                best_val = vq
                best_state = {k: v.detach().clone() for k, v in net.state_dict().items()}
                best_update = update + 1

    meta: dict[str, Any] = {"seed": float(seed), "best_val_qoe": best_val, "best_update": float(best_update),
            "updates": cfg.updates, "tail_updates": cfg.tail_updates,
            "history": [list(h) for h in history]}
    return best_state, meta


def save_pensieve(path: str, state_dict: dict[str, torch.Tensor], n_rungs: int,
                  meta: dict[str, float]) -> None:
    """Persist a self-describing Pensieve checkpoint."""
    n_extra = int(state_dict["fc_scalar.0.weight"].shape[1]) - 3
    torch.save({"state_dict": state_dict, "n_rungs": n_rungs, "n_extra": n_extra, "meta": meta}, path)


def load_pensieve(path: str) -> tuple[PensieveNet, dict[str, float]]:
    """Load a Pensieve checkpoint saved by :func:`save_pensieve`."""
    ckpt = torch.load(path, map_location="cpu", weights_only=False)
    net = PensieveNet(int(ckpt["n_rungs"]), n_extra=int(ckpt.get("n_extra", 0)))
    net.load_state_dict(ckpt["state_dict"])
    return net.eval(), dict(ckpt.get("meta", {}))


def main() -> None:
    """Best-of-3 fair training: run seeds {42, 123, 7}, select on val, save the winner."""
    import sys

    cfg = Config()
    from abr.data.scenarios import build_suite, build_training_suite

    out = sys.argv[1] if len(sys.argv) > 1 else "artifacts/pensieve.pt"
    train_traces = build_training_suite(cfg.seeds.train, variants=8, duration_s=240,
                                        forbidden_seeds=cfg.seeds.all_forbidden_for_training)
    val_traces = build_suite(cfg.seeds.val, duration_s=240)
    best: tuple[float, dict[str, torch.Tensor], dict[str, float]] | None = None
    for seed in (42, 123, 7):
        state, meta = train_pensieve(train_traces, val_traces, cfg.ladder, seed=seed)
        print(f"[pensieve] seed {seed} best_val_qoe={meta['best_val_qoe']:.3f}", flush=True)
        if best is None or meta["best_val_qoe"] > best[0]:
            best = (meta["best_val_qoe"], state, meta)
    assert best is not None
    save_pensieve(out, best[1], cfg.ladder.n_rungs, best[2])
    print(f"[pensieve] SELECTED seed={int(best[2]['seed'])} val_qoe={best[0]:.3f} -> {out}", flush=True)


if __name__ == "__main__":
    main()
