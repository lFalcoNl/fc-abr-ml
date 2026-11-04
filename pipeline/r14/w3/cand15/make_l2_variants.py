"""R14 W3 L2 levers (rq / rq_slowonly: forecaster quantile recalibration, recal15/) -> variants15_l2.json and appended to variants15.json (idempotent; existing
entries untouched).  4 anchors x {rq, rq_slowonly} = 8 cells.   python3 -I make_l2_variants.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402

ANCHORS = ["c0.4_gnone_q0", "c0.4_gnone_q0_vs1_la0.5_nr04_ct", "f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct", "f1_c1_Fnone_sw0.75"]
REQ = [(a, suf, ex) for a in ANCHORS for suf, ex in (("_rq", dict(rq=1)), ("_rqs", dict(rq_slowonly=1)))]
doc = json.loads((HERE / "variants15.json").read_text())
byname = {v["name"]: v for v in doc["variants"]}
cells = []
for anchor, suf, ex in REQ:
    name = anchor + suf
    lv = C.norm_levers({**byname[anchor]["levers"], **ex})
    if name in byname:
        assert byname[name]["levers"] == lv, name
        cells.append(byname[name])
        continue
    cells.append({"name": name, "levers": lv})
Path(HERE / "variants15_l2.json").write_text(json.dumps({"n": len(cells), "variants": cells}, indent=1))
new = [c for c in cells if c["name"] not in byname]
doc["variants"] += new
doc["n"] = len(doc["variants"])
(HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
print(len(new), "new cells appended;", len(cells), "in variants15_l2.json")
for c in cells:
    print(" ", c["name"])
