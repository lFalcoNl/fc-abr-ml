"""claim6 equals claim5 under the strict spec, and non-inferiority margins behave as specified."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

from claim5 import claim5  # noqa: E402
from claim6 import STRICT, claim6  # noqa: E402

METRICS = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "startup_s")


def _rows(n: int = 300, ml_gain: float = 0.2, seed: int = 0) -> list[dict]:
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n):
        base = {m: float(abs(rng.normal(1.0, 0.5))) for m in METRICS}
        base["qoe_lin"] = float(rng.normal(12.0, 1.0))
        m = {"b": base}
        for s in range(5):
            ml = {k: v * (1 - ml_gain) for k, v in base.items()}
            ml["qoe_lin"] = base["qoe_lin"] + ml_gain + float(rng.normal(0, 0.05))
            ml["startup_s"] = base["startup_s"]
            m[f"ml_s{s}"] = ml
        rows.append({"name": f"puffer/s{i // 2}#0.{i % 2}", "m": m})
    return rows


def test_strict_spec_reproduces_claim5() -> None:
    rows = _rows()
    a = claim5(rows, ["b"], "superior", seed=11)
    b = claim6(rows, {"b": STRICT}, seed=11)
    assert a["PASS"] == b["PASS"]
    for u in a["units"]:
        for k5, t5 in a["units"][u]["b"]["tests"].items():
            m = k5.replace("_sup", "").replace("qoe_lin", "qoe_lin")
            m = "startup_s" if k5 == "startup_NI" else m
            t6 = b["units"][u]["b"]["tests"][m]
            assert abs(t5["p"] - t6["p"]) < 1e-12 and abs(t5["mean_diff_good"] - t6["mean_diff_good"]) < 1e-12


def test_non_inferiority_margin() -> None:
    rows = _rows(ml_gain=-0.02)          # the ML is 2% worse on stall metrics and 0.02 worse on QoE
    strict = claim6(rows, {"b": {"rebuffer_s": "sup"}}, seed=3)
    loose = claim6(rows, {"b": {"rebuffer_s": ("NI", 0.20, 0.0)}}, seed=3)
    assert not strict["PASS"] and loose["PASS"]
