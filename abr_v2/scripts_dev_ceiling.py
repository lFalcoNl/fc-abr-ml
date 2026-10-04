#!/usr/bin/env python3
"""Clairvoyant ceiling per environment type on the DEVELOPMENT seeds 300..339 (V13 declaration):
how much room does each type leave above its best baseline? Beam search with full future
knowledge (abr.eval.ceiling.best_schedule, beam 64), real-time physics.
Usage: PYTHONPATH=src python scripts_dev_ceiling.py out.json
"""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from abr.config import Config
from abr.data.scenarios import build_suite
from abr.eval.ceiling import best_schedule
from abr.eval.metrics import linear_qoe

def _c(t):
    cfg = Config()
    return t.name, t.seed, linear_qoe(best_schedule(t, cfg.ladder, cfg.policy, cfg.eval.mu_primary, 64),
                                      cfg.eval.mu_primary).qoe

def main():
    suite = build_suite(tuple(range(300, 340)), duration_s=240)
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "6"))) as ex:
        res = list(ex.map(_c, suite))
    ref = json.loads(Path("evidence/v12/regime_study.json").read_text())["rows"]
    out = {}
    print("| type | best baseline | its QoE | ceiling | room above best | ML v12 |")
    print("|---|---|---|---|---|---|")
    for ty in sorted({n for n, _, _ in res}):
        R = [r for r in ref if r["group"] == ty]
        names = [k for k in R[0]["q"] if k != "arbiter"]
        m = {k: float(np.mean([r["q"][k] for r in R])) for k in names}
        best = max(m, key=m.get)
        # the ceiling is at least the best controller on every session
        ceil = float(np.mean([max(q, max(r["q"].values())) for (n, s, q) in res if n == ty
                              for r in R if r["cluster"] == f"{ty}_s{s}"]))
        ml = float(np.mean([r["q"]["arbiter"] for r in R]))
        out[ty] = {"best_baseline": best, "best_q": m[best], "ceiling": ceil, "room": ceil - m[best], "ml_v12": ml}
        print(f"| {ty} | {best} | {m[best]:.2f} | {ceil:.2f} | {ceil - m[best]:+.2f} | {ml:.2f} |")
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
