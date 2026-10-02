#!/usr/bin/env python3
"""Next iteration: validation finally contains the regime the deployment contains.

What v4 already carries, so this does not repeat it: real VBR sizes in both the
certificate and the simulator, the next-segment size and nominal-ratio inputs
(34 features), the quantile head trained on the horizon minimum at weight 0.9,
the teacher planning with a beam, and training traces mixing the synthetic
generator with real recordings.

What is new here, and why. Pensieve and the Comyco-style learner are each
trained from three seeds with the best selected on validation. The controller
was trained from one. That asymmetry runs AGAINST us, since a single draw is
worse in expectation than the best of three, but it is still an asymmetry and a
reviewer is entitled to see the same protocol applied to every learned model.
This trains the controller from the same three seeds and selects on the same
validation suite.

The split is the fixed 106 training / 43 evaluation recordings produced by
data/real_traces.split_by_recording, which is process-stable, so this run is
comparable to v4 episode for episode.

Usage:
    cd abr_v2
    PYTHONPATH=src ../.venv-ml/bin/python scripts_train_v6.py artifacts/v6 [epochs]

Typical: 60 epochs, about 70 minutes per seed on this host when it has the
machine to itself, roughly three times that with the baseline retrains running
alongside.
"""
from __future__ import annotations

import json
import sys
import time
from dataclasses import replace
from pathlib import Path

import torch

from abr.config import Config
from abr.data.real_traces import train_val_suites
from abr.data.scenarios import build_suite, build_training_suite
from abr.model.network import ABRNetwork
from abr.model.persistence import save_checkpoint
from abr.training.dataset import build_dataset
from abr.training.loop import train
from abr.training.select import best_delta, best_max_up, best_resid_window

SEEDS = (7, 42, 123)


def main() -> None:
    """Train from each seed, select on validation, sweep the decision knobs, save."""
    art = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v6")
    epochs = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    art.mkdir(parents=True, exist_ok=True)
    repo = Path(__file__).resolve().parent.parent
    cfg = Config()

    synth = build_training_suite(cfg.seeds.train, variants=4, duration_s=240,
                                 forbidden_seeds=cfg.seeds.all_forbidden_for_training)
    # Validation now carries real traces too, carved from the TRAINING recordings so
    # the held-out split is untouched. v5's residual-window sweep returned its default
    # because the synthetic validation suite never drops below the lowest rung (0.0 % of
    # the time) while the Norway recordings spend 8.3 % there: the knob could not be
    # selected because validation could not see the problem it exists to fix.
    real, real_val = train_val_suites(repo)
    val_traces = build_suite(cfg.seeds.val, duration_s=240) + real_val
    print(f"[v6] train {len(synth)} synthetic + {len(real)} real; "
          f"val {len(val_traces)} ({len(real_val)} of them real)", flush=True)

    t0 = time.time()
    train_ds = build_dataset(synth + real, cfg.ladder, cfg.policy, cfg.features,
                             predictor_dims=cfg.model.predictor_dims)
    val_ds = build_dataset(val_traces, cfg.ladder, cfg.policy, cfg.features,
                           predictor_dims=cfg.model.predictor_dims)
    print(f"[v6] dataset {len(train_ds)} train / {len(val_ds)} val decisions "
          f"({time.time() - t0:.0f}s)", flush=True)

    best = None
    for seed in SEEDS:
        torch.manual_seed(seed)
        train_cfg = replace(cfg.train, epochs=epochs, predictor_coef=0.9, seed=seed)
        result = train([], val_traces, train_cfg, cfg.model, cfg.ladder, cfg.policy,
                       mu=cfg.eval.mu_primary, train_ds=train_ds, val_ds=val_ds)
        print(f"[v6 seed{seed}] best_epoch={result.best_epoch} "
              f"val_qoe={result.best_val_qoe:.3f} elapsed={time.time() - t0:.0f}s",
              flush=True)
        if best is None or result.best_val_qoe > best[0].best_val_qoe:
            best = (result, seed)

    assert best is not None
    result, seed = best
    net = ABRNetwork(result.model_cfg, result.n_features, result.n_rungs)
    net.load_state_dict(result.state_dict)
    sweep_pol = replace(cfg.policy, stall_veto_threshold=result.stall_veto_threshold)
    max_up, max_up_val = best_max_up(net, val_traces, cfg.ladder, sweep_pol,
                                     cfg.eval.mu_primary)
    delta, delta_val = best_delta(net, val_traces, cfg.ladder,
                                  replace(sweep_pol, max_up=max_up), cfg.eval.mu_primary)
    resid_w, resid_val = best_resid_window(
        net, val_traces, cfg.ladder,
        replace(sweep_pol, max_up=max_up, delta=delta), cfg.eval.mu_primary)
    meta = {"selected_seed": seed, "seeds_tried": list(SEEDS),
            "best_epoch": result.best_epoch, "best_val_qoe": result.best_val_qoe,
            "best_val_rank_acc": result.best_val_rank_acc,
            "stall_veto_threshold": result.stall_veto_threshold,
            "max_up": max_up, "max_up_val_qoe": max_up_val,
            "delta": delta, "delta_val_qoe": delta_val,
            "resid_window": resid_w, "resid_window_val_qoe": resid_val,
            "n_synthetic_traces": len(synth), "n_real_traces": len(real),
            "predictor_coef": 0.9, "quantile_target": "horizon_minimum"}
    save_checkpoint(art / "model.pt", result.state_dict, result.model_cfg,
                    result.n_features, result.n_rungs, meta=meta)
    with open(art / "train_meta.json", "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, default=str)
    print(f"[v6] SELECTED seed={seed} val_qoe={result.best_val_qoe:.3f} "
          f"veto={result.stall_veto_threshold:.2f} max_up={max_up} delta={delta:.2f} "
          f"resid_window={resid_w} "
          f"total {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
