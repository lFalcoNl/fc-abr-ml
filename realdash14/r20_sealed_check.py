#!/usr/bin/env python3
"""R20 kit-level sealed-name check: the R19 check (realdash14/r19_sealed_check.py, B1 DECISIONS 2026-11-08 14:20) carried over unchanged in logic (prereg V3 section 0).  A NEW file: realdash14/sealed_guard.py is pinned byte-identical to R18 (HARNESS_IDENTITY.json)
and is not edited.  Refuses (exit 2) when the tree contains ANY path that carries a sealed / protected name:
  file or directory names containing (case-insensitive): reserve_fresh, holdout14b, holdout500, stageb14, stageb500, windows4_test
  path fragments (case-insensitive): stagedata, results/stage, runs/stage
It only looks at PATH NAMES (os.walk); it never opens a file.  Called by pipeline/realdash14/r20_run.sh, draw20 tooling and realdash14/r20_verdict.py; pinned in pipeline/r20/FREEZE_MANIFEST.json.
    python3 -I realdash14/r20_sealed_check.py [ROOT]"""
import os
import sys
from pathlib import Path

NAMES = ("reserve_fresh", "holdout14b", "holdout500", "stageb14", "stageb500", "windows4_test")
FRAGMENTS = ("stagedata", "results/stage", "runs/stage")
SKIP_DIRS = {".git"}


def offending(root: Path) -> list[str]:
    root = Path(root)
    bad = []
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for n in dns + fns:
            rel = (Path(dp) / n).relative_to(root).as_posix()
            low = rel.lower()
            if any(k in n.lower() for k in NAMES) or any(f in low + "/" for f in FRAGMENTS):
                bad.append(rel)
    return sorted(bad)


def assert_clean(root: Path | None = None) -> None:
    root = Path(root) if root else Path(__file__).resolve().parent.parent
    bad = offending(root)
    if bad:
        raise SystemExit(f"R19 kit refuses to start: sealed or protected names in the tree ({len(bad)}): {bad[:8]}")


if __name__ == "__main__":
    assert_clean(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
    print("r20_sealed_check: no sealed or protected name in the tree")
