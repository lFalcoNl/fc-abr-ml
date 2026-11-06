"""Freeze a configuration: write fcabr/frozen/<config>.json with the sha256 of everything a decision depends on.

    python3 -I tools/freeze.py srch_abm_rqbins1_never_j2_k76 [--check]

The manifest pins the configuration (its content hash and file hash), every package source file, and every data and
model file the configuration names. ``--check`` recomputes and compares (exit 1 on any difference), so a decider
can refuse to start on a modified tree: ``fcabr.frozen.verify(name)`` does the same from Python.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fcabr.frozen import manifest, verify, write


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        bad = verify(a.config)
        print("FROZEN OK" if not bad else f"FROZEN MISMATCH {bad}")
        return 1 if bad else 0
    path = write(a.config)
    print(path, manifest(a.config)["tree_sha256"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
