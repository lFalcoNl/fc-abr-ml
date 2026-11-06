"""R16 C3 (fcabr.variants.startup_cap): off = bit-identical to the base controller; a cap that never binds = identical;
on = the chosen rung of decisions k <= k_max never exceeds the documented cap; the frozen tree hash is untouched."""

from __future__ import annotations

import json
import random
from pathlib import Path

import pytest

from fcabr.config import CONFIGS
from fcabr.controller import Controller
from fcabr.state import Download, Observation
from fcabr.variants import startup_cap as SC

BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"


def _session(ctl: Controller, seed: int, n: int = 30, rates: tuple[float, ...] = (300.0, 800.0, 1500.0, 4000.0)):
    """A synthetic session: decisions, combined values, and per decision (k, buffer, rho_min before the cap)."""
    rng = random.Random(seed)
    rungs, vals, ctx, last, buf = [], [], [], ctl.first_rung(), 0.0
    for k in range(1, n):
        size = ctl.media.size_row(k - 1)[last]
        kbps = rng.choice(rates) * rng.uniform(0.7, 1.3)
        rtt = rng.uniform(40, 200)
        dl = rtt / 1000 + size / kbps
        buf = max(0.0, buf - dl) + ctl.media.segment_s
        r = ctl.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt, size / dl)))
        h = ctl.history
        ctx.append((k, buf, min(s / t for s, t in zip(h.sizes_kbit, h.times_s))))
        rungs.append(r)
        vals.append(list(ctl.log[-1].combined))
        last = r
    return rungs, vals, ctx


def _variant(tmp: Path, beta: float | None, k_max: int = 3) -> Path:
    p = tmp / "v.json"
    p.write_text(json.dumps({"name": "t", "base": BASE, "beta": beta, "k_max": k_max}))
    return p


def test_cap_function() -> None:
    sizes = [290.0, 730.0, 1460.0]
    assert SC.startup_cap(sizes, 1.0, 400.0, 2.0) == 1  # 800 kbit budget
    assert SC.startup_cap(sizes, 0.8, 400.0, 2.0) == 0  # 640 kbit
    assert SC.startup_cap(sizes, 1.0, 100.0, 2.0) == 0  # nothing fits -> lowest rung
    assert SC.startup_cap(sizes, 1.0, 1e6, 2.0) == 2


@pytest.mark.parametrize("seed", [0, 3])
def test_off_is_bit_identical(tmp_path: Path, seed: int) -> None:
    base = _session(Controller.build(seed, CONFIGS / f"{BASE}.json"), seed)[:2]
    assert SC.build_controller(seed, _variant(tmp_path, None)).batch.__class__.__name__ == "BatchSearch"
    assert SC.build_controller(seed, _variant(tmp_path, 1.0, 0)).batch.__class__.__name__ == "BatchSearch"
    # wrapped path with a cap that can never bind (huge beta): decisions and values exactly equal
    never = SC.apply(Controller.build(seed, CONFIGS / f"{BASE}.json"), SC.load_variant(_variant(tmp_path, 1e12)))
    assert never.batch.__class__.__name__ == "CappedBatch"
    assert _session(never, seed)[:2] == base


@pytest.mark.parametrize("beta", [1.0, 0.8])
def test_on_caps_startup_only(tmp_path: Path, beta: float) -> None:
    slow = (150.0, 250.0, 400.0)
    ctl = SC.build_controller(2, _variant(tmp_path, beta))
    plain = Controller.build(2, CONFIGS / f"{BASE}.json")
    rungs, _, ctx = _session(ctl, 2, 12, slow)
    prungs, _, _ = _session(plain, 2, 12, slow)
    for r, (k, buf, rho) in zip(rungs, ctx):
        if k <= 3:
            assert r <= SC.startup_cap(ctl.media.size_row(k), beta, rho, buf)
    assert ctl.batch.caps and set(ctl.batch.caps) <= {1, 2, 3}
    assert any(prungs[k - 1] > c for k, c in ctl.batch.caps.items()) or rungs[:3] == prungs[:3]


def test_shipped_variants_load_and_frozen_tree_unchanged() -> None:
    from fcabr.frozen import verify

    assert verify(BASE) == []
    got = {SC.load_variant(p).beta for p in sorted(SC.VARIANTS.glob("*.json"))}
    assert got == {1.0, 0.8}
    for p in SC.VARIANTS.glob("*.json"):
        v = SC.load_variant(p)
        assert v.base == BASE and v.k_max == 3 and not v.off


def test_screen_resolver() -> None:
    from fcabr.frozen import manifest

    assert SC.variant_file(BASE) is None
    assert SC.tree_sha256(BASE) == manifest(BASE)["tree_sha256"]
    names = [p.stem for p in sorted(SC.VARIANTS.glob("*.json"))]
    assert names == [f"{BASE}_scap0.8_k3", f"{BASE}_scap1_k3"]
    for n in names:
        assert SC.load_variant(SC.variant_file(n)).name == n  # file name = variant name (the screen's --config)
        assert SC.tree_sha256(n) != SC.tree_sha256(BASE)
        assert isinstance(SC.build_named(0, n).batch, SC.CappedBatch)
    assert SC.build_named(0, BASE).batch.__class__.__name__ == "BatchSearch"
