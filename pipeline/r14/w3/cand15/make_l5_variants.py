"""R14 W3 L5 `imit` cells -> variants15_l5.json and appended to variants15.json (idempotent; existing entries untouched).  python3 -I make_l5_variants.py
8 cells: policy (net of lambda 40, lambda 80); prior w 0.5 / 1 (lambda-40 net) and w 1 (lambda-80 net) on the two anchors.  Models: imit15/models/imit_lam{40,80}_r2.npz (DAgger round 2)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402

ANCH = ["c0.4_gnone_q0_vs1_la0.5_nr04_ct", "f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct"]
M = lambda lam: f"imit15/models/imit_lam{lam}_r2.npz"  # noqa: E731
doc = json.loads((HERE / "variants15.json").read_text())
byname = {v["name"]: v for v in doc["variants"]}
cells = [("imit_policy_lam40", {"imit": "policy", "imit_model": M(40)}), ("imit_policy_lam80", {"imit": "policy", "imit_model": M(80)})]
for a in ANCH:
    for lam, w in ((40, 0.5), (40, 1.0), (80, 1.0)):
        cells.append((f"{a}_imitprior_lam{lam}_w{w:g}", {**byname[a]["levers"], "imit": "prior", "imit_model": M(lam), "imit_w": w}))
out = []
for name, lv in cells:
    out.append({"name": name, "levers": C.norm_levers(lv)})
assert len(out) <= 8
(HERE / "variants15_l5.json").write_text(json.dumps({"n": len(out), "variants": out}, indent=1))
new = [c for c in out if c["name"] not in byname]
doc = json.loads((HERE / "variants15.json").read_text())      # re-read right before the write (shared file)
have = {v["name"] for v in doc["variants"]}
doc["variants"] += [c for c in new if c["name"] not in have]
doc["n"] = len(doc["variants"])
(HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
print(len(new), "new cells")
for c in out:
    print(" ", c["name"])
