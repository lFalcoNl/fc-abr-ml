#!/usr/bin/env python3
"""Where does each controller lose, and how much could a "never repeat their weaknesses"
controller gain? VALIDATION ONLY (ABR_REAL_SPLIT suites); no held-out data is touched.

Per episode: faithful linear QoE (mu = 16) of every roster controller, the per-episode best
of the roster (an upper bound for a selector that picks one controller per session), and the
clairvoyant beam ceiling. Also splits each controller's loss vs the ceiling into its bitrate,
stall, startup and switching terms, which is the "weakness" profile.

Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_val_headroom.py out.json \
       <ml_ckpt_dir> <baseline_dir>
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from abr.cli import _roster
from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.ceiling import best_schedule
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.policy.pensieve import PensievePolicy
from abr.training.pensieve_rl import load_pensieve

BEAM = int(os.environ.get("HEADROOM_BEAM", "64"))


def _suites(cfg: Config):
    _, real_val = selected_train_val_suites(Path(".").resolve().parent)
    synth = build_suite(cfg.seeds.val, duration_s=240)
    return [("synthetic", t) for t in synth] + [("real", t) for t in real_val]


def _episode(args):
    idx, ml_dir, base_dir = args
    cfg = Config()
    sub, trace = _suites(cfg)[idx]
    roster = _roster(cfg, Path(ml_dir) / "model.pt")
    for name, f in (("pensieve", "pensieve.pt"), ("comyco", "comyco.pt")):
        p = Path(base_dir) / f
        if p.exists():
            net, _ = load_pensieve(str(p))
            roster[name] = PensievePolicy(net, cfg.ladder, name=name)
    simc = SimConfig(policy=cfg.policy)
    row = {"substrate": sub, "name": trace.name, "q": {}, "terms": {}}
    for name, pol in roster.items():
        s = simulate(pol, trace, cfg.ladder, simc)
        q = linear_qoe(s, cfg.eval.mu_primary)
        row["q"][name] = q.qoe
        row["terms"][name] = dict(q._asdict(), startup_s=getattr(s, "startup_s", 0.0))
    ceil = best_schedule(trace, cfg.ladder, cfg.policy, cfg.eval.mu_primary, BEAM)
    qc = linear_qoe(ceil, cfg.eval.mu_primary)
    row["q"]["ceiling"] = max(qc.qoe, max(row["q"].values()))
    row["terms"]["ceiling"] = dict(qc._asdict(), startup_s=ceil.startup_s)
    print(f"{idx} {sub} {trace.name} " + " ".join(f"{k}={v:.2f}" for k, v in row["q"].items()),
          flush=True)
    return row


def main() -> None:
    out, ml_dir, base_dir = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    n = len(_suites(Config()))
    workers = int(os.environ.get("HEADROOM_WORKERS", "5"))
    with ProcessPoolExecutor(workers) as ex:
        rows = list(ex.map(_episode, [(i, ml_dir, base_dir) for i in range(n)]))
    out.write_text(json.dumps({"split": os.environ.get("ABR_REAL_SPLIT", "original"),
                               "beam": BEAM, "episodes": rows}, indent=1))


if __name__ == "__main__":
    main()
