#!/usr/bin/env python3
"""Train the Q-plan controller (training/qplan.py) on hard-type TRAINING traces and score it on the hard
DEVELOPMENT sessions (HARD_SCENARIO_RULE.md). Never touches the confirmation seeds.

Usage: PYTHONPATH=src python scripts_train_qplan.py <out.pt> '<json QPlanConfig overrides>' [variants] [dev a:b]
Env: WORKERS (4), DATA (cache of the collected points), ITERS (fitted-Q iterations: 1 = rule
     continuations only; each further iteration relabels with the previous network as the continuation),
     CONT_NET (start the iterations from this network's continuation)
"""
from __future__ import annotations

import json
import os
import sys
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from pathlib import Path

import numpy as np
import torch

from abr.config import Config
from abr.data.scenarios import build_training_suite
from abr.eval.metrics import faithful_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import CONFIRM_SEEDS, DEV_SEEDS, HARD_TYPES, hard_suite
from abr.training.qplan import QPlanConfig, QPlanPolicy, collect_points, label, load_qnet, save_qnet, train_qnet

_G: dict = {}


def _collect(args):
    traces, qc, seed = args
    torch.set_num_threads(1)
    return collect_points(traces, Config().ladder, qc, seed)


def _label(args):
    pts, qc, net_path = args
    torch.set_num_threads(1)
    net = load_qnet(net_path)[0] if net_path else None
    return label(pts, Config().ladder, qc, net)


def label_parallel(points: dict, qc, net_path: str | None, jobs: int):
    n = len(points["buf"])
    parts = [{k: v[i::jobs * 2] for k, v in points.items()} for i in range(jobs * 2)]
    with ProcessPoolExecutor(jobs) as ex:
        res = list(ex.map(_label, [(p, qc, net_path) for p in parts]))
    _ = n
    return np.concatenate([r[0] for r in res]), np.concatenate([r[1] for r in res])


def _init(path):
    torch.set_num_threads(1)
    _G["net"], _ = load_qnet(path)


def _ep(item):
    group, tr = item
    cfg = Config()
    s = simulate(QPlanPolicy(_G["net"], cfg.ladder), tr, cfg.ladder, SimConfig(policy=cfg.policy))
    q = faithful_qoe(s, 16.0)
    return group, q.qoe, q.total_rebuffer_s, q.mean_bitrate_mbps


def dev_score(path: str, seeds: tuple[int, ...], jobs: int) -> dict:
    assert not set(seeds) & set(CONFIRM_SEEDS)
    with ProcessPoolExecutor(jobs, initializer=_init, initargs=(path,)) as ex:
        rows = list(ex.map(_ep, hard_suite(seeds), chunksize=4))
    by = defaultdict(list)
    for g, q, _, _ in rows:
        by[g].append(q)
    res = {g: round(float(np.mean(v)), 3) for g, v in by.items()}
    res["mean"] = round(float(np.mean(list(res.values()))), 3)
    res["rebuf"] = round(float(np.mean([r[2] for r in rows])), 3)
    res["bitrate"] = round(float(np.mean([r[3] for r in rows])), 3)
    return res


def main() -> None:
    out = sys.argv[1]
    ov = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    qc = replace(QPlanConfig(), **{k: tuple(v) if isinstance(v, list) else v for k, v in ov.items()})
    variants = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    a, b = (sys.argv[4] if len(sys.argv) > 4 else "300:340").split(":")
    jobs = int(os.environ.get("WORKERS", "4"))
    iters = int(os.environ.get("ITERS", "1"))
    cfg = Config()
    t0 = time.time()
    cache = os.environ.get("DATA")
    if cache and Path(cache).exists():
        points = dict(np.load(cache))
    else:
        forbidden = cfg.seeds.all_forbidden_for_training | frozenset(DEV_SEEDS) | frozenset(CONFIRM_SEEDS)
        train = [t for t in build_training_suite(cfg.seeds.train, variants=variants, duration_s=240,
                                                 forbidden_seeds=forbidden) if t.name.split("~")[0] in HARD_TYPES]
        chunks = [train[i::jobs * 4] for i in range(jobs * 4)]
        with ProcessPoolExecutor(jobs) as ex:
            parts = list(ex.map(_collect, [(c, qc, i) for i, c in enumerate(chunks)]))
        points = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
        print(f"[qplan] {len(train)} training traces -> {len(points['buf'])} points ({time.time() - t0:.0f}s)",
              flush=True)
        if cache:
            np.savez(cache, **points)
    prev: str | None = os.environ.get("CONT_NET") or None
    for it in range(iters):
        X, Y = label_parallel(points, qc, prev, jobs)
        torch.set_num_threads(jobs)
        net = train_qnet(X, Y, qc, cfg.ladder.n_rungs, seed=it)
        path = out if it == iters - 1 else out.replace(".pt", f"_it{it}.pt")
        save_qnet(path, net, qc, {"variants": variants, "n_samples": int(X.shape[0]), "iteration": it,
                                  "continuation": prev or "rules"})
        res = dev_score(path, tuple(range(int(a), int(b))), jobs)
        print(json.dumps({"cfg": ov, "variants": variants, "iter": it, **res, "secs": round(time.time() - t0)}),
              flush=True)
        prev = path
        del X, Y


if __name__ == "__main__":
    main()
