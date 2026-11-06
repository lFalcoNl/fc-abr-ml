"""Synthetic check of screen_verdict.py (no real screen data): planted effects, imputation of ARM failures, refusal rules, DESC handling, fragile flag."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
ARMS = ["r15", "c1a", "c1b", "c2a", "c4", "dashjs_throughput", "dashjs_bola"]


def make(tmp, n, weeks, plant, arm_fail=None, verdict_input="OK", reassigned_frac=0.0, seed=1):
    rng = np.random.default_rng(seed); W = []
    for q in range(n):
        week = weeks[q % len(weeks)]; i = q + {"rp13": 0, "rp9": 100000, "dev4": 200000}[week]
        base = abs(rng.normal(0.01, 0.01)); arms = {}
        for k in ARMS:
            reb = max(0.0, base + plant.get(k, 0.0) + rng.normal(0, 0.002)); arms[k] = {"status": "ok", "rebuffer_ratio": reb, "vmaf_mean": 90 + (plant.get(k + "_v", 0.0)) + rng.normal(0, 0.5), "first_rung": 2}
        for (k, qq) in (arm_fail or []):
            if qq == q: arms[k] = {"status": "ARM_FAIL"}
        W.append({"week": week, "i": i, "name": f"puffer/r{q // 2}#{q}", "recording": f"puffer/r{q // 2}", "pos": q, "slice": q % 45, "source": "b", "reassigned": q < n * reassigned_frac, "first_rung_mismatch": False, "arms": arms})
    tmp.mkdir(parents=True, exist_ok=True); (tmp / "windows.json").write_text(json.dumps(W)); (tmp / "provenance.json").write_text(json.dumps({"verdict_input": verdict_input, "report_commit": "x", "refusal_reasons": []}))
    return W


def groups(tmp, W, half_b=None):
    ids = [w["i"] for w in W]
    (tmp / "gp.json").write_text(json.dumps({"strict_slow_all": ids[:416], "strict_slow": ids[:24], "near_slow": ids[24:], "w4dev_strict_slow": ids[24:416]}))
    (tmp / "gs.json").write_text(json.dumps({"halfB": half_b if half_b is not None else ids[:99], "halfA_rest": ids[99:]}))


def run(tmp, sec=True, *extra):
    cmd = [sys.executable, str(ROOT / "realdash14/screen_verdict.py"), str(tmp / "p")] + ([str(tmp / "s")] if sec else []) + ["--groups-primary", str(tmp / "gp.json"), "--groups-secondary", str(tmp / "gs.json"), "--B", "300", "--out", str(tmp / "o.json")] + list(extra)
    return subprocess.run(cmd, capture_output=True, text=True)


def test_planted_effect_passes_desc_excluded_and_refusal(tmp_path):
    Wp = make(tmp_path / "p", 610, ["rp13", "rp9", "dev4"], {"c2a": -0.004, "c1b": -0.004, "c4": -0.004})
    make(tmp_path / "s", 200, ["rp13", "rp9"], {"c2a": -0.004, "c1b": -0.004, "c4": -0.004}, seed=2)
    # secondary ids must match the groups file: the generator builds ids from the same offsets
    Ws = json.loads((tmp_path / "s" / "windows.json").read_text()); groups(tmp_path, Wp); (tmp_path / "gs.json").write_text(json.dumps({"halfB": [w["i"] for w in Ws][:99], "halfA_rest": [w["i"] for w in Ws][99:]}))
    r = run(tmp_path); assert r.returncode == 0, r.stderr[-400:]
    o = json.loads((tmp_path / "o.json").read_text())
    assert o["main_imputed"]["c2a"]["pass"] is True and o["winner"] == "c2a"               # c4 DESC by default, c1b always DESC
    assert o["main_imputed"]["c1a"]["pass"] is False
    assert "c1b" in o["desc_only"] and "c4" in o["desc_only"]
    # a missing secondary is incomplete, not a fail of (d)
    r2 = run(tmp_path, sec=False); o2 = json.loads((tmp_path / "o.json").read_text()); assert o2["secondary_incomplete"] is True and o2["winner"] is None
    # refusal when provenance is not OK
    (tmp_path / "p" / "provenance.json").write_text(json.dumps({"verdict_input": "PENDING_HARNESS_REPLAY", "report_commit": "x", "refusal_reasons": ["harness"]}))
    r3 = run(tmp_path); assert r3.returncode != 0 and "REFUSED" in (r3.stdout + r3.stderr)


def test_arm_failures_are_imputed_and_counted(tmp_path):
    fails = [("c2a", q) for q in range(12)]                       # 12 ARM failures for c2a, none for r15
    Wp = make(tmp_path / "p", 610, ["rp13", "rp9", "dev4"], {"c2a": -0.004}, arm_fail=fails)
    make(tmp_path / "s", 200, ["rp13", "rp9"], {"c2a": -0.004}, seed=2)
    Ws = json.loads((tmp_path / "s" / "windows.json").read_text()); groups(tmp_path, Wp); (tmp_path / "gs.json").write_text(json.dumps({"halfB": [w["i"] for w in Ws][:99], "halfA_rest": [w["i"] for w in Ws][99:]}))
    r = run(tmp_path); assert r.returncode == 0, r.stderr[-400:]
    o = json.loads((tmp_path / "o.json").read_text())
    assert o["arm_failures_primary"]["c2a"] == 12 and o["arm_failures_primary"]["r15"] == 0
    assert o["main_imputed"]["c2a"]["rules"]["arm_fail_le_r15"] is False and o["main_imputed"]["c2a"]["pass"] is False      # more ARM failures than R15 fails the screen
    assert o["main_imputed"]["c2a"]["a_cand_minus_r15_rebuffer"]["n"] == 610                                             # imputed windows stay in
    assert o["sensitivities"]["complete_case"]["c2a"] is False


def test_required_n_uses_bootstrap_se_and_keeps_descriptive(tmp_path):
    Wp = make(tmp_path / "p", 610, ["rp13", "rp9", "dev4"], {"c2a": -0.004})
    make(tmp_path / "s", 200, ["rp13", "rp9"], {"c2a": -0.004}, seed=2)
    Ws = json.loads((tmp_path / "s" / "windows.json").read_text()); groups(tmp_path, Wp); (tmp_path / "gs.json").write_text(json.dumps({"halfB": [w["i"] for w in Ws][:99], "halfA_rest": [w["i"] for w in Ws][99:]}))
    r = run(tmp_path, True, "--desc", "c4"); assert r.returncode == 0, r.stderr[-300:]
    o = json.loads((tmp_path / "o.json").read_text()); a = o["strict_slow_ML_minus_Thr_and_required_N"]["c2a"]; e = a["ml_minus_thr"]
    assert a["required_N_90pct_power_z2.5"] is not None and a["required_N_per_window_sd_DESCRIPTIVE"] is not None
    expect = e["n"] * ((2.5 + 1.2816) * e["se_boot"] / abs(e["ub80"])) ** 2
    assert abs(a["required_N_90pct_power_z2.5"] - expect) < 1e-6
