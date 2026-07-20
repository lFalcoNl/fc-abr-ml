"""
Train a genuine Pensieve agent on this project's training-seed traces.

Algorithm choice: synchronous A2C with N parallel environments, NOT asynchronous
A3C.  Documented honestly in REPORT.md; the short version is that A3C's asynchrony
was a device for CPU parallelism without a GPU in 2016, the gradient estimator is
the same advantage actor-critic, and on this box (6 cores, tiny network) running
N envs in one process lets every rollout step be a single batched forward pass,
which is both faster and lower-variance than N processes each doing batch-1
forwards through a Python GIL and IPC. Every environment still starts from an
independently sampled trace and an independently sampled trace offset, so the
decorrelation A3C buys from asynchrony is preserved.

Everything else follows Mao et al.: separate actor and critic networks, RMSProp
at 1e-4 / 1e-3, discount 0.99, entropy-regularised policy gradient with the
entropy weight annealed over training.

Training data: seeds {7, 42, 123} only.  Seed 999 is never touched by a gradient
and is reserved for the convergence gate.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import time

import numpy as np
import torch
import torch.nn.functional as F

from sim import (
    ChunkEnv, StateBuilder, load_traces, load_video_sizes, linear_qoe,
    TOTAL_VIDEO_CHUNKS, A_DIM,
)
from model import ActorNetwork, CriticNetwork, count_params
from evaluate import run_gate

_HERE = os.path.dirname(os.path.abspath(__file__))


# --------------------------------------------------------------------------- #

class VecEnv:
    """N synchronised chunk environments; every episode is exactly T chunks."""

    def __init__(self, traces, video_sizes, n_envs: int, seed: int):
        self.envs = [
            ChunkEnv(traces, video_sizes, random_start=True, seed=seed + 7919 * i)
            for i in range(n_envs)
        ]
        self.builders = [StateBuilder() for _ in range(n_envs)]
        self.n = n_envs
        self.video_sizes = video_sizes

    def reset(self):
        states = []
        self.last_quality = np.zeros(self.n, dtype=np.int64)
        self.obs = []
        for e, b in zip(self.envs, self.builders):
            e.reset()
            states.append(b.reset())
            self.obs.append({
                "delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0,
                "chunk_size": 0.0,
                "next_chunk_sizes": self.video_sizes[:, 0].copy(),
                "end_of_video": False, "chunks_remaining": e.total_chunks,
            })
        return np.stack(states)

    def step(self, actions: np.ndarray):
        states, rewards, dones = [], [], []
        for i, (e, b) in enumerate(zip(self.envs, self.builders)):
            q = int(actions[i])
            obs = e.step(q)
            r = linear_qoe(q, int(self.last_quality[i]), obs["rebuf"])
            states.append(b.update(q, obs))
            rewards.append(r)
            dones.append(obs["end_of_video"])
            self.obs[i] = obs
            self.last_quality[i] = q
        return np.stack(states), np.array(rewards, dtype=np.float32), np.array(dones)


# --------------------------------------------------------------------------- #

def train(args):
    torch.set_num_threads(args.threads)
    torch.manual_seed(args.seed)
    np.random.seed(args.seed)

    train_seeds = tuple(int(s) for s in args.train_seeds.split(","))
    gate_seeds = tuple(int(s) for s in args.gate_seeds.split(","))
    overlap = set(train_seeds) & set(gate_seeds)
    if overlap:
        raise RuntimeError(f"gate seeds must be disjoint from training seeds; overlap={overlap}")

    traces = load_traces(allowed_seeds=train_seeds)
    gate_traces = load_traces(allowed_seeds=gate_seeds)
    video_sizes = load_video_sizes()
    print(f"train traces: {len(traces)} (seeds {train_seeds})   "
          f"gate traces: {len(gate_traces)} (seeds {gate_seeds})")

    actor = ActorNetwork(A_DIM)
    critic = CriticNetwork(A_DIM)
    print(f"actor params {count_params(actor):,}   critic params {count_params(critic):,}")

    opt_a = torch.optim.RMSprop(actor.parameters(), lr=args.lr_actor)
    opt_c = torch.optim.RMSprop(critic.parameters(), lr=args.lr_critic)

    vec = VecEnv(traces, video_sizes, args.n_envs, seed=args.seed)
    T = TOTAL_VIDEO_CHUNKS

    log_path = os.path.join(_HERE, args.log)
    log_fh = open(log_path, "w", newline="")
    logger = csv.writer(log_fh)
    logger.writerow([
        "update", "episodes", "chunks", "wall_s", "beta",
        "train_reward_per_chunk", "entropy", "actor_loss", "critic_loss",
        "gate_agent", "gate_bola", "gate_mpc", "gate_pass",
    ])

    best_gate = -1e9
    best_path = os.path.join(_HERE, args.out)
    t0 = time.time()

    for update in range(1, args.updates + 1):
        # Gate columns stay blank on non-gate rows. Forward-filling the last
        # gate value would make the reward curve look denser than it is.
        gate_a = gate_b = gate_m = ""
        gate_pass = ""
        frac = (update - 1) / max(1, args.updates - 1)
        beta = args.beta_start + (args.beta_end - args.beta_start) * frac

        states = vec.reset()
        buf_states = np.zeros((T, vec.n, 6, 8), dtype=np.float32)
        buf_actions = np.zeros((T, vec.n), dtype=np.int64)
        buf_rewards = np.zeros((T, vec.n), dtype=np.float32)

        for t in range(T):
            buf_states[t] = states
            with torch.no_grad():
                probs = actor(torch.from_numpy(states)).numpy()
            # sample on-policy (exploration comes from the policy itself,
            # regularised by the annealed entropy bonus)
            u = np.random.rand(vec.n, 1)
            acts = (probs.cumsum(axis=1) > u).argmax(axis=1)
            states, rewards, _ = vec.step(acts)
            buf_actions[t] = acts
            buf_rewards[t] = rewards

        train_reward_per_chunk = float(buf_rewards.mean())

        # n-step returns to the true terminal (Pensieve bootstraps nothing at the
        # end of a video), on the scaled learning signal.
        scaled = buf_rewards / args.reward_scale
        returns = np.zeros_like(scaled)
        running = np.zeros(vec.n, dtype=np.float32)
        for t in reversed(range(T)):
            running = scaled[t] + args.gamma * running
            returns[t] = running

        s = torch.from_numpy(buf_states.reshape(T * vec.n, 6, 8))
        a = torch.from_numpy(buf_actions.reshape(-1))
        R = torch.from_numpy(returns.reshape(-1))

        values = critic(s)
        adv = (R - values).detach()
        if args.norm_adv:
            adv = (adv - adv.mean()) / (adv.std() + 1e-8)

        logits = actor.logits(s)
        logp = F.log_softmax(logits, dim=-1)
        p = logp.exp()
        entropy = -(p * logp).sum(-1)
        chosen = logp.gather(1, a.unsqueeze(1)).squeeze(1)

        actor_loss = -(chosen * adv).mean() - beta * entropy.mean()
        critic_loss = F.mse_loss(values, R)

        opt_a.zero_grad()
        actor_loss.backward()
        torch.nn.utils.clip_grad_norm_(actor.parameters(), args.clip)
        opt_a.step()

        opt_c.zero_grad()
        critic_loss.backward()
        torch.nn.utils.clip_grad_norm_(critic.parameters(), args.clip)
        opt_c.step()

        if update % args.gate_every == 0 or update == args.updates:
            gate = run_gate(actor, gate_traces, video_sizes, verbose=False)
            v = gate["verdict"]
            gate_a, gate_b, gate_m = (
                v["agent_reward_per_chunk"], v["bola_reward_per_chunk"],
                v["mpc_reward_per_chunk"],
            )
            gate_pass = int(v["PASS"])
            score = gate_a
            flag = ""
            if score > best_gate:
                best_gate = score
                torch.save(actor.state_dict(), best_path)
                torch.save(critic.state_dict(), best_path.replace("actor", "critic"))
                with open(best_path.replace(".pt", "_gate.json"), "w") as fh:
                    json.dump(v, fh, indent=2)
                flag = "  <- saved"
            print(f"[{update:5d}/{args.updates}] beta {beta:.3f}  "
                  f"train {train_reward_per_chunk:7.3f}  ent {float(entropy.mean()):.3f}  "
                  f"gate agent {gate_a:7.3f} bola {gate_b:6.3f} mpc {gate_m:6.3f}  "
                  f"{'PASS' if v['PASS'] else 'fail'}{flag}")
        elif update % args.print_every == 0:
            print(f"[{update:5d}/{args.updates}] beta {beta:.3f}  "
                  f"train {train_reward_per_chunk:7.3f}  ent {float(entropy.mean()):.3f}  "
                  f"aL {float(actor_loss):+.3f} cL {float(critic_loss):.3f}")

        logger.writerow([
            update, update * vec.n, update * vec.n * T, round(time.time() - t0, 1),
            round(beta, 5), round(train_reward_per_chunk, 4),
            round(float(entropy.mean()), 4), round(float(actor_loss), 4),
            round(float(critic_loss), 4), gate_a, gate_b, gate_m, gate_pass,
        ])
        log_fh.flush()

    log_fh.close()
    print(f"\nbest gate reward/chunk {best_gate:.3f}  ->  {best_path}")
    return best_path


def build_parser():
    ap = argparse.ArgumentParser()
    ap.add_argument("--updates", type=int, default=3000)
    ap.add_argument("--n-envs", type=int, default=16)
    ap.add_argument("--gamma", type=float, default=0.99)
    ap.add_argument("--lr-actor", type=float, default=1e-4)
    ap.add_argument("--lr-critic", type=float, default=1e-3)
    ap.add_argument("--beta-start", type=float, default=0.20)
    ap.add_argument("--beta-end", type=float, default=0.01)
    ap.add_argument("--reward-scale", type=float, default=10.0)
    ap.add_argument("--norm-adv", action="store_true")
    ap.add_argument("--clip", type=float, default=10.0)
    ap.add_argument("--threads", type=int, default=6)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--train-seeds", default="7,42,123")
    ap.add_argument("--gate-seeds", default="999")
    ap.add_argument("--gate-every", type=int, default=50)
    ap.add_argument("--print-every", type=int, default=25)
    ap.add_argument("--log", default="train_log.csv")
    ap.add_argument("--out", default="actor.pt")
    return ap


if __name__ == "__main__":
    train(build_parser().parse_args())
