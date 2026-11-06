"""Unit tests of the audit logic in screen_report.py (classification, ML-only first-rung rule, single-source choice); synthetic inputs only."""
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14")]
import screen_report as R  # noqa: E402
ML = {"r15", "c1a", "c1b", "c2a", "c4"}


def test_classify_harness_only_on_positive_evidence():
    assert R.classify("player error in w1-fugu: session w1 did not finish in 1100.0 s", False) == "ARM"          # timeout of a started/hung session
    assert R.classify("whatever", True) == "ARM"                                                                 # playback started (segments loaded)
    assert R.classify("unscorable log", False, zero_media=True) == "HARNESS"                                     # a log with zero media requests
    assert R.classify("no result from lane 3", False) == "HARNESS" and R.classify("late start", False) == "HARNESS"
    assert R.classify("port 8800 busy", False) == "UNCLASSIFIED"                                                 # the old loose substrings no longer count
    assert R.classify("mm-link failed", False) == "UNCLASSIFIED"
    assert R.classify(None, False) == "UNCLASSIFIED"


def test_first_rung_mismatch_looks_at_ml_arms_only():
    ok = lambda r: {"status": "ok", "first_rung": r}  # noqa: E731
    arms = {"r15": ok(2), "c1a": ok(2), "c2a": ok(2), "dashjs_throughput": ok(0), "dashjs_bola": ok(0)}      # comparators start lower on slow links
    assert R.ml_first_rung_mismatch(arms, ML) is False
    arms["c2a"] = ok(1)
    assert R.ml_first_rung_mismatch(arms, ML) is True                                                            # r15 vs a candidate
    arms["c2a"] = {"status": "ARM_FAIL"}
    assert R.ml_first_rung_mismatch(arms, ML) is False                                                           # failed arms do not count


def test_single_source_choice_never_mixes():
    cands = [("screen", 3), ("screenR", 3)]
    assert R.choose_source(cands, lambda c: c[0] == "screen") == ("screen", 3)                                   # screen-K complete -> screen-K
    assert R.choose_source(cands, lambda c: c[0] == "screenR") == ("screenR", 3)                                 # only screenR-K complete -> screenR-K
    assert R.choose_source(cands, lambda c: False) == ("screen", 3)                                              # none complete: the first existing, still ONE branch
    assert R.choose_source([], lambda c: True) is None


def test_verdict_refuses_many_ml_first_rung_mismatches(tmp_path):
    sys.path.insert(0, str(ROOT / "realdash14" / "tests"))
    import test_screen_verdict as T
    T.make(tmp_path / "p", 610, ["rp13", "rp9", "dev4"], {})
    W = json.loads((tmp_path / "p" / "windows.json").read_text())
    for w in W[:20]: w["first_rung_mismatch"] = True                                                              # 3.3% > 2%
    (tmp_path / "p" / "windows.json").write_text(json.dumps(W)); T.groups(tmp_path, W)
    r = T.run(tmp_path, sec=False)
    assert r.returncode != 0 and "first-rung mismatch" in (r.stdout + r.stderr)
