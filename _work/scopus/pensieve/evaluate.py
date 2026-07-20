"""
Deterministic evaluation of a trained actor against the in-sim reference policies.

This module implements the CONVERGENCE GATE.  The gate is the integrity control
on the whole Ф1 deliverable: an undertrained Pensieve would be a straw man, so
the agent is only accepted if, on episodes never used for gradient updates, it
beats both BOLA and RobustMPC at Pensieve's own linear QoE (mu = 4.3).
"""

from __future__ import annotations

import numpy as np
import torch

from sim import (
    ChunkEnv, Trace, run_episode, load_traces, load_video_sizes,
    VIDEO_BIT_RATE_KBPS,
)
from baselines_sim import BolaSim, RobustMpcSim


class TorchActorPolicy:
    """Wraps an ActorNetwork in the sim's policy calling convention."""

    def __init__(self, actor, deterministic: bool = True, rng: np.random.RandomState | None = None):
        self.actor = actor
        self.deterministic = deterministic
        self.rng = rng or np.random.RandomState(0)

    def reset(self):
        pass

    def __call__(self, state, obs, last_quality: int) -> int:
        with torch.no_grad():
            x = torch.from_numpy(state).unsqueeze(0)
            probs = self.actor(x).numpy()[0]
        if self.deterministic:
            return int(np.argmax(probs))
        probs = probs / probs.sum()
        return int(self.rng.choice(len(probs), p=probs))


def evaluate_policy(env: ChunkEnv, policy, trace_indices) -> dict:
    """Deterministic sweep: every trace played from t = 0, as the runner plays it."""
    per_trace = []
    for i in trace_indices:
        r = run_episode(env, policy, i, start_ptr=0)
        r["trace"] = f"{env.traces[i].name}_seed{env.traces[i].seed}"
        per_trace.append(r)
    return {
        "mean_reward_per_chunk": float(np.mean([r["reward_per_chunk"] for r in per_trace])),
        "mean_reward_total": float(np.mean([r["reward_total"] for r in per_trace])),
        "mean_rebuf_s": float(np.mean([r["rebuf_s"] for r in per_trace])),
        "mean_bitrate_mbps": float(np.mean([r["mean_bitrate_mbps"] for r in per_trace])),
        "mean_switches": float(np.mean([r["switches"] for r in per_trace])),
        "per_trace": per_trace,
    }


def run_gate(actor, traces, video_sizes, trace_indices=None, verbose: bool = True) -> dict:
    """Agent vs BOLA vs RobustMPC on held-out episodes.  Returns the gate verdict."""
    env = ChunkEnv(traces, video_sizes, random_start=False, seed=1234)
    if trace_indices is None:
        trace_indices = list(range(len(traces)))

    actor.eval()
    results = {
        "pensieve": evaluate_policy(env, TorchActorPolicy(actor, True), trace_indices),
        "bola": evaluate_policy(env, BolaSim(), trace_indices),
        "robust_mpc": evaluate_policy(env, RobustMpcSim(video_sizes), trace_indices),
    }

    a = results["pensieve"]["mean_reward_per_chunk"]
    b = results["bola"]["mean_reward_per_chunk"]
    m = results["robust_mpc"]["mean_reward_per_chunk"]

    # Per-episode win counts: a mean can be carried by one easy trace, so the
    # gate also records how often the agent wins head to head.
    pa = [r["reward_per_chunk"] for r in results["pensieve"]["per_trace"]]
    pb = [r["reward_per_chunk"] for r in results["bola"]["per_trace"]]
    pm = [r["reward_per_chunk"] for r in results["robust_mpc"]["per_trace"]]
    wins_bola = int(sum(1 for x, y in zip(pa, pb) if x > y))
    wins_mpc = int(sum(1 for x, y in zip(pa, pm) if x > y))

    verdict = {
        "agent_reward_per_chunk": a,
        "bola_reward_per_chunk": b,
        "mpc_reward_per_chunk": m,
        "margin_vs_bola_pct": 100.0 * (a - b) / abs(b) if b else float("nan"),
        "margin_vs_mpc_pct": 100.0 * (a - m) / abs(m) if m else float("nan"),
        "episodes": len(trace_indices),
        "wins_vs_bola": wins_bola,
        "wins_vs_mpc": wins_mpc,
        "beats_bola": a > b,
        "beats_mpc": a > m,
        "PASS": bool(a > b and a > m),
    }

    if verbose:
        print(f"\n{'policy':<14}{'reward/chunk':>14}{'rebuf s':>10}"
              f"{'Mb/s':>9}{'switches':>10}")
        for k in ("pensieve", "bola", "robust_mpc"):
            r = results[k]
            print(f"{k:<14}{r['mean_reward_per_chunk']:>14.3f}{r['mean_rebuf_s']:>10.2f}"
                  f"{r['mean_bitrate_mbps']:>9.2f}{r['mean_switches']:>10.1f}")
        print(f"\nagent vs BOLA  {verdict['margin_vs_bola_pct']:+.1f}%  "
              f"(wins {wins_bola}/{len(trace_indices)})")
        print(f"agent vs MPC   {verdict['margin_vs_mpc_pct']:+.1f}%  "
              f"(wins {wins_mpc}/{len(trace_indices)})")
        print(f"GATE: {'PASS' if verdict['PASS'] else 'FAIL'}")

    actor.train()
    return {"verdict": verdict, "results": results}


def per_trace_table(gate: dict) -> str:
    """Readable per-trace breakdown, so no single easy trace can hide a loss."""
    rows = gate["results"]["pensieve"]["per_trace"]
    lines = [f"{'trace':<38}{'agent':>9}{'BOLA':>9}{'MPC':>9}{'best':>10}"]
    for i, r in enumerate(rows):
        a = r["reward_per_chunk"]
        b = gate["results"]["bola"]["per_trace"][i]["reward_per_chunk"]
        m = gate["results"]["robust_mpc"]["per_trace"][i]["reward_per_chunk"]
        best = "agent" if a >= max(b, m) else ("BOLA" if b >= m else "MPC")
        lines.append(f"{r['trace']:<38}{a:>9.2f}{b:>9.2f}{m:>9.2f}{best:>10}")
    return "\n".join(lines)


if __name__ == "__main__":
    import argparse, json, os
    from model import ActorNetwork

    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", default="actor.pt")
    ap.add_argument("--trace-root", default=None)
    ap.add_argument("--seeds", default="999", help="comma seeds to evaluate on")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    seeds = tuple(int(s) for s in args.seeds.split(","))
    traces = load_traces(allowed_seeds=seeds) if args.trace_root is None \
        else load_traces(args.trace_root, allowed_seeds=seeds)
    vs = load_video_sizes()
    actor = ActorNetwork()
    actor.load_state_dict(torch.load(args.ckpt, map_location="cpu"))
    gate = run_gate(actor, traces, vs)
    print()
    print(per_trace_table(gate))
    if args.out:
        with open(args.out, "w") as fh:
            json.dump(gate["verdict"], fh, indent=2)
