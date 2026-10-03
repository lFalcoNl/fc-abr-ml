#!/usr/bin/env python3
"""Validation-only ablation of the deployed controller's decision layers (certificate, stall
veto, up-cap) on one checkpoint. Answers: which layer makes the controller conservative?
Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_val_layers.py <ckpt_dir>
"""
from __future__ import annotations
import dataclasses, statistics as st, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from abr.cli import _roster
from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate

VARIANTS = ("full", "no_veto", "no_cert", "no_cap", "raw")

def _pol(cfg, ck, v):
    p = _roster(cfg, Path(ck) / "model.pt")["fcabr_full"]
    n = len(cfg.ladder.bitrates_kbps) if hasattr(cfg.ladder, "bitrates_kbps") else 8
    if v in ("no_veto", "raw"):
        p._policy = dataclasses.replace(p._policy, stall_veto_threshold=1.01)
    if v in ("no_cap", "raw"):
        p._policy = dataclasses.replace(p._policy, max_up=n)
    if v in ("no_cert", "raw"):
        p._safe_set = lambda state, lcb: list(range(n))
    return p

def _ep(a):
    ck, sub, i = a
    cfg = Config()
    tr = (build_suite(cfg.seeds.val, duration_s=240) if sub == "synthetic"
          else selected_train_val_suites(Path(".").resolve().parent)[1])[i]
    out = {}
    for v in VARIANTS:
        q = linear_qoe(simulate(_pol(cfg, ck, v), tr, cfg.ladder, SimConfig(policy=cfg.policy)),
                       cfg.eval.mu_primary)
        out[v] = (q.qoe, q.mean_bitrate_mbps, q.total_rebuffer_s)
    return sub, out

def main():
    ck = sys.argv[1]
    cfg = Config()
    jobs = [(ck, "synthetic", i) for i in range(len(build_suite(cfg.seeds.val, duration_s=240)))]
    jobs += [(ck, "real", i) for i in range(len(selected_train_val_suites(Path(".").resolve().parent)[1]))]
    with ProcessPoolExecutor(6) as ex:
        rows = list(ex.map(_ep, jobs))
    for sub in ("synthetic", "real"):
        R = [o for s, o in rows if s == sub]
        print(f"== {sub} n={len(R)}")
        for v in VARIANTS:
            print(f"  {v:8s} qoe={st.mean(o[v][0] for o in R):6.3f} br={st.mean(o[v][1] for o in R):5.2f}"
                  f" rebuf={st.mean(o[v][2] for o in R):5.2f}s")

if __name__ == "__main__":
    main()
