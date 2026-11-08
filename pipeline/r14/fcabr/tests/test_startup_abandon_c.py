"""R19b / R19c (fcabr.variants.startup_abandon_c): act at k = 1 and only after an abandoned segment 0; otherwise decisions equal R19a's / R15's."""

from __future__ import annotations

import random

from fcabr import frozen
from fcabr.state import Download, Observation
from fcabr.variants import named

BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"


def _run(name: str, abandoned: bool, seed: int = 2, n: int = 14):
    ctl = named.build_named(seed, name)
    rng = random.Random(5)
    out, last, buf = [], ctl.first_rung(), 0.0
    for k in range(1, n):
        rung_in = 0 if (k == 1 and abandoned) else last
        size = ctl.media.size_row(k - 1)[rung_in]
        kbps, rtt = rng.choice([400.0, 2000.0, 9000.0]) * rng.uniform(0.7, 1.3), rng.uniform(40, 200)
        final = rtt / 1000 + size / kbps
        total = final + (1.7 if (k == 1 and abandoned) else 0.0)
        buf = max(0.0, buf - total) + ctl.media.segment_s
        r = ctl.decide(Observation(k, buf, k > 1, rung_in, Download(size, total, rtt, size / final)))
        out.append((r, ctl.log[-1].values))
        last = r
    return ctl, out


def test_base_and_r19a_unchanged() -> None:
    assert frozen.verify(BASE) == []
    assert named.tree_sha256("r19a").startswith("caa23669")


def test_without_abandon_all_variants_equal() -> None:
    ref = _run(BASE, False)[1]
    for v in ("r19a", "r19b", "r19c"):
        assert _run(v, False)[1] == ref, v


def test_fix_c_replaces_first_observation_only() -> None:
    a, _ = _run("r19a", True)
    b, _ = _run("r19b", True)
    ta, tb = a.history.times_s[0], b.history.times_s[0]
    assert tb < ta and abs(tb - a.history.sizes_kbit[0] / a.history.goodputs_kbps[0]) < 1e-9
    assert a.history.times_s[1:3] != [] and b.history.sizes_kbit[0] == a.history.sizes_kbit[0]


def test_lock_mirror_only_in_r19c() -> None:
    b, _ = _run("r19b", True, n=3)
    c, _ = _run("r19c", True, n=3)
    assert b._lock_until < 0 and c._lock_until > 0
    c2, _ = _run("r19c", True, n=2)
    assert c2.log[0].in_lock  # decision k = 1 itself already sees the lock
