"""Round 3 build: specs13.build + round 3's apply (adds the adaptive lam)."""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round1"))
sys.path.insert(0, str(HERE))
import r1common as C  # noqa: E402,F401


def build_ml(spec, variant):
    import specs13
    import variants3
    pol = specs13.build(spec)
    variants3.apply(getattr(pol, "inner", pol), variant)
    return pol
