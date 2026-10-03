"""The data expansion must not move the held-out suite or leak into it.

Every committed verdict (v6 to v10) was scored on the 43 windows frozen in
evidence/data_v11/eval_manifest.json. These tests fail if the expansion changes a single
eval window, or if any training or validation window shares a recording or its content with
evaluation. Skipped when the raw logs are not present (they are gitignored; see
datasets/real_traces/fetch_expansion.sh).
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from abr.data.real_traces import (EXTRA_DATASETS, eval_suite, expanded_train_val_suites,
                                  recording_digest, recording_of, train_val_suites)

ABR = Path(__file__).resolve().parents[2]
REPO = ABR.parent
MANIFEST = ABR / "evidence" / "data_v11" / "eval_manifest.json"

needs_data = pytest.mark.skipif(
    not all((REPO / ds.root).exists() for ds in EXTRA_DATASETS),
    reason="expansion datasets not downloaded")


@needs_data
def test_eval_suite_matches_frozen_manifest():
    frozen = json.loads(MANIFEST.read_text())["eval_suite"]["windows"]
    now = [{"name": t.name, "seed": t.seed, "sha256_bandwidth": recording_digest(t)}
           for t in eval_suite(REPO)]
    assert now == frozen


@needs_data
def test_expanded_split_is_disjoint_from_eval_and_keeps_the_original_split():
    tr, va = expanded_train_val_suites(REPO)
    ev = eval_suite(REPO)
    recs = lambda ws: {recording_of(w.name) for w in ws}  # noqa: E731
    digests = lambda ws: {recording_digest(w) for w in ws}  # noqa: E731
    assert not recs(tr) & recs(ev) and not recs(va) & recs(ev) and not recs(tr) & recs(va)
    assert not digests(tr) & digests(ev) and not digests(va) & digests(ev)
    btr, bva = train_val_suites(REPO)
    assert [w.name for w in tr[:len(btr)]] == [w.name for w in btr]
    assert [w.name for w in va[:len(bva)]] == [w.name for w in bva]


@needs_data
def test_norway_only_split_excludes_5g_and_keeps_its_norway_assignment():
    tr, va = expanded_train_val_suites(REPO, include=("norway_3g_full",))
    atr, ava = expanded_train_val_suites(REPO)
    assert not any(w.name.startswith("ireland_5g/") for w in tr + va)
    norway = lambda ws: [w.name for w in ws if not w.name.startswith("ireland_5g/")]  # noqa: E731
    assert [w.name for w in tr] == norway(atr) and [w.name for w in va] == norway(ava)
