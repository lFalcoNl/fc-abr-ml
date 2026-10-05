"""The GPS eval pool must never be trained or selected on.

The pool is evidence/gps_scenarios/scenarios.json, committed eb0711a. The arbiter driver trains
on ABR_REAL_SPLIT=expanded_norway; these tests fail if any of its train or validation windows
shares a recording, or recorded content, with a pool window. Skipped when the raw logs are absent.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from abr.data.real_traces import (
    EXTRA_DATASETS,
    eval_suite,
    expanded_train_val_suites,
    load_extra,
    recording_digest,
    recording_of,
    windows,
)

ABR = Path(__file__).resolve().parents[2]
REPO = ABR.parent
POOL = ABR / "evidence" / "gps_scenarios" / "scenarios.json"

needs_data = pytest.mark.skipif(
    not all((REPO / ds.root).exists() for ds in EXTRA_DATASETS) or not POOL.exists(),
    reason="datasets or GPS pool not present")


def _pool_recordings() -> set[str]:
    pool = json.loads(POOL.read_text())["pool"]
    return {re.sub(r"_p\d+$", "", c["recording"]) for c in pool}


def _norm(name: str) -> str:
    """Recording identity across loader naming (5G loader keeps Static/ or Driving/)."""
    rec = recording_of(name)
    if rec.startswith("ireland_5g/"):
        return "ireland_5g/" + rec.split("/")[-1]
    return rec


@needs_data
def test_arbiter_split_shares_no_recording_with_gps_pool():
    tr, va = expanded_train_val_suites(REPO, include=("norway_3g_full",))
    pool = _pool_recordings()
    leaked = {_norm(t.name) for t in tr + va} & pool
    assert not leaked, f"train/val recordings in the GPS eval pool: {sorted(leaked)[:5]}"
    assert not any(t.name.startswith("ireland_5g/") for t in tr + va)


@needs_data
def test_arbiter_split_shares_no_content_with_gps_pool():
    tr, va = expanded_train_val_suites(REPO, include=("norway_3g_full",))
    pool = _pool_recordings()
    ext = [t for t in load_extra(REPO) if t.name.startswith("ireland_5g/")]
    pool_windows = [t for t in eval_suite(REPO) + windows(ext, 240) if _norm(t.name) in pool]
    held = {recording_digest(t) for t in pool_windows}
    clash = [t.name for t in tr + va if recording_digest(t) in held]
    assert not clash, f"train/val windows identical to GPS pool windows: {clash[:5]}"
