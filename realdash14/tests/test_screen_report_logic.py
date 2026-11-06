"""Unit tests of the audit logic in screen_report.py (classification, ML-only first-rung rule, single-source choice); synthetic inputs only."""
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14")]
import screen_report as R  # noqa: E402
ML = {"r15", "c1a", "c1b", "c2a", "c4"}


def test_classify_harness_only_exact_messages_or_zero_media_log():
    assert R.classify("player error in w1-fugu: session w1 did not finish in 1100.0 s", False) == "ARM"          # timeout
    assert R.classify("player error in w2-ml: produced no result", False) == "ARM"                                # "player error" / "produced no result" are ARM ...
    assert R.classify("player error in w2-ml: produced no result", False, zero_media=True) == "HARNESS"           # ... unless the log proves zero media requests
    assert R.classify("whatever", True) == "ARM"                                                                 # playback started (segments loaded)
    for m in ("late start", "did not start", "Address already in use", "init.mp4 is not available"): assert R.classify("RuntimeError: " + m, False) == "HARNESS"
    assert R.classify("port 8800 busy", False) == "UNCLASSIFIED" and R.classify("mm-link failed", False) == "UNCLASSIFIED" and R.classify(None, False) == "UNCLASSIFIED"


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


def test_verdict_subset_arm_failures_c_imputed_and_incomplete_secondary(tmp_path):
    sys.path.insert(0, str(ROOT / "realdash14" / "tests"))
    import test_screen_verdict as T
    fails = [("c2a", q) for q in range(40)]
    Wp = T.make(tmp_path / "p", 610, ["rp13", "rp9", "dev4"], {"c2a": -0.004}, arm_fail=fails, reassigned_frac=0.5)
    T.make(tmp_path / "s", 200, ["rp13", "rp9"], {"c2a": -0.004}, seed=2)
    Ws = json.loads((tmp_path / "s" / "windows.json").read_text()); T.groups(tmp_path, Wp); (tmp_path / "gs.json").write_text(json.dumps({"halfB": [w["i"] for w in Ws][:99], "halfA_rest": [w["i"] for w in Ws][99:]}))
    r = T.run(tmp_path); assert r.returncode == 0, r.stderr[-300:]
    o = json.loads((tmp_path / "o.json").read_text())
    assert "c_point_nonimputed_sensitivity" in o["main_imputed"]["c2a"] and o["main_imputed"]["c2a"]["c_triple_n"] >= 570            # (c) on the imputed data (failed windows stay in)
    assert o["main_imputed"]["c2a"]["rules"]["arm_fail_le_r15"] is False
    ex = o["sensitivities"]["excluding_reassigned_slices"]; assert ex["c2a"] is True and "c2a" in o["fragile_flag_candidates"]      # failures sit in reassigned slices: recounted on the subset (0 <= R15) -> flips -> fragile
    assert o["verdict_commit"] and o["input_hashes"]["primary/windows.json"] and o["input_hashes"]["primary/provenance.json"] and "keep_ml_first_rung_mismatch_windows" in o["sensitivities"]
    r2 = T.run(tmp_path, sec=False); assert "VERDICT INCOMPLETE" in r2.stdout and json.loads((tmp_path / "o.json").read_text())["winner"] is None


def test_report_runs_end_to_end_on_the_kit_smoke_branch(tmp_path):
    """Plumbing check (catches a broken main()): the 2-window kit smoke branch must produce windows.json/provenance.json; skipped when that branch is not in this clone."""
    import pytest
    if subprocess.run(["git", "rev-parse", "-q", "--verify", "refs/remotes/origin/claude/r14-w1-screen-smoke-0"], cwd=ROOT, capture_output=True).returncode != 0:
        pytest.skip("smoke branch not fetched")
    r = subprocess.run([sys.executable, str(ROOT / "realdash14/screen_report.py"), "--set", "primary", "--smoke", "--identity-table", str(ROOT / "realdash14/lists/A8_IDENTITY_51de5ef0.json"), "--out", str(tmp_path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-400:]
    prov = json.loads((tmp_path / "provenance.json").read_text()); W = json.loads((tmp_path / "windows.json").read_text())
    assert prov["branches_found"] and len(W) == 610 and prov["input_hashes"] and "tips" in prov


def test_r17_report_runs_on_the_r17_smoke_branch(tmp_path):
    """Plumbing check of r17_report.py (catches a broken main()); skipped when the r17 smoke branch is not fetched in this clone."""
    import pytest
    if subprocess.run(["git", "rev-parse", "-q", "--verify", "refs/remotes/origin/claude/r17-smoke3-0"], cwd=ROOT, capture_output=True).returncode != 0:
        pytest.skip("r17 smoke branch not fetched")
    r = subprocess.run([sys.executable, str(ROOT / "realdash14/r17_report.py"), "--out", str(tmp_path), "--identity-table", str(ROOT / "realdash14/lists/R17_IDENTITY_839f791f.json"), "--branch-prefix", "r17-smoke3", "--n", "1"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-400:]
    prov = json.loads((tmp_path / "provenance.json").read_text()); assert prov["row_sha256"]["mismatch"] == 0 and len(prov["env_values"]) == 1 and prov["tips"]
