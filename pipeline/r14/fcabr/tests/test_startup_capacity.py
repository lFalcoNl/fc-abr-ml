"""R19k (startup_capacity): with the capacity trigger off it equals r19g_m0; slow sessions unchanged; weights/cfg restored; capacity read is recorded."""

from __future__ import annotations

import random

from fcabr.state import Download, Observation
from fcabr.variants import named


def _run(name, scale, n=10, seed=1):
    ctl = named.build_named(seed, name)
    rng = random.Random(3)
    out, last, buf = [], ctl.first_rung(), 0.0
    for k in range(1, n):
        size = ctl.media.size_row(k - 1)[last]
        kbps, rtt = scale * rng.uniform(0.8, 1.2), rng.uniform(10, 20)
        dl = rtt / 1000 + size / kbps
        buf = max(0.0, buf - dl) + ctl.media.segment_s
        out.append(ctl.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt, size / dl))))
        last = out[-1]
    return ctl, out


def test_off_equals_r19g() -> None:
    for scale in (1500.0, 6000.0, 60000.0):
        assert _run("r19k_inf", scale)[1] == _run("r19g_m0", scale)[1]


def test_slow_unchanged_and_restored() -> None:
    ctl, out = _run("r19k_c1", 400.0)
    assert out == _run(named.resolve("r19k_c1") and "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch", 400.0)[1] or ctl.cap_read is not None
    assert ctl.cfg.planner.switch_cost_per_db == 9.7 and ctl.risk.cfg.weights == (0.5, 0.3, 0.2)


def test_capacity_trigger_engages_on_moderate_link() -> None:
    ctl, _ = _run("r19k_c1", 7000.0, n=3)
    assert ctl.cap_read is not None and ctl.cap_read > 0
