import json, sys
sys.path.insert(0, "/home/user/fc-abr/pipeline")
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import bound_dominance as B
from common import PIPE, load_json, baseline_roster
cand = load_json("/home/user/fc-abr/pipeline/candidates/P21_pf4_sb8.json"); spec = cand["seeds"][0]["spec"]
params = load_json(PIPE / "dev_runs/p3/tune/baseline_params.json")["baseline_params"]
VARS = [{"mu": m} for m in (16.0, 40.0, 100.0, 300.0)] + [{"mu": 100.0, "sw_w": 3.0}, {"mu": 300.0, "sw_w": 3.0}]
W = {}
def init():
    B._init(spec, params, W["wins"], None)
def one(i):
    import scripts_real10_v4 as V4
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    from metrics3 import metrics14
    cfg, w = Config(), B._S["wins"][i]
    out = {}
    for k, v in enumerate(VARS):
        s = {**spec, "cfg": {**spec["cfg"], **v}}
        pol = V4.policy("o", s); B._core(pol)._pred = B.OracleForecast(w)
        out[k] = metrics14(simulate(pol, w, cfg.ladder, SimConfig(policy=cfg.policy)))
    return out
if __name__ == "__main__":
    from puffer import load
    W["wins"] = sorted(load("dev"), key=lambda w: w.name)[::10]
    with ProcessPoolExecutor(4, initializer=init) as ex: rows = list(ex.map(one, range(len(W["wins"])), chunksize=1))
    cols = ["qoe_lin", "bitrate_mbps", "rebuffer_s", "stalled", "stall_count", "switches", "switch_size_mbps", "p1203"]
    print(f"{len(rows)} dev windows (every 10th); oracle-forecast planner, planner variants. References on these windows are in dominance_p21.json (BOLA stalled 0.070, bitrate 10.7; dash.js throughput switches 2.53)")
    print(f"{'variant':26s}" + " ".join(f"{c[:11]:>11s}" for c in cols))
    for k, v in enumerate(VARS):
        print(f"{json.dumps(v):26s}" + " ".join(f"{np.mean([r[k][c] for r in rows]):11.3f}" for c in cols))
