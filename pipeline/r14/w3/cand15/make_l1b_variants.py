"""L1b (srch + rq + terminal value) cells -> variants15_l1b.json (8 cells) and APPENDED to variants15.json (idempotent).  python3 -I make_l1b_variants.py
base = srch_l{40,80}_H6_b1_P05_P20_P50_wmean  x  {rq + tv2, rq + tv5, rq_slowonly + tv5, rq + tv5 + tvr5}.  Units: tv / tvr in VMAF points per second of buffer
(lam is VMAF points per second of stall); B_cap 20 s, B_ref 8 s."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402

VAR = (("rq_tv2", {"rq": 1, "srch_tv": 2}), ("rq_tv5", {"rq": 1, "srch_tv": 5}),
       ("rqs_tv5", {"rq": 1, "rq_slowonly": 1, "srch_tv": 5}), ("rq_tv5_tvr5", {"rq": 1, "srch_tv": 5, "srch_tvr": 5}))
doc = json.loads((HERE / "variants15.json").read_text())
have = {v["name"] for v in doc["variants"]}
cells = []
for lam in (40, 80):
    for suf, ex in VAR:
        lv = C.norm_levers({"srch": 1, "srch_lam": lam, "srch_H": 6, "srch_beam": 1, "srch_q": "P05_P20_P50", "srch_risk": "wmean", **ex})
        cells.append({"name": f"srch_l{lam}_H6_b1_P05_P20_P50_wmean_{suf}", "levers": lv})
assert len(cells) == 8
(HERE / "variants15_l1b.json").write_text(json.dumps({"n": len(cells), "variants": cells}, indent=1))
new = [c for c in cells if c["name"] not in have]
doc["variants"] += new
doc["n"] = len(doc["variants"])
(HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
print(len(cells), "cells,", len(new), "appended")
