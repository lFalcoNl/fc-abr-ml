"""Round 5 variant definitions: deltas from n1 / n2 of round4/grid_v2.json. L1 = fill_cap c; L2 = retrained TTP nets (ttp8_parity14_s{5+k}, same seed->set mapping as ttp8_parity_s{5+k})."""
from __future__ import annotations

import copy
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R4 = HERE.parent / "round4"
TTP14 = "/home/user/fc-abr-ml/pipeline/r14/w3/retrain/out/V1/ttp/ttp8_parity14_s{}.npz"

# (id, base, fill_cap, ttp14, why)
DEFS = [
    ("p1", "n1", 0.05, False, "n1 + fill cap 0.05"), ("p2", "n1", 0.1, False, "n1 + fill cap 0.1"), ("p3", "n1", 0.2, False, "n1 + fill cap 0.2"),
    ("p4", "n2", 0.05, False, "n2 + fill cap 0.05"), ("p5", "n2", 0.1, False, "n2 + fill cap 0.1"), ("p6", "n2", 0.2, False, "n2 + fill cap 0.2"),
    ("q1", "n1", None, True, "n1 + retrained TTP nets"), ("q2", "n2", None, True, "n2 + retrained TTP nets"),
]


def canon(o) -> str:
    return json.dumps(o, sort_keys=True, separators=(",", ":"))


def base() -> dict:
    return {v["id"]: v for v in json.loads((R4 / "grid_v2.json").read_text())["variants"]}


def make(vid, b, cap, ttp14, why, extra=None) -> dict:
    v = copy.deepcopy(base()[b])
    var = dict(v["variant"])
    if cap is not None:
        var["fill_cap"] = cap
    specs = v["specs"]
    if ttp14:
        for s in range(5):
            specs[f"ml_s{s}"]["ttp_net"] = TTP14.format(5 + s)
    d = {"id": vid, "why": why, "delta_from": b, "delta": {"fill_cap": cap, "ttp14": ttp14}, "overrides": v["overrides"], "price_scale": v["price_scale"], "variant": var, "specs": specs}
    d["sha256"] = hashlib.sha256(canon({"variant": var, "specs": specs}).encode()).hexdigest()
    return d


def build(ids=None, defs=None) -> list[dict]:
    return [make(*d) for d in (defs or DEFS) if not ids or d[0] in ids]


GRID_DEFS = [
    ("r1", "n2", 0.1, False, "n2 + fill cap 0.1 (= p5: startup WINs vs all 6 arms, both strata; all VMAF vs Fugu -0.78 LOSS)"),
    ("r2", "n2", 0.15, False, "n2 + fill cap 0.15: between p5 (wins everything) and p6 (cap 0.2: still LOSS vs robustmpc/bba on 'all'), to find the knee"),
    ("r3", "n2", 0.2, False, "n2 + fill cap 0.2 (= p6: smaller VMAF cost, all VMAF vs Fugu -0.34, startup LOSS vs robustmpc/bba on 'all' by 0.05/0.21 s)"),
    ("r4", "n1", 0.1, False, "n1 + fill cap 0.1 (= p2)"),
    ("r5", "n5", 0.1, False, "n5 (n2 + lam x2: hard VMAF vs Fugu -1.24 vs n2 -1.39) + fill cap 0.1, to win back VMAF"),
    ("r6", "n5", 0.15, False, "n5 + fill cap 0.15"),
]
