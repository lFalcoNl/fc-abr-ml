"""R14 W3 L3 `up` / L4 `ab` cells -> variants15_l34.json and appended to variants15.json (idempotent; existing entries untouched).  python3 -I make_l34_variants.py
12 cells = 2 anchors x {up alone (conservative, aggressive), ab alone (calibrated-conservative, calibrated-active), up+ab (the two pairings)}.
Settings: up (F_up s, w_up) = (10, 1) conservative, (6, 2) aggressive;  ab (ab_ts, ab_g) = (1.25, 2) the T1-style pick on the burned browser rows (calib_ab.py), (1.5, 2) the active point."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402

ANCH = ["c0.4_gnone_q0_vs1_la0.5_nr04_ct", "f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct"]
UPA, UPB = dict(up_f=10, up_w=1), dict(up_f=6, up_w=2)
ABA, ABB = dict(ab_ts=1.25, ab_g=2), dict(ab_ts=1.5, ab_g=2)
REQ = [("_up10w1", UPA), ("_up6w2", UPB), ("_abts1.25g2", ABA), ("_abts1.5g2", ABB), ("_up10w1_abts1.25g2", {**UPA, **ABA}), ("_up6w2_abts1.5g2", {**UPB, **ABB})]
doc = json.loads((HERE / "variants15.json").read_text())
byname = {v["name"]: v for v in doc["variants"]}
cells = []
for a in ANCH:
    for suf, ex in REQ:
        name = a + suf
        lv = C.norm_levers({**byname[a]["levers"], **ex})
        if name in byname:
            continue
        cells.append({"name": name, "levers": lv})
assert len(cells) <= 12
(HERE / "variants15_l34.json").write_text(json.dumps({"n": len(cells), "variants": cells}, indent=1))
doc["variants"] += cells
doc["n"] = len(doc["variants"])
(HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
print(len(cells), "new cells")
for c in cells:
    print(" ", c["name"])
