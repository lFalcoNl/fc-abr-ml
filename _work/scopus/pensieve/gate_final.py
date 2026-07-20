"""
FINAL convergence gate.

Protocol, and why it is shaped this way
--------------------------------------
Checkpoint selection during training used the seed-999 traces played from t = 0.
Reporting the same episodes as the gate would be selecting and grading on the
same data, so the final gate separates the two:

  SELECTION episodes   seed 999, start offset 0      (10 episodes) - disclosed,
                       not the headline, because the checkpoint was chosen on them
  UNSEEN episodes      seed 999, start offsets 17/41/73/101 (40 episodes) -
                       different phase alignments of the same profiles, never used
                       for selection and never used for a gradient update.
                       THIS IS THE HEADLINE GATE.

All three policies play byte-identical episodes. Paired Wilcoxon over the unseen
episodes reports whether the agent's margin is a real ordering or noise.

Honest limitation, stated up front: the project's trace generator is phase
scripted, so seed 999 is structurally a near-replicate of the training seeds
rather than a novel network. This gate therefore certifies "the agent is trained
to competence and is not a straw man" - which is exactly what it is for - and
does NOT certify generalisation to unseen network conditions. The evaluation
seeds that would test that are forbidden here by design.
"""

from __future__ import annotations

import argparse
import json
import os

import numpy as np
import torch
from scipy.stats import wilcoxon

from sim import ChunkEnv, run_episode, load_traces, load_video_sizes
from baselines_sim import BolaSim, RobustMpcSim
from evaluate import TorchActorPolicy
from model import ActorNetwork

_HERE = os.path.dirname(os.path.abspath(__file__))

DIFFICULTY = {
    "stable_wifi_easy": "easy", "office_wifi_easy": "easy",
    "fake_recovery_mobile": "medium", "wifi_roam_congested_ap": "medium",
    "lte_5g_handover": "medium", "home_evening_mild_congestion": "medium",
    "stadium_congestion_collapse": "hard", "starlink_obstruction_cluster": "hard",
    "dsl_crosstalk_retrain": "hard", "train_tunnel_fades": "hard",
}

SELECTION_OFFSETS = [0]
UNSEEN_OFFSETS = [17, 41, 73, 101]


def sweep(env, policies: dict, offsets) -> dict:
    """Run every policy over every (trace, offset) cell. Returns per-cell records."""
    out = {name: [] for name in policies}
    for name, pol in policies.items():
        for i, tr in enumerate(env.traces):
            for off in offsets:
                r = run_episode(env, pol, i, start_ptr=off)
                out[name].append({
                    "trace": tr.name,
                    "seed": tr.seed,
                    "offset": off,
                    "difficulty": DIFFICULTY.get(tr.name, "?"),
                    "reward_per_chunk": r["reward_per_chunk"],
                    "rebuf_s": r["rebuf_s"],
                    "mean_bitrate_mbps": r["mean_bitrate_mbps"],
                    "switches": r["switches"],
                    "actions": r["actions"],
                })
    return out


def rung_usage(records) -> list:
    """Share of chunks served at each ladder rung.

    Degeneracy check: a policy that collapsed onto one or two rungs would post a
    respectable mean on some traces while being useless as a baseline, and the
    aggregate reward alone would not reveal it.
    """
    from sim import A_DIM
    counts = np.zeros(A_DIM)
    for r in records:
        for a in r["actions"]:
            counts[a] += 1
    total = counts.sum()
    return [round(float(c / total), 4) for c in counts] if total else [0.0] * A_DIM


def agg(records) -> dict:
    return {
        "reward_per_chunk": float(np.mean([r["reward_per_chunk"] for r in records])),
        "rebuf_s": float(np.mean([r["rebuf_s"] for r in records])),
        "mean_bitrate_mbps": float(np.mean([r["mean_bitrate_mbps"] for r in records])),
        "switches": float(np.mean([r["switches"] for r in records])),
        "n": len(records),
    }


def compare(a_recs, b_recs, label: str) -> dict:
    a = np.array([r["reward_per_chunk"] for r in a_recs])
    b = np.array([r["reward_per_chunk"] for r in b_recs])
    wins = int((a > b).sum())
    d = a - b
    if np.allclose(d, 0):
        p = 1.0
    else:
        p = float(wilcoxon(a, b, zero_method="zsplit").pvalue)
    return {
        "vs": label,
        "agent_mean": float(a.mean()),
        "baseline_mean": float(b.mean()),
        "abs_margin": float(a.mean() - b.mean()),
        "pct_margin": float(100.0 * (a.mean() - b.mean()) / abs(b.mean())) if b.mean() else float("nan"),
        "wins": wins,
        "n": len(a),
        "wilcoxon_p": p,
        "beats": bool(a.mean() > b.mean()),
    }


def by_difficulty(recs) -> dict:
    out = {}
    for tier in ("easy", "medium", "hard"):
        sel = [r for r in recs if r["difficulty"] == tier]
        if sel:
            out[tier] = float(np.mean([r["reward_per_chunk"] for r in sel]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", default="actor.pt")
    ap.add_argument("--gate-seeds", default="999")
    ap.add_argument("--out", default="gate_final.json")
    args = ap.parse_args()

    seeds = tuple(int(s) for s in args.gate_seeds.split(","))
    traces = load_traces(allowed_seeds=seeds)
    vs = load_video_sizes()
    env = ChunkEnv(traces, vs, random_start=False, seed=4242)

    actor = ActorNetwork()
    actor.load_state_dict(torch.load(args.ckpt, map_location="cpu"))
    actor.eval()

    # Both reference policies are entered TWICE: once at the configuration a
    # reviewer would expect (the project's own browser BOLA anchor; RobustMPC's
    # published 5-chunk horizon) and once at the configuration that is best for
    # them in this simulator. Baselines are tuned in the agent's DISFAVOUR on
    # purpose: a margin that only survives against a badly parameterised
    # heuristic is not a margin. The gate verdict is taken against the strongest
    # of the four.
    policies = {
        "pensieve_trained": TorchActorPolicy(actor, deterministic=True),
        "bola_bufhigh12": BolaSim(buf_high_s=12.0),   # project's bolaPolicy.js setting
        "bola_bufhigh15": BolaSim(buf_high_s=15.0),   # best-tuned in this simulator
        "robust_mpc_h5": RobustMpcSim(vs, horizon=5),  # Yin et al. published horizon
        "robust_mpc_h3": RobustMpcSim(vs, horizon=3),  # best-tuned in this simulator
    }
    baseline_names = [k for k in policies if k != "pensieve_trained"]

    report = {"checkpoint": os.path.basename(args.ckpt), "gate_seeds": list(seeds)}

    for tag, offsets in (("selection", SELECTION_OFFSETS), ("unseen", UNSEEN_OFFSETS)):
        recs = sweep(env, policies, offsets)
        block = {
            "offsets": offsets,
            "aggregate": {k: agg(v) for k, v in recs.items()},
            "by_difficulty": {k: by_difficulty(v) for k, v in recs.items()},
            "comparisons": [
                compare(recs["pensieve_trained"], recs[b], b) for b in baseline_names
            ],
        }
        strongest = max(baseline_names,
                        key=lambda b: block["aggregate"][b]["reward_per_chunk"])
        block["strongest_baseline"] = strongest
        block["PASS"] = bool(all(c["beats"] for c in block["comparisons"]))
        block["rung_usage"] = {k: rung_usage(v) for k, v in recs.items()}
        block["distinct_rungs_used"] = {
            k: int(sum(1 for s in u if s > 0.01))
            for k, u in block["rung_usage"].items()
        }
        report[tag] = block

        print(f"\n===== {tag.upper()} episodes (offsets {offsets}) =====")
        print(f"{'policy':<20}{'reward/chunk':>13}{'rebuf s':>10}{'Mb/s':>8}{'sw':>7}{'n':>5}")
        for k, v in block["aggregate"].items():
            print(f"{k:<20}{v['reward_per_chunk']:>13.3f}{v['rebuf_s']:>10.2f}"
                  f"{v['mean_bitrate_mbps']:>8.2f}{v['switches']:>7.1f}{v['n']:>5}")
        for c in block["comparisons"]:
            print(f"  vs {c['vs']:<16} {c['abs_margin']:+.3f} ({c['pct_margin']:+.1f}%)  "
                  f"wins {c['wins']}/{c['n']}  wilcoxon p={c['wilcoxon_p']:.2e}")
        print(f"  strongest baseline:    {strongest} "
              f"({block['aggregate'][strongest]['reward_per_chunk']:.3f})")
        print(f"  by difficulty (agent): {block['by_difficulty']['pensieve_trained']}")
        print(f"  by difficulty ({strongest}): {block['by_difficulty'][strongest]}")
        print(f"  rung usage (agent):    {block['rung_usage']['pensieve_trained']}  "
              f"-> {block['distinct_rungs_used']['pensieve_trained']}/8 rungs used")
        print(f"  {tag} GATE: {'PASS' if block['PASS'] else 'FAIL'}")

        if tag == "unseen":
            print(f"\n{'trace':<32}{'agent':>8}{'BOLA12':>8}{'BOLA15':>8}"
                  f"{'MPC5':>8}{'MPC3':>8}{'winner':>9}")
            names = sorted({r["trace"] for r in recs["pensieve_trained"]},
                           key=lambda n: (DIFFICULTY.get(n, "?"), n))
            per_trace = {}
            for n in names:
                vals = {k: float(np.mean([r["reward_per_chunk"]
                                          for r in recs[k] if r["trace"] == n]))
                        for k in policies}
                w = max(vals, key=vals.get)
                per_trace[n] = {**vals, "winner": w, "difficulty": DIFFICULTY.get(n, "?")}
                print(f"{n:<32}{vals['pensieve_trained']:>8.2f}"
                      f"{vals['bola_bufhigh12']:>8.2f}{vals['bola_bufhigh15']:>8.2f}"
                      f"{vals['robust_mpc_h5']:>8.2f}{vals['robust_mpc_h3']:>8.2f}"
                      f"{('agent' if w == 'pensieve_trained' else w):>9}")
            block["per_trace"] = per_trace
            block["traces_won_by_agent"] = sum(
                1 for v in per_trace.values() if v["winner"] == "pensieve_trained")

    report["HEADLINE_PASS"] = report["unseen"]["PASS"]
    with open(args.out, "w") as fh:
        json.dump(report, fh, indent=2)
    print(f"\nHEADLINE GATE (unseen offsets): "
          f"{'PASS' if report['HEADLINE_PASS'] else 'FAIL'}   -> {args.out}")


if __name__ == "__main__":
    main()
