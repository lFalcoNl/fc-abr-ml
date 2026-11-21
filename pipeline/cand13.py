"""R13 ML candidates: r11c and its successors (LEDGER R13-*), each five seeds ``ml_s0`` .. ``ml_s4``.

    specs(name) -> {"ml_s0": spec, ...}

``r11c`` is RP10's candidate unchanged (``p11_specs/cand_r11c.json`` through ``r11.ml_specs``). A successor is a file
``p13_specs/cand_<name>.json`` {"base": "r11c", "set": {field: value, ...}, "why": ...}: the base's seeds with those
fields replaced in every seed (fields of the ML spec, e.g. its stall price or its rule's arguments).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
SPECS = PIPE / "p13_specs"


def _r11c() -> dict[str, Any]:
    import r11
    c = json.loads((PIPE / "p11_specs" / "cand_r11c.json").read_text())["abandon11"]
    return r11.ml_specs(float("inf") if c["guard_s"] == "inf" else float(c["guard_s"]), c["min_k"], c["thr_scale"],
                        c["fill"], c["steady_min_k"], c["persist"])


def specs(name: str) -> dict[str, Any]:
    if name == "r11c":
        return _r11c()
    c = json.loads((SPECS / f"cand_{name}.json").read_text())
    base = specs(c["base"])
    out = {}
    for k, v in base.items():
        v = json.loads(json.dumps(v))
        for f, x in c.get("set", {}).items():
            v[f] = x
        for f, x in c.get("set_seed", {}).get(k, {}).items():
            v[f] = x
        if "abandon_args" in c:                       # the rule's argument tuple, by position: {index: value}
            rule, args = v["abandon"]
            args = list(args)
            for i, x in c["abandon_args"].items():
                args[int(i)] = x
            v["abandon"] = (rule, tuple(args))
        out[k] = v
    return out
