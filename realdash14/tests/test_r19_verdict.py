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
            "env_values": ENV, "row_sha256": {"mismatch": 0}, "causes": {}, "report_commit": "x", "tips": {}, "identity_table_sha256": "0" * 64, "draw_files_sha256": {}, "classes": {}}
    if prov_mut: prov_mut(prov)
    rep = tmp / "rep"; rep.mkdir()
    (rep / "provenance.json").write_text(json.dumps(prov)); (rep / "windows.json").write_text(json.dumps(wins))
    with gzip.open(rep / "scores.jsonl.gz", "wt") as g:
        for r in srows: g.write(json.dumps(r) + "\n")
    return rep


def unseal(tmp, monkeypatch, rep, name="out", nw=NW):
    monkeypatch.setenv("R19_HOME_MARKER", str(tmp / "home_marker"))
    out = tmp / name
    rc = V.main(["--report", str(rep), "--mode", "unseal", "--out", str(out), "--identity", str(IDENT_FILE)], _b=B_TEST, _guard=False, _expect=nw)
    return rc, out, json.loads((out / "r19_verdict.json").read_text())


def refused(tmp, rep, capsys, mode="verify", nw=NW):
    with pytest.raises(SystemExit) as e:
        V.main(["--report", str(rep), "--mode", mode, "--out", str(tmp / "o"), "--identity", str(IDENT_FILE)], _b=B_TEST, _guard=False, _expect=nw)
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
    assert V.main(["--report", str(rep), "--mode", "verify", "--out", str(tmp_path / "o"), "--identity", str(IDENT_FILE)], _b=B_TEST, _guard=False, _expect=NW) == 0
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
