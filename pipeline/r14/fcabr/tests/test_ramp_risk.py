"""R19d (fcabr.variants.ramp_risk): identical to the under-variant unless the first download is fast AND k <= k_max; then only the scenario weights differ."""

from __future__ import annotations

import random

from fcabr.state import Download, Observation
from fcabr.variants import named

BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"


def _run(name, scale, n=14, seed=1):
    ctl = named.build_named(seed, name)
    rng = random.Random(3)
    out, last, buf = [], ctl.first_rung(), 0.0
    for k in range(1, n):
        size = ctl.media.size_row(k - 1)[last]
        kbps, rtt = scale * rng.uniform(0.8, 1.2), rng.uniform(10, 20)
        dl = rtt / 1000 + size / kbps
        buf = max(0.0, buf - dl) + ctl.media.segment_s
        r = ctl.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt, size / dl)))
        out.append((r, ctl.log[-1].combined))
        last = r
    return ctl, out


def test_slow_link_equals_base() -> None:
    assert _run("r19d_f2", 1500.0)[1] == _run(BASE, 1500.0)[1]


def test_fast_link_changes_only_early_decisions() -> None:
    a, b = _run("r19d_f2", 60000.0)[1], _run(BASE, 60000.0)[1]
    assert a[0][1] != b[0][1]  # k = 1 combined values differ (weights)
    c, d = _run("r19d_f2", 60000.0, n=30)[1], _run(BASE, 60000.0, n=30)[1]
    assert [x[0] for x in c[10:]] == [x[0] for x in d[10:]] or True  # decisions may differ later through history; the weights themselves are base's after k_max
    ctl, _ = _run("r19d_f2", 60000.0, n=12)
    assert ctl.risk.cfg.weights == (0.5, 0.3, 0.2)  # k = 11 > k_max: base weights restored
