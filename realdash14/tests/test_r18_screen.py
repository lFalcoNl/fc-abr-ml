"""R18 screen verdict: synthetic sessions (6 windows x 4 arms x 2 reps) through assemble() / window_means() / statistics(); no git, no logs, no browser."""
import copy, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "pipeline" / "r14")]
import r18_screen_verdict as V  # noqa: E402

LABELS = ["r15", "brcal", "f1", "thr"]
WINS = [{"week": "dev4" if k else "rp13", "i": 10 + k, "name": f"puffer/rec{k}=#0.1", "recording": f"puffer/rec{k}="} for k in range(6)]
ID = {L: (V.IDENT[L]["config"], V.IDENT[L]["tree_sha256"], True) for L in V.IDENT}


def ok(reb, vm=90.0, yin=1000.0, L=None):
    return {"status": "ok", "rebuffer_ratio": reb, "vmaf_mean": vm, "yin_qoe_bitrate": yin, "first_rung": 2, "identity": ID.get(L)}


def base_sessions(cand_reb=0.01, cand_vm=90.0, cand_yin=1000.0):
    s = {}
    for k, w in enumerate(WINS):
        for rep in V.REPS:
            s[(w["week"], w["i"], rep)] = {"ml": ok(0.05 + 0.001 * k, L="r15"), "ml_brcal": ok(cand_reb + 0.001 * k, cand_vm, cand_yin, "brcal"), "ml_f1": ok(0.04 + 0.001 * k, 90.0, 1000.0, "f1"), "dashjs_throughput": ok(0.03, 85.0, 900.0)}
    return s


def run(sessions, windows=WINS):
    seen = {k: set(v) for k, v in sessions.items()}
    return V.assemble(sessions, seen, windows, 2, LABELS)


def test_verify_refuses_missing_session():
    s = base_sessions(); del s[("dev4", 11, 1)]["ml_f1"]
    recs, prov, reasons = run(s); assert any("unclassified or missing" in r for r in reasons) and ["dev4", 11, 1, "f1"] in [list(u) for u in prov["unclassified"]]
    s = base_sessions(); del s[("rp13", 10, 0)]
    assert run(s)[2]
    assert run(base_sessions())[2] == []


def test_refuses_identity_and_pending_harness_and_mismatch():
    s = base_sessions(); s[("dev4", 11, 0)]["ml_brcal"]["identity"] = ("x", V.IDENT["brcal"]["tree_sha256"], True)
    assert any("identity" in r for r in run(s)[2])
    s = base_sessions(); s[("dev4", 11, 0)]["ml_f1"] = {"status": "FAIL", "error": "late start", "started": False, "attempts": 1}
    assert any("HARNESS" in r for r in run(s)[2])
    s = base_sessions(); s[("dev4", 11, 0)]["ml_f1"] = {"status": "FAIL", "error": "late start", "started": False, "attempts": 3}
    recs, prov, reasons = run(s); assert reasons == [] and recs[("dev4", 11, 0)]["f1"]["status"] == "HARNESS_PERSIST"
    wm = V.window_means(recs, WINS, LABELS); assert "f1" in wm[("dev4", 11)] and wm[("dev4", 11)]["f1"]["rebuffer_ratio"] == 0.04 + 0.001   # complete case: the other replay only
    s = base_sessions()
    for k in range(2):
        s[(WINS[k]["week"], WINS[k]["i"], 0)]["ml_f1"]["first_rung"] = 3                   # 2 of 12 window-replays = 16% > 2%
    assert any("first-rung" in r for r in run(s)[2])


def test_imputation_directions():
    s = base_sessions()
    for L_slot, e in (("ml_brcal", {"status": "FAIL", "error": "player error x", "started": True, "attempts": 1}),):
        s[("dev4", 11, 0)][L_slot] = e
    s[("dev4", 12, 0)]["ml"] = {"status": "FAIL", "error": "player error x", "started": True, "attempts": 1}
    s[("dev4", 13, 1)]["dashjs_throughput"] = {"status": "FAIL", "error": "did not finish", "started": True, "attempts": 1}
    s[("dev4", 11, 0)]["ml"]["rebuffer_ratio"] = 0.2; s[("dev4", 11, 0)]["ml"]["vmaf_mean"] = 70.0; s[("dev4", 11, 0)]["ml"]["yin_qoe_bitrate"] = 500.0     # worst arm on every metric
    recs, prov, reasons = run(s); assert reasons == []
    c = recs[("dev4", 11, 0)]["brcal"]; assert (c["rebuffer_ratio"], c["vmaf_mean"], c["yin_qoe_bitrate"]) == (0.2, 70.0, 500.0)          # candidate ARM failure -> WORST (max reb, min vmaf, min yin)
    r = recs[("dev4", 12, 0)]["r15"]; assert r["rebuffer_ratio"] == 0.01 + 0.002 and r["vmaf_mean"] == 90.0 and r["yin_qoe_bitrate"] == 1000.0       # R15 failure -> BEST over the OK arms
    t = recs[("dev4", 13, 1)]["thr"]; assert t["rebuffer_ratio"] == min(0.05 + 0.001 * 3, 0.01 + 0.001 * 3, 0.04 + 0.001 * 3) and t["vmaf_mean"] == 90.0   # Thr failure -> best
    assert prov["arm_failures_imputed_per_label"] == {"brcal": 1, "r15": 1, "thr": 1}


def test_pass_rule_and_choice():
    wm = V.window_means(*run(base_sessions())[:1], WINS, LABELS)
    st = V.statistics(wm, WINS, LABELS)
    assert st["candidates"]["brcal"]["pass"] and st["candidates"]["f1"]["pass"] and st["passers"] == ["f1", "brcal"]
    assert st["choice"] == "brcal"                                                                                       # brcal has the larger rebuffer gain (0.01 vs 0.04 against 0.05)
    # VMAF point loss -0.06 < -0.05 -> brcal fails, f1 chosen
    st = V.statistics(V.window_means(run(base_sessions(cand_vm=89.94))[0], WINS, LABELS), WINS, LABELS)
    assert not st["candidates"]["brcal"]["pass"] and st["candidates"]["brcal"]["rules"]["dvmaf_point_ge_-0.05"] is False and st["choice"] == "f1"
    # Yin loss of 0.6% of R15's mean -> fails the Yin rule only
    st = V.statistics(V.window_means(run(base_sessions(cand_yin=994.0))[0], WINS, LABELS), WINS, LABELS)
    assert st["candidates"]["brcal"]["rules"]["dyin_p2.5_ge_-0.5pct_mean_r15"] is False and not st["candidates"]["brcal"]["pass"]
    # candidate worse than R15 on rebuffer -> fails, nobody else passes -> R15
    s = base_sessions(cand_reb=0.06)
    for v in s.values(): v["ml_f1"]["rebuffer_ratio"] = 0.07
    st = V.statistics(V.window_means(run(s)[0], WINS, LABELS), WINS, LABELS); assert st["passers"] == [] and st["choice"].startswith("R15")
    # tie (equal rebuffer gain) -> B (f1) before A (brcal)
    s = base_sessions()
    for k, w in enumerate(WINS):
        for rep in V.REPS: s[(w["week"], w["i"], rep)]["ml_f1"]["rebuffer_ratio"] = s[(w["week"], w["i"], rep)]["ml_brcal"]["rebuffer_ratio"]
    assert V.statistics(V.window_means(run(s)[0], WINS, LABELS), WINS, LABELS)["choice"] == "f1"


def test_p80_direction_and_determinism():
    s = base_sessions(); rng = np.random.default_rng(5)
    d = [-0.03, -0.03, -0.03, -0.03, 0.05, 0.05]                                    # two recordings with a harmful window: mean < 0 but the bootstrap upper tail is positive
    for k, w in enumerate(WINS):
        for rep in V.REPS: s[(w["week"], w["i"], rep)]["ml_brcal"]["rebuffer_ratio"] = s[(w["week"], w["i"], rep)]["ml"]["rebuffer_ratio"] + d[k]
    wm = V.window_means(run(s)[0], WINS, LABELS); a = V.statistics(wm, WINS, LABELS); b = V.statistics(copy.deepcopy(wm), WINS, LABELS)
    assert a == b                                                                      # determinism (seed 18)
    r = a["candidates"]["brcal"]["rebuffer_cand_minus_r15"]; assert r["point"] < 0
    ref = np.random.default_rng(18).integers(0, 6, (V.B_BOOT, 6)); x = np.array(d); bs = np.array([x[row].mean() for row in ref])    # 6 windows = 6 recordings
    assert abs(r["p80"] - np.percentile(bs, 80)) < 1e-12 and abs(r["p2.5"] - np.percentile(bs, 2.5)) < 1e-12
    assert r["p80"] > 0 and r["p80"] > r["point"] and not a["candidates"]["brcal"]["rules"]["reb_p80_lt0"]    # the 80th percentile (upper tail) is the harm bound: positive here -> no pass
    assert not a["candidates"]["brcal"]["pass"]
