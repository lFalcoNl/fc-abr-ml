#!/usr/bin/env python3
"""Train the v12 throughput-distribution forecaster on TRAIN traces; early-stop on VALIDATION.
Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_train_forecast_v12.py <out_dir> [seed]
"""
from __future__ import annotations
import json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.policy.classics import BOLAPolicy, RobustMPCPolicy
from abr.policy.scenario_mpc import ScenarioMPCPolicy, empirical_scenarios, with_outage
from abr.training import forecast as F

def _behaviors(cfg):
    return [ScenarioMPCPolicy(cfg.ladder, with_outage(empirical_scenarios(8), 0.1, 0.2), horizon=cfg.policy.horizon,
                              mu=cfg.eval.mu_primary, risk_weight=0.0, terminal_buffer_value=0.1),
            BOLAPolicy(cfg.ladder), RobustMPCPolicy(cfg.ladder, horizon=cfg.policy.horizon, mu=cfg.eval.mu_primary)]

def _job(a):
    which, i = a
    cfg = Config()
    root = Path(".").resolve().parent
    tr_real, va_real = selected_train_val_suites(root)
    pool = {"train": build_suite(cfg.seeds.train, duration_s=240) + tr_real,
            "val": build_suite(cfg.seeds.val, duration_s=240) + va_real}[which]
    H = cfg.policy.horizon * cfg.ladder.segment_duration_s
    return which, F.collect([pool[i]], _behaviors(cfg), cfg.ladder, cfg.policy, H)

def main():
    if __import__('os').environ.get('ABR_REAL_SPLIT') != 'expanded_norway':
        sys.exit('set ABR_REAL_SPLIT=expanded_norway (the expanded split holds the GPS test pool)')
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    cfg = Config(); root = Path(".").resolve().parent
    tr_real, va_real = selected_train_val_suites(root)
    n_tr = len(build_suite(cfg.seeds.train, duration_s=240)) + len(tr_real)
    n_va = len(build_suite(cfg.seeds.val, duration_s=240)) + len(va_real)
    t0 = time.time()
    with ProcessPoolExecutor(int(__import__('os').environ.get('WORKERS', '6'))) as ex:
        res = list(ex.map(_job, [("train", i) for i in range(n_tr)] + [("val", i) for i in range(n_va)], chunksize=4))
    X = np.concatenate([r[1][0] for r in res if r[0] == "train"]); y = np.concatenate([r[1][1] for r in res if r[0] == "train"])
    Xv = np.concatenate([r[1][0] for r in res if r[0] == "val"]); yv = np.concatenate([r[1][1] for r in res if r[0] == "val"])
    print(f"[forecast] collected train {X.shape} val {Xv.shape} in {time.time()-t0:.0f}s", flush=True)
    np.savez_compressed(out / "data.npz", X=X, y=y, Xv=Xv, yv=yv)
    for frac in (0.35, 0.5):
        hz = F.train_hazard(X, F.collapse_labels(X, y, frac), Xv, F.collapse_labels(Xv, yv, frac), frac, seed=seed)
        hz.save(str(out / f"hazard_{frac}.pt"))
    fc = F.train(X, y, Xv, yv, seed=seed)
    fc.save(str(out / "forecaster.pt"))
    (out / "forecaster_meta.json").write_text(json.dumps({"seed": seed, "n_train": int(len(y)), "n_val": int(len(yv)),
        "taus": list(F.TAUS), "split": __import__("os").environ.get("ABR_REAL_SPLIT", "original"),
        "elapsed_s": time.time() - t0}, indent=1))
    print(f"[forecast] done {time.time()-t0:.0f}s", flush=True)

if __name__ == "__main__":
    main()
