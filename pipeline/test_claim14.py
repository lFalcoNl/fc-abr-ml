"""Tests of claim14.py (work package T3, DRAFT constants). Run: python3 -m pytest pipeline/test_claim14.py -q"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
for p in (str(HERE), str(HERE.parent / "abr_v2" / "src")):
    if p not in sys.path:
        sys.path.append(p)

import claim13  # noqa: E402
import claim14  # noqa: E402
import from_findings14 as ff  # noqa: E402
from claim14 import COMPARATORS, CONS_COMPARATORS, SEED_DECIDE, SEED_REPORT, synthetic  # noqa: E402

R13_3 = claim14.COMPARATORS_R13[:3]


def _tie_cons(rows, extra=None):
    for r in rows:
        for c in CONS_COMPARATORS:
            for m in claim14.STALL_METRICS:
                r["m"][c][m] = r["m"]["ml"][m]
    return rows


def _fin(rows, n, **kw):
    kw.setdefault("comparators", COMPARATORS)
    return claim14.final(rows, kw.pop("seed", SEED_DECIDE), expected=n, **kw)


@pytest.fixture
def small(monkeypatch):
    monkeypatch.setattr(claim14, "RP_WINDOWS", 150)


def _strip(t):
    return {c: {"tests": {m: {k: v for k, v in x.items() if k not in ("p_signflip", "ci_level")}
                          for m, x in d["tests"].items()}, "pass": d["pass"],
                "secondary": {m: {k: v for k, v in x.items() if k != "ci_level"} for m, x in d["secondary"].items()}}
            for c, d in t.items()}


def test_parity_with_claim13_in_r13_mode():
    rows = synthetic(150, R13_3)
    assert _strip(claim14.tests(rows, 99, 0.05, R13_3, p1203="r13")) == claim13.tests(rows, 99, 0.05, R13_3)
    assert claim14.test_list("r13") == claim13.TESTS
    assert (claim14.SEED_DECIDE, claim14.SEED_REPORT) == (14050, 14051)


def test_pool_is_ten_and_matches_the_names():
    assert len(claim14.comparators()) == 10
    assert claim14.COMPARATORS_R13 == claim13.COMPARATORS
    assert claim14.EXTRA_COMPARATORS == ("ttp_mpc", "cons_robustmpc_h8", "cons_mpc_h8", "cons_bola_bt12")
    assert claim14.CONS_COMPARATORS == tuple(ff.CONS_ROSTER)
    assert ff.conservative_consistent() == []
    assert ff.CONSERVATIVE_LABELS == {"robustmpc_h8": "robustmpc|h8|mu16|own", "mpc_h8": "mpc|h8|mu24|lowest",
                                      "bola_bt12": "bola|bt12|lowest"}
    assert ff.TTP_MPC_LABEL == "ttp_mpc_p4|h5|mu16|lowest"


def test_comparator_specs14_builds_the_ten():
    try:
        specs = ff.comparator_specs14()
    except ImportError as e:                                  # the repository's modules are not importable here
        pytest.skip(str(e))
    assert tuple(specs) == claim14.COMPARATORS
    assert specs["cons_mpc_h8"] == ff.CONSERVATIVE["mpc_h8"]


def test_p1203_is_secondary_by_default_and_switchable():
    assert claim14.PRIMARY_P1203 is None and "p1203" not in claim14.TESTS and len(claim14.TESTS) == 9
    rows = synthetic(150, ("bba",))
    for r in rows:
        for slot in r["m"].values():
            slot["p1203_14"], slot["p1203_1080"] = slot["p1203"] + 0.1, slot["p1203"] - 0.1
    t = claim14.tests(rows, SEED_DECIDE, 0.05, ("bba",))["bba"]
    assert "p1203" not in t["tests"] and set(t["secondary"]) >= {"p1203", "p1203_14", "p1203_1080"}
    assert "pass" not in t["secondary"]["p1203"] and t["secondary"]["p1203"]["ci_level"] == 0.95
    sup = claim14.tests(rows, SEED_DECIDE, 0.05, ("bba",), p1203="sup")["bba"]
    assert sup["tests"]["p1203"]["test"] == "sup" and "p1203" not in sup["secondary"]
    ni = claim14.tests(rows, SEED_DECIDE, 0.05, ("bba",), p1203=("ni", 0.05))["bba"]
    assert (ni["tests"]["p1203"]["test"], ni["tests"]["p1203"]["margin"]) == ("NI", 0.05)
    with pytest.raises(ValueError):
        claim14.tests(rows, SEED_DECIDE, 0.05, ("bba",), p1203="bogus")


def test_final_reports_p1203_variants_under_both_seeds(small):
    rows = synthetic(150, ("bba",))
    for r in rows:
        for slot in r["m"].values():
            slot["p1203_14"], slot["p1203_1080"] = slot["p1203"], slot["p1203"]
    res = _fin(rows, 150, comparators=("bba",))
    sec = res["secondary_by_seed"]
    assert set(sec) == {str(SEED_DECIDE), str(SEED_REPORT)}
    for s in sec.values():
        assert set(s["bba"]) >= {"p1203", "p1203_14", "p1203_1080"}


def test_ni_stall_tests_against_conservative_only(small):
    rows = _tie_cons(synthetic(150, COMPARATORS))
    res = _fin(rows, 150)
    assert res["decision"] == "PASS"
    for c in CONS_COMPARATORS:
        for m, margin in claim14.NI_STALL.items():
            t = res["comparators"][c]["tests"][m]
            assert (t["test"], t["margin"], t["pass"]) == ("NI", margin, True)
        assert res["comparators"][c]["tests"]["qoe_lin"]["test"] == "sup"
    assert all(res["comparators"]["bba"]["tests"][m]["test"] == "sup" for m in claim14.STALL_METRICS)
    # the same exact tie is a FAIL as superiority
    tie = res["comparators"]["cons_mpc_h8"]["tests"]["stall_count"]
    sup = claim14.one(np.array([r["m"]["ml"]["stall_count"] for r in rows]), np.array([r["m"]["cons_mpc_h8"]["stall_count"] for r in rows]),
                      "stall_count", [claim14.recording_of(r["name"]) for r in rows], 0.05, SEED_DECIDE, "bba")
    assert tie["pass"] and not sup["pass"]


def test_ni_stall_fails_when_worse_than_the_margin(small):
    rows = _tie_cons(synthetic(150, COMPARATORS))
    for r in rows:
        r["m"]["cons_bola_bt12"]["rebuffer_s"] = r["m"]["ml"]["rebuffer_s"] - 0.2     # ML 10x the 0.02 s margin worse
        r["m"]["cons_robustmpc_h8"]["stalled"] = r["m"]["ml"]["stalled"] - 0.001      # inside the 0.005 margin
    res = _fin(rows, 150)
    failing = sorted((c, m) for c, v in res["comparators"].items() for m, t in v["tests"].items() if not t["pass"])
    assert failing == [("cons_bola_bt12", "rebuffer_s")]
    assert res["decision"] == "FAIL" and res["passed"] == res["of"] - 1


def test_counts_are_separate(small):
    res = _fin(_tie_cons(synthetic(150, COMPARATORS)), 150)
    assert (res["sup_of"], res["ni_of"], res["of"]) == (3 * 1 + 7 * 6, 3 * 8 + 7 * 3, 90)
    assert res["sup_passed"] + res["ni_passed"] == res["passed"] == 90


def test_max_excluded_and_failure_table(small):
    assert claim14.MAX_EXCLUDED == 30
    rows = _tie_cons(synthetic(150, COMPARATORS))
    failed = [{"i": 7, "name": "rec1#w2", "tries": [{"attempt": 0, "slot": "ml", "class": "timeout"},
                                                    {"attempt": 1, "slot": "bba", "class": "init_fetch"},
                                                    {"attempt": 2, "slot": "bba", "class": "init_fetch"}]}, 9]
    res = _fin(rows[:-2], 150, failed=failed, comparators=("bba", "fugu"))
    assert (res["n_windows"], res["n_excluded"], res["excluded"]) == (148, 2, [7, 9])
    ft = res["failure_table"]
    assert ft["slots"]["bba"] == {"windows": 1, "tries": 2, "classes": {"init_fetch": 2}}
    assert ft["slots"]["ml"]["classes"] == {"timeout": 1} and ft["sunk_by"] == {"bba": 1} and ft["no_tries_recorded"] == 1
    with pytest.raises(ValueError, match="listed twice"):
        _fin(rows[:-2], 150, failed=[7, 7])
    with pytest.raises(ValueError, match="needs all 150"):
        _fin(rows[:-2], 150)


def test_more_than_max_excluded_is_refused(monkeypatch):
    monkeypatch.setattr(claim14, "RP_WINDOWS", 150)
    monkeypatch.setattr(claim14, "MAX_EXCLUDED", 3)
    rows = synthetic(150, ("bba",))
    with pytest.raises(ValueError, match="exceed the registered maximum 3"):
        _fin(rows[:-4], 150, failed=[1, 2, 3, 4], comparators=("bba",))
    monkeypatch.setattr(claim14, "MAX_EXCLUDED", None)
    with pytest.raises(ValueError, match="not set"):
        _fin(rows[:-1], 150, failed=[1], comparators=("bba",))


def test_impute_is_the_ml_worst_played_value():
    rows = synthetic(100, ("bba",))
    imp = claim14.impute_ml_worst("rec99#w0", rows)
    ml = [r["m"]["ml"] for r in rows]
    assert imp["m"]["ml"]["stall_count"] == max(x["stall_count"] for x in ml)
    assert imp["m"]["ml"]["p1203"] == min(x["p1203"] for x in ml) and imp["m"]["ml"]["qoe_lin"] == min(x["qoe_lin"] for x in ml)
    assert abs(imp["m"]["bba"]["qoe_lin"] - np.mean([r["m"]["bba"]["qoe_lin"] for r in rows])) < 1e-12
    assert imp["m"]["ml"]["rebuffer_s"] < 5          # not the old 1200 s timeout


def test_tipping_k_bisection():
    assert ff.tipping_k(lambda k: k < 7, 30) == 7
    assert ff.tipping_k(lambda k: True, 30) is None
    assert ff.tipping_k(lambda k: False, 30) == 1


def test_tipping_point_on_synthetic_rows():
    rows = synthetic(150, ("bba",))
    tp = claim14.tipping_point(rows, SEED_DECIDE, ("bba",), max_k=30)
    k = tp["tests"]["bba|qoe_lin"]
    assert isinstance(k, int) and 1 <= k <= 30
    # consistent with direct evaluation: passes with k-1 imputations, fails with k
    for kk, want in ((k - 1, True), (k, False)):
        rr = rows + [claim14.impute_ml_worst(f"imputed{j}#w0", rows) for j in range(kk)]
        got = claim14.tests(rr, SEED_DECIDE, 0.05, ("bba",))["bba"]["tests"]["qoe_lin"]["pass"]
        assert got is want
    assert tp["fewest"][1] == min(v for v in tp["tests"].values() if isinstance(v, int))
    easy = claim14.tipping_point(synthetic(150, ("bba",), ml_edge=3.0), SEED_DECIDE, ("bba",), max_k=2)
    assert easy["tests"]["bba|qoe_lin"] is None


def test_signflip_p_direction():
    rows = synthetic(150, ("bba",))
    cl = [claim14.recording_of(r["name"]) for r in rows]
    win = np.array([r["m"]["ml"]["qoe_lin"] - r["m"]["bba"]["qoe_lin"] for r in rows])
    p_win, p_loss = (claim14.signflip_p(d, cl, 0.0, SEED_DECIDE, n=2000) for d in (win, -win))
    assert 0 <= p_win <= 1 and 0 <= p_loss <= 1
    assert p_win < 0.01 and p_loss > 0.99
    assert claim14.signflip_p(win, cl, 0.0, SEED_DECIDE, n=2000) == p_win          # same seed, same answer
    t = claim14.tests(rows, SEED_DECIDE, 0.05, ("bba",))["bba"]["tests"]["qoe_lin"]
    assert (t["p_signflip"] < 0.05) == (t["p"] < 0.05)


def test_lost_machine_rule():
    assert "MIN_ANALYSED" in claim14.LOST_MACHINE_RULE and claim14.MIN_ANALYSED == 4800
    lm = claim14.exclude_lost_machines([3, 17])
    assert lm["n"] == 5760 and lm["seed_counts"] == [1152] * 5
    assert not any(ff.owner14(i, 50) in (3, 17) for i in lm["kept"])
    assert claim14.exclude_lost_machines(list(range(10)))["n"] == 4800
    with pytest.raises(ValueError, match="MIN_ANALYSED"):
        claim14.exclude_lost_machines(list(range(11)))
    with pytest.raises(ValueError, match="not all in"):
        claim14.exclude_lost_machines([50])
    with pytest.raises(ValueError, match="unbalanced"):          # the old i % M owner is confounded with the seed
        claim14.exclude_lost_machines([5], owner=lambda i, m: i % m)


def test_final_with_lost_machines_checks_the_sample_size(monkeypatch):
    rows = synthetic(150, ("bba",))
    with pytest.raises(ValueError, match="registered sample"):
        _fin(rows, 150, comparators=("bba",))                    # 150 != 6000, no lost machines named


def test_sim_target_counts_and_units():
    comps = ("bba", "cons_mpc_h8")
    srows = synthetic(100, comps)
    for r in srows:
        for k in range(5):
            r["m"][f"ml_s{k}"] = dict(r["m"]["ml"])
    st = claim14.sim_target(srows, [f"ml_s{k}" for k in range(5)], {c: c for c in comps}, SEED_DECIDE)
    assert st["of"] == 6 * 2 * 9


def test_power_table_on_d1():
    score = HERE / "r14" / "results_from_findings" / "full" / "score.json"
    dev = json.loads(score.read_text())
    pt = claim14.power_table(dev, arms=["a1_bba", "a1_robustmpc"])
    assert pt["n0"] == 1500 and "| arm | metric |" in pt["md"]
    for r in pt["rows"]:
        pw = [r["power"][k] for k in ("4900", "6000", "12000")]
        assert all(0 <= x <= 1 for x in pw)
        if r["diff"] > 0:
            assert pw == sorted(pw)                                # more windows, more power, for a positive effect
    losing = [r for r in pt["rows"] if r["diff"] < 0 and r["p"] > 0.5]
    assert all(r["power"]["12000"] < 0.05 for r in losing)


def test_format_and_report_lines(small):
    assert claim14.format_p(1.0 / (claim14.BOOT + 1)) == "p < 0.00010"
    res = _fin(_tie_cons(synthetic(150, COMPARATORS)), 150, comparators=("bba",))
    lines = claim14.report_lines(res)
    assert len(lines) == 9 and "95% CI" in lines[0] and "sign-flip p" in lines[0]


# ------------------------------------------------------------------------------ phase B review fixes (H2, L1, L6, L7)
def test_exclude_lost_one_segment_keeps_the_seeds_balanced():
    """H2: one (machine, segment) window set (60 windows, 12 per ML seed) is excluded whole; the other segment stays."""
    r = claim14.exclude_lost([(7, 1)])
    assert r["n"] == 5940 and r["seed_counts"] == [1188] * 5 and r["lost"] == [[7, 1]] and r["lost_machines"] == []
    own = ff.owner14
    assert not any(own(i, 50) == 7 and i >= 3000 for i in r["kept"])
    assert sum(1 for i in r["kept"] if own(i, 50) == 7 and i < 3000) == 60                # segment 1 of machine 7 is kept
    both = claim14.exclude_lost([(7, 0), (7, 1)])
    assert both["lost_machines"] == [7] and both["n"] == claim14.exclude_lost_machines([7])["n"] == 5880


def test_exclude_lost_limits_and_validation():
    assert claim14.exclude_lost([(k, s) for k in range(20) for s in (1,)])["n"] == 6000 - 20 * 60 == 4800
    with pytest.raises(ValueError, match="MIN_ANALYSED"):
        claim14.exclude_lost([(k, 1) for k in range(21)])
    with pytest.raises(ValueError, match="not all in"):
        claim14.exclude_lost([(3, 2)])
    with pytest.raises(ValueError, match="not all in"):
        claim14.exclude_lost([(50, 0)])
    with pytest.raises(ValueError, match="unbalanced"):
        claim14.exclude_lost([(5, 0)], owner=lambda i, m: i % m)


def test_old_name_is_a_wrapper_with_the_machines_listed():
    r = claim14.exclude_lost_machines([3, 17])
    assert r["lost"] == [3, 17] and r["n"] == 5760 and r["seed_counts"] == [1152] * 5


def test_final_accepts_a_lost_segment_and_reports_it(monkeypatch):
    monkeypatch.setattr(claim14, "RP_WINDOWS", 150)
    monkeypatch.setattr(claim14, "MACHINES", 5)
    monkeypatch.setattr(claim14, "PUSH_EVERY", 75)          # 2 segments of 75 windows; 15 per machine-segment
    monkeypatch.setattr(claim14, "MIN_ANALYSED", 100)
    rows = synthetic(150, ("bba",))
    lost = claim14.exclude_lost([(2, 1)])
    keep = lost["kept"]
    sub = [rows[i] for i in keep]
    res = _fin(sub, lost["n"], comparators=("bba",), lost_segments=[(2, 1)], scored=keep)
    assert res["lost_segments"] == [[2, 1]] and res["lost_machines"] == [] and res["n_windows"] == lost["n"] == 135
    with pytest.raises(ValueError, match="analysed n is 135, not 150"):
        _fin(rows, 150, comparators=("bba",), lost_segments=[(2, 1)])


def test_accounting_checks_the_sets_not_only_the_counts(monkeypatch):
    """L1: counts alone accepted a failed index that is also scored, an index outside 0..RP_WINDOWS-1, and a missing window
    compensated by a duplicate."""
    chk = claim14._check_accounting
    allw = list(range(6000))
    assert chk(5999, [7], 6000, (), (), [i for i in allw if i != 7]) == [7]
    with pytest.raises(ValueError, match="both scored and excluded"):
        chk(5999, [7], 6000, (), (), allw[:5999])                       # 7 is scored AND failed, 5999 missing
    with pytest.raises(ValueError, match="outside the analysed sample"):
        chk(5999, [99999], 6000, (), (), allw[:5999])
    with pytest.raises(ValueError, match="scored window is listed twice"):
        chk(6000, [], 6000, (), (), allw[:5999] + [0])
    with pytest.raises(ValueError, match="outside the analysed sample"):
        chk(5940, [], 5940, (), [(7, 1)], claim14.exclude_lost([(7, 1)])["kept"][:-1]
            + [next(i for i in allw if ff.owner14(i, 50) == 7 and i >= 3000)])        # a window of the lost segment scored
    ok_scored = claim14.exclude_lost([(7, 1)])["kept"]
    assert chk(len(ok_scored), [], 5940, (), [(7, 1)], ok_scored) == []


def test_missing_secondary_metric_is_listed_not_dropped():
    """L7: one row without p1203 used to remove the metric from the report without a word."""
    rows = synthetic(150, ("bba",))
    for r in rows:
        for slot in r["m"]:
            r["m"][slot]["p1203"] = 4.0
    del rows[3]["m"]["bba"]["p1203"]
    t = claim14.tests(rows, SEED_DECIDE, 0.05, ("bba",))["bba"]
    assert "p1203" in t["secondary_missing"] and "p1203" not in t["secondary"]
    for r in rows:
        r["m"]["bba"]["p1203"] = 4.0
    assert "p1203" not in claim14.tests(rows, SEED_DECIDE, 0.05, ("bba",))["bba"]["secondary_missing"]


def test_sim_target_lists_the_secondary_metrics_the_rows_lack():
    """L6: the simulator looks (R13's play_one) have no p1203_14 / p1203_1080: listed, not silently dropped."""
    comps = ("bba",)
    srows = synthetic(100, comps)
    for r in srows:
        for k in range(5):
            r["m"][f"ml_s{k}"] = dict(r["m"]["ml"])
    out = claim14.sim_target(srows, [f"ml_s{k}" for k in range(5)], {"bba": "bba"}, SEED_DECIDE)
    assert set(out["secondary_missing"]) <= set(claim14.SECONDARY) and "p1203_14" in out["secondary_missing"]
