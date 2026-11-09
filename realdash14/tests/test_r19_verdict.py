"""R19 browser verdict + bar, SYNTHETIC (no real data, no browser): a report directory (provenance.json / windows.json / scores.jsonl.gz, the format r18_report.py writes and
r19_verdict.py reads) is built from random rows, the real analysis14 / FG.gate run with B = 1000.  Needs a kit checkout (realdash14/, pipeline/r14/fcabr, pipeline/r14/w4).
  pytest realdash14/tests/test_r19_verdict.py
Covers: r19_bar (z bar per run, 10 cells, NI Holm, power); verify; a clean PASS; an NI failure (startup 0.6 s worse) and a primary failure; refusals (N, env, ml_r15 slot,
first rung, missing session, missing score); imputation (ML ARM failure -> worst, comparator -> best); the once-only unseal marker (second unseal exits 3, home marker too)."""
import gzip
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import pytest

try:
    import torch  # noqa: F401
except ImportError:                                         # analysis / gate never run torch; a bare environment may lack it
    from unittest import mock
    for _m in ("torch", "torch.nn", "torch.nn.functional", "torch.optim", "torch.utils", "torch.utils.data"):
        sys.modules[_m] = mock.MagicMock()
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "pipeline" / "r19"), str(ROOT / "pipeline" / "r14"), str(ROOT / "pipeline" / "r14" / "fcabr"), str(ROOT / "pipeline" / "r14" / "w4")]
import r18_identity as ID  # noqa: E402
import r19_bar as BAR  # noqa: E402
import r19_verdict as V  # noqa: E402
import fcabr.analysis as FA  # noqa: E402

AN = FA.scorer()
NW, B_TEST = 120, 1000
IDENT_FILE = ROOT / "pipeline" / "r19" / "IDENTITY_R19.json"
IDENT = ID.load(IDENT_FILE)
ARMS = ID.arms(IDENT)                                     # ml + 4 comparators
SECOND = list(AN.SECONDARY) + list(AN.YIN_SENSITIVITY)
ENV = ["chrome141|torch2"]


def make_scores(seed=3, ml_startup_extra=0.0, ml_reb_eff=1.0, nw=NW):
    """-> {i: {slot: score}}.  ML strong on the primaries (ml_reb_eff scales the rebuffer advantage); the three NI metrics share a per-window base across arms, so differences are tiny
    (+ ml_startup_extra seconds on the ML arm's startup)."""
    rng = np.random.default_rng(seed)
    rec_eff = {r: rng.normal() for r in range(nw // 2 + 1)}
    out = {}
    for i in range(nw):
        base = {k: float(rng.gamma(2.0, 0.5) + rec_eff[i // 2] * 0.01) for k in SECOND}
        base["vmaf_p5"] = 60 + float(rng.normal(0, 3)); base["startup_time_s"] = 1.0 + float(rng.gamma(2.0, 0.3)); base["stall_count"] = float(rng.poisson(0.6))
        out[i] = {}
        for s in ARMS:
            ml = s == "ml"; eff = 1.0 if ml else 0.0
            reb_eff = ml_reb_eff if ml else 0.0
            sc = {"primary": {"yin_qoe_bitrate": 1000 + 600 * eff + rec_eff[i // 2] * 50 + rng.normal(0, 20), "rebuffer_ratio": max(0.0, 0.03 - 0.03 * reb_eff + rec_eff[i // 2] * 0.002 + rng.normal(0, 0.001)),
                              "vmaf_mean": 80 + 10 * eff + rec_eff[i // 2] + rng.normal(0, 0.5)}, "first_rung": 2}
            for k in SECOND: sc[k] = base[k] + float(rng.normal(0, 0.01))
            sc["startup_time_s"] = base["startup_time_s"] + float(rng.normal(0, 0.01)) + (ml_startup_extra if ml else 0.0)
            sc.update(sc["primary"]); out[i][s] = sc
    return out


def write_report(tmp, scores=None, nw=NW, mutate=None, prov_mut=None, identity=None):
    scores = scores or make_scores(nw=nw)
    wins, srows = [], []
    for i in range(nw):
        w = {"i": i, "name": f"rec{i // 2}#{i % 2}", "stratum": "slow" if i % 2 == 0 else "normal", "month": f"2025-0{1 + i % 4}", "arms": {s: {"status": "ok", "first_rung": 2} for s in ARMS}}
        pl = dict(scores[i])
        if mutate: mutate(i, w, pl)
        wins.append(w); srows.append({"i": i, "arms": pl})
    ident = identity or IDENT
    prov = {"verdict_input": "OK", "refusal_reasons": [], "arms": ID.arms(ident), "identity_table": {s: ident[s] for s in ident}, "n_expected_windows": nw, "natural_slow_share": 0.07,
            "env_values": ENV, "row_sha256": {"unmatched_logs_ignored": 0}, "causes": {}, "report_commit": "x", "tips": {}, "identity_table_sha256": "0" * 64, "draw_files_sha256": dict(LAUNCH), "classes": {}}
    if prov_mut: prov_mut(prov)
    rep = tmp / "rep"; rep.mkdir()
    (rep / "provenance.json").write_text(json.dumps(prov)); (rep / "windows.json").write_text(json.dumps(wins))
    with gzip.open(rep / "scores.jsonl.gz", "wt") as g:
        for r in srows: g.write(json.dumps(r) + "\n")
    return rep


LAUNCH = {"draw19.json": "1" * 64, "draw19_windows.npz": "2" * 64}


def launch_file(tmp, launch=None):
    p = Path(tmp) / "launch_shas.json"
    p.write_text(json.dumps(LAUNCH if launch is None else launch))
    return str(p)


NOGUARD = lambda *a, **k: None  # noqa: E731  (the M5 git guard has its own tests below)


def unseal(tmp, monkeypatch, rep, name="out", nw=NW, guard=NOGUARD):
    monkeypatch.setenv("R19_HOME_MARKER", str(tmp / "home_marker"))
    out = tmp / name
    rc = V.main(["--report", str(rep), "--mode", "unseal", "--out", str(out), "--identity", str(IDENT_FILE), "--launch-shas", launch_file(tmp)], _b=B_TEST, _guard=False, _expect=nw, _unseal_guard=guard)
    return rc, out, json.loads((out / "r19_verdict.json").read_text())


def refused(tmp, rep, capsys, mode="verify", nw=NW):
    with pytest.raises(SystemExit) as e:
        V.main(["--report", str(rep), "--mode", mode, "--out", str(tmp / "o"), "--identity", str(IDENT_FILE), "--launch-shas", launch_file(tmp)], _b=B_TEST, _guard=False, _expect=nw, _unseal_guard=NOGUARD)
    return e.value.code, capsys.readouterr().out


# ------------------------------------------------------------------ r19_bar
def test_bar_logic_and_zbar():
    z = {f"c{k}": 3.0 for k in range(10)}
    ni_ok = {"all_noninferior_holm": True, "cells": []}
    assert BAR.ZBAR == {"browser": 2.81, "simulator": 4.0}
    assert BAR.run_bar("browser", True, z, ni_ok)["bar_pass"] is True
    assert BAR.run_bar("simulator", True, z, ni_ok)["primaries_pass"] is False                          # z 3.0 < 4
    assert BAR.run_bar("browser", True, {**z, "c0": 2.80}, ni_ok)["bar_pass"] is False                   # just under 2.81
    assert BAR.run_bar("browser", True, {**z, "c0": 2.81}, ni_ok)["bar_pass"] is True                    # exactly at the bar
    assert BAR.run_bar("browser", False, z, ni_ok)["bar_pass"] is False                                  # a primary not Holm-rejected
    assert BAR.run_bar("browser", True, {k: v for k, v in list(z.items())[:9]}, ni_ok)["bar_pass"] is False    # 9 cells
    assert BAR.run_bar("browser", True, {**z, "c1": None}, ni_ok)["bar_pass"] is False
    ni_bad = {"all_noninferior_holm": False, "cells": [{"comparator": "fugu", "metric": "vmaf_p5", "noninferior_holm": False}]}
    r = BAR.run_bar("browser", True, z, ni_bad)
    assert r["bar_pass"] is False and r["ni_cells_failed"] == ["fugu:vmaf_p5"] and r["primaries_pass"] is True


def test_ni_power_matches_prereg_table():
    p = BAR.ni_power(0.0388, 0.05, (0.042, 0.0, -0.02))
    assert abs(p["effect_+0.042"] - 0.77) < 0.01 and abs(p["effect_+0"] - 0.36) < 0.01 and abs(p["effect_-0.02"] - 0.19) < 0.01
    p6 = BAR.ni_power(0.0388 * (4000 / 6000) ** 0.5, 0.05, (0.042,))
    assert abs(p6["effect_+0.042"] - 0.90) < 0.01
    assert BAR.ni_power(0, 0.05, (0.0,)) is None


def test_ni_bar_cells_and_holm():
    sc = make_scores()
    ml = {i: {"m": sc[i]["ml"], "stratum": "slow"} for i in sc}
    key = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
    comps = {k: {i: {"m": sc[i][s]} for i in sc} for k, s in key.items()}
    ids = sorted(sc)
    boot = AN.Boot([f"rec{i // 2}" for i in ids], B_TEST, 19050)
    ni = BAR.ni_bar(AN, ml, comps, ids, boot)
    assert len(ni["cells"]) == 12 and {(o["comparator"], o["metric"]) for o in ni["cells"]} == {(c, m) for c in ("dashjs_throughput", "dashjs_bola", "robustmpc", "fugu") for m in BAR.NI_MARGINS}
    assert ni["all_noninferior_holm"] and all(o["margin"] == BAR.NI_MARGINS[o["metric"]] for o in ni["cells"])
    assert all(abs(o["advantage"]) < 0.05 for o in ni["cells"])                                            # shared base: ML ~ comparator on the NI metrics
    sc2 = make_scores(ml_startup_extra=0.6)                                                                 # ML 0.6 s slower on startup (margin 0.25)
    ml2 = {i: {"m": sc2[i]["ml"], "stratum": "slow"} for i in sc2}
    comps2 = {k: {i: {"m": sc2[i][s]} for i in sc2} for k, s in key.items()}
    ni2 = BAR.ni_bar(AN, ml2, comps2, ids, boot)
    bad = sorted(o["comparator"] for o in ni2["cells"] if not o["noninferior_holm"])
    assert not ni2["all_noninferior_holm"] and bad == ["dashjs_bola", "dashjs_throughput", "fugu", "robustmpc"]
    assert all(o["metric"] == "startup_time_s" for o in ni2["cells"] if not o["noninferior_holm"])


# ------------------------------------------------------------------ verdict
def test_verify_and_clean_pass_and_once_only(tmp_path, monkeypatch, capsys):
    rep = write_report(tmp_path)
    assert V.main(["--report", str(rep), "--mode", "verify", "--out", str(tmp_path / "o"), "--identity", str(IDENT_FILE), "--launch-shas", launch_file(tmp_path)], _b=B_TEST, _guard=False, _expect=NW) == 0
    assert "VERIFY PASS" in capsys.readouterr().out
    rc, out, res = unseal(tmp_path, monkeypatch, rep)
    a = res["arms"]["ml"]
    assert rc == 0 and a["browser_bar_pass"] is True and a["bar"]["primaries_pass"] and a["bar"]["ni_pass"] and len(a["ni"]["cells"]) == 12 and len(a["primary_z"]) == 10
    assert a["bar"]["primaries"]["zbar"] == 2.81 and res["verdict"]["seed"] == 19050 and res["verdict"]["frozen_n"] == NW and len(res["verdict"]["r19_bar_sha256"]) == 64
    assert res["binding"] == {"ml": {"browser_bar_pass": True, "primaries_pass": True, "ni_pass": True}}
    assert set(res["sensitivities"]) == {"symmetric_worst_arm_imputation", "complete_case", "look1_fugu_whole_window_drop", "ml_and_thr_complete_P2"}
    assert a["ni_stall_vs_bola_power"] and a["p2_achieved_power"] and (out / "UNSEAL_ONCE_MARKER.json").is_file() and (tmp_path / "home_marker").is_file()
    # single look: the marker in the out dir, then the home marker alone, both refuse with exit 3
    with pytest.raises(SystemExit) as e:
        unseal(tmp_path, monkeypatch, rep)
    assert e.value.code == 3
    (out / "UNSEAL_ONCE_MARKER.json").unlink()
    with pytest.raises(SystemExit) as e:
        unseal(tmp_path, monkeypatch, rep, name="out")
    assert e.value.code == 3
    capsys.readouterr()


def test_ni_failure_fails_the_bar_but_not_the_primaries(tmp_path, monkeypatch):
    rep = write_report(tmp_path, scores=make_scores(ml_startup_extra=0.6))
    rc, out, res = unseal(tmp_path, monkeypatch, rep)
    b = res["arms"]["ml"]["bar"]
    assert b["primaries_pass"] is True and b["ni_pass"] is False and b["bar_pass"] is False and len(b["ni_cells_failed"]) == 4
    assert all(c.endswith(":startup_time_s") for c in b["ni_cells_failed"])
    # analysis14's secondary rule (gate_holds) is informational only: it flags the same startup cells but is not what decides
    assert "gate_holds_informational" in res["arms"]["ml"]


def test_primary_failure_fails_the_bar(tmp_path, monkeypatch):
    rep = write_report(tmp_path, scores=make_scores(ml_reb_eff=0.0))                                         # no rebuffer advantage -> P2/P7/P10 not rejected
    rc, out, res = unseal(tmp_path, monkeypatch, rep)
    b = res["arms"]["ml"]["bar"]
    assert b["primaries_pass"] is False and b["bar_pass"] is False and b["primaries"]["cells_below_bar"]
    assert b["ni_pass"] is True


def test_refusals(tmp_path, capsys):
    def sub(name):
        d = tmp_path / name; d.mkdir(); return d
    code, msg = refused(tmp_path, write_report(sub("a"), nw=NW), capsys, nw=NW + 2)
    assert code == 2 and "windows" in msg
    code, msg = refused(tmp_path, write_report(sub("b"), prov_mut=lambda p: p.update(env_values=["a", "b"])), capsys)
    assert code == 2 and "environment" in msg
    two = {**IDENT, "ml_r15": {"config": ID.R15_CONFIG, "tree_sha256": ID.R15_TREE, "frozen_verified": True}}
    code, msg = refused(tmp_path, write_report(sub("c"), identity=two), capsys)
    assert code == 2 and ("ml_r15" in msg or "identity" in msg)
    def fr(i, w, pl):
        if i < 6: w["arms"]["ml"]["first_rung"] = 4                                                           # 6/120 = 5% deviate
    code, msg = refused(tmp_path, write_report(sub("d"), mutate=fr), capsys)
    assert code == 2 and "first-rung" in msg
    def miss(i, w, pl):
        if i == 3: w["arms"]["fugu"]["status"] = "MISSING"
    code, msg = refused(tmp_path, write_report(sub("e"), mutate=miss), capsys)
    assert code == 2 and "sessions" in msg
    def noscore(i, w, pl):
        if i == 5: pl.pop("robustmpc")
    code, msg = refused(tmp_path, write_report(sub("f"), mutate=noscore), capsys)
    assert code == 2 and "without a score" in msg
    code, msg = refused(tmp_path, write_report(sub("g"), prov_mut=lambda p: p.update(verdict_input="REFUSED", refusal_reasons=["x"])), capsys)
    assert code == 2


def test_imputation_ml_worst_comparator_best(tmp_path):
    sc = make_scores()
    def fail(i, w, pl):
        if i == 10: w["arms"]["ml"]["status"] = "ARM"; pl.pop("ml")
        if i == 11: w["arms"]["fugu"]["status"] = "ARM"; pl.pop("fugu")
        if i == 12: w["arms"]["dashjs_bola"]["status"] = "HARNESS_PERSIST"; pl.pop("dashjs_bola")
    rep = write_report(tmp_path, scores=sc, mutate=fail)
    wins = json.loads((rep / "windows.json").read_text())
    scores = {r["i"]: r for r in map(json.loads, gzip.open(rep / "scores.jsonl.gz", "rt"))}
    vals, acct, _ = V.rows_for_policy(wins, scores, IDENT, AN, "asym")
    played10 = scores[10]["arms"]
    assert vals["ml"][10]["rebuffer_ratio"] == max(x["primary"]["rebuffer_ratio"] for x in played10.values())     # lower is better -> WORST = max
    assert vals["ml"][10]["vmaf_mean"] == min(x["primary"]["vmaf_mean"] for x in played10.values())               # higher is better -> worst = min
    played11 = scores[11]["arms"]
    assert vals["fugu"][11]["rebuffer_ratio"] == min(x["primary"]["rebuffer_ratio"] for x in played11.values())   # comparator -> BEST
    assert vals["fugu"][11]["vmaf_mean"] == max(x["primary"]["vmaf_mean"] for x in played11.values())
    assert 12 not in vals["dashjs_bola"] and acct["dashjs_bola"]["dropped_complete_case"] == 1                    # HARNESS_PERSIST -> complete case
    assert acct["ml"]["imputed_worst"] == 1 and acct["fugu"]["imputed_best"] == 1


# ------------------------------------------------------------------ review fixes (DECISIONS 2026-11-08 14:20)
def test_m4_ni_bar_refuses_missing_or_nonfinite_metric():
    """M4: an all-missing (or partly missing) NI metric used to pass with lower95 = 0; it must now refuse."""
    sc = make_scores()
    key = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
    ids = sorted(sc)
    boot = AN.Boot([f"rec{i // 2}" for i in ids], B_TEST, 19050)

    def cells(drop_ml=None, drop_comp=None, frac=1.0):
        ml = {i: {"m": dict(sc[i]["ml"])} for i in ids}
        comps = {k: {i: {"m": dict(sc[i][s])} for i in ids} for k, s in key.items()}
        for i in ids[: int(len(ids) * frac)]:
            if drop_ml:
                for d in (ml[i]["m"], ml[i]["m"].get("primary", {})):
                    d.pop(drop_ml, None)
            if drop_comp:
                for d in (comps["dashjs_bola"][i]["m"], comps["dashjs_bola"][i]["m"].get("primary", {})):
                    d.pop(drop_comp, None)
        return ml, comps
    ml, comps = cells()
    assert BAR.ni_bar(AN, ml, comps, ids, boot)["all_noninferior_holm"]                                    # control: complete data passes
    for kw in ({"drop_ml": "vmaf_p5"}, {"drop_comp": "stall_count"}, {"drop_ml": "startup_time_s", "frac": 0.1}):
        ml, comps = cells(**kw)
        with pytest.raises(BAR.NIIncomplete):
            BAR.ni_bar(AN, ml, comps, ids, boot)
    ml, comps = cells()
    ml[ids[0]]["m"]["vmaf_p5"] = float("nan")
    with pytest.raises(BAR.NIIncomplete):
        BAR.ni_bar(AN, ml, comps, ids, boot)
    with pytest.raises(BAR.NIIncomplete):
        BAR.ni_bar(AN, {}, {k: {} for k in key}, [], boot)


def test_m2_launch_line_shas(tmp_path, capsys):
    rep = write_report(tmp_path)
    bad = dict(LAUNCH, **{"draw19.json": "f" * 64})
    code, msg = refused_with(tmp_path, rep, capsys, launch=bad)
    assert code == 2 and "differs from the launch line" in msg and "draw19.json" in msg
    code, msg = refused_with(tmp_path, rep, capsys, launch=dict(LAUNCH, **{"draw19_windows.npz": "e" * 64}))
    assert code == 2 and "draw19_windows.npz" in msg
    code, msg = refused_with(tmp_path, rep, capsys, launch={"draw19.json": LAUNCH["draw19.json"]})
    assert code == 2 and "launch-line shas" in msg
    code, msg = refused_with(tmp_path, rep, capsys, launch={})
    assert code == 2
    with pytest.raises(SystemExit):                                   # --launch-shas is mandatory
        V.main(["--report", str(rep), "--mode", "verify", "--out", str(tmp_path / "o"), "--identity", str(IDENT_FILE)], _guard=False, _expect=NW)
    capsys.readouterr()


def refused_with(tmp, rep, capsys, launch, mode="verify"):
    with pytest.raises(SystemExit) as e:
        V.main(["--report", str(rep), "--mode", mode, "--out", str(tmp / "o"), "--identity", str(IDENT_FILE), "--launch-shas", launch_file(tmp, launch)], _b=B_TEST, _guard=False, _expect=NW, _unseal_guard=NOGUARD)
    return e.value.code, capsys.readouterr().out


def test_m2_run_script_requires_the_launch_line_shas():
    import subprocess
    env = {k: v for k, v in __import__("os").environ.items() if not k.startswith("R19_")}
    r = subprocess.run(["sh", str(ROOT / "pipeline" / "realdash14" / "r19_run.sh"), "0", "60"], capture_output=True, text=True, env=env, cwd=ROOT)
    assert "R19_FAILED launch line" in r.stdout and "mandatory" in r.stdout, (r.stdout, r.stderr)
    src = (ROOT / "pipeline" / "realdash14" / "r19_run.sh").read_text()
    assert "r19_sealed_check.py" in src and "-n \"${R19_DRAW19_JSON_SHA256:-}\"" in src


def test_b1_sealed_check_refuses_sealed_names(tmp_path):
    import r19_sealed_check as SC
    assert SC.offending(ROOT) == [], SC.offending(ROOT)                                          # the kit tree itself is clean
    for rel in ("a/lists/reserve_fresh.json", "x/holdout14b.json", "x/stageB14.json", "d/windows4_test.npz", "r/realdash14/stagedata/f", "r/results/stage1/a", "r/runs/stage2.log"):
        t = tmp_path / rel.replace("/", "_"); (t / Path(rel).parent).mkdir(parents=True); (t / rel).write_text("x")
        assert SC.offending(t), rel
        with pytest.raises(SystemExit):
            SC.assert_clean(t)
    ok = tmp_path / "ok"; (ok / "realdash14/runs/r19").mkdir(parents=True); (ok / "realdash14/runs/r19/r19_0.jsonl").write_text("x")
    SC.assert_clean(ok)


def test_m6_harness_persist_over_2pct_forces_bar_not_met(tmp_path, monkeypatch, capsys):
    def hp(i, w, pl):
        if i < 4:                                                    # 4/120 = 3.3% of windows
            w["arms"]["fugu"]["status"] = "HARNESS_PERSIST"; pl.pop("fugu")
    rep = write_report(tmp_path, mutate=hp)
    rc, out, res = unseal(tmp_path, monkeypatch, rep)
    a = res["arms"]["ml"]
    assert "BROWSER BAR NOT MET" in capsys.readouterr().out and a["browser_bar_pass"] is False and a["browser_bar_pass_if_not_forced"] is True
    assert res["binding"]["ml"]["browser_bar_pass"] is False and "HARNESS_PERSIST" in a["bar_not_met_reason"]
    assert res["verdict"]["home_marker"] == str(tmp_path / "home_marker") and res["verdict"]["launch_shas"] == LAUNCH


def _scratch_origin(tmp):
    import subprocess
    git = lambda *a, cwd=None: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=cwd, check=True, capture_output=True, text=True)  # noqa: E731
    bare, work = tmp / "origin.git", tmp / "work"
    git("init", "-q", "--bare", "-b", "main", str(bare))
    git("clone", "-q", str(bare), str(work))
    git("checkout", "-q", "-b", "main", cwd=work)
    (work / "DECISIONS.md").write_text("# D\n## 2026-11-08 14:20 something\n")
    git("add", "DECISIONS.md", cwd=work); git("commit", "-q", "-m", "init", cwd=work); git("push", "-q", "origin", "main", cwd=work)
    return git, bare, work


def test_m5_unseal_guard_decisions_line_outputs_and_pushed_marker(tmp_path):
    import r19_unseal as UN
    git, bare, work = _scratch_origin(tmp_path)
    out = tmp_path / "out"
    with pytest.raises(SystemExit, match="no DECISIONS header"):                                  # 1. no 'R19 verdict unblocked' line on origin/main
        UN.guard("verdict", work, out, "cmd")
    assert not UN.remote_marker_exists("verdict", work)
    (work / "DECISIONS.md").write_text("# D\n## 2026-11-09 10:00 R19 verdict unblocked (both runs complete)\n")
    git("commit", "-q", "-am", "unblock", cwd=work); git("push", "-q", "origin", "main", cwd=work)
    (work / "pipeline/r19/results/browser").mkdir(parents=True); (work / "pipeline/r19/results/browser/r19_verdict.json").write_text("{}")      # 2. an earlier R19 output under pipeline/r19
    with pytest.raises(SystemExit, match="already exists"):
        UN.guard("verdict", work, out, "cmd")
    (work / "pipeline/r19/results/browser/r19_verdict.json").unlink()
    m = UN.guard("verdict", work, out, "cmd")                                                    # 3. first unseal: marker committed AND pushed
    assert m.is_file() and UN.remote_marker_exists("verdict", work)
    assert git("ls-remote", "--heads", str(bare), "claude/r19-unsealed-verdict").stdout.strip()
    assert "R19 unseal started: verdict" in git("log", "-1", "--format=%s", cwd=work).stdout
    clone2 = tmp_path / "work2"                                                                  # a fresh container, new --out: still refused (remote marker)
    git("clone", "-q", str(bare), str(clone2))
    with pytest.raises(SystemExit, match="claude/r19-unsealed-verdict"):
        UN.guard("verdict", clone2, tmp_path / "other_out", "cmd")
    (clone2 / "pipeline" / "r14" / "w3" / "r19").mkdir(parents=True); (clone2 / "pipeline/r14/w3/r19/CONF19_SIM.json").write_text("{}")   # the simulator has its own marker + output check
    with pytest.raises(SystemExit, match="already exists"):
        UN.guard("sim", clone2, tmp_path / "o3", "cmd")
    (clone2 / "pipeline/r14/w3/r19/CONF19_SIM.json").unlink()
    assert UN.guard("sim", clone2, tmp_path / "o3", "cmd").is_file() and UN.remote_marker_exists("sim", clone2)


def test_m5_verdict_unseal_calls_the_guard_before_computing(tmp_path, monkeypatch):
    rep = write_report(tmp_path)
    seen = []

    def deny(kind, root, out, cmd):
        seen.append(kind)
        raise SystemExit("UNSEAL REFUSED: test")
    with pytest.raises(SystemExit):
        unseal(tmp_path, monkeypatch, rep, guard=deny)
    assert seen == ["verdict"] and not (tmp_path / "out" / "r19_verdict.json").exists() and not (tmp_path / "out" / "UNSEAL_ONCE_MARKER.json").exists()


def test_m8_real_r19_report_output_through_the_verdict(tmp_path, monkeypatch):
    """M8: r19_report.assemble/main output (synthetic sessions behind the fake git source) -> check_report -> run_unseal; no hand-built report."""
    import test_r19_e2e as E
    nw = 40
    out, prov, idf = E.run_report(tmp_path, nw=nw)
    assert prov["verdict_input"] == "OK"
    launch = {"draw19.json": prov["draw_files_sha256"]["draw19.json"], "draw19_windows.npz": prov["draw_files_sha256"]["draw19_windows.npz"]}
    ident = ID.load(idf)
    reasons, p2, wins, scores = V.check_report(out, ident, nw, launch)
    assert reasons == [], reasons
    assert V.check_report(out, ident, nw, dict(launch, **{"draw19.json": "0" * 64}))[0]                       # launch mismatch on the real report refuses
    monkeypatch.setenv("R19_HOME_MARKER", str(tmp_path / "home_marker"))
    o = tmp_path / "verdict_out"
    rc = V.main(["--report", str(out), "--mode", "unseal", "--out", str(o), "--identity", str(idf), "--launch-shas", launch_file(tmp_path, launch)], _b=B_TEST, _guard=False, _expect=nw, _unseal_guard=NOGUARD)
    res = json.loads((o / "r19_verdict.json").read_text())
    assert rc == 0 and set(res["arms"]) == {"ml"} and len(res["arms"]["ml"]["primary_z"]) == 10 and len(res["arms"]["ml"]["ni"]["cells"]) == 12
    assert res["provenance"]["draw_files_sha256"]["draw19.json"] == launch["draw19.json"] and res["arms"]["ml"]["bar"]["kind"] == "browser"


def test_unseal_search_limited_to_r19_paths(tmp_path):
    """DECISIONS 2026-11-09 16:20: R18's committed marker (and other non-R19 files) are ignored; an R19 marker/output (pipeline/r19, pipeline/r14/w3/r19, --out) still refuses."""
    import r19_unseal as UN
    root, out = tmp_path / "repo", tmp_path / "out"; root.mkdir()
    for rel in ("pipeline/r18/results/browser/UNSEAL_ONCE_MARKER.json", "pipeline/r18/results/browser/r19_verdict.json", "realdash14/r19_verdict.json", "other/CONF19_SIM.json"):
        (root / rel).parent.mkdir(parents=True, exist_ok=True); (root / rel).write_text("{}")
    assert UN.existing_outputs("verdict", root, out) == [] and UN.existing_outputs("sim", root, out) == []
    for kind, rel in (("verdict", "pipeline/r19/results/browser/UNSEAL_ONCE_MARKER.json"), ("verdict", "pipeline/r19/x/r19_verdict.json"), ("sim", "pipeline/r14/w3/r19/CONF19_SIM.md")):
        (root / rel).parent.mkdir(parents=True, exist_ok=True); (root / rel).write_text("{}")
        assert UN.existing_outputs(kind, root, out) == [str(root / rel)]; (root / rel).unlink()
    out.mkdir(); (out / "r19_verdict.json").write_text("{}")
    assert UN.existing_outputs("verdict", root, out) == [str(out / "r19_verdict.json")]


FIXT = Path(__file__).resolve().parent / "fixtures" / "r19_markers"      # the three real marker files: 485c56a7 (verdict, aborted), 5fcd8d70 (verdict-2, aborted), af84a055 (sim, test artefact)


@pytest.fixture(autouse=True)
def _guard_env(monkeypatch):
    """Guard tests run against a local bare origin: R19_TEST off for them (set only by the kit's own tests/self-test), the project-remote pattern widened to the local path. Individual tests restore the default."""
    monkeypatch.delenv("R19_TEST", raising=False); monkeypatch.setenv("R19_PROJECT_REMOTE_RE", ".*")


def _push_marker(git, bare, work, name, fixture):
    """a marker branch whose tip commit carries a real marker file (pipeline/r19/unseal/<kind>.json); -> tip sha"""
    kind = json.loads((FIXT / fixture).read_text())["kind"]
    git("checkout", "-q", "--detach", "main", cwd=work); (work / "pipeline/r19/unseal").mkdir(parents=True, exist_ok=True); (work / f"pipeline/r19/unseal/{kind}.json").write_text((FIXT / fixture).read_text())
    git("add", "-f", "pipeline/r19/unseal", cwd=work); git("commit", "-q", "-m", f"R19 unseal started: {kind}", cwd=work); git("push", "-q", "origin", f"HEAD:refs/heads/{name}", cwd=work)
    tip = git("rev-parse", "HEAD", cwd=work).stdout.strip(); git("checkout", "-q", "main", cwd=work); return tip


def _list(git, work, *shas):
    (work / "DECISIONS.md").write_text((work / "DECISIONS.md").read_text() + "".join(f"- **R19 unseal re-armed: {x[:8]}**\n" for x in shas))
    git("commit", "-q", "-am", "rearm lines", cwd=work); git("push", "-q", "origin", "main", cwd=work)


def _unblocked_origin(tmp):
    git, bare, work = _scratch_origin(tmp)
    (work / "DECISIONS.md").write_text("# D\n## 2026-11-09 10:00 R19 verdict unblocked (both runs complete)\n")
    git("commit", "-q", "-am", "unblock", cwd=work); git("push", "-q", "origin", "main", cwd=work)
    return git, bare, work


def _clone(git, bare, tmp, name):
    c = tmp / name; git("clone", "-q", str(bare), str(c)); return c


def test_real_marker_fixtures_are_what_the_ruling_says():
    for f, kind in (("485c56a7_verdict.json", "verdict"), ("5fcd8d70_verdict.json", "verdict"), ("af84a055_sim.json", "sim")):
        d = json.loads((FIXT / f).read_text()); assert d["kind"] == kind and d["command"] and d["unblocked_line"]
    assert json.loads((FIXT / "5fcd8d70_verdict.json").read_text())["rearm_of"].startswith("485c56a7")


def test_rearm_chain_verdict_then_verdict_3_once(tmp_path):
    import r19_unseal as UN
    git, bare, work = _unblocked_origin(tmp_path)
    t1 = _push_marker(git, bare, work, "claude/r19-unsealed-verdict", "485c56a7_verdict.json")
    c = _clone(git, bare, tmp_path, "c1")
    with pytest.raises(SystemExit, match="claude/r19-unsealed-verdict"):                           # unlisted sha refuses
        UN.guard("verdict", c, tmp_path / "o", "cmd")
    _list(git, work, t1)
    c = _clone(git, bare, tmp_path, "c2"); m = UN.guard("verdict", c, tmp_path / "o", "cmd")       # listed 485c56a7 -> -2 (once)
    assert m.is_file() and UN.LAST["rearm"] == t1 and git("ls-remote", "--heads", str(bare), "claude/r19-unsealed-verdict-2").stdout.strip()
    t2 = git("ls-remote", "--heads", str(bare), "claude/r19-unsealed-verdict-2").stdout.split()[0]
    c = _clone(git, bare, tmp_path, "c3")
    with pytest.raises(SystemExit, match="verdict-2"):                                              # an existing -2 refuses unless ITS tip is listed
        UN.guard("verdict", c, tmp_path / "o3", "cmd")
    _list(git, work, t2)
    c = _clone(git, bare, tmp_path, "c4"); UN.guard("verdict", c, tmp_path / "o4", "cmd")           # listed 5fcd8d70-like tip -> -3
    assert git("ls-remote", "--heads", str(bare), "claude/r19-unsealed-verdict-3").stdout.strip()
    c = _clone(git, bare, tmp_path, "c5")
    with pytest.raises(SystemExit, match="verdict-3"):                                              # a third re-arm needs a further listed line
        UN.guard("verdict", c, tmp_path / "o5", "cmd")


def test_rearm_sim_to_sim_2_once_and_outputs_refuse(tmp_path):
    import r19_unseal as UN
    git, bare, work = _unblocked_origin(tmp_path)
    t = _push_marker(git, bare, work, "claude/r19-unsealed-sim", "af84a055_sim.json"); _list(git, work, t)
    c = _clone(git, bare, tmp_path, "c1"); (c / "pipeline/r14/w3/r19").mkdir(parents=True, exist_ok=True); (c / "pipeline/r14/w3/r19/CONF19_SIM.json").write_text("{}")
    with pytest.raises(SystemExit, match="already exists"):                                         # an existing output refuses even with a listed sha
        UN.guard("sim", c, tmp_path / "o", "cmd")
    (c / "pipeline/r14/w3/r19/CONF19_SIM.json").unlink(); UN.guard("sim", c, tmp_path / "o", "cmd")
    assert git("ls-remote", "--heads", str(bare), "claude/r19-unsealed-sim-2").stdout.strip()
    c2 = _clone(git, bare, tmp_path, "c2")
    with pytest.raises(SystemExit, match="sim-2"):
        UN.guard("sim", c2, tmp_path / "o2", "cmd")


def test_guard_never_pushes_under_r19_test_or_a_non_project_origin(tmp_path, monkeypatch):
    import r19_unseal as UN
    git, bare, work = _unblocked_origin(tmp_path)
    c = _clone(git, bare, tmp_path, "c1"); monkeypatch.setenv("R19_TEST", "1")
    with pytest.raises(SystemExit, match="R19_TEST=1"):
        UN.guard("verdict", c, tmp_path / "o", "cmd")
    monkeypatch.delenv("R19_TEST"); monkeypatch.delenv("R19_PROJECT_REMOTE_RE")                      # default pattern: a local bare repo is not the project remote
    with pytest.raises(SystemExit, match="not the project remote"):
        UN.guard("verdict", c, tmp_path / "o", "cmd")
    assert not git("ls-remote", "--heads", str(bare), "claude/r19-unsealed-*").stdout.strip() and not (c / "pipeline/r19/unseal/verdict.json").exists()
    import re
    assert re.search(UN.PROJECT_REMOTE_RE, "https://github.com/lFalcoNl/fc-abr-ml", re.I) and not re.search(UN.PROJECT_REMOTE_RE, str(bare), re.I)


def test_home_marker_matches_by_kind_and_command(tmp_path):
    import r19_unseal as UN
    git, bare, work = _unblocked_origin(tmp_path)
    t1 = _push_marker(git, bare, work, "claude/r19-unsealed-verdict", "485c56a7_verdict.json"); _list(git, work, t1)
    old = json.loads((FIXT / "485c56a7_verdict.json").read_text()); hm = tmp_path / "home"
    hm.write_text(json.dumps({"utc": "2000-01-01T00:00:00Z", "command": old["command"], "home_marker": "x"}))      # utc differs (as in the real attempt): still accepted
    c = _clone(git, bare, tmp_path, "c1"); assert not UN.home_marker_ok(c, hm)                           # before a re-arm was accepted
    UN.guard("verdict", c, tmp_path / "o", "cmd"); assert UN.home_marker_ok(c, hm)
    hm.write_text(json.dumps({"utc": old["utc"], "command": "other command"})); assert not UN.home_marker_ok(c, hm)
