"""R17 F1/F2 (fcabr.variants.buffer_floor): inert where the condition is false (decisions and values bit-identical to
the base), the floored search at floor 0 is the base search, the rule fires and floors on a slow link, and the frozen
base still verifies."""

from __future__ import annotations

import json
import random
from pathlib import Path

import numpy as np
import pytest

from fcabr.config import CONFIGS
from fcabr.controller import Controller
from fcabr.player_model import decision_state
from fcabr.state import Download, Observation
from fcabr.variants import buffer_floor as BF  # noqa: N812
from fcabr.variants import named

BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
F1 = f"{BASE}_bf0.15_g1.5"
F2 = f"{BASE}_bf0.3_g2.0"
FAST = (3000.0, 6000.0, 12000.0, 25000.0)
SLOW = (250.0, 320.0, 400.0, 500.0)  # around rung 1 (365 kbit/s)


def _session(ctl: Controller, seed: int, n: int = 30, rates: tuple[float, ...] = FAST):
    rng = random.Random(seed)
    out, last, buf = [], ctl.first_rung(), 0.0
    for k in range(1, n):
        size = ctl.media.size_row(k - 1)[last]
        kbps = rng.choice(rates) * rng.uniform(0.7, 1.3)
        rtt = rng.uniform(40, 200)
        dl = rtt / 1000 + size / kbps
        buf = max(0.0, buf - dl) + ctl.media.segment_s
        r = ctl.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt, size / dl)))
        e = ctl.log[-1]
        out.append((r, e.values, e.combined, e.fast_switch, e.n_replaced))
        last = r
    return out


def _variant(name: str) -> Path:
    r = named.resolve(name)
    assert r is not None and r[0] is BF
    return r[1]


@pytest.mark.parametrize("name", [F1, F2])
@pytest.mark.parametrize("seed", [0, 3])
def test_inert_when_the_condition_is_false(name: str, seed: int) -> None:
    base = _session(Controller.build(seed, CONFIGS / f"{BASE}.json"), seed)
    ctl = named.build_named(seed, name)
    assert isinstance(ctl.batch, BF.FloorSwitch)
    assert _session(ctl, seed) == base  # fast link: P20 never below g x 365 kbit/s
    assert ctl.batch.log and not any(a for _, a in ctl.batch.log)


def test_floor_zero_search_is_the_base_search() -> None:
    ctl = Controller.build(0, CONFIGS / f"{BASE}.json")
    assert ctl.batch is not None
    zero = BF.FlooredBatchSearch(ctl.batch, 0.0)
    rng = np.random.default_rng(5)
    for _ in range(6):
        k = int(rng.integers(1, 70))
        rungs = [int(x) for x in rng.integers(0, 8, k)]
        s = decision_state(76, k, float(rng.uniform(0, 14)), True, rungs[-1], rungs, 0.0)
        paths = np.maximum(rng.lognormal(np.log(rng.choice([300, 1500, 8000])), 0.8, (3, 128)), 1.0)
        for fs in (True, False):
            assert np.array_equal(zero.values(paths, 80.0, s, fs), ctl.batch.values(paths, 80.0, s, fs))


@pytest.mark.parametrize("name", [F1, F2])
def test_fires_and_floors_on_a_slow_link(name: str) -> None:
    v = BF.load_variant(_variant(name))
    ctl = named.build_named(1, name)
    sw = ctl.batch
    assert isinstance(sw, BF.FloorSwitch)
    _session(ctl, 1, 40, SLOW)
    thr = v.gain * BF.rung1_kbps()
    assert any(a for _, a in sw.log), "the condition never held on a slow link"
    assert all(a == (q < thr) for q, a in sw.log)
    # a low buffer: the floored values differ from the base (lower somewhere; the greedy continuation may differ)
    rng = np.random.default_rng(2)
    rungs = [1] * 20
    s = decision_state(76, 20, 0.5, True, 1, rungs, 0.0)
    paths = np.maximum(rng.lognormal(np.log(400), 0.6, (3, 128)), 1.0)
    a, b = sw.floored.values(paths, 80.0, s), sw.base.values(paths, 80.0, s)
    assert np.any(a < b)


def test_named_identity_and_frozen_base_verifies() -> None:
    from fcabr.frozen import verify

    assert verify(BASE) == []
    assert named.tree_sha256(BASE) == "b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1"
    got = {}
    for name in (F1, F2):
        fam, p = named.variants()[name]
        v = BF.load_variant(p)
        assert fam == "buffer_floor" and v.base == BASE and not v.off and v.quantile == 0.2 and v.horizon_s == 2.0
        got[name] = (v.floor_s, v.gain, len(named.tree_sha256(name)))
    assert got == {F1: (0.15, 1.5, 64), F2: (0.3, 2.0, 64)}
    off = json.loads(_variant(F1).read_text()) | {"floor_s": 0.0}
    assert BF.load_variant(_write(off)).off


def _write(d: dict) -> Path:
    import tempfile

    p = Path(tempfile.mkdtemp()) / "v.json"
    p.write_text(json.dumps(d))
    return p
