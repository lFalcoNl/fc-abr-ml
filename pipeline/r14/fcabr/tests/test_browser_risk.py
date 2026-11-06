"""R16 C2 (fcabr.variants.browser_risk): off = bit-identical to the base controller; on = the documented corrections;
the frozen tree hash is untouched."""

from __future__ import annotations

import json
import random
from pathlib import Path

import numpy as np
import pytest

from fcabr.config import CONFIGS
from fcabr.controller import Controller
from fcabr.state import Download, Observation
from fcabr.variants import browser_risk as BR

BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"


def _session(ctl: Controller, seed: int, n: int = 30) -> tuple[list[int], list[list[float]]]:
    """A synthetic slow-ish session: decisions and combined values."""
    rng = random.Random(seed)
    rungs, vals, last, buf = [], [], ctl.first_rung(), 0.0
    for k in range(1, n):
        size = ctl.media.size_row(k - 1)[last]
        kbps = rng.choice([300.0, 800.0, 1500.0, 4000.0]) * rng.uniform(0.7, 1.3)
        rtt = rng.uniform(40, 200)
        dl = rtt / 1000 + size / kbps
        buf = max(0.0, buf - dl) + ctl.media.segment_s
        r = ctl.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt, size / dl)))
        rungs.append(r)
        vals.append(list(ctl.log[-1].combined))
        last = r
    return rungs, vals


def _variant(tmp: Path, o: float, c: float) -> Path:
    p = tmp / "v.json"
    p.write_text(json.dumps({"name": "t", "base": BASE, "overhead_s": o, "lower_rate_scale": c}))
    return p


@pytest.mark.parametrize("seed", [0, 3])
def test_off_is_bit_identical(tmp_path: Path, seed: int) -> None:
    base = _session(Controller.build(seed, CONFIGS / f"{BASE}.json"), seed)
    v = BR.load_variant(_variant(tmp_path, 0.0, 1.0))
    assert BR.build_controller(seed, _variant(tmp_path, 0.0, 1.0)).batch.__class__.__name__ == "BatchSearch"
    wrapped = BR.apply(Controller.build(seed, CONFIGS / f"{BASE}.json"), v, force_wrap=True)
    assert _session(wrapped, seed) == base  # decisions and values, exactly


def test_on_changes_inputs_as_documented(tmp_path: Path) -> None:
    ctl = BR.build_controller(1, _variant(tmp_path, 0.05, 0.9))
    plain = Controller.build(1, CONFIGS / f"{BASE}.json")
    _session(ctl, 1, 3), _session(plain, 1, 3)
    fc = plain.forecaster.forecast(plain.history)
    a, b = ctl.risk.scenarios(fc), plain.risk.scenarios(fc)
    q = list(plain.cfg.risk.quantiles)
    for i, (x, y) in enumerate(zip(a, b, strict=True)):
        want = np.maximum(y * 0.9, plain.cfg.risk.min_scenario_kbps) if q[i] in (0.05, 0.2) else y
        assert np.array_equal(x, want)
    assert ctl.batch.overhead_ms == 50.0


def test_shipped_variants_load_and_frozen_tree_unchanged() -> None:
    from fcabr.frozen import verify

    assert verify(BASE) == []
    for p in sorted(BR.VARIANTS.glob("*.json")):
        v = BR.load_variant(p)
        assert v.base == BASE and not v.off


def test_screen_resolver() -> None:
    from fcabr.frozen import manifest

    assert BR.variant_file(BASE) is None
    assert BR.tree_sha256(BASE) == manifest(BASE)["tree_sha256"]  # plain names: identity unchanged
    names = [p.stem for p in sorted(BR.VARIANTS.glob("*.json"))]
    assert len(names) == 2
    for n in names:
        assert BR.load_variant(BR.variant_file(n)).name == n  # file name = variant name (the screen's --config)
        assert BR.tree_sha256(n) != BR.tree_sha256(BASE)
        assert isinstance(BR.build_named(0, n).batch, BR.OverheadBatch)
    assert BR.build_named(0, BASE).batch.__class__.__name__ == "BatchSearch"
