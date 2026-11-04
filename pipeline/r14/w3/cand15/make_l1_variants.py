"""L1 (srch, non-clairvoyant search oracle) cells -> variants15_l1.json (16 cells) and APPENDED to variants15.json (idempotent; existing entries untouched).
python3 -I make_l1_variants.py
Levers: srch_lam {40,80,160}, srch_H 6, srch_beam {1,4}, srch_q {P05_P20_P50 (A), P10_P30_P50 (B)}, srch_risk {cvar, wmean}.  16 of the 24 combinations:
  A cvar  : lam {40,80,160} x beam {1,4}  (6)      A wmean: lam {40,80,160} x beam 1 (3) + lam 80 beam 4 (1)
  B cvar  : lam {40,80,160} x beam 1 (3)           B wmean: lam {40,80,160} x beam 1 (3)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402

CELLS = ([("P05_P20_P50", "cvar", lam, b) for b in (1, 4) for lam in (40, 80, 160)]
         + [("P05_P20_P50", "wmean", lam, 1) for lam in (40, 80, 160)] + [("P05_P20_P50", "wmean", 80, 4)]
         + [("P10_P30_P50", "cvar", lam, 1) for lam in (40, 80, 160)] + [("P10_P30_P50", "wmean", lam, 1) for lam in (40, 80, 160)])
assert len(CELLS) == 16
doc = json.loads((HERE / "variants15.json").read_text())
have = {v["name"] for v in doc["variants"]}
cells = []
for q, risk, lam, b in CELLS:
    name = f"srch_l{lam}_H6_b{b}_{q}_{risk}"
    lv = C.norm_levers({"srch": 1, "srch_lam": lam, "srch_H": 6, "srch_beam": b, "srch_q": q, "srch_risk": risk})
    cells.append({"name": name, "levers": lv})
(HERE / "variants15_l1.json").write_text(json.dumps({"n": len(cells), "variants": cells}, indent=1))
new = [c for c in cells if c["name"] not in have]
doc["variants"] += new
doc["n"] = len(doc["variants"])
(HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
print(len(cells), "cells,", len(new), "appended")
for c in cells:
    print(" ", c["name"])
