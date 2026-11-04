"""Adds the 16 F1 cells (credit x F x tau x switch_weight; qc_s 0.36, cost scale 0, guard none) to variants15.json (idempotent: replaces cells of the same name).
  python3 -I make_f1_variants.py"""
import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402

doc = json.loads((HERE / "variants15.json").read_text())
keep = [v for v in doc["variants"] if not v["name"].startswith("f1_")]
cells = []
for c, F, t, sw in itertools.product((0, 1), (1.0, 2.0), ("P10eff", "P05eff"), (0.75, 1.5)):
    name = f"f1_c{c}_F{int(F)}_t{t[1:3]}_sw{sw:g}"
    cells.append({"name": name, "levers": C.norm_levers({"f1": 1, "credit": c, "floor_s": F, "tau": t, "switch_weight": sw, "qc_s": 0.36})})
doc["variants"] = keep + cells
doc["n"] = len(doc["variants"])
(HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
print(len(keep), "kept +", len(cells), "F1 cells ->", doc["n"])
