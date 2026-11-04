"""R14 W3 ablation cells -> variants15_abl_<anchor>.json and appended to variants15.json (idempotent; existing entries untouched).
  python3 -I make_ablation_variants.py --anchor <variant name>      (LEDGER 488475f3: each learned component replaced alone and all together, SEL only)

Cells (names <anchor>_<suffix>): the anchor itself (copied as is, reference), _abhm, _abnottp, _abnostall, _aba1, _aball, and sw15 (c0_gnone_q0) for reference; plus _abhmsp
(ab_hm with the fixed multiplicative spread 0.6/1.0/1.2 instead of the point forecast; a sensitivity of the forecaster ablation, not part of ab_all).
Rules: (1) an anchor with rq: the ab_hm / ab_all cells drop rq / rq_slowonly (the quantile net's recalibration has nothing to recalibrate; candidate15 refuses the pair) -- the cell
records "dropped": ["rq", ...];  (2) an srch anchor has no TTP net and no stall classifier: _abnottp / _abnostall are not generated (refused by norm_levers), `_aball` = ab_hm + ab_a1.
Levers are normalised with candidate15.norm_levers (ab_all expands to the individual keys)."""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate15 as C  # noqa: E402

SW15 = "c0_gnone_q0"


def cells_for(anchor: str, byname: dict) -> list[dict]:
    if anchor not in byname:
        raise SystemExit(f"anchor {anchor!r} not in variants15.json")
    base = dict(byname[anchor]["levers"])
    srch = bool(C.norm_levers(base).get("srch"))
    cells = [{"name": anchor, "levers": C.norm_levers(base), "note": "anchor (reference)"}]
    plan = [("_abhm", {"ab_hm": 1}), ("_abhmsp", {"ab_hm": "spread"})]
    if not srch:
        plan += [("_abnottp", {"ab_nottp": 1}), ("_abnostall", {"ab_nostall": 1})]
    plan += [("_aba1", {"ab_a1": 1}), ("_aball", {"ab_all": 1})]
    for suf, ex in plan:
        lv = {**base, **ex}
        dropped = []
        if ("ab_hm" in ex or "ab_all" in ex):
            for k in ("rq", "rq_slowonly"):
                if lv.get(k) not in (None, 0, False, "none", "None"):
                    dropped.append(k)
                lv.pop(k, None)
        note = ("srch anchor: " if srch else "") + ("; ".join(filter(None, [f"dropped {dropped} (nothing to recalibrate under ab_hm)" if dropped else "",
                                                                          "ab_all = ab_hm + ab_a1 (srch has no TTP net / stall classifier)" if srch and "ab_all" in ex else ""])) or "single replacement")
        c = {"name": anchor + suf, "levers": C.norm_levers(lv), "note": note}
        if dropped:
            c["dropped"] = dropped
        cells.append(c)
    if SW15 in byname:
        cells.append({"name": SW15, "levers": C.norm_levers(byname[SW15]["levers"]), "note": "sw15 reference"})
    return cells


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--anchor", required=True)
    a = ap.parse_args()
    doc = json.loads((HERE / "variants15.json").read_text())
    byname = {v["name"]: v for v in doc["variants"]}
    cells = cells_for(a.anchor, byname)
    (HERE / f"variants15_abl_{a.anchor}.json").write_text(json.dumps({"anchor": a.anchor, "n": len(cells), "variants": cells}, indent=1) + "\n")
    doc = json.loads((HERE / "variants15.json").read_text())          # re-read right before the write (shared file)
    have = {v["name"] for v in doc["variants"]}
    new = [{"name": c["name"], "levers": c["levers"]} for c in cells if c["name"] not in have]
    doc["variants"] += new
    doc["n"] = len(doc["variants"])
    (HERE / "variants15.json").write_text(json.dumps(doc, indent=1))
    print(a.anchor, ":", len(cells), "cells,", len(new), "new in variants15.json")
    for c in cells:
        print(" ", c["name"], "-", c["note"])


if __name__ == "__main__":
    main()
