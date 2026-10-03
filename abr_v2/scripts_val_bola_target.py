#!/usr/bin/env python3
"""BOLA's buffer target under real-time playback, chosen on VALIDATION only (baseline fairness).

BOLA derives its Lyapunov parameters from a buffer target and picks the top rung only once the
buffer reaches it. The original derivation used the full capacity (15 s), which the old simulator
reached every segment (no wait, buffer pinned at the cap). With real-time playback the buffer at a
decision is at most cap minus the last download, so that target is never met and BOLA never plays
its top rung even on a 20 Mb/s link. The target is therefore re-selected here on validation, as the
setting that serves BOLA best. Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python
scripts_val_bola_target.py out.json
"""
import json, statistics as st, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.data.traces import Trace, TraceSample
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.policy.classics import BOLAPolicy

TARGETS = (15.0, 13.0, 12.0, 11.0, 10.0, 9.0, 8.0, 6.0)

def _val():
    cfg = Config(); _, va = selected_train_val_suites(Path(".").resolve().parent)
    return [("synthetic", t) for t in build_suite(cfg.seeds.val, duration_s=240)] + [("real", t) for t in va]

def _ep(i):
    cfg = Config(); sub, t = _val()[i]
    return sub, [linear_qoe(simulate(BOLAPolicy(cfg.ladder, buffer_target_s=x), t, cfg.ladder,
                                     SimConfig(policy=cfg.policy)), 16).qoe for x in TARGETS]

def main():
    cfg = Config()
    flat = Trace(name="flat20", seed=0, samples=tuple(TraceSample(20000.0, 50.0, 0.0, 0.0, 0.0, 0.0) for _ in range(240)))
    with ProcessPoolExecutor(3) as ex:
        rows = list(ex.map(_ep, range(len(_val()))))
    res = []
    for j, x in enumerate(TARGETS):
        s = simulate(BOLAPolicy(cfg.ladder, buffer_target_s=x), flat, cfg.ladder, SimConfig(policy=cfg.policy))
        r = {"target_s": x, "flat20_top_share": sum(1 for q in s.rungs if q == 7) / len(s.rungs)}
        for sub in ("synthetic", "real"):
            r[sub] = st.mean(o[j] for sb, o in rows if sb == sub)
        r["all"] = st.mean(o[j] for _, o in rows)
        res.append(r); print(json.dumps({k: round(v, 3) for k, v in r.items()}))
    Path(sys.argv[1]).write_text(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
