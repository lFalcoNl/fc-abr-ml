"""Reward-curve figure for the trained Pensieve agent.

Two panels: the on-policy training reward (stochastic, so it is deliberately
NOT the headline) and the held-out gate score of the deterministic argmax policy
against the two reference policies. The gap between the panels is the point:
a high entropy bonus keeps the sampling policy noisy while the greedy policy it
contains is already strong.
"""

from __future__ import annotations

import argparse
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))


def read_log(path):
    with open(path) as fh:
        rows = list(csv.DictReader(fh))
    upd = np.array([int(r["update"]) for r in rows])
    rew = np.array([float(r["train_reward_per_chunk"]) for r in rows])
    ent = np.array([float(r["entropy"]) for r in rows])
    g = [(int(r["update"]), float(r["gate_agent"]), float(r["gate_bola"]),
          float(r["gate_mpc"])) for r in rows if r["gate_agent"]]
    return upd, rew, ent, np.array(g)


def smooth(x, k=51):
    if len(x) < k:
        return x
    return np.convolve(x, np.ones(k) / k, mode="valid")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", nargs="+", required=True)
    ap.add_argument("--labels", nargs="+", default=None)
    ap.add_argument("--out", default="reward_curve.png")
    args = ap.parse_args()
    labels = args.labels or [os.path.basename(p) for p in args.logs]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.2))
    colors = plt.cm.viridis(np.linspace(0.15, 0.75, len(args.logs)))

    for path, lab, c in zip(args.logs, labels, colors):
        upd, rew, ent, g = read_log(path)
        sm = smooth(rew)
        ax1.plot(upd[: len(sm)], sm, color=c, lw=1.4, label=lab)
        if len(g):
            ax2.plot(g[:, 0], g[:, 1], color=c, lw=1.3, alpha=0.85, label=lab)

    _, _, _, g0 = read_log(args.logs[0])
    if len(g0):
        ax2.axhline(g0[:, 2].mean(), color="#b03060", ls="--", lw=1.4,
                    label=f"BOLA ({g0[:, 2].mean():.2f})")
        ax2.axhline(g0[:, 3].mean(), color="#1f6f8b", ls="--", lw=1.4,
                    label=f"RobustMPC ({g0[:, 3].mean():.2f})")

    ax1.set_title("on-policy training reward (sampled actions)")
    ax1.set_xlabel("A2C update")
    ax1.set_ylabel("linear QoE per chunk")
    ax1.grid(alpha=0.25)
    ax1.legend(fontsize=8)

    ax2.set_title("held-out gate: deterministic argmax policy")
    ax2.set_xlabel("A2C update")
    ax2.set_ylabel("linear QoE per chunk")
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=8)

    fig.suptitle("Pensieve A2C training, project training-seed traces "
                 "(mu = 4.3 linear QoE)", fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(_HERE, args.out), dpi=150)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
