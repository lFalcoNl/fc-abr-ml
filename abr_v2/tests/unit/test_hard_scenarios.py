"""Hard-scenario study (HARD_SCENARIO_RULE.md): seed isolation, metrics, and the planners' physics."""
from __future__ import annotations

import math

import numpy as np
import pytest

from abr.config import Config, LadderConfig
from abr.data.traces import Trace, TraceSample
from abr.eval.extra_metrics import benchmark_metrics, p1203_input, session_metrics, tail_stats
from abr.eval.metrics import Session, faithful_qoe
from abr.eval.simulator import _download_time_s
from abr.hard_suite import CONFIRM_SEEDS, DEV_SEEDS, HARD_TYPES, hard_suite
from abr.policy.lookahead import _Channel, causal_features
from abr.training.qplan import features_batch


def test_hard_seed_pools_are_disjoint_from_every_other_pool() -> None:
    s = Config().seeds
    used = set(s.train) | set(s.val) | set(s.eval)
    assert not set(DEV_SEEDS) & used
    assert not set(CONFIRM_SEEDS) & used
    assert not set(DEV_SEEDS) & set(CONFIRM_SEEDS)
    # derived training variants (seed * 1000 + k) never reach the dev or confirmation pools
    assert min(t * 1000 for t in s.train) > max(CONFIRM_SEEDS)


def test_hard_suite_is_the_five_volatile_types() -> None:
    suite = hard_suite((300, 301))
    assert {g for g, _ in suite} == set(HARD_TYPES)
    assert len(HARD_TYPES) == 5 and len(suite) == 10


def _session(rungs: list[int], rebuf: list[float], startup: float = 0.5) -> Session:
    return Session(rungs=tuple(rungs), rebuffer_s=tuple(rebuf), ladder=LadderConfig(), startup_s=startup)


def test_session_metrics_primary_is_the_faithful_qoe() -> None:
    s = _session([3, 4, 4, 2, 2], [0.0, 0.0, 1.5, 0.0, 0.0])
    m = session_metrics(s, with_p1203=False)
    assert m["qoe"] == pytest.approx(faithful_qoe(s, 16.0).qoe)
    assert m["stall_events"] == 1 and m["any_stall"] == 1.0
    assert m["hd_share"] == pytest.approx(2 / 5)          # rung 4 = 3000 kbps
    assert m["switches"] == 2
    # log QoE: log(R / R_min) utility, stall weight 2.66, the startup wait priced like a stall
    lq = [math.log(LadderConfig().bitrates_kbps[r] / 200.0) for r in s.rungs]
    expect = (sum(lq) - 2.66 * (1.5 + 0.5) - sum(abs(lq[i] - lq[i - 1]) for i in range(1, 5))) / 5
    assert m["log_qoe"] == pytest.approx(expect)


def test_p1203_input_places_startup_and_stalls_on_media_time() -> None:
    s = _session([0, 0, 5], [0.0, 0.0, 2.0], startup=1.0)
    r = p1203_input(s)
    seg = LadderConfig().segment_duration_s
    assert r["I23"]["stalling"] == [[0.0, 1.0], [round(2 * seg, 6), 2.0]]
    assert [x["bitrate"] for x in r["I13"]["segments"]] == [200, 6000]
    assert r["I13"]["segments"][0]["duration"] == pytest.approx(2 * seg)


def test_vectorised_download_matches_the_simulator() -> None:
    rng = np.random.default_rng(3)
    bw = rng.uniform(150, 9000, size=64)
    tr = Trace("x", 0, tuple(TraceSample(float(b), 60, 40, 1, 0, 0) for b in bw))
    ch = _Channel(bw[None, :])
    for t0, size in ((0.0, 800.0), (0.3, 24000.0), (5.7, 64000.0), (12.25, 3000.0)):
        want = _download_time_s(tr, t0, size, 0.06)
        got = ch.download(np.zeros(1, dtype=np.int64), np.asarray([t0]), np.asarray([size]), np.asarray([0.06]))
        assert got[0] == pytest.approx(want, rel=1e-9, abs=1e-9)


def test_batched_features_match_the_scalar_features() -> None:
    rng = np.random.default_rng(0)
    for n in range(1, 9):
        h = list(rng.uniform(100, 9000, size=n))
        f, _ = causal_features(h, [60.0, 150.0], True)
        fb = features_batch(np.asarray([[np.nan] * (8 - n) + h]), np.asarray([150.0]), np.asarray([60.0]))
        assert np.allclose(f, fb[0])


def test_benchmark_metrics_decompose_the_qoe_and_count_oscillations() -> None:
    s = _session([3, 4, 3, 3, 5, 0], [0.0, 0.0, 1.5, 0.0, 0.0, 0.5], startup=0.5)
    m = benchmark_metrics(s)
    q = faithful_qoe(s, 16.0)
    assert m["qoe_utility"] - m["qoe_stall_pen"] - m["qoe_smooth_pen"] == pytest.approx(q.qoe)
    assert m["longest_stall_s"] == 1.5
    assert m["lowest_share"] == pytest.approx(1 / 6)
    # switches +1, -1, +2, -5: (+1,-1) and (+2,-5) are reversals within 3 segments; (-1,+2) too
    assert m["oscillations"] == 3.0
    assert m["switch_size"] == pytest.approx((1 + 1 + 2 + 5) / 4)
    seg = LadderConfig().segment_duration_s
    assert m["stalls_per_min"] == pytest.approx(60 * 2 / (6 * seg))
    assert "low_buffer_share" not in m and "decide_ms" not in m       # not recorded on this session
    ext = session_metrics(s, with_p1203=False, extended=True)
    assert ext["qoe"] == pytest.approx(q.qoe) and ext["oscillations"] == 3.0


def test_tail_stats_cvar_is_the_mean_of_the_worst_tenth() -> None:
    t = tail_stats(list(range(20)))
    assert t["cvar10"] == pytest.approx(0.5) and t["median"] == pytest.approx(9.5)
    assert tail_stats([3.0])["cvar10"] == 3.0
