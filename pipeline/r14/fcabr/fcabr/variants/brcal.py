"""R18 candidate A: browser-calibrated forecaster map, off by default.

The base configuration with ONLY ``forecast.calibration`` replaced by another level-bin map file of the same forecaster
(``fcabr/data/calibration_r150_browser_bins.json``: the R15 PIT map refitted on burned real-browser R15 sessions, fitter
``pipeline/r18/candA/fit_browser_calibration.py``), and the matching ``files_sha256`` entry. Weights, planner, risk model,
objective, player and every other parameter are the base's; the controller is a plain ``Controller`` (no wrapper).

A variant is a JSON overlay ``{"name", "base", "calibration", "calibration_sha256"}`` in ``configs/brcal``;
``calibration`` is a file name in ``fcabr/data``. The derived configuration is built in memory (the base's JSON is never
touched); its ``name`` is the variant's. With ``calibration`` equal to the base's own map the controller's decisions are
bit-identical to the base's (tests/test_brcal.py).

    ctl = build_controller(seed, "fcabr/variants/configs/brcal/r18_candA.json")
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, replace
from pathlib import Path

from fcabr.config import CONFIGS, PACKAGE, Config, forecaster_tag, load_config
from fcabr.controller import Controller

VARIANTS = Path(__file__).resolve().parent / "configs" / "brcal"


@dataclass(frozen=True)
class BrowserCalibration:
    name: str
    base: str  # configuration name in fcabr/configs
    calibration: str  # calibration map file in fcabr/data
    calibration_sha256: str


def load_variant(path: Path | str) -> BrowserCalibration:
    d = json.loads(Path(path).read_text())
    return BrowserCalibration(str(d["name"]), str(d["base"]), str(d["calibration"]), str(d["calibration_sha256"]))


def derived_config(v: BrowserCalibration, calibration_file: Path | None = None) -> Config:
    """The base configuration with only ``forecast.calibration`` (and its ``files_sha256`` entry) changed.
    ``calibration_file`` (tests only) overrides the data file the overlay names; its hash is then the file's own."""
    base = load_config(CONFIGS / f"{v.base}.json")
    new = f"data/{v.calibration}"
    path = calibration_file if calibration_file is not None else PACKAGE / new
    got = hashlib.sha256(path.read_bytes()).hexdigest()
    if calibration_file is None and got != v.calibration_sha256:
        raise ValueError(f"{new}: sha256 {got} != overlay's {v.calibration_sha256}")
    old = f"data/{base.forecast.calibration}"
    files = {k: h for k, h in base.files_sha256.items() if k != old}
    files[new] = got
    cfg = replace(
        base,
        name=v.name,
        forecast=replace(base.forecast, calibration=v.calibration),
        files_sha256=files,
    )
    forecaster_tag(cfg)  # the map must be for the forecaster weights the configuration pins
    return cfg


def build_controller(seed: int, variant: Path | str) -> Controller:
    return Controller(derived_config(load_variant(variant)), seed)
