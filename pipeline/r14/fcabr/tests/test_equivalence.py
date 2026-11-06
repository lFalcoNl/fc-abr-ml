"""Equivalence with the experimental stack (W3 srch_abm): a quick in-test sample plus the recorded full runs.

The full runs are ``tests/equivalence/run_sel.py`` (1200 SEL windows x 5 seeds) and
``tests/equivalence/browser_parity.py``; their summaries are committed in ``tests/equivalence/results``.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent / "equivalence"
RESULTS = HERE / "results"
sys.path.insert(0, str(HERE))

needs_stack = pytest.mark.skipif(
    not (os.environ.get("R15_SELNPZ") and (Path(os.environ.get("FCABR_W3", "/home/user/w3")) / "pipeline").exists()),
    reason="experimental stack not available (FCABR_W3, LADDER14_BASE, R15_SELNPZ)",
)


@pytest.mark.experimental
@needs_stack
@pytest.mark.parametrize(("i", "seed"), [(0, 0), (61, 3), (300, 4), (650, 1)])
def test_sel_sample_identical(i: int, seed: int) -> None:
    import stacks

    w = next(w for w in stacks.setup()["windows"] if w["i"] == i)
    r = stacks.compare(w, seed)
    assert r["identical"], r


@pytest.mark.experimental
@needs_stack
def test_browser_sample_identical() -> None:
    import browser_parity

    name, kbps, rtt, _ = browser_parity.traces(0)[4]  # synth_e: 15 s at 2 Mb/s, abandons in every seed
    for seed in (0, 2):
        r = browser_parity.drive(kbps, rtt, seed)
        assert r["mismatches"] == [], (name, seed, r["mismatches"][:3])
        assert r["calls"]["abandon"] >= 1


@pytest.mark.parametrize("sub", ["", "srch_abm_rqbins1", "srch_abm_rqbins1_never_j2"])
def test_recorded_sel_run_is_identical(sub: str) -> None:
    f = RESULTS / sub / "SEL_SUMMARY.json"
    if not f.exists():
        pytest.skip("no recorded SEL run")
    s = json.loads(f.read_text())
    assert s["sessions"] == 6000 and s["windows"] == 1200 and s["seeds"] == [0, 1, 2, 3, 4]
    assert s["identical"] == s["sessions"] and not s["not_identical"]


@pytest.mark.parametrize(
    "sub",
    [
        "",
        "srch_abm_rqbins1",
        "srch_abm_rqbins1_never_j2",
        "srch_abm_rqbins1_never_j2_k76",
        "srch_abm_rqbins1_never_j2_k76_f100",
        "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126",
        "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch",
    ],
)
def test_recorded_browser_parity(sub: str) -> None:
    f = RESULTS / sub / "BROWSER_PARITY.json"
    if not f.exists():
        pytest.skip("no recorded browser parity run")
    s = json.loads(f.read_text())
    assert s["mismatches"] == 0 and s["decide"] > 0 and s["progress"] > 0
    assert (s["abandon"] == 0) == ("never" in sub)  # the never rule is consulted but never fires


@pytest.mark.parametrize(
    "sub",
    [
        "srch_abm_rqbins1_never_j2_k76",
        "srch_abm_rqbins1_never_j2_k76_f100",
        "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126",  # R15 N3c-B3: W3 SEL Stage 2-D
        "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch",  # same, batch engine
    ],
)
def test_recorded_fast_sel_run_is_identical(sub: str) -> None:
    """fcabr against W3's committed rows of the same variant (fast_sel.py): every committed session identical."""
    f = RESULTS / sub / "FAST_SUMMARY.json"
    if not f.exists():
        pytest.skip("no recorded fast SEL run")
    s = json.loads(f.read_text())
    assert (
        s["sessions"] == s["committed_sessions"] >= 1200 and s["identical"] == s["sessions"] and not s["not_identical"]
    )


def test_recorded_traj_check() -> None:
    """R15 N1': fcabr trajectory_paths + batch engine against W3's srch_traj on the fixed SEL set."""
    f = RESULTS / "srch_abm_rqbins1_never_j2_k76_f100_traj16" / "TRAJ_CHECK.json"
    if not f.exists():
        pytest.skip("no recorded traj check")
    s = json.loads(f.read_text())
    assert s["sessions"] >= 20 and s["identical"] == s["sessions"] and not s["not_identical"]


def test_recorded_latency() -> None:
    f = RESULTS / "LATENCY.json"
    if not f.exists():
        pytest.skip("no recorded latency run")
    s = json.loads(f.read_text())
    assert s["srch_abm_rqbins1_never_j2_k76_f100_traj16"]["p99_ms"] < 50.0


def test_recorded_inline_scoring_check() -> None:
    """A10: fcabr sessions + fcabr.pipeline.scoring == W3's committed three-pass-scored D300 rows."""
    f = RESULTS / "srch_abm_rqbins1_never_j2_k76_f100" / "SCORE_CHECK.json"
    if not f.exists():
        pytest.skip("no recorded inline-scoring check")
    s = json.loads(f.read_text())
    assert s["rows"] == s["committed"] == s["identical"] >= 300 and not s["not_identical"]


def test_recorded_pipeline_screen_d300() -> None:
    """C2 screen: manifest + cache + fcabr sessions + inline scoring reproduce W3's committed final D300 rows."""
    f = RESULTS / "srch_abm_rqbins1_never_j2_k76_f100" / "SCREEN_D300.json"
    if not f.exists():
        pytest.skip("no recorded pipeline screen")
    s = json.loads(f.read_text())
    assert s["rows"] == s["committed"] == s["identical"] == 300 and set(s["manifests"]) == {"done"}


def test_recorded_gate_check() -> None:
    """C2 gate: fcabr.pipeline.gate reproduces W3's committed E1 gate.json for every cell."""
    f = RESULTS / "GATE_CHECK.json"
    if not f.exists():
        pytest.skip("no recorded gate check")
    cells = json.loads(f.read_text())["cells"]
    assert len(cells) == 8 and all(c["identical"] for c in cells.values())


def test_recorded_compare_and_collect_checks() -> None:
    """C2 compare: byte-identical REL_BASELINE_R15.md; collect: merged D300 rows identical to W3's committed rows."""
    c, k = RESULTS / "COMPARE_CHECK.json", RESULTS / "COLLECT_CHECK.json"
    if not (c.exists() and k.exists()):
        pytest.skip("no recorded compare / collect check")
    cc = json.loads(c.read_text())
    assert cc["release"]["byte_identical"] and cc["e1_switch"]["byte_identical"]
    assert json.loads(k.read_text())["identical_to_w3_committed_d300"] == 300


def test_recorded_n3c_check() -> None:
    """R15 N3/N3c: fcabr fs_swk5.15 against W3's srch_fs + srch_swk 5.15 (with the proposed fs_replay fix), SEL imod."""
    f = RESULTS / "srch_abm_rqbins1_never_j2_k76_f100_fs_swk5.15" / "N3C_CHECK.json"
    if not f.exists():
        pytest.skip("no recorded N3c check")
    s = json.loads(f.read_text())["fix"]
    assert s["sessions"] == s["identical"] == 1200 and not s["not_identical"]


@pytest.mark.parametrize(
    "sub",
    [
        "srch_abm_rqbins1_never_j2_k76_f100",
        "srch_abm_rqbins1_never_j2_k76_f100_fs",
        "srch_abm_rqbins1_never_j2_k76_r150",
        "srch_abm_rqbins1_never_j2_k76_r150_fs_rdk0.000529",
        "srch_abm_rqbins1_never_j2_k76_r150_fs_swk5.59_rdk0.000529",
        "srch_abm_rqbins1_never_j2_k76_r150_fs_swk4.85_rdk0.000529_swr",
        "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr",
    ],
)
def test_recorded_fast_d300_run_is_identical(sub: str) -> None:
    """fcabr against the stack's committed D300 rows (W3 d300_s1fix_f100k76; X2 d300_n8_r150k76): all 300 identical."""
    f = RESULTS / sub / "FAST_D300_SUMMARY.json"
    if not f.exists():
        pytest.skip("no recorded D300 run")
    s = json.loads(f.read_text())
    assert s["sessions"] == s["committed_sessions"] == s["identical"] == 300 and not s["not_identical"]
