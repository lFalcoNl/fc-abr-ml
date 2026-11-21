"""
Export the trained Pensieve actor to ONNX for onnxruntime-web, with a parity
check and a model card.

Opset 14 matches the project's own export (ml/train_models.py) and is inside
what onnxruntime-web 1.17.1 (the version index.html loads from jsDelivr)
supports.  Only the ACTOR is exported: the critic exists solely to train it.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess

import numpy as np
import torch

from model import ActorNetwork, count_params
from sim import (
    VIDEO_BIT_RATE_KBPS, SEGMENT_DURATION_S, BUFFER_THRESH_S, MU_REBUF,
    TOTAL_VIDEO_CHUNKS, BUFFER_NORM_FACTOR, S_INFO, S_LEN, A_DIM,
    TRAIN_SEEDS, FORBIDDEN_EVAL_SEEDS,
)

_HERE = os.path.dirname(os.path.abspath(__file__))


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def export(ckpt: str, out_onnx: str, opset: int = 14) -> dict:
    actor = ActorNetwork(A_DIM)
    actor.load_state_dict(torch.load(ckpt, map_location="cpu"))
    actor.eval()

    dummy = torch.randn(1, S_INFO, S_LEN)
    torch.onnx.export(
        actor,
        dummy,
        out_onnx,
        export_params=True,
        opset_version=opset,
        do_constant_folding=True,
        input_names=["state"],
        output_names=["actor_probs"],
        dynamic_axes={"state": {0: "batch"}, "actor_probs": {0: "batch"}},
    )

    # ---- parity: ONNX vs torch on 100 random states ---------------------- #
    import onnxruntime as ort
    sess = ort.InferenceSession(out_onnx, providers=["CPUExecutionProvider"])
    rng = np.random.RandomState(20260720)
    max_abs = 0.0
    argmax_mismatch = 0
    for _ in range(100):
        x = rng.randn(1, S_INFO, S_LEN).astype(np.float32)
        with torch.no_grad():
            t = actor(torch.from_numpy(x)).numpy()
        o = sess.run(["actor_probs"], {"state": x})[0]
        max_abs = max(max_abs, float(np.max(np.abs(t - o))))
        if int(np.argmax(t)) != int(np.argmax(o)):
            argmax_mismatch += 1

    # ...and on 100 REALISTIC states drawn from the simulator's own distribution,
    # because random gaussians do not exercise the normalisation ranges.
    from sim import ChunkEnv, StateBuilder, load_traces, load_video_sizes
    traces = load_traces(allowed_seeds=TRAIN_SEEDS)
    env = ChunkEnv(traces, load_video_sizes(), random_start=True, seed=99)
    sb = StateBuilder()
    env.reset()
    state = sb.reset()
    real_max_abs = 0.0
    real_mismatch = 0
    for i in range(100):
        x = state.reshape(1, S_INFO, S_LEN).astype(np.float32)
        with torch.no_grad():
            t = actor(torch.from_numpy(x)).numpy()
        o = sess.run(["actor_probs"], {"state": x})[0]
        real_max_abs = max(real_max_abs, float(np.max(np.abs(t - o))))
        if int(np.argmax(t)) != int(np.argmax(o)):
            real_mismatch += 1
        obs = env.step(int(np.argmax(t)))
        state = sb.update(int(np.argmax(t)), obs)
        if obs["end_of_video"]:
            env.reset()
            state = sb.reset()

    return {
        "onnx_path": out_onnx,
        "opset": opset,
        "parity_random_max_abs_diff": max_abs,
        "parity_random_argmax_mismatches": argmax_mismatch,
        "parity_sim_max_abs_diff": real_max_abs,
        "parity_sim_argmax_mismatches": real_mismatch,
        "parity_pass": bool(max_abs < 1e-5 and real_max_abs < 1e-5
                            and argmax_mismatch == 0 and real_mismatch == 0),
        "actor_params": count_params(actor),
    }


def git_rev() -> str:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=_HERE, stderr=subprocess.DEVNULL
        ).decode().strip()
    except Exception:
        return "unknown"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", default="actor.pt")
    ap.add_argument("--out", default="pensieve_actor.onnx")
    ap.add_argument("--gate", default=None, help="gate verdict json to embed")
    ap.add_argument("--train-log", default="train_log.csv")
    ap.add_argument("--card", default="pensieve_model_card.json")
    ap.add_argument("--train-args", default=None, help="json string of training hyperparams")
    args = ap.parse_args()

    res = export(args.ckpt, args.out)
    print(json.dumps(res, indent=2))

    gate = json.load(open(args.gate)) if args.gate and os.path.exists(args.gate) else None

    episodes = chunks = None
    if os.path.exists(args.train_log):
        import csv as _csv
        with open(args.train_log) as fh:
            rows = list(_csv.DictReader(fh))
        if rows:
            episodes = int(rows[-1]["episodes"])
            chunks = int(rows[-1]["chunks"])

    card = {
        "name": "pensieve_a2c_actor",
        "description": (
            "Genuine learned Pensieve agent (Mao, Netravali & Alizadeh, "
            "SIGCOMM 2017 architecture and linear-QoE reward) trained from "
            "scratch on this project's own training-seed network traces. "
            "Replaces the weights-free receding-horizon stand-in in "
            "frontend/public/abr/pensievePolicy.js as the learned baseline."
        ),
        "architecture": {
            "family": "actor-critic, separate actor and critic networks",
            "state": {
                "shape": [S_INFO, S_LEN],
                "rows": [
                    "0 last chunk bitrate / max ladder bitrate (last slot)",
                    "1 buffer level seconds / 10 (last slot)",
                    "2 past-8 chunk throughputs, MB/s",
                    "3 past-8 chunk download times, seconds / 10",
                    "4 next-chunk size per rung, MB (first A_DIM slots)",
                    "5 chunks remaining / chunk cap (last slot)",
                ],
            },
            "trunk": (
                "FC(128) on rows 0,1,5; Conv1d(1->128, kernel 4) on rows 2,3,4; "
                "concat -> FC(128); all ReLU"
            ),
            "actor_head": f"FC({A_DIM}) + softmax",
            "critic_head": "FC(1) linear (training only, not exported)",
            "actor_params": res["actor_params"],
            "action_space_kbps": VIDEO_BIT_RATE_KBPS,
        },
        "reward": {
            "form": "q(R_n) - mu * rebuf_n - |q(R_n) - q(R_{n-1})|",
            "q": "R in Mb/s (Pensieve linear QoE)",
            "mu_rebuffer": MU_REBUF,
        },
        "environment": {
            "simulator": "_work/scopus/pensieve/sim.py",
            "segment_duration_s": SEGMENT_DURATION_S,
            "buffer_cap_s": BUFFER_THRESH_S,
            "chunks_per_episode": TOTAL_VIDEO_CHUNKS,
            "chunk_sizes": "real encoded byte sizes of backend/hls/v0..v7 segments",
            "throughput": (
                "10 project network profiles, effective goodput mapping ported "
                "from frontend/public/js/network/deterministicLoader.js"
            ),
        },
        "training": {
            "algorithm": "synchronous A2C (advantage actor-critic), N parallel envs",
            "why_not_a3c": (
                "same advantage-actor-critic gradient; asynchrony in A3C exists to "
                "decorrelate CPU rollouts, which independent per-env trace and "
                "offset sampling already provides, while a synchronous batch gives "
                "one batched forward per step and lower gradient variance"
            ),
            "discount": 0.99,
            "optimizer": (
                "RMSProp. Critic 1e-3 as in Pensieve; actor 3e-4, i.e. 3x Pensieve's "
                "1e-4, selected in the pilot sweep. Authoritative values are in "
                "training.hyperparameters."
            ),
            "entropy": "entropy-regularised policy gradient, weight annealed linearly",
            "training_seeds": list(TRAIN_SEEDS[:3]),
            "gate_seed_held_out": [TRAIN_SEEDS[3]],
            "forbidden_evaluation_seeds": list(FORBIDDEN_EVAL_SEEDS),
            "episodes": episodes,
            "chunks_seen": chunks,
            "hyperparameters": json.loads(args.train_args) if args.train_args else None,
            "seed_selection": (
                "Three independent training seeds (0, 1, 2) were run with this exact "
                "configuration; all three cleared the convergence gate against every "
                "baseline variant. The delivered checkpoint is the best of the three, "
                "so the headline figure is a best-of-3 and not a single pre-registered "
                "run. Per-seed gate verdicts are in final/s{0,1,2}_gate_final.json."
            ),
        },
        "deviations_from_pensieve": {
            "note": (
                "This is NOT Mao et al.'s released network. No Pensieve weights were "
                "used or consulted; only the published architecture, state "
                "representation, reward and training procedure. Report these in any "
                "paper that cites this model as a learned baseline."
            ),
            "algorithmic": [
                "synchronous A2C with 16 in-process envs, not asynchronous A3C "
                "(same advantage-actor-critic gradient estimator)",
                "per-batch advantage normalisation, which is NOT in the published "
                "algorithm; added because per-chunk reward differs by two orders of "
                "magnitude between easy and hard traces",
                "reward scaled by 1/10 for the learning signal only; a positive affine "
                "scaling does not move the optimum and all reported numbers are unscaled",
                "linear entropy anneal 0.5 -> 0.02 rather than Pensieve's stepped schedule",
            ],
            "environment": [
                "8-rung ladder to 16 Mb/s; Pensieve ships 6 rungs to 4.3 Mb/s",
                "consequently mu = 4.3 carries different relative weight: Pensieve's top "
                "quality term roughly equals mu, here it is 3.7x mu, so the same mu "
                "penalises rebuffering less. Absolute rewards are NOT comparable to "
                "values printed in the Pensieve paper",
                "15 s buffer cap (project ceiling); Pensieve uses 60 s",
                "30-chunk episodes matching the 120 s evaluation window; Pensieve ~49",
                "30 training traces from the project's 10 synthetic profiles; Pensieve "
                "used ~100 real FCC/Norway traces. No generalisation claim to real "
                "networks is made from this training corpus",
            ],
            "evaluation": [
                "the gate certifies competence, not generalisation: the project's trace "
                "generator is phase-scripted, so the held-out seed is structurally a "
                "near-replicate of the training seeds",
                "checkpoint selection used the held-out seed at offset 0, so the headline "
                "gate is reported on unseen start offsets and the selection episodes are "
                "reported separately",
                "the agent trained on these trace profiles and the heuristic baselines did "
                "not; this asymmetry is inherent to learned-vs-heuristic comparisons and is "
                "why both baselines were additionally tuned in the agent's disfavour",
            ],
        },
        "convergence_gate": gate,
        "artifacts": {
            "onnx": {
                "file": os.path.basename(args.out),
                "sha256": sha256_file(args.out),
                "opset": res["opset"],
                "input": {"name": "state", "shape": [1, S_INFO, S_LEN], "dtype": "float32"},
                "output": {"name": "actor_probs", "shape": [1, A_DIM], "dtype": "float32"},
            },
            "torch_checkpoint": {
                "file": os.path.basename(args.ckpt),
                "sha256": sha256_file(args.ckpt),
            },
        },
        "onnx_parity": {
            "random_states": 100,
            "max_abs_diff": res["parity_random_max_abs_diff"],
            "argmax_mismatches": res["parity_random_argmax_mismatches"],
            "simulator_states": 100,
            "sim_max_abs_diff": res["parity_sim_max_abs_diff"],
            "sim_argmax_mismatches": res["parity_sim_argmax_mismatches"],
            "tolerance": 1e-5,
            "pass": res["parity_pass"],
        },
        "normalization_constants": {
            "max_bitrate_kbps": max(VIDEO_BIT_RATE_KBPS),
            "buffer_norm_factor_s": BUFFER_NORM_FACTOR,
            "throughput_unit": "megabyte per second (chunk bytes / 1000 / delay ms)",
            "download_time_unit": "seconds / 10",
            "chunk_size_unit": "megabyte",
            "chunks_remaining_cap": TOTAL_VIDEO_CHUNKS,
        },
        "information_tier": (
            "buffer + observed throughput history + bitrate ladder + chunk sizes "
            "ONLY. No rtt / queue / jitter / loss telemetry, matching Pensieve's "
            "published agent and keeping the comparison against the project's "
            "telemetry-fed controller honest."
        ),
        "git_rev": git_rev(),
    }

    with open(args.card, "w") as fh:
        json.dump(card, fh, indent=2)
    print(f"\nwrote {args.card}")
    print(f"onnx sha256 {card['artifacts']['onnx']['sha256']}")
    print(f"ckpt sha256 {card['artifacts']['torch_checkpoint']['sha256']}")


if __name__ == "__main__":
    main()
