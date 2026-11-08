"""R19e (fcabr.variants.startup_abandon_e): min_saving_s = 0 equals r19b; a threshold suppresses exactly the firings whose saving is below it; no firing is invented."""

from __future__ import annotations

import random

from fcabr.ttp import CapacityPath
from fcabr.variants import named


def _paths(n=300):
    rng = random.Random(11)
    for j in range(n):
        base = rng.choice([150.0, 400.0, 900.0, 1500.0, 9000.0])
        yield CapacityPath(tuple(max(30.0, base * rng.uniform(0.2, 1.8)) for _ in range(rng.choice([8, 20, 60]))), 0.0, 1.0), rng.uniform(0.01, 0.4), j * 0.37


def test_zero_threshold_equals_r19a_rule() -> None:
    a, e = named.build_named(0, "r19a"), named.build_named(0, "r19e_s0")
    sizes = a.media.size_row(0)
    for path, rtt, t0 in _paths():
        a.abandon.reset(); e.abandon.reset()
        fa = a.abandon.fetch(path, t0, 2, sizes, rtt, 4.0, 0.0, False)
        fe = e.abandon.fetch(path, t0, 2, sizes, rtt, 4.0, 0.0, False)
        assert fa == fe


def test_threshold_only_suppresses() -> None:
    e0, e2 = named.build_named(0, "r19e_s0"), named.build_named(0, "r19e_s4")
    sizes = e0.media.size_row(0)
    fired = supp = 0
    for path, rtt, t0 in _paths():
        e0.abandon.reset(); e2.abandon.reset()
        f0 = e0.abandon.fetch(path, t0, 2, sizes, rtt, 4.0, 0.0, False)
        f2 = e2.abandon.fetch(path, t0, 2, sizes, rtt, 4.0, 0.0, False)
        s = e2.abandon.segment0
        if f0.abandoned:
            fired += 1
            if f2.abandoned:
                assert f2 == f0 and s["saving_s"] >= 4.0
            else:
                supp += 1
                assert s["saving_s"] < 4.0 and f2.rung == 2
        else:
            assert f2 == f0
    assert fired > 5 and supp >= 1
