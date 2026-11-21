#!/usr/bin/env python3
"""v7: DAgger from the v6 weights, selected on validation.

v6 was trained by behaviour cloning on teacher and certificate-greedy rollouts. On its own
trajectory it agrees with the teacher 64.5 percent of the time against 92 percent on the
cloning data, and the disagreement is concentrated where the buffer is full: it drops
below the top certified rung for no reason, and on calm links loses to its own ablation.
See src/abr/training/dagger.py.

Each round rolls out the DEPLOYED controller (the v6 decision knobs, bound_mode "own") on
the training traces, labels every visited state with the teacher, aggregates, and
fine-tunes from the previous round's weights. Round 0 is v6 itself and stays a candidate,
so the selected model cannot be worse than v6 on validation. Held-out data is not read.

The teacher's horizon is an argument. Measured on validation, the 5-segment teacher the
controller was trained on scores 4.549 on the real windows, BELOW Pensieve's 4.564, so a
perfect imitation of it could at best tie; at 10 segments it reaches 4.705 and at 15,
4.763. Five segments is 20 seconds, too short to see a Norway fade early enough to bank
buffer, which is the stall failure seen against Pensieve. The horizon is chosen between
runs on validation, never on held-out data.

Usage: PYTHONPATH=src ../.venv-ml/bin/python scripts_train_v7.py artifacts/v7 [rounds] [epochs] [teacher_horizon]
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import time
from dataclasses import replace
from pathlib import Path

import torch

from abr.config import Config
from abr.data.real_traces import selected_train_val_suites as train_val_suites
from abr.data.scenarios import build_suite, build_training_suite
from abr.eval.metrics import aggregate_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.model.network import ABRNetwork
from abr.model.persistence import load_meta, load_network, save_checkpoint
from abr.policy.neural import NeuralPolicy
from abr.training.dagger import build_dataset_parallel, collect_on_policy
from abr.training.teacher import TeacherConfig
from abr.training.dataset import Dataset, build_dataset
from abr.training.loop import train
from abr.training.select import best_delta, best_max_up, best_resid_window


def val_qoe(net, val, cfg, pol) -> float:
    sessions = [simulate(NeuralPolicy(net, cfg.ladder, pol, "v"), t, cfg.ladder,
                         SimConfig(policy=pol)) for t in val]
    return aggregate_qoe(sessions, cfg.eval.mu_primary)


def main() -> None:
    art = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v7")
    rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    epochs = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    horizon = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    workers = int(os.environ.get("DAGGER_WORKERS", "5"))
    tcfg = TeacherConfig(horizon=horizon)
    art.mkdir(parents=True, exist_ok=True)
    repo = Path(__file__).resolve().parent.parent
    cfg = Config()
    # DAGGER_INIT: the checkpoint directory to start from (v11 starts from v8). DAGGER_SEED:
    # the fine-tuning seed (v11 is multi-seed). Defaults reproduce the committed v7/v8 runs.
    src = Path(os.environ.get("DAGGER_INIT", "artifacts/v6"))
    train_seed = int(os.environ.get("DAGGER_SEED", "123"))
    meta6 = load_meta(src / "model.pt")
    net = load_network(src / "model.pt")
    # COLD_START=1: the model also takes the first decision, and training samples are taken
    # there, so the startup choice is learned from the startup-pricing teacher (v8).
    cold = os.environ.get("COLD_START") == "1"
    pol = replace(cfg.policy, stall_veto_threshold=float(meta6["stall_veto_threshold"]),
                  max_up=int(meta6["max_up"]), delta=float(meta6["delta"]),
                  resid_window=int(meta6["resid_window"]), bound_mode="own",
                  cold_start_model=cold)
    data_pol = replace(cfg.policy, cold_start_model=cold)

    synth = build_training_suite(cfg.seeds.train, variants=4, duration_s=240,
                                 forbidden_seeds=cfg.seeds.all_forbidden_for_training)
    real, real_val = train_val_suites(repo)
    val = build_suite(cfg.seeds.val, duration_s=240) + real_val
    # DAGGER_SMOKE_TRACES=N trims every suite to N traces, for the end-to-end regression test
    # that runs two full rounds in under a few minutes. Never set for a real run.
    smoke = int(os.environ.get("DAGGER_SMOKE_TRACES", "0"))
    if smoke:
        synth, real, val = synth[:smoke], real[:smoke], val[:smoke]
    t0 = time.time()
    data = build_dataset_parallel(synth + real, cfg.ladder, data_pol, cfg.features, tcfg,
                                  predictor_dims=cfg.model.predictor_dims, workers=workers)
    val_ds = build_dataset_parallel(val, cfg.ladder, data_pol, cfg.features, tcfg,
                                    behaviors=("teacher",), predictor_dims=cfg.model.predictor_dims,
                                    workers=workers)
    print(f"[v7] teacher horizon {horizon}, {workers} workers, init {src}, seed {train_seed}, "
          f"real split {os.environ.get('ABR_REAL_SPLIT', 'original')}: {len(real)} train / "
          f"{len(real_val)} val real windows", flush=True)
    print(f"[v7] base data {len(data)} train / {len(val_ds)} val ({time.time()-t0:.0f}s)", flush=True)

    best = {"round": 0, "val_qoe": val_qoe(net, val, cfg, pol),
            "state_dict": {k: v.clone() for k, v in net.state_dict().items()},
            "veto": pol.stall_veto_threshold}
    print(f"[v7] round 0 ({src.name} as is) val_qoe={best['val_qoe']:.3f}", flush=True)
    history = [{"round": 0, "val_qoe": best["val_qoe"], "dataset": len(data)}]
    cur_sd = best["state_dict"]
    cur_pol = pol
    for r in range(1, rounds + 1):
        t1 = time.time()
        on = collect_on_policy(synth + real, cur_sd, cfg.model,
                               net.n_features, net.n_rungs, cfg.ladder, cur_pol, cfg.features,
                               tcfg=tcfg, predictor_dims=cfg.model.predictor_dims, workers=workers)
        data = Dataset.concat([data, on])
        print(f"[v7] round {r}: +{len(on)} on-policy states -> {len(data)} "
              f"({time.time()-t1:.0f}s)", flush=True)
        # NOT `tcfg`: that name holds the TEACHER config and is read again by the next round's
        # collect_on_policy. Reusing it here passed a TrainConfig to the teacher from round 2
        # on, which crashed the first H=10 run with "'TrainConfig' has no attribute 'horizon'".
        train_cfg = replace(cfg.train, epochs=epochs, lr=2.5e-4, predictor_coef=0.9, seed=train_seed)
        res = train([], val, train_cfg, cfg.model, cfg.ladder, cur_pol, mu=cfg.eval.mu_primary,
                    train_ds=data, val_ds=val_ds, init_state_dict=cur_sd)
        cur_sd = res.state_dict
        cur_pol = replace(cur_pol, stall_veto_threshold=res.stall_veto_threshold)
        rnet = ABRNetwork(res.model_cfg, res.n_features, res.n_rungs)
        rnet.load_state_dict(cur_sd)
        q = val_qoe(rnet, val, cfg, cur_pol)
        history.append({"round": r, "val_qoe": q, "dataset": len(data),
                        "veto": res.stall_veto_threshold, "best_epoch": res.best_epoch})
        print(f"[v7] round {r} val_qoe={q:.3f} veto={res.stall_veto_threshold:.2f} "
              f"(round time {time.time()-t1:.0f}s)", flush=True)
        if q > best["val_qoe"] + 1e-9:
            best = {"round": r, "val_qoe": q, "state_dict": cur_sd, "veto": res.stall_veto_threshold}

    print(f"[v7] SELECTED round {best['round']} val_qoe={best['val_qoe']:.3f}", flush=True)
    fnet = ABRNetwork(cfg.model, net.n_features, net.n_rungs)
    fnet.load_state_dict(best["state_dict"])
    sp = replace(pol, stall_veto_threshold=best["veto"])
    max_up, mu_q = best_max_up(fnet, val, cfg.ladder, sp, cfg.eval.mu_primary)
    delta, d_q = best_delta(fnet, val, cfg.ladder, replace(sp, max_up=max_up), cfg.eval.mu_primary)
    rw, rw_q = best_resid_window(fnet, val, cfg.ladder, replace(sp, max_up=max_up, delta=delta),
                                 cfg.eval.mu_primary)
    meta = {"parent": src.name, "method": "DAgger fine-tune", "train_seed": train_seed,
            "real_split": os.environ.get("ABR_REAL_SPLIT", "original"), "teacher_horizon": horizon, "selected_round": best["round"],
            "rounds": rounds, "epochs_per_round": epochs, "history": history,
            "best_val_qoe": best["val_qoe"], "stall_veto_threshold": best["veto"],
            "max_up": max_up, "max_up_val_qoe": mu_q, "delta": delta, "delta_val_qoe": d_q,
            "resid_window": rw, "resid_window_val_qoe": rw_q, "bound_mode": "own",
            "cold_start_model": cold,
            "predictor_coef": 0.9, "quantile_target": "horizon_minimum"}
    save_checkpoint(art / "model.pt", best["state_dict"], cfg.model, net.n_features,
                    net.n_rungs, meta=meta)
    (art / "train_meta.json").write_text(json.dumps(meta, indent=2, default=str))
    for f in ("pensieve.pt", "comyco.pt"):
        shutil.copy(src / f, art / f)   # baselines unchanged, byte for byte
    print(f"[v7] saved: round {best['round']} max_up={max_up} delta={delta} resid_window={rw} "
          f"total {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
