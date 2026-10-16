import json, sys
sys.path.insert(0, "/home/user/fc-abr/pipeline")
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import tune_controller as T
from common import PIPE, load_json, baseline_roster
from puffer_train import load_sample
cand = load_json("/home/user/fc-abr/pipeline/candidates/P21_pf4_sb8.json")
params = load_json(PIPE / "dev_runs/p3/tune/baseline_params.json")["baseline_params"]
off, n = int(sys.argv[1]), int(sys.argv[2])
wins = load_sample(off + n)[off:]
spec = {"ml": cand["seeds"][0]["spec"], "baseline_params": params}
V = [{}, {"mu": 100.0}, {"mu": 300.0}, {"clean_z": 4.0}, {"clean_z": 2.0}, {"mu": 100.0, "clean_z": 3.0, "terminal_rel": 2.0},
     {"mu": 300.0, "clean_z": 2.0, "terminal_rel": 2.0, "recover_buf": 6.0}, {"mu": 300.0, "clean_z": 1.0, "terminal_rel": 2.0, "recover_buf": 8.0, "safe_buf": 0.0}]
def ev(job):
    import scripts_real10_v4 as V4
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    from metrics3 import metrics14
    i, k = job; cfg = Config(); w = wins[i]
    if k < 0:
        ro = baseline_roster(params); return {b: metrics14(simulate(ro[b], w, cfg.ladder, SimConfig(policy=cfg.policy))) for b in ("bola", "dashjs_throughput", "mpc")}
    v = dict(V[k]); sp = dict(spec["ml"]); sp["cfg"] = {**sp["cfg"], **{a: b for a, b in v.items() if a != "safe_buf"}}
    if "safe_buf" in v: sp["safe_buf"] = v["safe_buf"]
    return metrics14(simulate(V4.policy("m", sp), w, cfg.ladder, SimConfig(policy=cfg.policy)))
if __name__ == "__main__":
    cols = ["qoe_lin", "bitrate_mbps", "rebuffer_s", "stalled", "stall_count", "switches", "p1203"]
    with ProcessPoolExecutor(4, initializer=T._init if False else None) as ex:
        base = list(ex.map(ev, [(i, -1) for i in range(len(wins))], chunksize=4))
        print(f"{len(wins)} held-out TRAIN windows (positions {off}..{off+n-1})")
        print(f"{'':44s}" + " ".join(f"{c[:11]:>11s}" for c in cols))
        for b in ("bola", "dashjs_throughput", "mpc"):
            print(f"{b:44s}" + " ".join(f"{np.mean([r[b][c] for r in base]):11.3f}" for c in cols), flush=True)
        for k, v in enumerate(V):
            rows = list(ex.map(ev, [(i, k) for i in range(len(wins))], chunksize=4))
            print(f"{('ML ' + json.dumps(v))[:44]:44s}" + " ".join(f"{np.mean([r[c] for r in rows]):11.3f}" for c in cols), flush=True)
