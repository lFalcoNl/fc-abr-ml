"""R14 W3 v4 levers (vs / la / ca) -> variants15_v4.json and appended to variants15.json (idempotent; existing entries untouched).  python3 -I make_v4_variants.py
Names = anchor + the requested literal suffix.  vs1 == vu1 (see candidate15.norm_levers): a requested cell whose normalised levers equal an existing/earlier cell is NOT
appended; it is listed under 'aliases' (name -> the cell it equals)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402

A1, A2, A3 = "c0.5_gnone_q0_vu1_nr04_ct", "c0.4_gnone_q0", "f1_c1_Fnone_sw0.75_fs0.5"
REQ = [(A1, "_vs1", dict(vs=1)), (A1, "_vs1.5", dict(vs=1.5)), (A1, "_la0.5", dict(la=0.5)), (A1, "_la1", dict(la=1.0)), (A1, "_vs1_la0.5", dict(vs=1, la=0.5)),
       (A2, "_vu1_nr04_ct", dict(vu=1, nr0=4, ct=1)), (A2, "_vs1_nr04_ct", dict(vs=1, nr0=4, ct=1)), (A2, "_vs1_la0.5_nr04_ct", dict(vs=1, la=0.5, nr0=4, ct=1)),
       (A3, "_ca0.5", dict(ca=0.5)), (A3, "_ca1.5", dict(ca=1.5)), (A3, "_vu1_nr04_ct", dict(vu=1, nr0=4, ct=1)), (A3, "_vu1_nr04_ct_ca1.5", dict(vu=1, nr0=4, ct=1, ca=1.5))]
doc = json.loads((HERE / "variants15.json").read_text())
byname = {v["name"]: v for v in doc["variants"]}
seen = {json.dumps(C.norm_levers(v["levers"]), sort_keys=True): v["name"] for v in doc["variants"]}
cells, aliases = [], {}
for anchor, suf, ex in REQ:
    lv = C.norm_levers({**byname[anchor]["levers"], **ex})
    name = anchor + suf
    key = json.dumps(lv, sort_keys=True)
    if key in seen and seen[key] != name:
        aliases[name] = seen[key]
        continue
    if name in byname:
        continue
    seen[key] = name
    cells.append({"name": name, "levers": lv})
Path(HERE / "variants15_v4.json").write_text(json.dumps({"n": len(cells), "aliases": aliases, "variants": cells}, indent=1))
doc["variants"] += cells
doc["n"] = len(doc["variants"])
(HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
print(len(cells), "new cells; aliases:", aliases)
for c in cells:
    print(" ", c["name"])
