"""Time one SEL window x the 8 L2 cells (+ their 4 anchors).  No rows are written.   python3 -I time_cells.py [window_i]"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "cand15"))
import screen as S  # noqa: E402
import run15 as R  # noqa: E402

i = int(sys.argv[1]) if len(sys.argv) > 1 else 0
S.set_list("sel")
allv = {v["name"]: v["levers"] for v in json.loads((S.HERE / "variants15.json").read_text())["variants"]}
cells = [v["name"] for v in json.loads((S.HERE / "variants15_l2.json").read_text())["variants"]]
S.VARIANTS.update(allv)
w = json.loads(S.LIST.read_text())["windows"][i]
R.init()
mk = S.loader()
tr = mk(w["set"], w["pos"])
print("window", w["i"], w["name"], w["stratum"], "seed", w["seed"])
tot = 0.0
for name in dict.fromkeys([c.rsplit("_rq", 1)[0] for c in cells] + cells):
    t = time.perf_counter()
    m, st = S.play_one(tr, name, w["seed"])
    dt = time.perf_counter() - t       # first call of each cell includes building its candidate (loading the nets)
    t = time.perf_counter()
    S.play_one(tr, name, w["seed"])
    dt2 = time.perf_counter() - t
    tot += dt
    print(f"{name:50s} first {dt:6.2f}s  repeat {dt2:6.2f}s  yin_qoe-ish rebuf {m.get('rebuffer_ratio', m.get('rebuf_ratio', ''))}")
print(f"all 12 (first call incl. build): {tot:.1f}s")
