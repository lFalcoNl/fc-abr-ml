"""R16 C1 (fcabr.variants.buffer_margin): off = bit-identical to the base controller; on = only the planner's start
buffer changes (by exactly the margin, floored at 0, only while playing) and decisions differ somewhere; the frozen
tree hash is untouched.  Also the one-resolver check over every shipped variant (fcabr.variants.named)."""

from __future__ import annotations

import json
import random
from pathlib import Path

import pytest

from fcabr.config import CONFIGS
from fcabr.controller import Controller
from fcabr.state import Download, Observation
from fcabr.variants import buffer_margin as BM
from fcabr.variants import named as NM

BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"


def _session(ctl: Controller, seed: int, n: int = 30, rates: tuple[float, ...] = (300.0, 800.0, 1500.0, 4000.0)):
    rng = random.Random(seed)
    rungs, vals, last, buf = [], [], ctl.first_rung(), 0.0
    for k in range(1, n):
        size = ctl.media.size_row(k - 1)[last]
        kbps = rng.choice(rates) * rng.uniform(0.7, 1.3)
        rtt = rng.uniform(40, 200)
        dl = rtt / 1000 + size / kbps
        buf = max(0.0, buf - dl) + ctl.media.segment_s
        r = ctl.decide(Observation(k, buf, k > 1, last, Download(size, dl, rtt, size / dl)))
        rungs.append(r)
        vals.append(list(ctl.log[-1].combined))
        last = r
    return rungs, vals


def _variant(tmp: Path, m: float) -> Path:
    p = tmp / f"bm_{m}.json"
    p.write_text(json.dumps({"name": "t", "base": BASE, "margin_s": m}))
    return p


@pytest.mark.parametrize("seed", [0, 3])
def test_off_is_bit_identical(tmp_path: Path, seed: int) -> None:
    base = _session(Controller.build(seed, CONFIGS / f"{BASE}.json"), seed)
    off = _variant(tmp_path, 0.0)
    ctl = BM.build_controller(seed, off)
    assert not isinstance(ctl.batch, BM.MarginBatch)
    assert _session(ctl, seed) == base
    wrapped = BM.apply(Controller.build(seed, CONFIGS / f"{BASE}.json"), BM.load_variant(off), force_wrap=True)
    assert isinstance(wrapped.batch, BM.MarginBatch)
    assert _session(wrapped, seed) == base  # wrapped with a zero margin: decisions and values, exactly
    assert wrapped.batch.seen == []


@pytest.mark.parametrize("m", [0.3, 0.6])
def test_on_reduces_only_the_planner_buffer(tmp_path: Path, m: float) -> None:
    ctl = BM.build_controller(1, _variant(tmp_path, m))
    assert isinstance(ctl.batch, BM.MarginBatch)
    base = _session(Controller.build(1, CONFIGS / f"{BASE}.json"), 1, rates=(250.0, 320.0, 400.0, 600.0))
    got = _session(ctl, 1, rates=(250.0, 320.0, 400.0, 600.0))
    assert ctl.batch.seen and all(abs(p - max(0.0, b - m)) < 1e-12 for b, p in ctl.batch.seen)
    assert all(d.buffer_s >= 0 for d in ctl.log)
    assert got != base  # the margin changes some value on a slow link


def test_shipped_variants_load_and_frozen_tree_unchanged() -> None:
    from fcabr.frozen import manifest, verify

    assert verify(BASE) == []
    got = {p.name: BM.load_variant(p) for p in sorted(BM.VARIANTS.glob("*.json"))}
    assert {n: v.margin_s for n, v in got.items()} == {"c1_bm0.3.json": 0.3, "c1_bm0.6.json": 0.6}
    assert all(v.base == BASE and not v.off for v in got.values())
    assert NM.tree_sha256(BASE) == manifest(BASE)["tree_sha256"]


def test_named_resolves_every_family() -> None:
    from fcabr.variants import browser_risk as BR
    from fcabr.variants import refill as RF

    vs = NM.variants()
    fam = {n: f for n, (f, _) in vs.items()}
    assert sorted(fam.values()).count("browser_risk") == 2 and sorted(fam.values()).count("refill") == 2
    assert sorted(fam.values()).count("buffer_margin") == 2
    assert NM.resolve(BASE) is None
    assert NM.build_named(0, BASE).batch.__class__.__name__ == "BatchSearch"
    hashes = {NM.tree_sha256(n) for n in vs}
    assert len(hashes) == len(vs) and NM.tree_sha256(BASE) not in hashes
    for n, (f, p) in vs.items():
        ctl = NM.build_named(0, n)
        if f == "browser_risk":
            assert isinstance(ctl.batch, BR.OverheadBatch) and NM.tree_sha256(n) == BR.tree_sha256(n)
        elif f == "refill":
            assert isinstance(ctl.risk, RF.RefillMask)
        elif f == "buffer_floor":  # R17
            assert ctl.batch.__class__.__name__ == "FloorSwitch"
        elif f == "brcal":  # R18 candidate A: only the forecaster map differs; batch/risk are the base's
            assert ctl.batch.__class__.__name__ == "BatchSearch"
        else:
            assert isinstance(ctl.batch, BM.MarginBatch)
