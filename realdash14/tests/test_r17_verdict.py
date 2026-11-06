"""Synthetic checks of r17_verdict.py (no real data): planted effects, kill input, N_req gate, ARM-failure rule, refusals."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]


def make(tmp, n=416, plant=None, arm_fail=None, verdict_input="OK", seed=1, reassigned_frac=0.0):
    rng = np.random.default_rng(seed); plant = plant or {}; W = []
    for q in range(n):
        base = abs(rng.normal(0.02, 0.012)); arms = {}
        for k in ("r15", "f1", "f2", "dashjs_throughput"):
            arms[k] = {"status": "ok", "rebuffer_ratio": max(0.0, base + plant.get(k, 0.0) + rng.normal(0, 0.003)), "vmaf_mean": 90 + rng.normal(0, 0.4), "first_rung": 2, "ts": 1_000_000 + q * 1000}
        for (k, qq) in (arm_fail or []):
            if qq == q: arms[k] = {"status": "ARM_FAIL"}
        W.append({"week": "dev4" if q >= 24 else "rp13", "i": q + (200000 if q >= 24 else 0), "recording": f"r{q // 2}", "name": f"n{q}", "slice": q % 45, "source": "b", "source_kind": "screenR" if q < n * reassigned_frac else "original",
                  "reassigned": q < n * reassigned_frac, "first_rung_mismatch": False, "arms": arms})
    tmp.mkdir(parents=True, exist_ok=True); (tmp / "windows.json").write_text(json.dumps(W))
    (tmp / "provenance.json").write_text(json.dumps({"verdict_input": verdict_input, "refusal_reasons": [], "identity_expected": {"r15": {}, "f1": {}, "f2": {}}, "ml_first_rung_mismatch_windows": [], "tips": {}}))


def run(tmp, kill, *extra):
    (tmp / "kill.json").write_text(json.dumps(kill))
    return subprocess.run([sys.executable, str(ROOT / "realdash14/r17_verdict.py"), str(tmp), "--sim-kill", str(tmp / "kill.json"), "--B", "300", "--out", str(tmp / "o.json")] + list(extra), capture_output=True, text=True)


def test_planted_effect_passes_and_kill_blocks(tmp_path):
    make(tmp_path, plant={"f1": -0.006, "f2": -0.006, "dashjs_throughput": 0.0})
    r = run(tmp_path, {"f1": {"killed": False}, "f2": {"killed": True}}); assert r.returncode == 0, r.stderr[-400:]
    o = json.loads((tmp_path / "o.json").read_text())
    assert o["main_imputed"]["f1"]["rules"]["a_ci_below_0"] and o["main_imputed"]["f1"]["pass"] is True and o["winner"] == "f1"
    assert o["main_imputed"]["f2"]["rules"]["b_not_killed"] is False and o["main_imputed"]["f2"]["pass"] is False                          # killed by the simulator rule
    assert o["verdict_commit"] and o["input_hashes"]["windows.json"]


def test_no_effect_stops_negative_and_n_req_gate(tmp_path):
    make(tmp_path, plant={})
    r = run(tmp_path, {"f1": {"killed": False}, "f2": {"killed": False}}); assert r.returncode == 0
    o = json.loads((tmp_path / "o.json").read_text()); assert o["winner"] is None and o["verdict"] == "R17 STOPS NEGATIVE"
    assert all(o["main_imputed"][L]["pass"] is False for L in ("f1", "f2"))


def test_arm_failures_fail_a_candidate_and_missing_kill_refuses(tmp_path):
    make(tmp_path, plant={"f1": -0.006}, arm_fail=[("f1", q) for q in range(10)])
    r = run(tmp_path, {"f1": {"killed": False}, "f2": {"killed": False}}); assert r.returncode == 0
    o = json.loads((tmp_path / "o.json").read_text()); assert o["main_imputed"]["f1"]["rules"]["arm_fail_le_r15"] is False and o["main_imputed"]["f1"]["pass"] is False
    r2 = run(tmp_path, {"f1": {"killed": False}}); assert r2.returncode != 0 and "REFUSED" in (r2.stdout + r2.stderr)
    make(tmp_path / "b", verdict_input="PENDING_HARNESS_REPLAY"); r3 = run(tmp_path / "b", {"f1": {"killed": False}, "f2": {"killed": False}}); assert r3.returncode != 0 and "REFUSED" in (r3.stdout + r3.stderr)


def test_fragile_flag_when_subset_changes_arm_failure_outcome(tmp_path):
    make(tmp_path, plant={"f1": -0.006}, arm_fail=[("f1", q) for q in range(10)], reassigned_frac=0.5)           # the failures sit in reassigned windows
    r = run(tmp_path, {"f1": {"killed": False}, "f2": {"killed": True}}); assert r.returncode == 0
    o = json.loads((tmp_path / "o.json").read_text()); assert o["sens_excluding_reassigned"]["f1"] is True and "f1" in o["fragile"]
