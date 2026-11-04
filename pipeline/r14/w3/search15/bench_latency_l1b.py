"""decide() latency of the 8 L1b cells (+ the 2 plain srch bases) on 25 SEL slow windows (subB.json slow[:25]), one core.  python3 -I bench_latency_l1b.py -> latency_l1b.json"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "oracle15"), str(W3 / "cand15")]
import numpy as np
import screen as S, run15 as R, candidate15 as C15
S.set_list("sel"); R.init(); mk = S.loader()
wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
ids = json.loads((W3 / "oracle15/lists/subB.json").read_text())["slow"][:25]
allv = {v["name"]: v["levers"] for v in json.loads((W3 / "cand15/variants15.json").read_text())["variants"]}
names = ["srch_l40_H6_b1_P05_P20_P50_wmean", "srch_l80_H6_b1_P05_P20_P50_wmean"] + [v["name"] for v in json.loads((W3 / "cand15/variants15_l1b.json").read_text())["variants"]]
out = {}
for name in names:
    dts = []
    for wi in ids:
        w = wins[wi]; tr = mk(w["set"], w["pos"])
        c = C15.build15(f"ml_s{w['seed']}", allv[name])
        s = R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule, tr, c.first_rung(), False, R.SCREEN_OPTS)
        dts += [x * 1e3 for x in s.decide_s[1:]]
    a = np.asarray(dts)
    out[name] = {"n": len(a), "p50_ms": float(np.percentile(a, 50)), "p90_ms": float(np.percentile(a, 90)), "p99_ms": float(np.percentile(a, 99)), "max_ms": float(a.max())}
    print(name, {k: round(v, 1) for k, v in out[name].items()}, flush=True)
    (HERE / "latency_l1b.json").write_text(json.dumps(out, indent=1))
