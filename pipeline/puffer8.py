#!/usr/bin/env python3
"""PREREG8 splits, built with PREREG4's trace rule by puffer6's streaming builder (never-read weeks, chosen by file size
only on 2026-10-20, every day non-empty; recorded in PREREG8_PLAN.md before any of them was read).

    cd abr_v2 && python ../pipeline/puffer8.py build devcheck     # the second open dev week (Part B)

- devcheck: Puffer 2022-07-01..07, the first 1500 windows in hash order. Open: Part B's second dev week, which a
  candidate must also improve on (the prompt's rule against tuning to one week).
- confirm8: 2023-10-01..07, the first 1500. Sealed: only gate8.py builds or loads it, once, in Part C.
- test8: 2024-01-01..07, the first 3000. Sealed: only gate8.py, once, after a confirm8 pass.
"""
from __future__ import annotations

import datetime as dt
import sys
from typing import Any

import puffer6

FIRST_DAY = {"devcheck": dt.date(2022, 7, 1), "confirm8": dt.date(2023, 10, 1), "test8": dt.date(2024, 1, 1)}
KEEP = {"devcheck": 1500, "confirm8": 1500, "test8": 3000}
OPEN = ("devcheck",)
SEALED_OK = False                 # set only by gate8.py, after its checks


def _register(split: str) -> None:
    if split not in OPEN and not SEALED_OK:
        raise SystemExit(f"{split} is sealed: only gate8.py may read it")
    puffer6.FIRST_DAY[split], puffer6.KEEP6[split] = FIRST_DAY[split], KEEP[split]


def build(split: str) -> None:
    _register(split)
    prev = puffer6.SEALED_OK
    puffer6.SEALED_OK = True          # puffer6's own guard knows only PREREG6's splits; this module guards these
    try:
        puffer6.build(split)
    finally:
        puffer6.SEALED_OK = prev


def load(split: str, positions: list[int] | range | None = None) -> list[Any]:
    _register(split)
    prev = puffer6.SEALED_OK
    puffer6.SEALED_OK = True
    try:
        return puffer6.load(split, positions)
    finally:
        puffer6.SEALED_OK = prev


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "build" and sys.argv[2] in OPEN:
        build(sys.argv[2])
    else:
        raise SystemExit(__doc__)
