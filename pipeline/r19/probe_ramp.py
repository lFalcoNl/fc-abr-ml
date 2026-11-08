"""Exact replay probe of the early (k = 1..8) decisions of R15 on real windows: which scenario/term pins the plateau.

Runs the real session (same code path as run_fcabr_fid.py screen) and keeps the controller's decision log (DecisionLog.values = scenario x rung values,
.combined = after the weights). Alternative weights are applied to the logged values only (argmax of the weighted mean; the switch cost and fast-switch step of choose() are
not re-applied, so it says whether the weights alone could flip the choice).
  R15_SELNPZ=... python3 -I probe_ramp.py WINDOW_IDS...
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
W3 = ROOT / "pipeline" / "r14" / "w3"
os.environ.setdefault("R15_SELNPZ", str(W3 / "r18" / "draw" / "draw18_windows.npz"))
sys.path.insert(0, os.environ.get("FCABR_PATH", str(ROOT / "pipeline" / "r14" / "fcabr")))
sys.path.insert(0, str(W3 / "cand15"))
import run15 as R  # noqa: E402

R.SCREEN_OPTS_V2 = __import__("dataclasses").replace(R.SCREEN_OPTS_V2)
import fcabr.variants.named as N  # noqa: E402

CFG = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
ALT = {"base (.5,.3,.2)": (0.5, 0.3, 0.2), "ramp (.2,.3,.5)": (0.2, 0.3, 0.5), "(0,.2,.8)": (0.0, 0.2, 0.8), "(0,0,1)": (0.0, 0.0, 1.0)}
kept = {}
orig = N.build_named


def spy(seed, name):
    c = orig(seed, name)
    kept["ctl"] = c
    return c


N.build_named = spy
from fcabr.pipeline.screen import Stack  # noqa: E402

stack = Stack(ROOT, "draw18")
out = {}
for i in map(int, sys.argv[1:]):
    w = next(x for x in stack.windows if x["i"] == i)
    s, _ = stack.session(CFG, w)
    c = kept["ctl"]
    rows = []
    for L in c.log[:8]:
        V = np.array(L.values)
        cost = c.cfg.planner.switch_cost_per_db * c.switch_table.switch_db(L.last, L.k)
        r = {"k": L.k, "buffer_s": round(L.buffer_s, 2), "last": L.last, "chosen": L.rung, "best_rung_per_scenario": V.argmax(1).tolist(),
             "value_top_minus_chosen_per_scenario": [round(float(x), 1) for x in V[:, 7] - V[:, L.rung]],
             "argmax_by_weights": {k: int(np.dot(wt, V).argmax()) for k, wt in ALT.items()},
             "switch_cost_top": round(float(cost[7]), 1), "switch_cost_chosen": round(float(cost[L.rung]), 1),
             "argmax_weights_minus_cost": {k: int((np.dot(wt, V) - cost).argmax()) for k, wt in ALT.items()}}
        rows.append(r)
    out[i] = {"stratum": w["stratum"], "decisions": rows}
(HERE / "PROBE_RAMP.json").write_text(json.dumps(out, indent=1) + "\n")
for i, o in out.items():
    print("window", i, o["stratum"])
    for r in o["decisions"]:
        print("  k", r["k"], "buf", r["buffer_s"], "last", r["last"], "chosen", r["chosen"], "best/scen", r["best_rung_per_scenario"], "top-chosen/scen", r["value_top_minus_chosen_per_scenario"], "cost top/chosen", r["switch_cost_top"], r["switch_cost_chosen"], "argmax(w - cost)", list(r["argmax_weights_minus_cost"].values()))
