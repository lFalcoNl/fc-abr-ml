"""One resolver for every off-by-default variant family (the screen's ``--config`` and the run identity).

Families and where their overlays live:

* ``browser_risk`` (R16 C2): ``configs/<name>.json`` (file name = variant name), resolved by browser_risk itself, so
  its names, controllers and identity hashes are exactly browser_risk's.
* ``refill`` (R16 C4): ``configs/refill/*.json``, looked up by the overlay's ``name`` field.
* ``buffer_margin`` (R16 C1): ``configs/margin/*.json``, looked up by the overlay's ``name`` field.
* ``buffer_floor`` (R17 F1/F2): ``configs/floor/*.json``, looked up by the overlay's ``name`` field.

A plain configuration name (no overlay) builds ``Controller.build`` and keeps the frozen manifest tree hash.
Variant names are unique across families (checked).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from types import ModuleType

from fcabr.config import CONFIGS
from fcabr.controller import Controller
from fcabr.variants import brcal as BC
from fcabr.variants import browser_risk as BR
from fcabr.variants import buffer_floor as BF
from fcabr.variants import buffer_margin as BM
from fcabr.variants import refill as RF
from fcabr.variants import startup_abandon as SA
from fcabr.variants import startup_abandon_c as SC
from fcabr.variants import ramp_risk as RR
from fcabr.variants import startup_capacity as SK
from fcabr.variants import startup_capacity_guard as SG
from fcabr.variants import startup_capacity_k2 as SK2
from fcabr.variants import startup_jump as SJ
from fcabr.variants import startup_switch as SW
from fcabr.variants import startup_abandon_e as SE
from fcabr.variants import r20 as R20C  # R20 candidate family (merged levers; R20 pilot kit ships r20b_5 and r20_off), see r20.py

_BY_FIELD: tuple[ModuleType, ...] = (RF, BM, BF, BC, SA, SC, SE, RR, SW, SJ, SK, SG, SK2, R20C)


def _index() -> dict[str, tuple[ModuleType, Path]]:
    out: dict[str, tuple[ModuleType, Path]] = {}
    for p in sorted(BR.VARIANTS.glob("*.json")):
        out[p.stem] = (BR, p)
    for mod in _BY_FIELD:
        for p in sorted(mod.VARIANTS.glob("*.json")):
            n = str(json.loads(p.read_text())["name"])
            if n in out:
                raise ValueError(f"variant name {n} defined twice ({out[n][1]}, {p})")
            out[n] = (mod, p)
    return out


def variants() -> dict[str, tuple[str, Path]]:
    """name -> (family module name, overlay file) of every shipped variant."""
    return {n: (m.__name__.rsplit(".", 1)[1], p) for n, (m, p) in _index().items()}


def resolve(name: str) -> tuple[ModuleType, Path] | None:
    return _index().get(name)


def build_named(seed: int, name: str) -> Controller:
    """Controller of a configuration name or a variant name of any family."""
    r = resolve(name)
    if r is None:
        return Controller.build(seed, CONFIGS / f"{name}.json")
    mod, p = r
    return mod.build_controller(seed, p)


def tree_sha256(name: str) -> str:
    """Identity tree hash: frozen manifest tree for a plain name; browser_risk's own hash for its variants; for the
    other families sha256 of the base tree, the overlay file and the family module."""
    from fcabr.frozen import manifest

    r = resolve(name)
    if r is None:
        return str(manifest(name)["tree_sha256"])
    mod, p = r
    if mod is BR:
        return BR.tree_sha256(name)
    v = mod.load_variant(p)
    h = hashlib.sha256()
    for part in (str(manifest(v.base)["tree_sha256"]).encode(), p.read_bytes(), Path(mod.__file__).read_bytes()):
        h.update(hashlib.sha256(part).digest())
    return h.hexdigest()
