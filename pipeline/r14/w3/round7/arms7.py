"""Round 7 arm definitions (kind: dash | released | ml). ML specs are the ready-to-use ones of the earlier grids (variant['specs'])."""
from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
COMPARATORS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu", "released_bba", "released_mpc"]
SRC = {"g0": "round1/grid.json", "h2": "round2/grid.json", "k3": "round3/grid.json", "n1": "round4/grid_v2.json", "n2": "round4/grid_v2.json"}


def canon(o) -> str:
    return json.dumps(o, sort_keys=True, separators=(",", ":"))


def arms() -> list[dict]:
    out = [{"id": c, "kind": "dash" if c.startswith("dashjs") else "released", "first_rung": 2 if c.startswith("dashjs") else 0} for c in COMPARATORS]
    for c in out:
        c["sha256"] = hashlib.sha256(canon(c).encode()).hexdigest()
    for vid, f in SRC.items():
        v = next(x for x in json.loads((W3 / f).read_text())["variants"] if x["id"] == vid)
        a = {"id": vid, "kind": "ml", "source": f, "why": v.get("why"), "overrides": v["overrides"], "variant": v.get("variant"), "specs": v["specs"],
             "source_variant_sha256": v["sha256"]}
        a["sha256"] = hashlib.sha256(canon({"variant": a["variant"], "specs": a["specs"]}).encode()).hexdigest()
        out.append(a)
        if vid == "k3":                                   # k3 with the startup fill (dp6) off
            b = copy.deepcopy(a)
            b["id"], b["why"] = "k3_nodp", "k3 with the startup fill off (variant without 'startup'): the first segments' decisions are rung 0, as the service arms' chunk 0"
            b["variant"] = {k: x for k, x in a["variant"].items() if k != "startup"}
            b["sha256"] = hashlib.sha256(canon({"variant": b["variant"], "specs": b["specs"]}).encode()).hexdigest()
            out.append(b)
    return out


def by_id() -> dict[str, dict]:
    return {a["id"]: a for a in arms()}
