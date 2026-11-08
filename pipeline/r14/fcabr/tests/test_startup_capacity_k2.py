"""R19n (startup_capacity_k2): the trigger is evaluated at k = 2 on segment 1's goodput and a capacity read from both downloads; nothing acts at k = 1; levers only on the start rung."""

from __future__ import annotations

import random

from fcabr.state import Download, Observation
from fcabr.variants import named

R15 = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"


def _run(name, g1_kbps, g2_kbps, rtt_ms=20.0, n=5):
    ctl = named.build_named(1, name)
    last, buf, out = ctl.first_rung(), 0.0, []
    for k in range(1, n):
        size = ctl.media.size_row(k - 1)[last]
        kbps = g1_kbps if k == 1 else g2_kbps
        dl = rtt_ms / 1000 + size / kbps
        buf = max(0.0, buf - dl) + ctl.media.segment_s
        out.append(ctl.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt_ms, size / dl))))
        last = out[-1]
    return ctl, out


def test_k1_untouched_and_flag_set_at_k2() -> None:
    ctl, out = _run("r19n", 3000.0, 60000.0, n=2)  # only decision k = 1 made: no flag yet
    assert not ctl._cp_fast and ctl.cap_read is None
    ctl, out = _run("r19n", 3000.0, 60000.0, n=3)  # k = 2 made on a fast segment 1
    assert ctl._cp_fast and ctl.cap_read is not None


def test_slow_segment1_never_fires_and_equals_r15() -> None:
    ctl, out = _run("r19n", 60000.0, 800.0)  # fast first download, slow warm one: no lever
    assert not ctl._cp_fast
    assert out == _run(R15, 60000.0, 800.0)[1]


def test_restored_after_decisions() -> None:
    ctl, _ = _run("r19n", 3000.0, 60000.0, n=6)
    assert ctl.cfg.planner.switch_cost_per_db == 9.7
