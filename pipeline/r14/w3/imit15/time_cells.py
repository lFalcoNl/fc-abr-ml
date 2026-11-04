"""Smoke: one SEL window (index 0, slow) x the 8 L5 cells: wall seconds, decide latency (ms), VMAF/rebuffer of that single window (a smoke, not a result).
No rows are written.  python3 -I time_cells.py"""
import json, sys, time
from pathlib import Path
import numpy as np
W3 = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(W3 / "cand15")]
import screen as S, run15 as R
S.set_list("sel"); R.init(); mk = S.loader()
w = json.loads(S.LIST.read_text())["windows"][0]
tr = mk(w["set"], w["pos"])
for v in json.loads((W3 / "cand15/variants15_l5.json").read_text())["variants"]:
    t = time.perf_counter()
    s = R.ml_session(tr, w["seed"], v["levers"])
    m = R.sim14.score14.score14(s, R.sim14.K)
    d = 1e3 * np.asarray(s.decide_s)
    print(f"{v['name']:62s} {time.perf_counter() - t:5.2f}s decide mean {d.mean():6.2f} p99 {np.percentile(d, 99):6.2f} max {d.max():6.2f} ms  n={len(d)}  rungs {list(s.rungs)[:12]}")
