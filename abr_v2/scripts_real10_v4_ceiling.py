#!/usr/bin/env python3
"""Clairvoyant ceiling vs BOLA and the best ML variant on 2-5 Mb/s development windows, with the power arithmetic.

Usage: PYTHONPATH=src python scripts_real10_v4_ceiling.py  (development data only)
"""
import json, sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, '.')
import scripts_real10_v4 as v
from abr.config import Config
from abr.eval.ceiling import best_schedule
from abr.eval.metrics import linear_qoe

def one(w):
    import torch; torch.set_num_threads(1)
    c = Config()
    s = best_schedule(w, c.ladder, c.policy, 16.0)
    return w.name, linear_qoe(s, 16.0).qoe

if __name__ == "__main__":
    d = json.load(open('evidence/real10/v4/dev/v4_d23_xf/rows.json'))
    suite, _, _ = v.dev_pool(); tr = {w.name: w for _, w in suite}
    med = {r["name"]: np.median([s.bandwidth_kbps for s in tr[r["name"]].samples]) / 1000 for r in d["rows"]}
    rk = [r for r in d["rows"] if 2 <= med[r["name"]] < 5]
    with ProcessPoolExecutor(6) as ex:
        res = dict(ex.map(one, [tr[r["name"]] for r in rk]))
    c = np.array([res[r["name"]] for r in rk]); b = np.array([r["m"]["bola"]["qoe"] for r in rk])
    m = np.array([r["m"]["cz2g1_xf"]["qoe"] for r in rk])
    print(f"2-5 Mb/s n={len(rk)}: clairvoyant {c.mean():.3f}  BOLA {b.mean():.3f}  ML cz2g1_xf {m.mean():.3f}")
    print(f"headroom over BOLA {c.mean()-b.mean():+.3f}; ML captures {(m.mean()-b.mean())/(c.mean()-b.mean()):.0%} of it")
    print(f"sd of per-session (ML - BOLA): {np.std(m-b):.3f}; n for a 0.05 two-sided test at this effect ~ {int((2.8*np.std(m-b)/max(m.mean()-b.mean(),1e-6))**2)}")
    json.dump({"n": len(rk), "clairvoyant": c.mean(), "bola": b.mean(), "ml": m.mean()}, open('evidence/real10/v4/ceiling_2to5.json', 'w'))
