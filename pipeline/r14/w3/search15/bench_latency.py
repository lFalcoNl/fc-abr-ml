"""decide() latency of srch cells on 25 SEL slow windows (subB.json slow[:25]), one core.  python3 -I bench_latency.py   -> latency.json
decide_s = sim15's per-decision wall time (includes build_state and the forecaster)."""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "oracle15"), str(W3 / "cand15")]
import numpy as np
import screen as S, run15 as R, candidate15 as C15
S.set_list("sel"); R.init(); mk = S.loader()
wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
ids = json.loads((W3 / "oracle15/lists/subB.json").read_text())["slow"][:25]
CELLS = {"sw15 (reference)": {"repl_scale": 0.0, "repl_guard": None, "qc_s": 0.0}}
for H, b in ((6, 1), (6, 2), (6, 4), (4, 4), (3, 4), (4, 1)):
    for q, risk in (("P05_P20_P50", "cvar"),):
        CELLS[f"srch H{H} beam{b} K3"] = {"srch": 1, "srch_lam": 80, "srch_H": H, "srch_beam": b, "srch_q": q, "srch_risk": risk}
out = {}
for name, lv in CELLS.items():
    dts = []
    for wi in ids:
        w = wins[wi]; tr = mk(w["set"], w["pos"])
        c = C15.build15(f"ml_s{w['seed']}", lv)
        s = R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule, tr, c.first_rung(), False, R.SCREEN_OPTS)
        dts += [x * 1e3 for x in s.decide_s[1:]]
    a = np.asarray(dts)
    out[name] = {"n": len(a), "p50_ms": float(np.percentile(a, 50)), "p90_ms": float(np.percentile(a, 90)), "p99_ms": float(np.percentile(a, 99)), "max_ms": float(a.max())}
    print(name, {k: round(v, 1) for k, v in out[name].items()}, flush=True)
(HERE / "latency.json").write_text(json.dumps(out, indent=1))
