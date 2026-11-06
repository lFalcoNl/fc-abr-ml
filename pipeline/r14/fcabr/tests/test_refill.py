"""R16 C4 (fcabr.variants.refill): off = bit-identical to the base controller; on = only rungs admissible under the
refill rule are chosen, and the rule binds on a starving slow session; the frozen tree hash is untouched."""

from __future__ import annotations

import json
import random
from pathlib import Path

import numpy as np
import pytest

from fcabr.config import CONFIGS
from fcabr.controller import Controller
from fcabr.state import Download, Observation
from fcabr.variants import refill as RF

BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"


def _session(ctl: Controller, seed: int, n: int = 30, rates: tuple[float, ...] = (300.0, 800.0, 1500.0, 4000.0)):
    """A synthetic session (the link rate is drawn per segment): decisions, combined values, (k, buffer) per step."""
    rng = random.Random(seed)
    rungs, vals, states, last, buf = [], [], [], ctl.first_rung(), 0.0
    for k in range(1, n):
        size = ctl.media.size_row(k - 1)[last]
        kbps = rng.choice(rates) * rng.uniform(0.7, 1.3)
        rtt = rng.uniform(40, 200)
        dl = rtt / 1000 + size / kbps
        buf = max(0.0, buf - dl) + ctl.media.segment_s
        r = ctl.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt, size / dl)))
        rungs.append(r)
        vals.append(list(ctl.log[-1].combined))
        states.append((k, buf, k > 1))
        last = r
    return rungs, vals, states


def _variant(tmp: Path, b: float, m: float) -> Path:
    p = tmp / f"v_{b}_{m}.json"
    p.write_text(json.dumps({"name": "t", "base": BASE, "buffer_s": b, "margin": m}))
    return p


@pytest.mark.parametrize("seed", [0, 3])
def test_off_is_bit_identical(tmp_path: Path, seed: int) -> None:
    base = _session(Controller.build(seed, CONFIGS / f"{BASE}.json"), seed)
    off = _variant(tmp_path, 0.0, 0.2)
    ctl = RF.build_controller(seed, off)
    assert not isinstance(ctl.risk, RF.RefillMask)  # off: the plain base controller
    assert _session(ctl, seed) == base
    wrapped = RF.apply(Controller.build(seed, CONFIGS / f"{BASE}.json"), RF.load_variant(off), force_wrap=True)
    assert isinstance(wrapped.risk, RF.RefillMask)
    assert _session(wrapped, seed) == base  # wrapped, rule unable to fire (B = 0): decisions and values, exactly
    assert wrapped.risk.fired == []


@pytest.mark.parametrize("seed", [1, 2])
def test_on_chooses_only_admissible_rungs_and_binds_when_starving(tmp_path: Path, seed: int) -> None:
    slow = (250.0, 320.0, 400.0)  # a link around rung 1 (365 kbit/s): the starving case of calib300
    ctl = RF.build_controller(seed, _variant(tmp_path, 4.0, 0.2))
    mask = ctl.risk
    assert isinstance(mask, RF.RefillMask)
    plain = Controller.build(seed, CONFIGS / f"{BASE}.json")
    seen = []
    orig = mask.scenarios

    def spy(f):  # keep each decision's forecast to check the rule independently
        seen.append(f)
        return orig(f)

    mask.scenarios = spy  # type: ignore[method-assign]
    rungs, vals, states = _session(ctl, seed, 40, slow)
    assert len(seen) == len(rungs)
    for r, v, (k, buf, playing), f in zip(rungs, vals, states, seen, strict=True):
        q = mask.rate_kbps(f)
        ok = [r2 == 0 or not (playing and buf < 4.0) or ctl.media.size_row(k)[r2] * 1.2 <= q * 2.0 for r2 in range(8)]
        assert ok[r]
        assert all((x < RF.MASKED / 10) == (not o) for x, o in zip(v, ok, strict=True))  # logged = masked - switch cost
    assert mask.fired, "the rule never bound on a starving link"
    base_rungs, _, _ = _session(plain, seed, 40, slow)
    assert np.mean(rungs) <= np.mean(base_rungs)


def test_margin_zero_is_weaker_than_positive(tmp_path: Path) -> None:
    f = RF.build_controller(0, _variant(tmp_path, 4.0, 0.2)).risk
    z = RF.build_controller(0, _variant(tmp_path, 4.0, 0.0)).risk
    ctl = Controller.build(0, CONFIGS / f"{BASE}.json")
    _session(ctl, 0, 6)
    fc = ctl.forecaster.forecast(ctl.history)
    for buf in (1.0, 3.9, 4.0, 8.0):
        a, b = f.admissible(6, buf, True, fc), z.admissible(6, buf, True, fc)
        assert a[0] and b[0] and np.all(b >= a)
        if buf >= 4.0:
            assert a.all() and b.all()
    assert f.admissible(6, 1.0, False, fc).all()  # not playing (startup): no rule


def test_shipped_variants_load_and_frozen_tree_unchanged() -> None:
    from fcabr.frozen import verify

    assert verify(BASE) == []
    got = {}
    for p in sorted(RF.VARIANTS.glob("c4_*.json")):
        v = RF.load_variant(p)
        assert v.base == BASE and not v.off and v.buffer_s == 4.0 and v.quantile == 0.2 and v.horizon_s == 2.0
        got[p.name] = v.margin
    assert got == {"c4_c15_rfB4_m0.2.json": 0.2, "c4_c16_rfB4_m0.json": 0.0}
