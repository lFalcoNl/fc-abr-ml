"""R15 N1' pre-filter (b) (LEDGER 19:40Z): per-decision latency (sim15 decide_s, perf_counter around policy.decide) of the pick and of pick + srch_traj 16
on 20 held-out train6 windows (progF/lc/lists/eval_E.json, first 20; SEL-free), f100 forecaster + map (R15_FC_DIR / R15_RQ_MAP), R15_PLAN_K=76, 1 core.
Pass: N1' p99 < 50 ms.   OMP/torch threads 1.   python3 -I n1p_latency.py"""
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run15 as R  # noqa: E402
import screen as S  # noqa: E402

wins = json.loads((HERE.parent / "progF/lc/lists/eval_E.json").read_text())["windows"][:20]
pick = json.loads((HERE / "variants15_k76.json").read_text())["variants"][0]["levers"]
R.init()
S.LIST = HERE.parent / "progF/lc/lists/eval_E.json"      # the loader reads the sets of its list (train6 here; SEL-free)
mk = S.loader()
out = {}
for name, lv in (("pick", pick), ("pick+traj16", {**pick, "srch_traj": 16})):
    ds = []
    for w in wins:
        s = R.ml_session(mk(w["set"], w["pos"]), w["pos"] % 5, lv)
        ds += list(s.decide_s)
    d = np.asarray(ds) * 1e3
    out[name] = {"n": int(len(d)), "median_ms": float(np.median(d)), "p95_ms": float(np.percentile(d, 95)), "p99_ms": float(np.percentile(d, 99)), "max_ms": float(d.max())}
    print(name, out[name], flush=True)
out["PASS_b"] = bool(out["pick+traj16"]["p99_ms"] < 50.0)
(HERE.parent / "progF" / "N1P_LATENCY.json").write_text(json.dumps(out, indent=1))
print("PASS_b", out["PASS_b"])
