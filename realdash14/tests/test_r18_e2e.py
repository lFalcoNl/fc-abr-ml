"""R18 kit, synthetic end-to-end (no real data, no browser, single process): ~40 windows x 6 arms (ml = R18c, ml_r15, Thr, BOLA, RMPC, Fugu) written in the exact formats r18_report.py reads
(per-slice jsonl rows with env + row_sha256, concatenated-gzip window logs with the ML candidate meta) behind a fake git source; the real analysis14 / FG.gate runs with a small B."""
import gzip, hashlib, json, sys
from pathlib import Path
import numpy as np
import pytest
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "pipeline" / "r14"), str(ROOT / "pipeline" / "r14" / "fcabr"), str(ROOT / "pipeline" / "r14" / "w4")]
import r18_identity as ID  # noqa: E402
import r18_report as R  # noqa: E402
import r18_verdict as V  # noqa: E402
import fcabr.analysis as FA  # noqa: E402
from fcabr.pipeline import gate as FG  # noqa: E402

AN = FA.scorer(); NW, NS, B_TEST = 40, 4, 200
ENV = {"chrome_version": "Chrome 141", "chrome_sha256": "c" * 64, "torch_version": "2.x", "torch_git": None, "torch_build_sha": "abc"}
FIX = Path(__file__).resolve().parent / 'identity_two_slot.json'
TABLE2 = ID.load(FIX)                                               # shipped table: ml = F1, ml_r15 = frozen R15
SECOND = list(AN.SECONDARY) + list(AN.YIN_SENSITIVITY)


def table_file(tmp, only_ml=False):
    t = json.loads(FIX.read_text())
    if only_ml: t["slots"] = {"ml": {**t["slots"]["ml_r15"]}}
    p = tmp / "ident.json"; p.write_text(json.dumps(t)); return p


def score(rng, slot, rec_eff, i):
    ml = slot.startswith("ml"); strong = slot == "ml"; eff = 1.0 if strong else (0.5 if ml else 0.0)
    reb = max(0.0, 0.03 - 0.03 * eff + rec_eff * 0.002 + rng.normal(0, 0.001))
    sc = {"primary": {"yin_qoe_bitrate": 1000 + 600 * eff + rec_eff * 50 + rng.normal(0, 20), "rebuffer_ratio": reb, "vmaf_mean": 80 + 10 * eff + rec_eff + rng.normal(0, 0.5)}, "first_rung": 2}
    for k in SECOND: sc[k] = float(rng.gamma(2.0, 0.5) + rec_eff * 0.01)
    sc.update(sc["primary"]); return sc


class FakeSrc:
    def __init__(self, files): self.files = files
    def fetch(self, b): return "tip-" + b if any(k[0] == f"origin/{b}" for k in self.files) else None
    def show(self, ref, rel): return self.files.get((ref, rel))


def build(tmp, ident=None, nw=NW, ns=NS, mutate=None, seed=5):
    """-> (FakeSrc, score_fn, draw_dir, identity_file). mutate(i, slot, entry) -> entry or None (drop the session entirely); entry = {"error"..} | {"tree"..}"""
    ident = ident or TABLE2; rng = np.random.default_rng(seed); arms = ID.arms(ident); rec_eff = {r: rng.normal() for r in range(nw)}
    files, fake = {}, {}
    for k in range(ns):
        rows, lg = [], b""
        for i in range(k, nw, ns):
            win = {"i": i, "logs": {}}; row = {"i": i, "name": f"rec{i // 2}#{i % 2}", "lane": 0, "order": arms, "arms": {}}
            for s in arms:
                cfg = ident[s] if s in ident else None
                ent = {"error": None} if False else {}
                if mutate: ent = mutate(i, s) or {}
                if ent.get("drop"): continue
                if "error" in ent: row["arms"][s] = {"arm": s, "error": ent["error"], "attempts": ent.get("attempts", 1)}; continue
                sc = score(rng, s, rec_eff[i // 2], i); sc["first_rung"] = ent.get("first_rung", 2); fake[(i, s)] = sc
                cand = {"config": (ent.get("config") or cfg["config"]), "tree_sha256": ent.get("tree") or cfg["tree_sha256"], "frozen_verified": ent.get("verified", True)} if cfg else {}
                row["arms"][s] = {"arm": s, "first_rung": ent.get("first_rung", 2)}
                win["logs"][s] = {"events": [{"type": "segment_loaded", "index": 0, "rung": 2}], "extra": {"meta": {"candidate": cand}, "requests": [1]}, "fake": [i, s]}
            rec = json.dumps({"i": i, "logs": win["logs"]}); lg += gzip.compress((rec + "\n").encode())
            row["env"] = ENV if not (mutate and mutate(i, "__env__") and mutate(i, "__env__").get("env")) else {**ENV, "chrome_sha256": "d" * 64}
            row["row_sha256"] = hashlib.sha256(rec.encode()).hexdigest(); rows.append(row)
        ref = f"origin/claude/r18-{k}"; rel = f"realdash14/runs/r18/r18_{k}.jsonl"
        files[(ref, rel)] = ("\n".join(json.dumps(r) for r in rows) + "\n").encode(); files[(ref, rel + ".logs.jsonl.gz")] = lg
    d = tmp / "draw"; d.mkdir(exist_ok=True)
    (d / "draw18.json").write_text(json.dumps({"source": "synthetic", "n": nw, "windows": [{"i": i, "stratum": "slow" if i % 2 == 0 else "normal", "month": f"2022-0{1 + i % 4}", "name": f"rec{i // 2}#{i % 2}"} for i in range(nw)]}))
    (d / "DRAW18.json").write_text(json.dumps({"months": {"2022-01": {"eligible_slow_all": 300, "eligible_normal_all": 700}, "2022-02x": {"eligible_slow_all": 9999, "eligible_normal_all": 1}}}))
    return FakeSrc(files), (lambda win, slot: json.loads(json.dumps(fake[tuple(win["logs"][slot]["fake"])]))), d


def run_report(tmp, ident=None, idfile=None, **kw):
    src, sf, d = build(tmp, ident, **kw); out = tmp / "rep"; idfile = idfile or table_file(tmp)
    prov = R.main(["--out", str(out), "--n", str(NS), "--expect", str(kw.get("nw", NW)), "--draw-dir", str(d), "--identity", str(idfile)], src=src, score_fn=sf)
    return out, prov, idfile


@pytest.fixture(scope="module")
def clean(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("clean"); out, prov, idf = run_report(tmp); return out, prov, idf, tmp


def test_identity_table_shipped_and_validated(tmp_path):
    t = ID.load(FIX); assert t["ml"]["tree_sha256"].startswith("423c7f63") and t["ml_r15"]["tree_sha256"].startswith("b92fedba") and ID.arms(t)[:2] == ["ml", "ml_r15"]
    assert json.loads(ID.ml_configs_env(t)) == {"r15": ID.R15_CONFIG}
    only = ID.load(table_file(tmp_path, only_ml=True)); assert ID.arms(only) == ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"] and ID.ml_configs_env(only) == "{}"
    bad = json.loads(FIX.read_text()); bad["slots"]["ml"] = dict(bad["slots"]["ml_r15"]); p = tmp_path / "b.json"; p.write_text(json.dumps(bad))
    with pytest.raises(SystemExit): ID.load(p)                      # R18c == R15 with a ml_r15 slot is refused


def test_shipped_table_is_frozen_r15_only():
    t = ID.load(); assert list(t) == ["ml"] and t["ml"]["tree_sha256"].startswith("b92fedba") and t["ml"]["config"] == ID.R15_CONFIG


def test_clean_report_and_verify(clean, capsys):
    out, prov, idf, _ = clean
    assert prov["verdict_input"] == "OK" and prov["n_expected_sessions"] == NW * 6 and prov["natural_slow_share"] == pytest.approx(0.3)
    assert V.main(["--report", str(out), "--mode", "verify", "--out", str(out), "--identity", str(idf)], _guard=False, _expect=NW) == 0
    txt = capsys.readouterr().out; assert "VERIFY PASS" in txt and "z" not in txt.replace("accounted", "")      # verify prints no outcome values


def test_refuses_missing_session(tmp_path, capsys):
    out, prov, idf = run_report(tmp_path, mutate=lambda i, s: {"drop": True} if (i, s) == (7, "fugu") else None)
    assert prov["verdict_input"] == "REFUSED" and prov["replay_sessions"] == {"7": ["fugu"]} and prov["per_arm"]["fugu"]["MISSING"] == 1
    with pytest.raises(SystemExit): V.main(["--report", str(out), "--mode", "verify", "--out", str(out), "--identity", str(idf)], _guard=False, _expect=NW)


def test_refuses_identity_mismatch_and_voids_slice(tmp_path):
    out, prov, _ = run_report(tmp_path, mutate=lambda i, s: {"tree": "0" * 64} if (i, s) == (6, "ml_r15") else None)
    assert prov["verdict_input"] == "REFUSED" and any("identity" in r for r in prov["refusal_reasons"]) and prov["void_branches"] == ["claude/r18-2"]
    assert prov["per_arm"]["ml_r15"]["IDENTITY_FAIL"] == 1 and sorted(map(int, prov["replay_sessions"])) == list(range(2, NW, NS))          # the whole slice 2 is to be re-played


def test_ml_decider_refusal_is_identity_fail_not_arm(tmp_path):
    out, prov, _ = run_report(tmp_path, mutate=lambda i, s: {"error": "fcabr tree differs from the frozen manifest of X", "attempts": 1} if (i, s) == (5, "ml") else None)
    assert prov["verdict_input"] == "REFUSED" and "claude/r18-1" in prov["void_branches"] and prov["per_arm"]["ml"].get("ARM", 0) == 0


def test_refuses_unclassified_and_unverified_ml(tmp_path):
    out, prov, _ = run_report(tmp_path, mutate=lambda i, s: {"error": "something odd", "attempts": 1} if (i, s) == (3, "robustmpc") else None)
    assert prov["verdict_input"] == "REFUSED" and prov["unclassified"] == [[3, "robustmpc"]]
    out, prov, _ = run_report(tmp_path / "v" if (tmp_path / "v").mkdir() is None else tmp_path, mutate=lambda i, s: {"verified": False} if (i, s) == (4, "ml") else None)
    assert prov["verdict_input"] == "REFUSED" and prov["per_arm"]["ml"]["IDENTITY_FAIL"] == 1


def test_refuses_env_not_single_valued_and_first_rung(tmp_path):
    out, prov, _ = run_report(tmp_path, mutate=lambda i, s: {"env": 1} if (i, s) == (1, "__env__") else None)
    assert "Chrome/torch identity not a single value" in prov["refusal_reasons"]
    (tmp_path / "f").mkdir(); out, prov, _ = run_report(tmp_path / "f", mutate=lambda i, s: {"first_rung": 0} if s == "ml" and i % 10 == 0 else None)
    assert any("first-rung" in r for r in prov["refusal_reasons"])                 # 4 of 40 windows = 10% > 2%


def test_failure_classes_and_accounting(tmp_path):
    def mut(i, s):
        if (i, s) == (2, "ml"): return {"error": "player error: x", "attempts": 1}                       # ARM
        if (i, s) == (3, "dashjs_bola"): return {"error": "produced no result", "attempts": 3}             # persists after 3 -> still ARM unless the log proves zero requests?  (no log: error only)
        if (i, s) == (4, "fugu"): return {"error": "late start", "attempts": 3}                            # HARNESS_PERSIST
        if (i, s) == (5, "robustmpc"): return {"error": "did not start", "attempts": 2}                    # HARNESS < 3: re-play pending
        return None
    out, prov, _ = run_report(tmp_path, mutate=mut); w = {x["i"]: x for x in json.loads((out / "windows.json").read_text())}
    assert w[2]["arms"]["ml"]["status"] == "ARM" and w[3]["arms"]["dashjs_bola"]["status"] == "ARM" and w[4]["arms"]["fugu"]["status"] == "HARNESS_PERSIST" and w[5]["arms"]["robustmpc"]["status"] == "HARNESS"
    assert prov["replay_sessions"] == {"5": ["robustmpc"]} and prov["verdict_input"] == "REFUSED" and prov["causes"]["fugu"] == {"HARNESS_PERSIST:late start": 1}


def test_imputation_directions_every_metric():
    sc = lambda v: {"primary": {"yin_qoe_bitrate": 10.0 * v, "rebuffer_ratio": 0.01 * v, "vmaf_mean": 50.0 + v}, **{k: float(v) for k in SECOND}}      # noqa: E731
    played = {"dashjs_throughput": sc(1), "robustmpc": sc(3), "ml_r15": sc(2)}; keys = list(AN.PRIMARY) + SECOND; lower = set(AN.LOWER_BETTER)
    worst = V.impute(played, True, lower, keys, set(AN.PRIMARY)); best = V.impute(played, False, lower, keys, set(AN.PRIMARY))
    for m in keys:
        lo, hi = (1.0, 3.0) if m not in AN.PRIMARY else (None, None)
        w_, b_ = V.get_metric(worst, m), V.get_metric(best, m); vs = [V.get_metric(x, m) for x in played.values()]
        assert (w_, b_) == ((max(vs), min(vs)) if m in lower else (min(vs), max(vs))), m                      # worst = max for lower-is-better metrics, min otherwise; best the opposite
    assert worst["primary"]["rebuffer_ratio"] == 0.03 and worst["primary"]["vmaf_mean"] == 51.0 and best["primary"]["rebuffer_ratio"] == 0.01 and best["primary"]["yin_qoe_bitrate"] == 30.0
    assert len(set(keys) - set(SECOND) - set(AN.PRIMARY)) == 0 and {"stall_count", "startup_time_s", "total_bytes"} <= set(keys)       # every metric analysis14 reads is covered


def test_policy_rows_asym_vs_sym_cc_look1(clean):
    out, prov, idf, _ = clean; rep = out; wins = json.loads((rep / "windows.json").read_text()); scores = {r["i"]: r for r in map(json.loads, gzip.open(rep / "scores.jsonl.gz", "rt"))}
    wins[3]["arms"]["ml"]["status"] = "ARM"; wins[3]["arms"]["dashjs_bola"]["status"] = "ARM"; wins[4]["arms"]["fugu"]["status"] = "HARNESS_PERSIST"
    for s in ("ml", "dashjs_bola"): scores[3]["arms"].pop(s)
    scores[4]["arms"].pop("fugu")
    ident = ID.load(idf); a, ac, _ = V.rows_for_policy(wins, scores, ident, AN, "asym"); sy, _, _ = V.rows_for_policy(wins, scores, ident, AN, "sym"); cc, _, _ = V.rows_for_policy(wins, scores, ident, AN, "cc"); l1, _, _ = V.rows_for_policy(wins, scores, ident, AN, "look1")
    pl = [V.get_metric(x, "rebuffer_ratio") for x in scores[3]["arms"].values()]
    assert V.get_metric(a["ml"][3], "rebuffer_ratio") == max(pl) and V.get_metric(a["dashjs_bola"][3], "rebuffer_ratio") == min(pl)         # ML worst, comparator best
    assert V.get_metric(sy["dashjs_bola"][3], "rebuffer_ratio") == max(pl)                                                                    # symmetric: comparator worst too
    assert 3 not in cc["ml"] and 3 not in cc["dashjs_bola"] and 4 not in a["fugu"] and 4 not in cc["fugu"]                                       # persist: complete case in every policy
    assert all(4 not in l1[s] for s in l1) and ac["ml"]["imputed_worst"] == 1 and ac["dashjs_bola"]["imputed_best"] == 1 and ac["fugu"]["dropped_complete_case"] == 1


def test_bar_logic_and_single_call_per_ml_arm(monkeypatch, clean):
    out, prov, idf, _ = clean; wins = json.loads((out / "windows.json").read_text()); scores = {r["i"]: r for r in map(json.loads, gzip.open(out / "scores.jsonl.gz", "rt"))}; ident = ID.load(idf)
    vals, _, _ = V.rows_for_policy(wins, scores, ident, AN, "asym"); calls = []
    def fake_gate(analysis, by_arm, seed, b):
        calls.append((seed, b, sorted(by_arm))); return {"primary_z": dict(zs), "gate_holds": holds, "primary_all_rejected": True, "secondary_ok": holds}
    monkeypatch.setattr(V.FG if hasattr(V, "FG") else FG, "gate", fake_gate)
    zs = {f"c{k}:m": 3.0 for k in range(10)}; holds = True; assert V.gate_call(AN, FG, wins, vals, ident, "ml", 0.3, 100, V.SEED, NW)[1] is True
    zs["c3:m"] = 2.80; assert V.gate_call(AN, FG, wins, vals, ident, "ml", 0.3, 100, V.SEED, NW)[1] is False                  # one z below 2.81
    zs["c3:m"] = 2.81; assert V.gate_call(AN, FG, wins, vals, ident, "ml", 0.3, 100, V.SEED, NW)[1] is True
    holds = False; assert V.gate_call(AN, FG, wins, vals, ident, "ml", 0.3, 100, V.SEED, NW)[1] is False                       # gate_holds False
    holds = True; del zs["c9:m"]; assert V.gate_call(AN, FG, wins, vals, ident, "ml", 0.3, 100, V.SEED, NW)[1] is False        # fewer than 10 primaries
    assert all(c[0] == 14050 for c in calls) and calls[0][2] == ["dashjs_bola", "dashjs_throughput", "ml", "released_fugu", "released_robustmpc"]


def test_unseal_once_only_per_arm_bars_and_determinism(clean, tmp_path, monkeypatch):
    out, prov, idf, tmp = clean; monkeypatch.setenv("R18_HOME_MARKER", str(tmp_path / "home_marker"))
    uo = tmp_path / "u"; args = ["--report", str(out), "--mode", "unseal", "--out", str(uo), "--identity", str(idf)]
    assert V.main(args, _b=B_TEST, _guard=False, _expect=NW) == 0
    v = json.loads((uo / "r18_verdict.json").read_text()); assert set(v["arms"]) == {"ml", "ml_r15"} and v["verdict"]["seed"] == 14050 and v["verdict"]["frozen_n"] == NW
    assert len(v["arms"]["ml"]["primary_z"]) == 10 and v["arms"]["ml"]["browser_bar_pass"] is True and v["arms"]["ml_r15"]["identity"]["tree_sha256"].startswith("b92fedba")        # R18c planted strongly better
    assert v["paired_R18c_minus_R15_descriptive"]["all"]["rebuffer_ratio"]["mean_R18c_minus_R15"] < 0 and set(v["sensitivities"]) == {"symmetric_worst_arm_imputation", "complete_case", "look1_fugu_whole_window_drop", "ml_and_thr_complete_P2"}
    assert v["arms"]["ml"]["p2_achieved_power"] and set(v["arms"]["ml"]["per_month"]) and set(v["arms"]["ml"]["per_stratum"]["dashjs_throughput:rebuffer_ratio"]) == {"slow", "normal"}
    assert (uo / "gate_ml.json").exists() and (uo / "gate_ml_r15.json").exists() and v["accounting"]["denominator"] == NW
    with pytest.raises(SystemExit) as e: V.main(args, _b=B_TEST, _guard=False, _expect=NW)                                       # second look refused (marker in OUT and home)
    assert e.value.code == 3
    uo2 = tmp_path / "u2"; monkeypatch.setenv("R18_HOME_MARKER", str(tmp_path / "home_marker2"))
    with pytest.raises(SystemExit) as e: V.main(["--report", str(out), "--mode", "unseal", "--out", str(uo), "--identity", str(idf)], _b=B_TEST, _guard=False, _expect=NW)       # OUT marker alone also blocks
    assert e.value.code == 3
    assert V.main(["--report", str(out), "--mode", "unseal", "--out", str(uo2), "--identity", str(idf)], _b=B_TEST, _guard=False, _expect=NW) == 0
    v2 = json.loads((uo2 / "r18_verdict.json").read_text())                                                                      # determinism: same seed -> identical statistics
    for s in ("ml", "ml_r15"): assert v["arms"][s]["primary_z"] == v2["arms"][s]["primary_z"] and v["arms"][s]["primary"] == v2["arms"][s]["primary"]
    assert v["paired_R18c_minus_R15_descriptive"] == v2["paired_R18c_minus_R15_descriptive"]


def test_refusal_does_not_burn_the_marker(tmp_path, monkeypatch):
    monkeypatch.setenv("R18_HOME_MARKER", str(tmp_path / "hm"))
    out, prov, idf = run_report(tmp_path, mutate=lambda i, s: {"drop": True} if (i, s) == (7, "fugu") else None)
    with pytest.raises(SystemExit): V.main(["--report", str(out), "--mode", "unseal", "--out", str(tmp_path / "u"), "--identity", str(idf)], _b=B_TEST, _guard=False, _expect=NW)
    assert not (tmp_path / "hm").exists() and not (tmp_path / "u" / "UNSEAL_ONCE_MARKER.json").exists()


def test_single_ml_slot_when_r18c_is_r15(tmp_path):
    only = ID.load(table_file(tmp_path, only_ml=True)); out, prov, idf = run_report(tmp_path, ident=only, idfile=table_file(tmp_path, only_ml=True))
    assert prov["verdict_input"] == "OK" and prov["arms"] == ID.arms(only) and prov["n_expected_sessions"] == NW * 5
    assert V.main(["--report", str(out), "--mode", "verify", "--out", str(out), "--identity", str(table_file(tmp_path, only_ml=True))], _guard=False, _expect=NW) == 0


def test_report_vs_verdict_identity_table_mismatch_refuses(clean, tmp_path):
    out, prov, idf, _ = clean; other = table_file(tmp_path, only_ml=True)
    with pytest.raises(SystemExit): V.main(["--report", str(out), "--mode", "verify", "--out", str(out), "--identity", str(other)], _guard=False, _expect=NW)


def test_achieved_power_formula_and_natural_share():
    p = V.achieved_power(0.001); assert p["effect_0.00301"] == pytest.approx(0.5 * __import__("math").erfc(-(3.01 - 2.81) / 2 ** 0.5)) and p["effect_0.00058"] < p["effect_0.00301"]
    assert R.natural_slow_share({"natural_slow_share": 0.4}) == 0.4 and R.natural_slow_share({"months": {"a": {"eligible_slow_all": 1, "eligible_normal_all": 3}, "ax": {"eligible_slow_all": 50, "eligible_normal_all": 0}}}) == 0.25


def test_no_hardcoded_identities_and_shell_syntax():
    for f in ("pipeline/realdash14/r18_run.sh", "realdash14/r18_report.py", "realdash14/r18_verdict.py"):
        t = (ROOT / f).read_text(); assert "srch_abm" not in t and "b92fedba" not in t and "423c7f63" not in t, f
    import subprocess
    assert subprocess.run(["sh", "-n", str(ROOT / "pipeline/realdash14/r18_run.sh")]).returncode == 0
    t = (ROOT / "pipeline/realdash14/r18_run.sh").read_text(); assert "--check-frozen" in t and "r18_identity.py --arms" in t and "RD14_ML_CONFIGS" in t and "draw18_windows.sha256" in t
