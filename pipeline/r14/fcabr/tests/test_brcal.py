"""R18 candidate A (fcabr.variants.brcal): the derived configuration differs from the base only in forecast.calibration
(and its files_sha256 entry); with the base's own map swapped in, decisions are bit-identical to the base's; the browser
map changes the forecast; the frozen base still verifies."""

from __future__ import annotations

import dataclasses
import json
import random

import numpy as np
import pytest

from fcabr import frozen
from fcabr.config import CONFIGS, PACKAGE, load_config
from fcabr.controller import Controller
from fcabr.state import Download, Observation
from fcabr.variants import brcal as BC  # noqa: N812
from fcabr.variants import named_r18 as named

BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
CAND = f"{BASE}_brcal"


def _session(ctl: Controller, seed: int, n: int = 30, rates: tuple[float, ...] = (400.0, 1500.0, 6000.0, 20000.0)):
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


def test_base_still_frozen() -> None:
    assert frozen.verify(BASE) == []


def test_only_the_calibration_differs() -> None:
    v = BC.load_variant(named.resolve(CAND)[1])
    a, b = load_config(CONFIGS / f"{BASE}.json"), BC.derived_config(v)
    assert b.name == CAND
    da, db = dataclasses.asdict(a), dataclasses.asdict(b)
    diff = {k for k in da if da[k] != db[k]}
    assert diff == {"name", "forecast", "files_sha256"}
    assert {k for k in da["forecast"] if da["forecast"][k] != db["forecast"][k]} == {"calibration"}
    fa, fb = a.files_sha256, b.files_sha256
    assert {k for k in set(fa) | set(fb) if fa.get(k) != fb.get(k)} == {
        "data/calibration_r150_bins.json",
        "data/calibration_r150_browser_bins.json",
    }


@pytest.mark.parametrize("seed", [0, 3])
def test_base_map_swapped_in_is_bit_identical(seed: int) -> None:
    orig = PACKAGE / "data" / "calibration_r150_bins.json"
    sha = load_config(CONFIGS / f"{BASE}.json").files_sha256["data/calibration_r150_bins.json"]
    v = BC.BrowserCalibration(CAND, BASE, "calibration_r150_bins.json", sha)
    same = Controller(BC.derived_config(v), seed)
    assert _session(same, seed) == _session(Controller.build(seed, CONFIGS / f"{BASE}.json"), seed)
    assert orig.exists()


def test_variant_decides_and_its_map_differs() -> None:
    ctl = named.build_named(1, CAND)
    out = _session(ctl, 1)
    assert len(out) == 29 and all(0 <= r[0] < 8 for r in out)
    assert ctl.forecaster.calibration.forecaster_tag == "r150"
    assert len(ctl.forecaster.calibration.level_bins) == 2
    base = Controller.build(1, CONFIGS / f"{BASE}.json")
    assert any(
        not np.array_equal(ctl.forecaster.calibration.maps[k], base.forecaster.calibration.maps[k]) for k in ("b0", "b1", "b2")
    )
    d = json.loads((PACKAGE / "data" / "calibration_r150_browser_bins.json").read_text())
    assert np.asarray(d["h"]["b0"]).shape == (15, 12) and all(
        np.all(np.diff(np.asarray(d["h"][k]), axis=0) >= 0) for k in d["h"]
    )
