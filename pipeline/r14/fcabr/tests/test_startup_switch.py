"""R19g (fcabr.variants.startup_switch): multiplier 1 equals the under variant; slow sessions untouched; fast sessions change only decisions k <= k_max on the start rung."""

from __future__ import annotations

import json
import random
from pathlib import Path

from fcabr.state import Download, Observation
from fcabr.variants import named, startup_switch as SW  # noqa: N812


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


def test_slow_equals_under() -> None:
    assert _run("r19g_m0", 1500.0)[1] == _run("r19f", 1500.0)[1]


def test_multiplier_one_equals_under() -> None:
    v = json.loads((SW.VARIANTS / "r19g_m0.json").read_text())
    p = Path(SW.VARIANTS / "tmp_m1.json")
    p.write_text(json.dumps({**v, "name": "tmp_m1", "multiplier": 1.0}))
    try:
        c = SW.build_controller(1, p)
        c2, o2 = _run("r19f", 60000.0)
        rng = random.Random(3)
        last, buf, out = c.first_rung(), 0.0, []
        for k in range(1, 10):
            size = c.media.size_row(k - 1)[last]
            kbps, rtt = 60000.0 * rng.uniform(0.8, 1.2), rng.uniform(10, 20)
            dl = rtt / 1000 + size / kbps
            buf = max(0.0, buf - dl) + c.media.segment_s
            out.append(c.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt, size / dl))))
            last = out[-1]
        assert out == o2
    finally:
        p.unlink()


def test_fast_session_leaves_start_rung_earlier() -> None:
    a, b = _run("r19g_m0", 60000.0)[1], _run("r19f", 60000.0)[1]
    assert a[0] >= b[0] and a[0] > 2  # k = 1 already moves up when the cost is waived
    ctl, _ = _run("r19g_m0", 60000.0, n=12)
    assert ctl.cfg.planner.switch_cost_per_db == 9.7  # restored after every decision
