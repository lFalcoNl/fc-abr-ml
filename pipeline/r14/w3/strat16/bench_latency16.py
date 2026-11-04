"""decide() latency of strat16 cells (SEL slow windows of subB, one core; NOT a screen: decision times only).  python3 -I bench_latency16.py [N_WINDOWS=12] [vf_model.npz lam40]
decide_s = sim15's per-decision wall time (build_state + forecaster + search).  -> latency16.json"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "oracle15"), str(W3 / "cand15"), str(W3 / "imit15")]
import numpy as np
import screen as S, run15 as R, candidate15 as C15
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 12
MODEL = next((a for a in sys.argv[1:] if a.endswith(".npz")), None)
S.set_list("sel"); R.init(); mk = S.loader()
wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
ids = json.loads((W3 / "oracle15/lists/subB.json").read_text())["slow"][:N]
B = lambda b, **kw: {"srch": 1, "srch_lam": 40, "srch_H": 6, "srch_beam": b, "srch_q": "P05_P20_P50", "srch_risk": "cvar", "rq": 1, **kw}
CELLS = {"srch H6 b1 +rq (anchor family)": B(1), "srch H6 b4 +rq": B(4), "tree3-2 H6 b1": B(1, s16_tree="3-2"), "tree3-2 H6 b4": B(4, s16_tree="3-2"),
         "ah4-10 b1": B(1, s16_ah=1), "ah4-10 b4": B(4, s16_ah=1), "tree3-2 + ah b4": B(4, s16_tree="3-2", s16_ah=1)}
if MODEL:
    CELLS["vf b4"] = B(4, s16_vf=MODEL); CELLS["vf + tree3-2 + ah b4"] = B(4, s16_vf=MODEL, s16_tree="3-2", s16_ah=1)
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
(HERE / "latency16.json").write_text(json.dumps(out, indent=1))
