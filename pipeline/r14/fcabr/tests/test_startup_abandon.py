"""R19 fix A (fcabr.variants.startup_abandon): segment 0 abandons exactly when the dashjs14 simulator arm's
AbandonRequestsRule does (same Fetch on random capacity paths, the declared ladder equal); every later request and every
decision is the base's (R15's); the base still verifies against its frozen manifest; only the name differs in the config."""

from __future__ import annotations

import dataclasses
import random
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from fcabr import frozen
from fcabr.config import CONFIGS, load_config
from fcabr.state import Download, Observation
from fcabr.ttp import CapacityPath
from fcabr.variants import named
from fcabr.variants import startup_abandon as SA  # noqa: N812

BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
CAND = "r19a"
ROOT = Path(__file__).resolve().parents[4]


def _ref():
    """The dashjs14 arm's abandon rule (None when the simulator stack is not in this checkout)."""
    w3 = ROOT / "pipeline" / "r14" / "w3"
    paths = [ROOT / "abr_v2" / "src", ROOT / "pipeline", w3 / "ladder14", w3 / "sim14"]
    if not all(p.is_dir() for p in paths):
        return None
    sys.path[:0] = [str(p) for p in paths]
    try:
        import dashjs14 as d
    except ImportError:
        return None
    return d


def _trace(kbps: list[float]):
    from abr.data.traces import Trace, TraceSample

    return Trace(
        name="t",
        seed=0,
        samples=tuple(TraceSample(bandwidth_kbps=b, rtt_ms=0.0, queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0) for b in kbps),
    )


def test_base_still_frozen() -> None:
    assert frozen.verify(BASE) == []
    assert str(frozen.manifest(BASE)["tree_sha256"]).startswith("b92fedba")


def test_only_the_name_differs() -> None:
    v = SA.load_variant(named.resolve(CAND)[1])
    a, b = load_config(CONFIGS / f"{BASE}.json"), SA.derived_config(v)
    da, db = dataclasses.asdict(a), dataclasses.asdict(b)
    assert {k for k in da if da[k] != db[k]} == {"name"}
    assert b.name == CAND


def test_registered_and_tree_hash_differs() -> None:
    assert CAND in named.variants()
    assert named.tree_sha256(CAND) != named.tree_sha256(BASE)


def test_declared_ladder_is_dashjs14s() -> None:
    d = _ref()
    if d is None:
        pytest.skip("simulator stack not in this checkout")
    ctl = named.build_named(0, CAND)
    assert ctl.abandon._declared == d.DECLARED_BPS


def test_segment0_equals_dashjs14_rule() -> None:
    d = _ref()
    if d is None:
        pytest.skip("simulator stack not in this checkout")
    ctl = named.build_named(0, CAND)
    rule = ctl.abandon
    pol = SimpleNamespace(declared=d.DECLARED_BPS, _finfo={})
    ref = d.make_abandon_rule(pol)
    sizes = ctl.media.size_row(0)
    n_ab = 0
    rng = random.Random(19)
    for j in range(400):
        slow = j % 2 == 0
        base_kbps = rng.choice([150.0, 400.0, 900.0, 1500.0]) if slow else rng.choice([4000.0, 9000.0, 20000.0])
        kbps = [max(30.0, base_kbps * rng.uniform(0.2, 1.8)) for _ in range(rng.choice([8, 20, 60]))]
        rtt = rng.uniform(0.01, 0.4)
        t0 = j * 0.37
        tr = _trace(kbps)
        want = ref(tr, t0, 2, sizes, rtt, ctl.media.segment_s, 0.0, False, True)
        rule.reset()
        got = rule.fetch(CapacityPath(tuple(kbps), 0.0, 1.0), t0, 2, sizes, rtt, ctl.media.segment_s, 0.0, False)
        assert (got.rung, got.time_s, got.final_dl_s, got.abandoned, got.wasted_s, got.capped) == (
            want.rung, want.time_s, want.final_dl_s, want.abandoned, want.wasted_s, want.capped
        ), j
        n_ab += int(got.abandoned)
    assert 5 <= n_ab < 400  # the comparison exercised both outcomes


def test_later_requests_are_the_bases() -> None:
    ctl, base = named.build_named(0, CAND), named.build_named(0, BASE)
    sizes = ctl.media.size_row(1)
    rng = random.Random(7)
    for j in range(60):
        kbps = [rng.uniform(100.0, 20000.0) for _ in range(30)]
        path, rtt = CapacityPath(tuple(kbps), 0.0, 1.0), rng.uniform(0.02, 0.3)
        ctl.abandon.reset()
        ctl.abandon.fetch(path, 0.0, 2, ctl.media.size_row(0), rtt, 4.0, 0.0, False)  # segment 0
        for rung in (0, 2, 5):
            buf = rng.uniform(2.0, 20.0)
            a = ctl.abandon.fetch(path, 3.0, rung, sizes, rtt, 4.0, buf, True)
            b = base.abandon.fetch(path, 3.0, rung, sizes, rtt, 4.0, buf, True)
            assert a == b and not a.abandoned  # "never"


def test_segment0_playing_or_later_calls_never_abandon() -> None:
    ctl = named.build_named(0, CAND)
    path = CapacityPath((60.0,) * 30, 0.0, 1.0)
    sizes = ctl.media.size_row(0)
    f = ctl.abandon.fetch(path, 0.0, 2, sizes, 0.05, 4.0, 0.0, False)
    assert f.abandoned and f.rung == 0  # the slow path: the dash.js rule abandons segment 0
    g = ctl.abandon.fetch(path, 0.0, 2, sizes, 0.05, 4.0, 0.0, False)
    assert not g.abandoned  # a second not-playing request is not segment 0
    ctl.reset()
    h = ctl.abandon.fetch(path, 0.0, 2, sizes, 0.05, 4.0, 0.0, False)
    assert h.abandoned  # a new session: its first request is segment 0 again


def test_decisions_equal_the_bases_on_equal_observations() -> None:
    a, b = named.build_named(2, CAND), named.build_named(2, BASE)
    rng = random.Random(3)
    last = a.first_rung()
    buf = 0.0
    for k in range(1, 25):
        size = a.media.size_row(k - 1)[last]
        kbps, rtt = rng.choice([500.0, 2000.0, 9000.0]) * rng.uniform(0.7, 1.3), rng.uniform(40, 200)
        dl = rtt / 1000 + size / kbps
        buf = max(0.0, buf - dl) + a.media.segment_s
        obs = Observation(k, buf, k > 1, last, Download(size, dl, rtt, size / dl))
        ra, rb = a.decide(obs), b.decide(obs)
        assert ra == rb and a.log[-1].values == b.log[-1].values
        last = ra
