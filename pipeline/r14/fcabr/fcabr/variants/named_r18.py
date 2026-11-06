"""Resolver of the R18 variant families on top of ``fcabr.variants.named`` (which stays untouched).

``resolve``/``build_named``/``tree_sha256`` behave as ``named``'s for every earlier name; the ``brcal`` family (R18
candidate A) is added. The family's identity hash follows ``named.tree_sha256``'s rule for overlay families: sha256 of the
sha256 of the base's frozen tree, of the overlay file and of the family module, in that order.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from types import ModuleType

from fcabr.controller import Controller
from fcabr.variants import brcal as BC
from fcabr.variants import named


def _own() -> dict[str, Path]:
    return {str(json.loads(p.read_text())["name"]): p for p in sorted(BC.VARIANTS.glob("*.json"))}


def resolve(name: str) -> tuple[ModuleType, Path] | None:
    own = _own()
    if name in own:
        if named.resolve(name) is not None:
            raise ValueError(f"variant name {name} defined twice")
        return BC, own[name]
    return named.resolve(name)


def variants() -> dict[str, tuple[str, Path]]:
    return {**named.variants(), **{n: ("brcal", p) for n, p in _own().items()}}


def build_named(seed: int, name: str) -> Controller:
    r = resolve(name)
    if r is not None and r[0] is BC:
        return BC.build_controller(seed, r[1])
    return named.build_named(seed, name)


def tree_sha256(name: str) -> str:
    r = resolve(name)
    if r is None or r[0] is not BC:
        return named.tree_sha256(name)
    from fcabr.frozen import manifest

    v = BC.load_variant(r[1])
    h = hashlib.sha256()
    for part in (str(manifest(v.base)["tree_sha256"]).encode(), r[1].read_bytes(), Path(BC.__file__).read_bytes()):
        h.update(hashlib.sha256(part).digest())
    return h.hexdigest()
