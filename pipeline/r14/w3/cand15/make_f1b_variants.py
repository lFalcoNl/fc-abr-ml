"""Weaker F1 cells -> variants15_f1b.json and appended to variants15.json (idempotent, existing entries untouched).
  python3 -I make_f1b_variants.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402

cells = []
for c in (0, 1):
    for sw in (0.75, 1.5):
        cells.append((f"f1_c{c}_Fnone_sw{sw:g}", {"f1": 1, "credit": c, "switch_weight": sw, "qc_s": 0.36}))
for t in ("10", "05"):
    cells.append((f"f1_c1_F0_t{t}_sw0.75", {"f1": 1, "credit": 1, "floor_s": 0.0, "tau": f"P{t}eff", "switch_weight": 0.75, "qc_s": 0.36}))
cells.append(("f1_c1_Fnone_sw0.75_fs0.5", {"f1": 1, "credit": 1, "switch_weight": 0.75, "qc_s": 0.36, "f1_scale": 0.5}))
cells = [{"name": n, "levers": C.norm_levers(lv)} for n, lv in cells]
(HERE / "variants15_f1b.json").write_text(json.dumps({"anchor": "c0.5_gnone_q0", "n": len(cells), "variants": cells}, indent=1))
doc = json.loads((HERE / "variants15.json").read_text())
have = {v["name"] for v in doc["variants"]}
new = [c for c in cells if c["name"] not in have]
doc["variants"] += new
doc["n"] = len(doc["variants"])
(HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
print(len(cells), "cells,", len(new), "appended, n =", doc["n"])
