"""R13: claim13 on synthetic rows: a clearly better ML passes everything; a worse one fails; the browser analysis needs
all 6000 windows; the simulator target counts 6 units x 6 comparators x 10 tests."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import claim13  # noqa: E402

BASE = {"qoe_lin": 12.0, "rebuffer_s": 0.2, "rebuffer_ratio": 0.001, "stall_count": 0.1, "longest_stall_s": 0.1,
        "stalled": 0.05, "p1203": 4.0, "startup_s": 0.5, "bitrate_mbps": 13.0, "ssim_db": 20.5, "ssim_qoe": 18.6,
        "ssim_var_db": 2.0}


def rows(n: int, better: bool, labs: list[str]) -> list[dict]:
    rng = np.random.default_rng(0)
    out = []
    for i in range(n):
        m = {}
        for lab in labs:
            noise = {k: v * (1 + 0.005 * rng.standard_normal()) for k, v in BASE.items()}
            if lab.startswith("ml") and better:
                noise.update(qoe_lin=noise["qoe_lin"] + 1, rebuffer_s=0.0, rebuffer_ratio=0.0, stall_count=0.0,
                             longest_stall_s=0.0, stalled=0.0, p1203=noise["p1203"] + 0.3)
            if lab.startswith("ml") and not better:
                noise["qoe_lin"] -= 1
            m[lab] = noise
        out.append({"name": f"rec{i % 300}#{i}", "m": m})
    return out


def test_browser_final():
    labs = ["ml", *claim13.COMPARATORS]
    good = claim13.final(rows(claim13.RP_WINDOWS, True, labs), 1)
    assert good["decision"] == "PASS" and good["of"] == 60
    assert claim13.final(rows(claim13.RP_WINDOWS, False, labs), 1)["decision"] == "FAIL"
    try:
        claim13.final(rows(100, True, labs), 1)
        raise AssertionError("must need all windows")
    except ValueError:
        pass


def test_sim_target_counts():
    ml = [f"ml_s{k}" for k in range(5)]
    t = claim13.sim_target(rows(300, True, [*ml, *claim13.COMPARATORS]), ml, {c: c for c in claim13.COMPARATORS}, 1)
    assert t["of"] == 360 and t["PASS"]
    assert set(t["units"]["mean"]["comparators"]["fugu"]["secondary"]) == {"ssim_qoe", "ssim_var_db"}
