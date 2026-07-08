#!/usr/bin/env python3
"""DEPRECATED thin shim -> the single canonical scorer scripts/score_linear_qoe.py.

This file used to be an independent copy that hardcoded CL_DIR=
'backend/dev42_full_3round' (an unrelated synthetic single-seed-42 dir) and
os.chdir'd to the repo root, scoring ML against banked classics from a DIFFERENT
folder (apples-to-oranges). There must be exactly ONE committed scorer, so this
now just re-executes the canonical one with whatever args you pass.

Usage (identical to the canonical scorer):
    python3 _work/scripts/score_linear_qoe.py <results_dir> [--json out.json]
"""
import os
import runpy
import sys

# repo root = two levels up from _work/scripts/
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CANONICAL = os.path.join(ROOT, "scripts", "score_linear_qoe.py")

if __name__ == "__main__":
    if not os.path.exists(CANONICAL):
        sys.exit(f"canonical scorer not found at {CANONICAL}")
    # Hand off argv unchanged; run the canonical module as __main__.
    sys.argv[0] = CANONICAL
    runpy.run_path(CANONICAL, run_name="__main__")
