"""Round 6 lever-check variants: deltas from n2 (round4/grid_v2.json). a* = R1 p0; b* = R2 g; c* = R1+R2 (filled in after the first phase)."""
from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
R4 = HERE.parent / "round4"

DEFS = [("a1", {"stall_p0": 0.02}), ("a2", {"stall_p0": 0.05}), ("a3", {"stall_p0": 0.1}), ("b1", {"conf_g": 0.5}), ("b2", {"conf_g": 0.7})]
EXTRA = HERE / "combo.json"          # {"c1": {"stall_p0":..,"conf_g":..}}


def canon(o) -> str:
    return json.dumps(o, sort_keys=True, separators=(",", ":"))


def build(ids=None) -> list[dict]:
    n2 = next(v for v in json.loads((R4 / "grid_v2.json").read_text())["variants"] if v["id"] == "n2")
    defs = list(DEFS) + (list(json.loads(EXTRA.read_text()).items()) if EXTRA.exists() else [])
    out = []
    for vid, delta in defs:
        if ids and vid not in ids:
            continue
        v = copy.deepcopy(n2)
        var = {**v["variant"], **delta}
        out.append({"id": vid, "delta_from": "n2", "delta": delta, "overrides": v["overrides"], "variant": var, "specs": v["specs"],
                    "sha256": hashlib.sha256(canon({"variant": var, "specs": v["specs"]}).encode()).hexdigest()})
    return out
