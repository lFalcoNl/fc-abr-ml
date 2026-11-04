"""Time ONE SEL slow window x all variants15_l1b.json cells through the screen's own play_one (rows NOT written).  python3 -I time_l1.py [window_i]"""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "oracle15"), str(W3 / "cand15")]
import screen as S, run15 as R
S.set_list("sel"); R.init(); mk = S.loader()
allv = {v["name"]: v["levers"] for v in json.loads((W3 / "cand15/variants15.json").read_text())["variants"]}
cells = [v["name"] for v in json.loads((W3 / "cand15/variants15_l1b.json").read_text())["variants"]]
S.VARIANTS.update(allv)
wi = int(sys.argv[1]) if len(sys.argv) > 1 else 0
w = next(x for x in json.loads(S.LIST.read_text())["windows"] if x["i"] == wi)
assert w["stratum"] == "slow"
tr = mk(w["set"], w["pos"])
tot = 0.0
for name in ["c0.5_gnone_q0", "srch_l40_H6_b1_P05_P20_P50_wmean", "srch_l80_H6_b1_P05_P20_P50_wmean"] + cells:
    t0 = time.perf_counter(); m, st = S.play_one(tr, name, w["seed"]); dt = time.perf_counter() - t0; tot += dt
    print(f"{name:40s} {dt:6.2f}s  vmaf {m.get('vmaf_mean', m.get('vmaf', float('nan'))):.2f} rebuf {m.get('rebuffer_ratio', m.get('rebuf', float('nan'))):.4f}" if isinstance(m, dict) else name, flush=True)
print(f"window {wi} ({w['name']}) all {len(cells)+1} arms: {tot:.1f}s total (1 core)")
