"""R14's claim (PREREG_R14 D2-D8, DRAFT): claim13.py with the audit's changes, wired to the from_findings14 helpers.

DRAFT STATUS. Every line marked TODO(Dn) is a decision that stage 0 must settle and PREREG_R14.md must state before the
lock is written (PIPELINE_R14.md section 2.1). Until then the module computes exactly what claim13 computes, with new
bootstrap seeds, plus the machinery for the decisions (extra comparators, per-comparator non-inferiority overrides, the
failed-window rule). Nothing in this file is a result.

What is the same as claim13.py (checked by the self-test: ``tests`` agrees with ``claim13.tests`` to the last digit on
the same rows and seed):
- the primary tests per comparator: superiority on linear QoE, the five stall metrics and ITU-T P.1203; non-inferiority
  on startup (margin max(10% of the comparator's mean, 0.25 s)), bitrate (2%) and mean SSIM (0.2 dB);
- the statistic: one-sided recording-clustered paired bootstrap, 10,000 resamples (``common.clustered_bootstrap``),
  intersection-union, alpha 0.05;
- the two forms: ``sim_target`` (5-seed mean and each seed, against every comparator) and ``tests`` / ``final`` (the
  browser: the ML slot against every comparator, one analysis, alpha 0.05, no early stopping).

What differs:
- D8 seeds: 14050 decides, 14051 is reported (R13: 13050 / 13051).
- D2 ``EXTRA_COMPARATORS`` (TTP-MPC and any other added comparator) and ``NI_OVERRIDES`` (a per-(comparator, metric)
  non-inferiority test in place of superiority, for "state in advance whether the P.1203 test against TTP-MPC is
  superiority or non-inferiority", fairness-4).
- D11 ``final`` takes the windows that FAILED after the registered retries as ``excluded``: they leave every slot (the
  primary rule) and are disclosed in the result; ``final_sensitivity`` is the worst-case-for-the-ML imputation
  (``from_findings14.failure_row``). Without D11 the gate's "all 6000 windows" rule can block the final analysis forever.
- D8/report: ``format_p`` shows a p at the bootstrap floor as "p < 1/(n_boot+1)" (``from_findings14.fmt_p``).

    cd abr_v2 && PYTHONPATH=../pipeline python ../pipeline/r14/claim14.py --self-test
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
for _p in (str(HERE), str(HERE.parent)):
    if _p not in sys.path:
        sys.path.append(_p)

import from_findings14 as ff  # noqa: E402  (the helpers PIPELINE_R14 section 2.2 names; same directory)
from common import BOOT, clustered_bootstrap, recording_of  # noqa: E402

COMPARATORS_R13 = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")
EXTRA_COMPARATORS: tuple[str, ...] = ()       # TODO(D2): R14 adds TTP-MPC to the pool; give its roster label here
COMPARATORS = COMPARATORS_R13 + EXTRA_COMPARATORS
SUPERIOR = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "p1203")
NI = {"startup_s": (0.10, 0.25), "bitrate_mbps": (0.02, 0.0), "ssim_db": (0.0, 0.2)}   # (share of |mean|, floor)
# TODO(D2): (comparator, metric) -> (share of |mean|, floor): the metric is tested as non-inferiority against that
# comparator instead of superiority, e.g. {("ttp_mpc", "p1203"): (0.0, 0.05)}. Empty = every SUPERIOR test is superiority.
NI_OVERRIDES: dict[tuple[str, str], tuple[float, float]] = {}
HIGHER = {"qoe_lin": True, "bitrate_mbps": True, "ssim_qoe": True, "p1203": True, "ssim_db": True}
TESTS = SUPERIOR + tuple(NI)
SECONDARY = {"ssim_qoe": True, "ssim_var_db": False}      # TODO(D6): add the descriptive arms' metrics if they are tested
N_SEEDS = 5
RP_WINDOWS = 6000
ALPHA = 0.05
SEED_DECIDE, SEED_REPORT = 14050, 14051                   # TODO(D8): final values are written before the draw
MAX_EXCLUDED: int | None = None                           # TODO(D11): most windows that may fail and be excluded; None = unset


def _ni_for(comparator: str | None, m: str) -> tuple[float, float] | None:
    if comparator is not None and (comparator, m) in NI_OVERRIDES:
        return NI_OVERRIDES[(comparator, m)]
    return NI.get(m)


def one(a: np.ndarray, b: np.ndarray, m: str, cl: list[str], alpha: float, seed: int,
        comparator: str | None = None) -> dict[str, Any]:
    diff = (a - b) if HIGHER.get(m) else (b - a)
    ni = _ni_for(comparator, m)
    margin = max(ni[0] * abs(b.mean()), ni[1]) if ni else 0.0
    t = clustered_bootstrap(diff, cl, margin, alpha, seed)
    p = t.p_ni if ni else t.p_sup
    return {"test": "NI" if ni else "sup", "diff": float(diff.mean()), "margin": float(margin),
            "ci": [t.ci_low, t.ci_high], "p": float(p), "pass": bool(p < alpha and diff.mean() > -margin)}


def secondary(a: np.ndarray, b: np.ndarray, m: str, cl: list[str], seed: int) -> dict[str, Any]:
    """A secondary metric: the ML's mean advantage (positive = ML better), its 95% CI and one-sided p."""
    diff = (a - b) if SECONDARY[m] else (b - a)
    t = clustered_bootstrap(diff, cl, 0.0, 0.05, seed)
    return {"diff": float(diff.mean()), "ci": [t.ci_low, t.ci_high], "p": float(t.p_sup)}


def tests(rows: list[dict[str, Any]], seed: int, alpha: float, comparators: tuple[str, ...] = COMPARATORS
          ) -> dict[str, Any]:
    """Every test on ``rows`` ({"name", "m": {slot: metrics}}, slots "ml" and the comparators) at level alpha."""
    cl = [recording_of(r["name"]) for r in rows]
    out: dict[str, Any] = {}
    for c in comparators:
        res = {m: one(np.array([r["m"]["ml"][m] for r in rows]), np.array([r["m"][c][m] for r in rows]), m, cl,
                      alpha, seed, c) for m in TESTS}
        sec = {m: secondary(np.array([r["m"]["ml"][m] for r in rows]), np.array([r["m"][c][m] for r in rows]), m, cl,
                            seed) for m in SECONDARY}
        out[c] = {"tests": res, "pass": all(v["pass"] for v in res.values()), "secondary": sec}
    return out


def final(rows: list[dict[str, Any]], seed: int, expected: int = RP_WINDOWS, excluded: tuple[int, ...] | list[int] = (),
          comparators: tuple[str, ...] = COMPARATORS) -> dict[str, Any]:
    """The browser claim's one analysis: PASS only if every test passes at ALPHA.

    ``rows`` are the played windows that SUCCEEDED; ``excluded`` are the indices of windows that failed after the
    registered retries (D11: they leave every slot, ML and comparators alike, and are disclosed). The analysis needs
    ``len(rows) + len(excluded) == expected``, so a window is either scored or accounted for."""
    if len(rows) + len(excluded) != expected:
        raise ValueError(f"the analysis needs all {expected} windows: {len(rows)} scored + {len(excluded)} excluded")
    if len(set(excluded)) != len(excluded):
        raise ValueError("an excluded window is listed twice")
    if excluded and MAX_EXCLUDED is None:
        raise ValueError("windows failed but PREREG_R14 D11 (MAX_EXCLUDED) is not set: amend before scoring")
    if MAX_EXCLUDED is not None and len(excluded) > MAX_EXCLUDED:
        raise ValueError(f"{len(excluded)} excluded windows exceed the registered maximum {MAX_EXCLUDED}")
    t = tests(rows, seed, ALPHA, comparators)
    passed = sum(v["pass"] for c in t.values() for v in c["tests"].values())
    of = len(comparators) * len(TESTS)
    return {"n_windows": len(rows), "n_excluded": len(excluded), "excluded": sorted(excluded), "alpha": ALPHA,
            "passed": passed, "of": of, "decision": "PASS" if passed == of else "FAIL", "comparators": t}


def impute_ml_worst(name: str, rows: list[dict[str, Any]], timeout_s: float = 1200.0) -> dict[str, Any]:
    """DRAFT (D11 sensitivity): a window that failed, with the ML slot at its worst and every comparator slot at its
    mean over the played windows (a neutral value, so the imputation can only hurt the ML). The ML slot is
    ``from_findings14.failure_row`` (the whole timeout counted as one stall at the lowest rung); the metrics that row
    does not define take the worst value seen in ``rows`` over the ML slot. Not a registered rule; a sensitivity only."""
    base = ff.failure_row("ml", timeout_s)
    ml_rows = [r["m"]["ml"] for r in rows]
    worst: dict[str, float] = {}
    for m in (*TESTS, *SECONDARY):
        vals = [x[m] for x in ml_rows]
        worst[m] = float(min(vals) if HIGHER.get(m, SECONDARY.get(m, False)) else max(vals))
    ml = dict(worst)
    for k, v in base.items():            # the failure row's value, unless a played window was already worse
        if k in worst:
            higher = HIGHER.get(k, SECONDARY.get(k, False))
            ml[k] = float(min(worst[k], v) if higher else max(worst[k], v))
    comps = {c: {m: float(np.mean([r["m"][c][m] for r in rows])) for m in (*TESTS, *SECONDARY)}
             for c in rows[0]["m"] if c != "ml"}
    return {"name": name, "m": {"ml": ml, **comps}, "imputed": True}


def final_sensitivity(rows: list[dict[str, Any]], failed_names: list[str], seed: int,
                      comparators: tuple[str, ...] = COMPARATORS) -> dict[str, Any]:
    """The same analysis with every failed window imputed by ``impute_ml_worst``; reported next to ``final``."""
    all_rows = rows + [impute_ml_worst(n, rows) for n in failed_names]
    return final(all_rows, seed, expected=len(all_rows), comparators=comparators)


def sim_target(rows: list[dict[str, Any]], ml: list[str], comps: dict[str, str], seed: int, alpha: float = 0.05
               ) -> dict[str, Any]:
    """The simulator claim: units "mean" (5-seed mean) and s0..s4, each against each comparator, every test.

    ``ml``: the five seed labels in order; ``comps``: {comparator: its row label}."""
    if len(ml) != N_SEEDS:
        raise SystemExit(f"the ML needs {N_SEEDS} seeds")
    cl = [recording_of(r["name"]) for r in rows]

    def col(lab: str, m: str) -> np.ndarray:
        return np.array([r["m"][lab][m] for r in rows])
    units = {"mean": ml} | {f"s{k}": [ml[k]] for k in range(N_SEEDS)}
    out: dict[str, Any] = {"n_windows": len(rows), "units": {}}
    for u, labs in units.items():
        res = {}
        for c, lab in comps.items():
            a_ = {m: np.mean([col(x, m) for x in labs], axis=0) for m in (*TESTS, *SECONDARY)}
            t = {m: one(a_[m], col(lab, m), m, cl, alpha, seed, c) for m in TESTS}
            sec = {m: secondary(a_[m], col(lab, m), m, cl, seed) for m in SECONDARY}
            res[c] = {"tests": t, "pass": all(v["pass"] for v in t.values()), "secondary": sec}
        out["units"][u] = {"comparators": res, "pass": all(v["pass"] for v in res.values())}
    out["passed"] = sum(v["pass"] for u in out["units"].values() for c in u["comparators"].values()
                        for v in c["tests"].values())
    out["of"] = len(units) * len(comps) * len(TESTS)
    out["PASS"] = out["passed"] == out["of"]
    return out


def format_p(p: float) -> str:
    """A bootstrap p with its resolution (statistics-5): at the floor it is 'p < 1/(BOOT+1)', not 'p = 0.0001'."""
    return ff.fmt_p(p, BOOT)


def report_lines(res: dict[str, Any]) -> list[str]:
    """One line per test of a ``final`` result: comparator, test, difference, CI, p with its resolution, verdict."""
    out = []
    for c, v in res["comparators"].items():
        for m, t in v["tests"].items():
            out.append(f"{c:16s} {m:16s} {t['test']:3s} diff {t['diff']:+.4f} CI [{t['ci'][0]:+.4f}, {t['ci'][1]:+.4f}] "
                       f"margin {t['margin']:.4f} {format_p(t['p'])} {'pass' if t['pass'] else 'FAIL'}")
    return out


# ------------------------------------------------------------------------------------------------- self-test
def _synthetic(n: int, comps: tuple[str, ...], seed: int = 3, ml_edge: float = 1.0) -> list[dict[str, Any]]:
    """n windows over n // 5 recordings; the ML beats every comparator by ``ml_edge`` x a clear margin on every test."""
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n):
        base = {"qoe_lin": 10 + rng.normal(0, 1), "rebuffer_s": abs(rng.normal(1.0, 0.4)),
                "rebuffer_ratio": abs(rng.normal(0.02, 0.008)), "stall_count": float(rng.poisson(1.0)),
                "longest_stall_s": abs(rng.normal(0.8, 0.3)), "stalled": float(rng.random() < 0.4),
                "p1203": 3.5 + rng.normal(0, 0.2), "startup_s": 1.5 + abs(rng.normal(0, 0.2)),
                "bitrate_mbps": 12 + rng.normal(0, 1), "ssim_db": 17 + rng.normal(0, 0.3),
                "ssim_qoe": 16 + rng.normal(0, 0.4), "ssim_var_db": abs(rng.normal(1.0, 0.2))}
        m = {c: dict(base) | {"qoe_lin": base["qoe_lin"] - 0.5 * ml_edge - abs(rng.normal(0, 0.1))} for c in comps}
        m["ml"] = {**base, "qoe_lin": base["qoe_lin"], "rebuffer_s": base["rebuffer_s"] * (1 - 0.4 * ml_edge),
                   "rebuffer_ratio": base["rebuffer_ratio"] * (1 - 0.4 * ml_edge),
                   "stall_count": base["stall_count"] * (1 - 0.4 * ml_edge),
                   "longest_stall_s": base["longest_stall_s"] * (1 - 0.4 * ml_edge),
                   "stalled": base["stalled"] * (1 - 0.4 * ml_edge), "p1203": base["p1203"] + 0.3 * ml_edge}
        rows.append({"i": i, "name": f"rec{i // 5}#w{i % 5}", "m": m})
    return rows


def self_test() -> int:
    import claim13
    fails = 0

    def check(name: str, got: object, want: object) -> None:
        nonlocal fails
        ok = got == want
        fails += not ok
        print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": got {got!r} expected {want!r}"))
    global RP_WINDOWS, MAX_EXCLUDED, NI_OVERRIDES
    comps = COMPARATORS_R13[:3]
    rows = _synthetic(150, comps)
    # 1. fidelity to claim13: same rows, same seed, same numbers
    a, b = tests(rows, 99, ALPHA, comps), claim13.tests(rows, 99, ALPHA, comps)
    check("tests() equals claim13.tests() on the same rows and seed", a == b, True)
    check("the R14 seeds differ from R13's", (SEED_DECIDE, SEED_REPORT) != (claim13.SEED_DECIDE, claim13.SEED_REPORT), True)
    check("TESTS / SECONDARY unchanged from claim13 (draft)", (TESTS, SECONDARY, N_SEEDS) == (claim13.TESTS, claim13.SECONDARY, claim13.N_SEEDS), True)
    # 2. a clear ML win passes every test; a regression on one metric fails exactly that test
    res = final(rows, SEED_DECIDE, expected=150, comparators=comps)
    check("clear win: PASS, 10 tests x 3 comparators", (res["decision"], res["passed"], res["of"]), ("PASS", 30, 30))
    bad = _synthetic(150, comps)
    for r in bad:
        r["m"]["bba"]["stall_count"] = 0.0                       # bba never stalls; the ML (0.6 x base) now loses to it
    res2 = final(bad, SEED_DECIDE, expected=150, comparators=comps)
    failing = sorted((c, m) for c, v in res2["comparators"].items() for m, t in v["tests"].items() if not t["pass"])
    check("a stall_count regression against bba fails exactly that test", failing, [("bba", "stall_count")])
    check("intersection-union: one failing test gives FAIL", res2["decision"], "FAIL")
    # 3. non-inferiority override replaces superiority for the named pair only
    tie = _synthetic(150, comps)
    for r in tie:
        r["m"]["mpc"]["p1203"] = r["m"]["ml"]["p1203"]            # an exact tie on P.1203 against mpc
    sup = tests(tie, SEED_DECIDE, ALPHA, comps)["mpc"]["tests"]["p1203"]
    NI_OVERRIDES = {("mpc", "p1203"): (0.0, 0.05)}
    try:
        ni = tests(tie, SEED_DECIDE, ALPHA, comps)["mpc"]["tests"]["p1203"]
        other = tests(tie, SEED_DECIDE, ALPHA, comps)["bba"]["tests"]["p1203"]
    finally:
        NI_OVERRIDES = {}
    check("a tie fails superiority", (sup["test"], sup["pass"]), ("sup", False))
    check("the same tie passes the registered non-inferiority margin 0.05", (ni["test"], ni["pass"], ni["margin"]), ("NI", True, 0.05))
    check("the override does not touch another comparator", other["test"], "sup")
    # 4. failed windows: accounting, exclusion, the D11 maximum
    try:
        final(rows[:-2], SEED_DECIDE, expected=150, comparators=comps)
        r = "no error"
    except ValueError as e:
        r = str(e)[:40]
    check("a missing window is refused", r, "the analysis needs all 150 windows: 148 ")
    try:
        final(rows[:-2], SEED_DECIDE, expected=150, excluded=[7, 9], comparators=comps)
        r = "no error"
    except ValueError as e:
        r = "unset" if "not set" in str(e) else str(e)
    check("exclusions are refused while D11 (MAX_EXCLUDED) is unset", r, "unset")
    MAX_EXCLUDED = 3
    try:
        ok = final(rows[:-2], SEED_DECIDE, expected=150, excluded=[7, 9], comparators=comps)
        check("2 exclusions within MAX_EXCLUDED=3 are scored and disclosed", (ok["n_windows"], ok["n_excluded"], ok["excluded"]), (148, 2, [7, 9]))
        try:
            final(rows[:-4], SEED_DECIDE, expected=150, excluded=[1, 2, 3, 4], comparators=comps)
            r = "no error"
        except ValueError as e:
            r = "exceeds" if "exceed" in str(e) else str(e)
        check("4 exclusions exceed MAX_EXCLUDED=3", r, "exceeds")
        try:
            final(rows[:-2], SEED_DECIDE, expected=150, excluded=[7, 7], comparators=comps)
            r = "no error"
        except ValueError as e:
            r = str(e)
        check("a window listed twice is refused", r, "an excluded window is listed twice")
        # 5. the sensitivity imputes the ML slot worst and keeps the comparators neutral
        imp = impute_ml_worst("rec99#w0", rows[:-2])
        check("imputed ML window has the worst stall_count seen", imp["m"]["ml"]["stall_count"] >= max(r_["m"]["ml"]["stall_count"] for r_ in rows[:-2]), True)
        check("imputed ML p1203 is the lowest seen", imp["m"]["ml"]["p1203"] <= min(r_["m"]["ml"]["p1203"] for r_ in rows[:-2]), True)
        check("imputed comparator slot is the played mean", abs(imp["m"]["bba"]["qoe_lin"] - np.mean([r_["m"]["bba"]["qoe_lin"] for r_ in rows[:-2]])) < 1e-9, True)
        sens = final_sensitivity(rows[:-2], ["rec98#w0", "rec98#w1"], SEED_DECIDE, comps)
        check("sensitivity scores all 150 windows", sens["n_windows"], 150)
    finally:
        MAX_EXCLUDED = None
    # 6. simulator form: 6 units, every comparator, every test
    srows = _synthetic(100, comps)
    for r in srows:
        for k in range(N_SEEDS):
            r["m"][f"ml_s{k}"] = dict(r["m"]["ml"])
    st = sim_target(srows, [f"ml_s{k}" for k in range(N_SEEDS)], {c: c for c in comps}, SEED_DECIDE)
    check("sim_target: 6 units x 3 comparators x 10 tests", (st["of"], st["passed"], st["PASS"]), (180, 180, True))
    # 7. reporting: a p at the bootstrap floor is shown as a bound
    check("format_p at the floor", format_p(1.0 / (BOOT + 1)), "p < 0.00010")
    check("format_p above the floor", format_p(0.0312), "p 0.03120")
    check("report_lines: one per test", len(report_lines(res)), 30)
    # 8. the protocol still ties together with the gate's expectations
    check("RP_WINDOWS is 6000 (D9)", RP_WINDOWS, 6000)
    RP_WINDOWS = 6000
    print("claim14 self-test OK" if not fails else f"claim14 self-test FAILED: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    print(__doc__)
