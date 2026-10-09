"""Amendment 1 (pipeline/AMENDMENT_1.md): the four added metrics in the research-loop gate, on synthetic rows."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "pipeline"))
import common as C  # noqa: E402

BASE = {"qoe": 2.0, "p1203": 3.0, "rebuffer_s": 2.0, "bitrate_mbps": 3.0, "switches": 8.0,
        "any_stall": 0.3, "longest_stall_s": 1.0, "startup_s": 0.5}


def _rows(ml: dict, n_rec: int = 60, per_rec: int = 2, seed: int = 0) -> list[dict]:
    rng = np.random.default_rng(seed)
    rows = []
    scen = [f"L{k}" for k in range(1, 11)]
    for i in range(n_rec):
        for j in range(per_rec):
            noise = rng.normal(0, 0.05)
            base = {k: v + noise for k, v in BASE.items()}
            mlv = {k: base[k] + ml.get(k, 0.0) for k in BASE}
            m = {b: dict(base) for b in C.BASELINES}
            m["bola"] = {k: v + 0.01 for k, v in base.items()}          # one clearly best baseline
            for s in range(C.N_SEEDS):
                m[f"ml_s{s}"] = dict(mlv)
            q = {k: v["qoe"] for k, v in m.items()}
            rows.append({"name": f"rec{i}#{j}", "scenario": scen[(i * per_rec + j) % 10], "q": q, "m": m})
    return rows


def test_clear_win_on_all_five_passes() -> None:
    g = C.gate(_rows({"qoe": 0.5, "p1203": 0.3, "rebuffer_s": -0.5, "bitrate_mbps": 0.2, "switches": -1.0}), 0.01)
    assert g["best_baseline"] == "bola"
    assert g["PASS_prereg"] and g["amendment1"]["pass"] and g["PASS"]


def test_each_added_metric_can_fail_alone() -> None:
    good = {"qoe": 0.5, "p1203": 0.3, "rebuffer_s": -0.5, "bitrate_mbps": 0.2, "switches": -1.0}
    for key, bad in (("p1203", -0.2), ("rebuffer_s", 3.0), ("bitrate_mbps", -0.5), ("switches", 4.0)):
        g = C.gate(_rows({**good, key: bad}), 0.01)
        assert g["PASS_prereg"], key
        assert not g["amendment1"]["pass"] and not g["PASS"], key


def test_non_inferiority_margin_allows_a_small_loss() -> None:
    # 0.4 s more rebuffer is inside the 0.5 s margin; 0.1 Mb/s less bitrate is inside 5% of 3 Mb/s
    g = C.gate(_rows({"qoe": 0.5, "p1203": 0.3, "rebuffer_s": 0.3, "bitrate_mbps": -0.1, "switches": 1.0}), 0.01)
    t = g["amendment1"]["tests"]
    assert t["rebuffer_s:pooled"]["pass"] and t["bitrate_mbps:pooled"]["pass"] and t["switches:pooled"]["pass"]


def test_hard_rebuffer_uses_only_l6_to_l10() -> None:
    g = C.gate(_rows({"qoe": 0.5, "p1203": 0.3, "rebuffer_s": -0.5, "bitrate_mbps": 0.2, "switches": -1.0}), 0.01)
    assert g["amendment1"]["tests"]["rebuffer_s:hard"]["n_windows"] == 60


def test_rows_without_metrics_cannot_pass() -> None:
    rows = _rows({"qoe": 0.5})
    for r in rows:
        del r["m"]
    g = C.gate(rows, 0.01)
    assert g["amendment1"]["evaluated"] is False and not g["PASS"]
