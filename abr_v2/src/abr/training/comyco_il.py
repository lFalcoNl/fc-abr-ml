"""Train a Comyco-style imitation-learning baseline fairly in this substrate.

Comyco (Huang et al., ACM MM 2019) trains an ABR policy by imitating an instant-solver: at every visited
state an expert with access to the true near-future channel searches the chunk decisions over a short
horizon and returns the QoE-optimal first action; the policy network is trained by cross-entropy on these
expert labels over states visited BY THE LEARNER (on-policy imitation with dataset aggregation, the
DAgger pattern), which is the paradigm difference from Pensieve's policy-gradient RL. This implementation
is faithful to that structure while sharing this project's simulator physics:

- the expert is an unconstrained true-future lookahead over ALL ladder rungs (no safety certificate),
  scoring the linear QoE at the primary mu over the horizon with a myopic unconstrained tail, exactly the
  published instant-solver role;
- the policy network reuses the canonical ABR input encoding of this codebase's Pensieve implementation
  (past-throughput and download-time convolutions, next-chunk sizes, buffer / remaining / last-bitrate
  scalars), so the two learned baselines differ by LEARNING PARADIGM, not by feature access;
- fairness protocol as everywhere else: the same augmented training traces, a matched labeled-decision
  budget, greedy-policy selection on the canonical VAL suite each round, best-of-three training seeds
  selected on val by the caller. Eval seeds are never touched.
"""

from __future__ import annotations

from abr.config import STARTUP_PRICED

from dataclasses import dataclass

import numpy as np
import torch
from torch import nn

from abr.config import Config, LadderConfig
from abr.data.traces import Trace
from abr.eval.metrics import aggregate_qoe
from abr.eval.simulator import PlayerState, n_segments_for, player_step
from abr.policy.lcb import ConformalLCB
from abr.policy.pensieve import PensieveNet, PensieveObs, PensievePolicy


@dataclass(frozen=True)
class ComycoTrainConfig:
    """DAgger-style imitation hyperparameters (fair-budget bar)."""

    rounds: int = 6                 # dataset-aggregation rounds
    traces_per_round: int = 60      # learner rollouts labeled by the expert per round
    epochs_per_round: int = 8
    batch_size: int = 512
    lr: float = 3e-4
    horizon: int = 5
    mu: float = 16.0
    epsilon: float = 0.15           # exploration in learner rollouts (decays per round)
    # Price the startup wait like a stall, as the published QoE and Pensieve's released
    # environment do (empty initial buffer). False reproduces every model through v6.
    price_startup: bool = STARTUP_PRICED
    grad_clip: float = 5.0


def _myopic_best_unconstrained(ps: PlayerState, trace: Trace, ladder: LadderConfig,
                               prev_mbps: float, mu: float, price_startup: bool = False) -> int:
    best_r, best_v = 0, float("-inf")
    for r in range(ladder.n_rungs):
        b = ps.clone()
        was_playing = b.playing
        step = player_step(b, trace, ladder, r)
        q = ladder.bitrates_kbps[r] / 1000.0
        wait = step.rebuffer_s + (step.download_time_s if price_startup and not was_playing else 0.0)
        v = q - mu * wait - abs(q - prev_mbps)
        if v > best_v:
            best_v, best_r = v, r
    return best_r


def expert_action(ps: PlayerState, trace: Trace, ladder: LadderConfig, cfg: ComycoTrainConfig,
                  first_segment: bool) -> int:
    """The instant-solver: true-future horizon search over ALL rungs, QoE-best first action."""
    best_r, best_v = 0, float("-inf")
    for r in range(ladder.n_rungs):
        branch = ps.clone()
        prev = ladder.bitrates_kbps[ps.last_rung] / 1000.0
        total_q = total_smooth = total_stall = 0.0
        rung = r
        for h in range(cfg.horizon):
            was_playing = branch.playing
            step = player_step(branch, trace, ladder, rung)
            q = ladder.bitrates_kbps[rung] / 1000.0
            total_q += q
            if not (h == 0 and first_segment):
                total_smooth += abs(q - prev)
            total_stall += step.rebuffer_s + (step.download_time_s
                                              if cfg.price_startup and not was_playing else 0.0)
            prev = q
            if h + 1 < cfg.horizon:
                rung = _myopic_best_unconstrained(branch, trace, ladder, prev, cfg.mu,
                                                  cfg.price_startup)
        v = (total_q - total_smooth) / cfg.horizon - cfg.mu * total_stall / cfg.horizon
        if v > best_v:
            best_v, best_r = v, r
    return best_r


def _learner_rollout(net: PensieveNet, trace: Trace, ladder: LadderConfig, cfg: ComycoTrainConfig,
                     epsilon: float, rng: np.random.Generator
                     ) -> tuple[list[tuple[torch.Tensor, ...]], list[int]]:
    """Roll the LEARNER (epsilon-greedy); label every visited state with the expert action."""
    obs = PensieveObs(ladder)
    ps = PlayerState(lcb=ConformalLCB(0.2))
    observations: list[tuple[torch.Tensor, ...]] = []
    labels: list[int] = []
    from abr.eval.simulator import build_state
    for _ in range(n_segments_for(trace, ladder)):
        sample = trace.samples[min(len(trace.samples) - 1, int(ps.t_s / trace.tick_s))]
        state = build_state(ps, sample, 8, None)
        tensors = obs.tensors(state)
        labels.append(expert_action(ps, trace, ladder, cfg, first_segment=not ps.tp_history))
        observations.append(tensors)
        if rng.random() < epsilon:
            act = int(rng.integers(ladder.n_rungs))
        else:
            with torch.no_grad():
                logits, _ = net(*tensors)
            act = int(logits.argmax(dim=1).item())
        step = player_step(ps, trace, ladder, act)
        obs.update_after_download(act, step.measured_tp_kbps)
    return observations, labels


def train_comyco(
    train_traces: list[Trace],
    val_traces: list[Trace],
    ladder: LadderConfig | None = None,
    cfg: ComycoTrainConfig | None = None,
    seed: int = 42,
) -> tuple[dict[str, torch.Tensor], dict[str, float]]:
    """DAgger-imitate the instant-solver; return (best-on-val state_dict, selection meta)."""
    ladder = ladder or LadderConfig()
    cfg = cfg or ComycoTrainConfig()
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    net = PensieveNet(ladder.n_rungs)
    opt = torch.optim.Adam(net.parameters(), lr=cfg.lr)

    agg_obs: list[tuple[torch.Tensor, ...]] = []
    agg_lab: list[int] = []
    best_val = float("-inf")
    best_state = {k: v.detach().clone() for k, v in net.state_dict().items()}
    best_round = -1
    for rnd in range(cfg.rounds):
        eps = cfg.epsilon * (1.0 - rnd / max(1, cfg.rounds - 1))
        for _ in range(cfg.traces_per_round):
            tr = train_traces[int(rng.integers(len(train_traces)))]
            observations, labels = _learner_rollout(net, tr, ladder, cfg, eps, rng)
            agg_obs.extend(observations)
            agg_lab.extend(labels)
        tp = torch.cat([o[0] for o in agg_obs])
        dl = torch.cat([o[1] for o in agg_obs])
        sz = torch.cat([o[2] for o in agg_obs])
        sc = torch.cat([o[3] for o in agg_obs])
        lab = torch.tensor(agg_lab, dtype=torch.long)
        n = len(agg_lab)
        for _ in range(cfg.epochs_per_round):
            order = torch.from_numpy(rng.permutation(n))
            for start in range(0, n, cfg.batch_size):
                idx = order[start:start + cfg.batch_size]
                logits, _ = net(tp[idx], dl[idx], sz[idx], sc[idx])
                loss = nn.functional.cross_entropy(logits, lab[idx])
                opt.zero_grad()
                loss.backward()  # type: ignore[no-untyped-call]  # torch stubs mark Tensor.backward untyped
                nn.utils.clip_grad_norm_(net.parameters(), cfg.grad_clip)
                opt.step()
        from abr.eval.simulator import SimConfig, simulate
        pol = PensievePolicy(net, ladder, name="comyco")
        sessions = [simulate(pol, tr, ladder, SimConfig()) for tr in val_traces]
        vq = aggregate_qoe(sessions, cfg.mu)
        print(f"[comyco seed{seed}] round {rnd + 1}/{cfg.rounds} dataset={n} val_qoe={vq:.3f}", flush=True)
        if vq > best_val:
            best_val = vq
            best_state = {k: v.detach().clone() for k, v in net.state_dict().items()}
            best_round = rnd + 1
    meta = {"seed": float(seed), "best_val_qoe": best_val, "best_round": float(best_round)}
    return best_state, meta


def main() -> None:
    """Best-of-3 fair training: seeds {42, 123, 7}, select on val, save the winner."""
    import sys

    from abr.data.scenarios import build_suite, build_training_suite
    from abr.training.pensieve_rl import save_pensieve

    cfg = Config()
    out = sys.argv[1] if len(sys.argv) > 1 else "artifacts/comyco.pt"
    train_traces = build_training_suite(cfg.seeds.train, variants=8, duration_s=240,
                                        forbidden_seeds=cfg.seeds.all_forbidden_for_training)
    val_traces = build_suite(cfg.seeds.val, duration_s=240)
    best: tuple[float, dict[str, torch.Tensor], dict[str, float]] | None = None
    for seed in (42, 123, 7):
        state, meta = train_comyco(train_traces, val_traces, cfg.ladder, seed=seed)
        print(f"[comyco] seed {seed} best_val_qoe={meta['best_val_qoe']:.3f}", flush=True)
        if best is None or meta["best_val_qoe"] > best[0]:
            best = (meta["best_val_qoe"], state, meta)
    assert best is not None
    save_pensieve(out, best[1], cfg.ladder.n_rungs, best[2])
    print(f"[comyco] SELECTED seed={int(best[2]['seed'])} val_qoe={best[0]:.3f} -> {out}", flush=True)


if __name__ == "__main__":
    main()
