"""R19m (startup_capacity_guard): below the guard goodput the capacity trigger does not fire; the goodput flag still does; otherwise as r19k."""

from __future__ import annotations

import random

from fcabr.state import Download, Observation
from fcabr.variants import named


def _run(name, scale, rtt_ms, n=4, seed=1):
    ctl = named.build_named(seed, name)
    rng = random.Random(3)
    last, buf = ctl.first_rung(), 0.0
    for k in range(1, n):
        size = ctl.media.size_row(k - 1)[last]
        kbps = scale * rng.uniform(0.95, 1.05)
        dl = rtt_ms / 1000 + size / kbps
        buf = max(0.0, buf - dl) + ctl.media.segment_s
        last = ctl.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt_ms, size / dl)))
    return ctl


def test_guard_blocks_slow_goodput_but_not_fast() -> None:
    # high capacity but rtt-bound first download: goodput = 1435 kbit / (0.4 + ...) < 6000
    g, k = _run("r19m_c1", 30000.0, 400.0), _run("r19k_c1", 30000.0, 400.0)
    assert k._cp_fast and not g._cp_fast
    # fast link: both fire (goodput flag)
    assert _run("r19m_c1", 60000.0, 10.0)._cp_fast
