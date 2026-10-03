"""The ``abr`` command line: one reproducible pipeline from data to a gated, exported, evaluated model.

Subcommands compose into ``abr pipeline``:
  build-data  roll the teacher over the TRAIN seeds -> train.npz, VAL seeds -> val.npz (disjoint enforced).
  train       imitation-train the network, select on simulated val QoE -> model.pt + history.json.
  export      write the ONNX graph and the serve contract, gated by a numerical parity check.
  eval        run the held-out roster (classics + FC-ABR safe/full) on the EVAL seeds -> report.txt/json.

Every command writes a manifest with the exact config, so a run is a single self-describing artifact set.
Seed pools are resolved from Seeds() at the boundary, so train/serve can never leak an eval seed.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from functools import partial
from pathlib import Path
from typing import Any

from abr.config import Config
from abr.data.scenarios import build_suite, build_training_suite
from abr.eval.harness import evaluate, format_report
from abr.eval.simulator import SimConfig
from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
from abr.policy.neural import NeuralPolicy


def _manifest(cfg: Config, extra: dict[str, Any]) -> dict[str, Any]:
    return {"config": cfg.to_dict(), "python": sys.version.split()[0], "platform": platform.platform(), **extra}


def _write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2))


def _build_parallel(traces: list[Any], cfg: Config, behaviors: tuple[str, ...], jobs: int) -> Any:
    """Build a dataset over ``traces``, fanning out per-trace to worker processes when jobs > 1."""
    from abr.training.dataset import Dataset, build_dataset

    build = partial(build_dataset, ladder=cfg.ladder, policy=cfg.policy, feat=cfg.features,
                    predictor_dims=cfg.model.predictor_dims, behaviors=behaviors)
    if jobs <= 1 or len(traces) <= 1:
        return build(traces)
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        parts = list(ex.map(build, ([t] for t in traces), chunksize=1))
    return Dataset.concat(parts)


def cmd_build_data(cfg: Config, args: argparse.Namespace) -> dict[str, Any]:
    """Build the train and val imitation datasets from disjoint seed pools.

    Training traces are the augmented suite (``--variants`` jittered realizations per scenario x train
    seed, derived seeds asserted disjoint from val + eval); the val suite stays canonical so selection
    reflects the unmodified scenario distribution.
    """
    art = Path(args.artifacts)
    art.mkdir(parents=True, exist_ok=True)
    train_traces = build_training_suite(cfg.seeds.train, variants=args.variants,
                                        duration_s=args.trace_duration,
                                        forbidden_seeds=cfg.seeds.all_forbidden_for_training)
    val_traces = build_suite(cfg.seeds.val, duration_s=args.trace_duration)
    train_ds = _build_parallel(train_traces, cfg, ("teacher", "greedy", "noisy"), args.jobs)
    val_ds = _build_parallel(val_traces, cfg, ("teacher",), args.jobs)
    train_ds.save(art / "train.npz")
    val_ds.save(art / "val.npz")
    info = {"train_samples": len(train_ds), "val_samples": len(val_ds),
            "train_seeds": list(cfg.seeds.train), "val_seeds": list(cfg.seeds.val),
            "variants": args.variants, "n_train_traces": len(train_traces)}
    _write_json(art / "manifest_build_data.json", _manifest(cfg, info))
    print(f"[build-data] train={len(train_ds)} val={len(val_ds)} "
          f"({len(train_traces)} train traces, variants={args.variants}) -> {art}")
    return info


def cmd_train(cfg: Config, args: argparse.Namespace) -> dict[str, Any]:
    """Imitation-train the network and select the best epoch by simulated val QoE."""
    from abr.model.network import ABRNetwork
    from abr.model.persistence import save_checkpoint
    from abr.training.dataset import Dataset
    from abr.training.loop import train
    from abr.training.select import best_delta, best_max_up

    art = Path(args.artifacts)
    val_traces = build_suite(cfg.seeds.val, duration_s=args.trace_duration)
    # reuse the (possibly parallel-built, augmented) datasets from build-data when present
    train_ds = Dataset.load(art / "train.npz") if (art / "train.npz").exists() else None
    val_ds = Dataset.load(art / "val.npz") if (art / "val.npz").exists() else None
    train_traces = [] if train_ds is not None else build_training_suite(
        cfg.seeds.train, variants=args.variants, duration_s=args.trace_duration,
        forbidden_seeds=cfg.seeds.all_forbidden_for_training)
    tcfg = replace(cfg.train, epochs=args.epochs) if args.epochs else cfg.train
    result = train(train_traces, val_traces, tcfg, cfg.model, cfg.ladder, cfg.policy,
                   mu=cfg.eval.mu_primary, train_ds=train_ds, val_ds=val_ds)
    # post-training val sweep of the smoothness up-cap (decision hyperparameter, never eval)
    net = ABRNetwork(result.model_cfg, result.n_features, result.n_rungs)
    net.load_state_dict(result.state_dict)
    sweep_pol = replace(cfg.policy, stall_veto_threshold=result.stall_veto_threshold)
    max_up, max_up_val_qoe = best_max_up(net, val_traces, cfg.ladder, sweep_pol, cfg.eval.mu_primary)
    delta, delta_val_qoe = best_delta(net, val_traces, cfg.ladder,
                                      replace(sweep_pol, max_up=max_up), cfg.eval.mu_primary)
    meta = {"best_epoch": result.best_epoch, "best_val_qoe": result.best_val_qoe,
            "best_val_rank_acc": result.best_val_rank_acc, "train_seeds": list(cfg.seeds.train),
            "stall_veto_threshold": result.stall_veto_threshold,
            "max_up": max_up, "max_up_val_qoe": max_up_val_qoe,
            "delta": delta, "delta_val_qoe": delta_val_qoe}
    save_checkpoint(art / "model.pt", result.state_dict, result.model_cfg, result.n_features,
                    result.n_rungs, meta=meta)
    _write_json(art / "history.json", [vars(r) for r in result.history])
    _write_json(art / "manifest_train.json", _manifest(cfg, meta))
    print(f"[train] best_epoch={result.best_epoch} val_qoe={result.best_val_qoe:.3f} "
          f"rank_acc={result.best_val_rank_acc:.3f} veto={result.stall_veto_threshold:.2f} "
          f"max_up={max_up} delta={delta:.2f} -> {art / 'model.pt'}")
    return meta


def cmd_export(cfg: Config, args: argparse.Namespace) -> dict[str, Any]:
    """Export ONNX + serve contract, gated by the eager-vs-ONNX parity check."""
    import torch

    from abr.export.contract import write_feature_contract
    from abr.export.onnx_export import assert_parity, export_onnx
    from abr.model.persistence import load_network

    art = Path(args.artifacts)
    net = load_network(art / "model.pt")
    onnx_path = export_onnx(net, art / "abr.onnx", cfg.features.window)
    diffs = assert_parity(net, onnx_path, cfg.features.window, tol=args.parity_tol)
    # ship the VALIDATION-SELECTED safety parameters, not the config defaults (see write_feature_contract)
    ckpt = torch.load(art / "model.pt", map_location="cpu", weights_only=False)
    ckpt_meta = ckpt.get("meta") if isinstance(ckpt, dict) else None
    write_feature_contract(art / "contract.json", checkpoint_meta=ckpt_meta, feature=cfg.features,
                           ladder=cfg.ladder, model=cfg.model, policy=cfg.policy)
    info = {"onnx": str(onnx_path), "parity_max_diff": diffs, "parity_tol": args.parity_tol}
    _write_json(art / "manifest_export.json", _manifest(cfg, info))
    print(f"[export] onnx + contract written, parity OK {diffs} -> {art}")
    return info


BOLA_TARGET_S = 11.0


def _roster(cfg: Config, model_path: Path | None) -> dict[str, Any]:
    lad, pol = cfg.ladder, cfg.policy
    roster: dict[str, Any] = {
        "ewma": EWMAPolicy(lad),
        # Buffer target selected on VALIDATION under real-time playback (11 s, from 6 to 15 s
        # tried; evidence/v12/val_bola_target.json). The old full-capacity target was never met
        # once the player waits at a full buffer, so BOLA never played its top rung.
        "bola": BOLAPolicy(lad, buffer_target_s=BOLA_TARGET_S),
        # Yin et al. set the rebuffer weight to R_max; the teacher and the model selection
        # use the same mu_primary, so every controller is configured for the same objective.
        "robustmpc": RobustMPCPolicy(lad, horizon=pol.horizon, mu=cfg.eval.mu_primary),
        "fcabr_safe": NeuralPolicy(None, lad, pol, name="fcabr_safe"),
    }
    if model_path and model_path.exists():
        from abr.model.persistence import load_meta, load_network
        meta = load_meta(model_path)
        from abr.config import policy_from_meta
        full_pol = policy_from_meta(pol, meta)
        roster["fcabr_full"] = NeuralPolicy(load_network(model_path), lad, full_pol, name="fcabr_full")
    if model_path is not None:
        from abr.policy.pensieve import PensievePolicy
        from abr.training.pensieve_rl import load_pensieve
        for ckpt_name, roster_name in (("pensieve.pt", "pensieve"), ("comyco.pt", "comyco")):
            ckpt = model_path.parent / ckpt_name
            if ckpt.exists():
                net, _meta = load_pensieve(str(ckpt))
                roster[roster_name] = PensievePolicy(net, lad, name=roster_name)
    return roster


def cmd_eval(cfg: Config, args: argparse.Namespace) -> dict[str, Any]:
    """Run the held-out roster on the EVAL seeds and write the paired-stats report."""
    art = Path(args.artifacts)
    suite = build_suite(cfg.seeds.eval, duration_s=args.trace_duration)
    roster = _roster(cfg, art / "model.pt")
    method = "fcabr_full" if "fcabr_full" in roster else "fcabr_safe"
    report = evaluate(roster, method, suite, cfg.ladder, SimConfig(policy=cfg.policy),
                      cfg.eval.mu_primary, cfg.eval.mu_sens)
    text = format_report(report)
    (art / "report.txt").write_text(text)
    payload = {
        "method": report.method, "eval_seeds": list(cfg.seeds.eval), "n_sessions": len(suite),
        "summaries": [vars(s) for s in report.summaries],
        "comparisons_mu16": [vars(c) for c in report.comparisons_mu16],
        "comparisons_mu4_3": [vars(c) for c in report.comparisons_mu4_3],
    }
    _write_json(art / "report.json", payload)
    # raw per-session data: every later analysis (mu sweeps etc.) becomes a pure re-scoring
    _write_json(art / "sessions.json", {
        name: [{"scenario": s.scenario, "seed": s.seed, "rungs": list(s.rungs),
                "rebuffer_s": list(s.rebuffer_s), "startup_s": s.startup_s} for s in sess]
        for name, sess in report.sessions.items()
    })
    _write_json(art / "manifest_eval.json", _manifest(cfg, {"method": method, "n_sessions": len(suite)}))
    print(text)
    print(f"\n[eval] method={method} -> {art / 'report.txt'}")
    return payload


def cmd_pipeline(cfg: Config, args: argparse.Namespace) -> dict[str, Any]:
    """build-data -> train -> export -> eval, end to end."""
    cmd_build_data(cfg, args)
    cmd_train(cfg, args)
    cmd_export(cfg, args)
    return cmd_eval(cfg, args)


_MU_GRID: tuple[float, ...] = (4.3, 8.0, 11.0, 16.0, 20.0, 30.0)


def cmd_robustness(cfg: Config, args: argparse.Namespace) -> dict[str, Any]:
    """Metric-robustness sweep: re-score the saved eval sessions across the mu grid (no re-simulation)."""
    from abr.eval.metrics import Session, linear_qoe
    from abr.eval.stats import compare

    art = Path(args.artifacts)
    raw = json.loads((art / "sessions.json").read_text())
    from abr.config import STARTUP_PRICED

    if STARTUP_PRICED and any("startup_s" not in r for rows in raw.values() for r in rows):
        # Records saved before the startup wait was recorded cannot be scored faithfully;
        # treating the missing wait as zero would quietly score them startup-blind again.
        raise SystemExit("sessions.json predates startup accounting; re-run the evaluation, or "
                         "set ABR_LEGACY_STARTUP_BLIND=1 to rescore it on the old metric")
    sessions = {
        name: [Session(tuple(r["rungs"]), tuple(r["rebuffer_s"]), cfg.ladder, r["scenario"], r["seed"],
                       startup_s=float(r.get("startup_s", 0.0)))
               for r in rows]
        for name, rows in raw.items()
    }
    method = "fcabr_full" if "fcabr_full" in sessions else "fcabr_safe"
    baselines = [n for n in sessions if n != method]
    table: dict[str, Any] = {"method": method, "mu_grid": list(_MU_GRID), "cells": []}
    lines = [f"mu-sweep ({method} vs baselines), re-scored from saved sessions:"]
    lines.append(f"  {'mu':>5} | " + " | ".join(f"{b:>18}" for b in baselines))
    for mu in _MU_GRID:
        mq = [linear_qoe(s, mu).qoe for s in sessions[method]]
        row = []
        for b in baselines:
            c = compare(mq, [linear_qoe(s, mu).qoe for s in sessions[b]], b)
            table["cells"].append({"mu": mu, "baseline": b, "mean_diff": c.mean_diff,
                                   "wilcoxon_p": c.wilcoxon_p, "wins": c.wins, "n": c.n})
            row.append(f"{c.mean_diff:+7.3f} p={c.wilcoxon_p:.3f}")
        lines.append(f"  {mu:>5} | " + " | ".join(f"{r:>18}" for r in row))
    text = "\n".join(lines)
    (art / "robustness_mu.txt").write_text(text)
    _write_json(art / "robustness_mu.json", table)
    print(text)
    print(f"[robustness] -> {art / 'robustness_mu.json'}")
    return table


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="abr", description="FC-ABR v2 pipeline")
    p.add_argument("--config", type=str, default=None, help="optional YAML config overlay")
    p.add_argument("--artifacts", type=str, default=str(Config().paths.artifacts), help="artifacts dir")
    p.add_argument("--trace-duration", type=int, default=240, help="seconds per synthetic trace")
    p.add_argument("--epochs", type=int, default=0, help="override training epochs (0 = config default)")
    p.add_argument("--parity-tol", type=float, default=1e-4, help="ONNX parity tolerance")
    p.add_argument("--variants", type=int, default=1,
                   help="jittered TRAINING realizations per (scenario, train seed); eval untouched")
    p.add_argument("--jobs", type=int, default=1, help="parallel worker processes for build-data")
    sub = p.add_subparsers(dest="command", required=True)
    for name in ("build-data", "train", "export", "eval", "pipeline", "robustness"):
        sub.add_parser(name)
    return p


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    args = _build_parser().parse_args(argv)
    cfg = Config.from_yaml(args.config) if args.config else Config()
    dispatch = {
        "build-data": cmd_build_data, "train": cmd_train, "export": cmd_export,
        "eval": cmd_eval, "pipeline": cmd_pipeline, "robustness": cmd_robustness,
    }
    dispatch[args.command](cfg, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
