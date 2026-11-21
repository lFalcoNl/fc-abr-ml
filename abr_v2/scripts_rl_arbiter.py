#!/usr/bin/env python3
"""Reinforcement-learning fine-tune of the competitor switch on FULL training sessions.

The imitation labels of scripts_train_arbiter.py look H segments ahead; the metric is the whole
session. This fine-tunes the switch with advantage actor-critic on the faithful QoE of complete
TRAIN sessions (reward per segment = its QoE contribution, return-to-go, a learned value baseline,
entropy bonus), starting from an imitation checkpoint. Validation QoE is measured greedily every
VAL_EVERY updates; the best validation checkpoint is kept. No test data is read.

Usage: ABR_REAL_SPLIT=expanded_norway ARBITER_EXPERTS=... ARBITER_FC=... PYTHONPATH=src \
  python scripts_rl_arbiter.py <init_arbiter.pt> <out_dir>
Env: UPDATES (600), EPISODES (6 per update), LR (1e-4), ENTROPY (0.01), VAL_EVERY (50), WORKERS (6),
     TEMP (1.0: divides the initial output layer, softening the imitation policy)
"""
from __future__ import annotations

import json
import os
import pickle
import random
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import torch
from torch import nn

from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.training import arbiter as A

if os.environ.get("ABR_REAL_SPLIT") != "expanded_norway":
    sys.exit("set ABR_REAL_SPLIT=expanded_norway")
UPDATES = int(os.environ.get("UPDATES", "600"))
EPISODES = int(os.environ.get("EPISODES", "6"))
LR = float(os.environ.get("LR", "1e-4"))
ENT = float(os.environ.get("ENTROPY", "0.01"))
VAL_EVERY = int(os.environ.get("VAL_EVERY", "50"))
_G: dict = {}


def _init():
    torch.set_num_threads(1)
    cfg = Config()
    tr, va = selected_train_val_suites(Path(".").resolve().parent)
    _G["train"] = build_suite(cfg.seeds.train, duration_s=240) + tr
    _G["val"] = build_suite(cfg.seeds.val, duration_s=240) + va
    _G["cfg"] = cfg


def _episode(args):
    blob, idx, seed = args
    net = pickle.loads(blob)
    cfg = _G["cfg"]
    rng = np.random.default_rng(seed)
    ro = A.Rollout(_G["train"][idx], cfg.ladder, SimConfig(policy=cfg.policy), A.build_experts(cfg))
    xs, acts, rews = [], [], []
    while not ro.done:
        st = ro.state()
        props = [e.decide(st) for e in ro.experts]
        x = A.arbiter_input(st, props, cfg.ladder)
        with torch.no_grad():
            p = torch.softmax(net(torch.from_numpy(x).unsqueeze(0)), dim=1)[0].numpy().astype(np.float64)
        k = int(rng.choice(len(p), p=p / p.sum()))
        rews.append(ro.step(props[k], cfg.eval.mu_primary))
        for e in ro.experts:
            A.told_played(e, props[k])
        xs.append(x)
        acts.append(k)
    return np.stack(xs), np.asarray(acts), np.asarray(rews, dtype=np.float32)


def _val_episode(args):
    blob, idx = args
    net = pickle.loads(blob)
    cfg = _G["cfg"]
    pol = A.ArbiterPolicy(net, A.build_experts(cfg), cfg.ladder)
    return linear_qoe(simulate(pol, _G["val"][idx], cfg.ladder, SimConfig(policy=cfg.policy)),
                      cfg.eval.mu_primary).qoe


def main() -> None:
    init, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    torch.manual_seed(0)
    random.seed(0)
    sd = torch.load(init)
    n_in = sd["net.0.weight"].shape[1]
    actor = A.ArbiterNet(n_in, len(A.EXPERT_NAMES))
    actor.load_state_dict(sd)
    # soften the imitation policy (near-deterministic, entropy ~0) so RL can explore around it
    temp = float(os.environ.get("TEMP", "1.0"))
    with torch.no_grad():
        last = actor.net[-1]
        last.weight /= temp
        last.bias /= temp
    critic = nn.Sequential(nn.Linear(n_in + 1, 128), nn.ReLU(), nn.Linear(128, 1))
    opt_a = torch.optim.Adam(actor.parameters(), lr=LR)
    opt_c = torch.optim.Adam(critic.parameters(), lr=1e-3)
    _init()
    n_train, n_val = len(_G["train"]), len(_G["val"])
    log = open(out / "train.log", "a")

    def say(m):
        print(m, flush=True)
        log.write(m + "\n")
        log.flush()
    say(f"[rl-arbiter] init={init} experts={A.EXPERT_NAMES} fc={os.environ.get('ARBITER_FC')} "
        f"train={n_train} val={n_val} updates={UPDATES} episodes={EPISODES} lr={LR} ent={ENT} temp={os.environ.get('TEMP', '1.0')}")
    best, hist = -1e9, []
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "6")), initializer=_init) as ex:
        for u in range(UPDATES + 1):
            if u % VAL_EVERY == 0:
                actor.eval()
                blob = pickle.dumps(actor)
                v = float(np.mean(list(ex.map(_val_episode, [(blob, i) for i in range(n_val)]))))
                hist.append({"update": u, "val_qoe": v})
                if v > best:
                    best = v
                    torch.save(actor.state_dict(), out / "best.pt")
                (out / "history.json").write_text(json.dumps(hist, indent=1))
                say(f"[rl-arbiter] update {u} val_qoe={v:.4f} best={best:.4f}")
                if u == UPDATES:
                    break
            actor.eval()
            blob = pickle.dumps(actor)
            jobs = [(blob, random.randrange(n_train), random.randrange(1 << 30)) for _ in range(EPISODES)]
            eps = list(ex.map(_episode, jobs))
            actor.train()
            X, Aidx, G = [], [], []
            for xs, acts, rews in eps:
                ret = np.cumsum(rews[::-1])[::-1].copy()          # return-to-go, gamma = 1
                tfrac = np.arange(len(rews), dtype=np.float32) / len(rews)
                X.append(np.column_stack([xs, tfrac]))
                Aidx.append(acts)
                G.append(ret)
            X = torch.from_numpy(np.concatenate(X).astype(np.float32))
            Aidx = torch.from_numpy(np.concatenate(Aidx))
            G = torch.from_numpy(np.concatenate(G).astype(np.float32))
            vpred = critic(X).squeeze(-1)
            adv = (G - vpred).detach()
            adv = (adv - adv.mean()) / (adv.std() + 1e-6)
            logits = actor(X[:, :-1])
            logp = torch.log_softmax(logits, dim=1)
            ent = -(logp.exp() * logp).sum(1).mean()
            loss_a = -(logp.gather(1, Aidx[:, None]).squeeze(1) * adv).mean() - ENT * ent
            opt_a.zero_grad()
            loss_a.backward()
            nn.utils.clip_grad_norm_(actor.parameters(), 1.0)
            opt_a.step()
            loss_c = ((vpred - G) ** 2).mean()
            opt_c.zero_grad()
            loss_c.backward()
            opt_c.step()
            if u % 10 == 0:
                say(f"[rl-arbiter] update {u} mean_return={float(G[0:1].mean()):.2f} entropy={float(ent):.3f}"
                    f" ep_qoe={np.mean([r.sum() for _, _, r in eps]) / 49:.3f}")


if __name__ == "__main__":
    main()
