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


def test_primary_family_and_p1203_is_secondary():
    assert claim14.PRIMARY_P1203 is None and claim14.TESTS == ("qoe_lin", "rebuffer_s") == claim14.PRIMARY_METRICS
    assert "p1203" not in claim14.TESTS and "p1203" in claim14.SECONDARY_TESTS and claim14.MULTIPLICITY == "holm"
    assert set(claim14.SECONDARY_TESTS) == {"rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "p1203", "startup_s",
                                            "bitrate_mbps", "ssim_db"}
    rows = synthetic(150, ("bba",))
    for r in rows:
        for slot in r["m"].values():
            slot["p1203_14"], slot["p1203_1080"] = slot["p1203"] + 0.1, slot["p1203"] - 0.1
    t = claim14.tests(rows, SEED_DECIDE, 0.05, ("bba",))["bba"]
    assert set(t["tests"]) == {"qoe_lin", "rebuffer_s"} and set(t["secondary_tests"]) == set(claim14.SECONDARY_TESTS)
    assert set(t["secondary"]) >= {"p1203_14", "p1203_1080"} and "pass" not in t["secondary"]["p1203_14"]
    assert t["secondary"]["p1203_14"]["ci_level"] == 0.95
    # the removed decisive switches are refused; 'r13' is the parity mode
    for bad in ("sup", ("ni", 0.05), "bogus"):
        with pytest.raises(ValueError):
            claim14.tests(rows, SEED_DECIDE, 0.05, ("bba",), p1203=bad)
    assert claim14.test_list("r13") == claim13.TESTS and claim14.secondary_test_list("r13") == ()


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


def test_primary_tests_are_superiority_against_everyone(small):
    """The owner's family is superiority only: rebuffer_s is a superiority test even against the conservative specs; the NI
    stall margins apply to the SECONDARY stall tests there (machinery kept, out of the decision)."""
    rows = _tie_cons(synthetic(150, COMPARATORS))
    res = _fin(rows, 150)
    for c, v in res["comparators"].items():
        assert {m: t["test"] for m, t in v["tests"].items()} == {"qoe_lin": "sup", "rebuffer_s": "sup"}
    # _tie_cons ties the ML with each conservative spec on rebuffer_s: superiority fails there (as NI it would have passed)
    failing = sorted((c, m) for c, v in res["comparators"].items() for m, t in v["tests"].items() if not t["pass"])
    assert failing == [(c, "rebuffer_s") for c in sorted(CONS_COMPARATORS)] and res["decision"] == "FAIL"
    # secondary stall tests vs a conservative spec keep their NI form and margin
    sec = res["comparators"]["cons_mpc_h8"]["secondary_tests"]
    for m in ("rebuffer_ratio", "stall_count", "longest_stall_s", "stalled"):
        assert (sec[m]["test"], sec[m]["margin"]) == ("NI", claim14.NI_STALL[m]) and sec[m]["pass"]
    assert res["comparators"]["bba"]["secondary_tests"]["stall_count"]["test"] == "sup"
    assert res["comparators"]["bba"]["secondary_tests"]["startup_s"]["test"] == "NI"


def test_a_secondary_never_decides(small):
    rows = synthetic(150, COMPARATORS)
    base = _fin(rows, 150)
    assert base["decision"] == "PASS" and base["passed"] == base["of"] == 20
    for r in rows:                                   # destroy every secondary: the ML is terrible on all of them
        ml = r["m"]["ml"]
        for m in ("rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "startup_s"):
            ml[m] = ml[m] + 50.0
        for m in ("p1203", "bitrate_mbps", "ssim_db"):
            ml[m] = ml[m] - 50.0
    worse = _fin(rows, 150)
    assert (worse["decision"], worse["passed"], worse["of"]) == ("PASS", 20, 20)
    assert worse["secondary_summary"]["decisive"] is False and worse["secondary_summary"]["passed"] == 0
    assert worse["secondary_summary"]["of"] == 10 * len(claim14.SECONDARY_TESTS)
    for c, v in worse["comparators"].items():
        assert all(not t["pass"] for t in v["secondary_tests"].values()) and v["pass"]


def test_holm_ordering_and_decision():
    p = {"a": 0.001, "b": 0.012, "c": 0.04, "d": 0.5}
    h = claim14.holm(p, 0.05)
    assert [h[k]["rank"] for k in "abcd"] == [0, 1, 2, 3]
    assert [round(h[k]["threshold"], 6) for k in "abcd"] == [0.0125, 0.016667, 0.025, 0.05]
    assert [h[k]["reject"] for k in "abcd"] == [True, True, False, False]            # c: 0.04 > 0.025 stops the procedure
    assert [round(h[k]["p_holm"], 6) for k in "abcd"] == [0.004, 0.036, 0.08, 0.5]
    assert all((h[k]["p_holm"] <= 0.05) == h[k]["reject"] for k in p)
    # step-down stops: a later small-looking p cannot be rejected after a failure
    g = claim14.holm({"a": 0.03, "b": 0.0301, "c": 0.0302}, 0.05)
    assert [g[k]["reject"] for k in "abc"] == [False, False, False]
    assert claim14.holm({"a": 0.049}, 0.05)["a"]["reject"] and not claim14.holm({"a": 0.051}, 0.05)["a"]["reject"]
    # order of insertion does not matter
    h2 = claim14.holm(dict(reversed(list(p.items()))), 0.05)
    assert {k: (v["rank"], v["reject"], v["p_holm"]) for k, v in h2.items()} == {k: (v["rank"], v["reject"], v["p_holm"]) for k, v in h.items()}


def test_holm_is_applied_over_all_2k_primary_tests(small):
    """A p that passes at 0.05 alone but not at Holm's threshold over 2K tests must FAIL the look."""
    rows = synthetic(150, ("bba", "fugu"))
    res = claim14.tests(rows, SEED_DECIDE, 0.05, ("bba", "fugu"))
    ps = {(c, m): t["p"] for c, v in res.items() for m, t in v["tests"].items()}
    h = claim14.holm(ps, 0.05)
    for (c, m), x in h.items():
        t = res[c]["tests"][m]
        assert t["p_holm"] == pytest.approx(x["p_holm"]) and t["holm_reject"] == x["reject"]
        assert t["pass"] == (x["reject"] and t["diff"] > 0) and t["pass_unadjusted"] in (True, False)
    # force one weak test: shrink the ML's rebuffer edge against bba so that its p lands between alpha/4 and alpha
    rng = np.random.default_rng(5)
    for r in rows:
        r["m"]["bba"]["rebuffer_s"] = r["m"]["ml"]["rebuffer_s"] + rng.normal(0.01, 0.25)
    weak = claim14.tests(rows, SEED_DECIDE, 0.05, ("bba", "fugu"))["bba"]["tests"]["rebuffer_s"]
    assert weak["p_holm"] >= weak["p"]
    if 0.0125 < weak["p"] < 0.05:                    # (depends on the draw; the identity above always holds)
        assert weak["pass_unadjusted"] and not weak["pass"]


def test_per_seed_rule_in_sim_target():
    comps = ("bba", "fugu")
    srows = synthetic(150, comps)
    for r in srows:
        for k in range(5):
            r["m"][f"ml_s{k}"] = dict(r["m"]["ml"])
    labs = [f"ml_s{k}" for k in range(5)]
    cm = {c: c for c in comps}
    ok = claim14.sim_target(srows, labs, cm, SEED_DECIDE)
    assert ok["per_seed_rule"] == claim14.PER_SEED_RULE == "direction"
    assert (ok["of"], ok["passed"], ok["PASS"], ok["mean_pass"], ok["seeds_ok"]) == (6 * 2 * 2, 24, True, True, True)
    # seed 3 is worse than the comparator on rebuffer_s vs bba (wrong sign) while the mean unit still passes
    for r in srows:
        r["m"]["ml_s3"] = dict(r["m"]["ml"]) | {"rebuffer_s": r["m"]["bba"]["rebuffer_s"] + 0.2}
    bad = claim14.sim_target(srows, labs, cm, SEED_DECIDE)
    assert bad["units"]["s3"]["direction"] is False and bad["units"]["s0"]["direction"] is True
    assert bad["seeds_ok"] is False and bad["PASS"] is False
    # the mean unit alone ('none') ignores the seed; ('holm') needs every seed to pass its own Holm
    mean_only = claim14.sim_target(srows, labs, cm, SEED_DECIDE, per_seed_rule="none")
    assert mean_only["PASS"] is bad["mean_pass"]
    assert claim14.sim_target(srows, labs, cm, SEED_DECIDE, per_seed_rule="holm")["PASS"] is False
    with pytest.raises(ValueError):
        claim14.sim_target(srows, labs, cm, SEED_DECIDE, per_seed_rule="bogus")
    # a significant-but-small seed passes 'direction' even when it fails Holm
    noise = np.random.default_rng(11).normal(0, 0.3, len(srows))
    noise = noise - noise.mean()                       # mean diff exactly +0.002 (right sign), far from significant
    for r, e in zip(srows, noise, strict=True):
        r["m"]["ml_s3"] = dict(r["m"]["ml"])
        r["m"]["ml_s4"] = dict(r["m"]["ml"]) | {"rebuffer_s": r["m"]["bba"]["rebuffer_s"] - 0.002 + e}
    weak = claim14.sim_target(srows, labs, cm, SEED_DECIDE)
    assert weak["units"]["s4"]["direction"] is True and weak["units"]["s4"]["pass"] is False and weak["PASS"] is True


def test_counts_are_separate(small):
    res = _fin(synthetic(150, COMPARATORS), 150)
    assert (res["sup_of"], res["ni_of"], res["of"]) == (20, 0, 20)
    assert res["sup_passed"] + res["ni_passed"] == res["passed"] == 20 and res["multiplicity"] == "holm"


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
    assert st["of"] == 6 * 2 * 2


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


def test_power_table_primary_and_holm_level():
    score = HERE / "r14" / "results_from_findings" / "full" / "score.json"
    dev = json.loads(score.read_text())
    full = claim14.power_table(dev, arms=["a1_bba", "a1_robustmpc"])
    prim = claim14.power_table(dev, arms=["a1_bba", "a1_robustmpc"], metrics=claim14.PRIMARY_METRICS, holm_m=20)
    assert {r["metric"] for r in prim["rows"]} == {"qoe_lin", "rebuffer_s"} and len(prim["rows"]) == 4
    f = {(r["arm"], r["metric"]): r for r in full["rows"]}
    for r in prim["rows"]:                                       # a stricter level can only lose power
        assert r["power"]["6000"] <= f[(r["arm"], r["metric"])]["power"]["6000"] + 1e-12


def test_format_and_report_lines(small):
    assert claim14.format_p(1.0 / (claim14.BOOT + 1)) == "p < 0.00010"
    res = _fin(_tie_cons(synthetic(150, COMPARATORS)), 150, comparators=("bba",))
    lines = claim14.report_lines(res)
    assert len(lines) == 2 + len(claim14.SECONDARY_TESTS) and "95% CI" in lines[0] and "sign-flip p" in lines[0]
    assert "Holm-adjusted p" in lines[0] and all("secondary:" in x and "pass" not in x.split("secondary:")[0].split()[-1:] for x in lines[2:])
    assert all(("pass" in x or "FAIL" in x) for x in lines[:2]) and not any(x.rstrip().endswith(("pass", "FAIL")) for x in lines[2:])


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
