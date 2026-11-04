"""F3 variants on an anchor (an F1 cell or a wrapper cell of variants15.json) -> variants15_f3.json, and appended to variants15.json (idempotent; existing entries untouched).
  python3 -I make_f3_variants.py --anchor f1_c1_F2_t10_sw0.75 [--out variants15_f3.json]
Names = <anchor> + lever suffix (run15.suffix_f3)."""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402
import run15 as R  # noqa: E402

SETS = [dict(vu=0.5), dict(vu=1.0), dict(nr0=4), dict(nr0=8), dict(mu=2, md=3), dict(dd=4), dict(fu=14), dict(fu=20), dict(ct=1),
        dict(vu=0.5, nr0=4, ct=1), dict(vu=1.0, nr0=4, ct=1), dict(vu=0.5, nr0=4, mu=2, md=3, dd=4, ct=1)]


def f3_levers(anchor_levers, extra):
    lv = dict(anchor_levers)
    for k in ("vu", "nr0", "mu", "md", "dd", "fu", "ct"):
        lv.pop(k, None)
    lv.update(extra)
    return C.norm_levers(lv)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--anchor", required=True)
    ap.add_argument("--out", default="variants15_f3.json")
    a = ap.parse_args()
    doc = json.loads((HERE / "variants15.json").read_text())
    byname = {v["name"]: v for v in doc["variants"]}
    if a.anchor not in byname:
        raise SystemExit(f"unknown anchor {a.anchor}")
    alv = byname[a.anchor]["levers"]
    cells = [{"name": a.anchor + R.suffix_f3(f3_levers(alv, e)), "levers": f3_levers(alv, e)} for e in SETS]
    Path(HERE / a.out).write_text(json.dumps({"anchor": a.anchor, "n": len(cells), "variants": cells}, indent=1))
    new = [c for c in cells if c["name"] not in byname]
    doc["variants"] += new
    doc["n"] = len(doc["variants"])
    (HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
    print(len(cells), "F3 cells ->", a.out, f"({len(new)} appended to variants15.json, n={doc['n']})")
    for c in cells:
        print(" ", c["name"])


main()
