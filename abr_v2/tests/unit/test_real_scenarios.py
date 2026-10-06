"""Real-scenario construction (data/real_scenarios.py): labels, levels, and a leak-free split."""

from __future__ import annotations

import numpy as np

from abr.data.real_scenarios import candidates, scenario_of, select, split
from abr.data.traces import Trace, TraceSample


def _rec(name: str, level: float, var: float, n: int = 600, seed: int = 0) -> Trace:
    rng = np.random.default_rng(seed)
    bw = np.maximum(50.0, level * np.exp(rng.normal(0, var, n)))
    return Trace(name=name, seed=0, samples=tuple(TraceSample(float(b), 50.0, 0.0, 0.0, 0.0, 0.0) for b in bw))


def test_labels_from_paths() -> None:
    assert scenario_of("norway_3g/metro/report.2010-09-29_0852CEST") == "norway_3g:metro"
    assert scenario_of("norway_3g_full/tram.ljabru-jernbanetorget/report.x") == "norway_3g:tram"
    assert scenario_of("belgium_4g/report_bicycle_0003") == "belgium_4g:bicycle"
    assert scenario_of("ireland_5g/Driving/B_2019_p0") == "ireland_5g:driving"
    assert scenario_of("belgium_4g/report_unknown_1") is None


def test_levels_and_split() -> None:
    recs = []
    modes = ["bus", "metro", "tram", "ferry", "car", "train"]
    for i, m in enumerate(modes):
        for k in range(6):
            recs.append(_rec(f"norway_3g/{m}/r{k}", 300.0 + 400 * i, 0.2 + 0.1 * (5 - i), seed=10 * i + k))
    for i, m in enumerate(["foot", "bicycle", "bus", "tram", "train", "car"]):
        for k in range(5):
            recs.append(_rec(f"belgium_4g/report_{m}_{k:04d}", 4000.0 + 900 * i, 0.3, seed=100 + 10 * i + k))
    chosen = select(candidates(recs))
    assert [c.level for c in chosen] == ["easy"] * 2 + ["medium"] * 3 + ["hard"] * 5
    assert chosen[0].index <= chosen[-1].index
    for c in chosen:
        s = split(c)
        names = {k: {t.name for t in v} for k, v in s.items()}
        assert len(names["test"]) >= 2 and len(names["val"]) >= 1 and names["train"]
        assert not (names["train"] & names["test"]) and not (names["val"] & names["test"])
