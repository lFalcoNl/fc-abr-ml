"""R14's claim (PREREG_R14 D2-D8, D11, DRAFT): claim13.py with the audit's changes, wired to the from_findings14 helpers.

DRAFT STATUS. Every constant marked DRAFT is a decision the owner freezes before the lock (PIPELINE_R14.md section 2.1).
Nothing in this file is a result. claim13.py and common.py are locked and untouched; this module re-implements the
claim around ``common.clustered_bootstrap`` (10,000 resamples, locked).

CLAIM SET (T3, owner's decision DECISIONS.md 2026-11-03 20:10Z, DRAFT): the PRIMARY family is linear QoE (``qoe_lin``) and
rebuffer time (``rebuffer_s``), superiority only, against EACH comparator of ``comparators()``: 2 x K tests, Holm-corrected at
familywise alpha 0.05 (``holm``). Every other test (rebuffer_ratio, stall_count, longest_stall_s, stalled, P.1203, startup,
bitrate, SSIM dB) is SECONDARY: same bootstrap, same output (diff, CI, p), listed under ``secondary_tests``, never part of
pass/fail. The non-inferiority machinery (``NI``, ``NI_STALL``, ``NI_OVERRIDES``) stays available for those secondary tests and
for the 'r13' parity mode; it is OUT of the primary decision. A look PASSES iff all 2K primary tests are rejected by Holm in
the 5-seed-mean unit (simulator) or in the one browser analysis. The simulator looks add ``PER_SEED_RULE``: every seed unit
must also have a positive estimate on all 2K primary tests ('direction'; see ``sim_target``). The older text below that
describes a 9-test primary list, the stall NI tests as decisive, and the 'sup'/('ni', margin) P.1203 switch is superseded.

What is the same as claim13.py (``test_claim14.py`` checks that ``tests`` agrees with ``claim13.tests`` to the last
digit on the same rows and seed when ``p1203='r13'`` and the pool is R13's): the statistic (one-sided recording-clustered
paired bootstrap, intersection-union, alpha 0.05), the margins of startup (max(10% of the comparator's mean, 0.25 s)),
bitrate (2%) and mean SSIM (0.2 dB), and the two forms: ``sim_target`` (5-seed mean and each seed) and ``tests`` /
``final`` (the browser: the ML slot against every comparator, one analysis, no early stopping).

What differs (every item DRAFT):
- POOL (D2/D3): ``COMPARATORS`` = R13's six + ``ttp_mpc`` (PREREG9's frozen 'ttp_mpc_p4|h5|mu16|lowest') + the three
  stall-conservative fixed specs of ``from_findings14.CONSERVATIVE`` (cons_robustmpc_h8 'robustmpc|h8|mu16|own',
  cons_mpc_h8 'mpc|h8|mu24|lowest', cons_bola_bt12 'bola|bt12|lowest'). ``EXTRA_COMPARATORS`` lists the four; the
  harness COMPARATORS (realplayer14/control.py) must equal ``COMPARATORS`` (the gate refuses otherwise). Ten in all.
- P.1203 (F-metrics-1, metrics-1; RP13 failed on it): P.1203 leaves the primary family. ``PRIMARY_P1203 = None``; the
  alternatives the owner may switch to before the freeze are ``'sup'`` (R13's superiority test) and ``('ni', margin)``
  (non-inferiority at the stated margin in MOS). ``SECONDARY`` carries ``p1203`` (registered 4K input), ``p1203_14`` (R14
  input) and ``p1203_1080``: each reported with its 95% CI under BOTH bootstrap seeds, no pass/fail. 'r13' is the parity
  mode (superiority, as claim13) and is for tests only.
- STALL TESTS (F-statistics-5): against the three conservative comparators the five stall tests are NON-INFERIORITY with
  the fixed margins ``NI_STALL`` (rebuffer_s 0.02 s, rebuffer_ratio 0.0001, stall_count 0.01 per window, longest_stall_s
  0.02 s, stalled 0.005); against every other comparator they stay superiority. QoE stays superiority against everyone.
  DISCLOSURE: these margins were set AFTER the development run D1 (pipeline/r14/results_from_findings/full/score.txt) had
  shown the ML does not beat the conservative settings on stalls; they are therefore not blind and must be fixed in the
  PREREG text (checked by prereg14_check.py) before the draw.
- COUNTS (statistics-4): ``final`` returns superiority and non-inferiority counts separately
  ({'passed', 'of', 'sup_passed', 'sup_of', 'ni_passed', 'ni_of'}).
- FAILED WINDOWS (D11, statistics-8): at most ``MAX_EXCLUDED`` = 30 (0.5% of 6000) windows that failed after the registered
  retries leave EVERY slot, are listed, and a per-slot failure table is built from each failed row's ``tries``. The
  sensitivity is a TIPPING-POINT report (``tipping_point``): how many ML-worst-played imputations flip each primary test
  (replacing the degenerate 1200 s imputation, F-statistics-3); excluding a failed window from all slots can favour the
  failing slot (F-statistics-4), which is exactly what the tipping point bounds.
- ROBUSTNESS CO-REPORT (statistics-2, not decisive): every test also reports ``p_signflip``, a cluster sign-flip
  randomisation p on the same clusters and seed, next to the percentile-bootstrap p. The decision uses the bootstrap p.
- LOST MACHINES (F-statistics-2, F-rp13risk-6): ``LOST_MACHINE_RULE`` / ``exclude_lost_machines``.
- POWER (F-statistics-6): ``power_table`` (plug-in power from D1's per-test diff and p), for the PREREG writer to paste.
- Seeds (D8): 14050 decides, 14051 is reported; every CI is printed with its level (95%); ``format_p`` shows a p at the
  bootstrap floor as 'p < 1/(n_boot+1)'.

    python3 pipeline/claim14.py --self-test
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
CONS_COMPARATORS = ("cons_robustmpc_h8", "cons_mpc_h8", "cons_bola_bt12")        # DRAFT: ff.CONS_ROSTER (checked)
EXTRA_COMPARATORS = ("ttp_mpc", "cons_robustmpc_h8", "cons_mpc_h8", "cons_bola_bt12")   # DRAFT (D2/D3)
COMPARATORS = COMPARATORS_R13 + EXTRA_COMPARATORS
SUPERIOR_BASE = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled")
STALL_METRICS = ("rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled")
SUPERIOR = SUPERIOR_BASE + ("p1203",)                     # R13's superiority list (the 'r13' parity mode / 'sup' switch)
NI = {"startup_s": (0.10, 0.25), "bitrate_mbps": (0.02, 0.0), "ssim_db": (0.0, 0.2)}   # (share of |mean|, floor)
# DRAFT (F-statistics-5), set after D1 (disclosed above): fixed non-inferiority margins of the stall tests against the
# three conservative comparators, in the metric's own unit.
NI_STALL = {"rebuffer_s": 0.02, "rebuffer_ratio": 0.0001, "stall_count": 0.01, "longest_stall_s": 0.02, "stalled": 0.005}
# DRAFT (F-metrics-1; owner 20:10Z): None = P.1203 is a SECONDARY test (superiority form, reported, never decisive). The only
# other value is 'r13' (parity with claim13: its 10-test list is decisive; tests only). The old 'sup' / ('ni', margin) switches
# that made P.1203 decisive are removed: the owner's primary family is qoe_lin + rebuffer_s.
PRIMARY_P1203 = None
# DRAFT (T3, owner's decision 2026-11-03 20:10Z): the PRIMARY family, superiority only, Holm-corrected over len(PRIMARY_METRICS)
# x len(comparators()) tests, and the SECONDARY tests (same bootstrap, reported, not decisive).
PRIMARY_METRICS = ("qoe_lin", "rebuffer_s")
SECONDARY_TESTS = ("rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "p1203", "startup_s", "bitrate_mbps", "ssim_db")
MULTIPLICITY = "holm"
# DRAFT (T3 decision, see PREREG_R14 section 3 and r14/results_power/power_r14.md): the simulator looks pass only if the
# 5-seed-mean unit passes all primary tests after Holm AND, per seed unit, 'direction': every seed has a positive estimate
# (ML better) on every primary test. Alternatives: 'holm' (every seed passes every primary test after its own Holm),
# 'none' (mean unit only).
PER_SEED_RULE = "direction"
# optional extra (comparator, metric) -> (share of |mean|, floor) non-inferiority overrides; empty in the draft
NI_OVERRIDES: dict[tuple[str, str], tuple[float, float]] = {}
HIGHER = {"qoe_lin": True, "bitrate_mbps": True, "ssim_qoe": True, "p1203": True, "p1203_14": True, "p1203_1080": True,
          "ssim_db": True}
# secondary metrics (reported, not decisive): True = higher is better. A secondary that is also a primary test (the
# 'r13'/'sup'/'ni' P.1203 switch) is tested instead and dropped from the secondary report.
SECONDARY = {"ssim_qoe": True, "ssim_var_db": False, "p1203": True, "p1203_14": True, "p1203_1080": True}
N_SEEDS = 5
RP_WINDOWS = 6000
ALPHA = 0.05
CI_LEVEL = 0.95
SEED_DECIDE, SEED_REPORT = 14050, 14051                   # DRAFT (D8): final values are written before the draw
MAX_EXCLUDED: int | None = 30                             # DRAFT (D11): 0.5% of 6000 windows may fail and be excluded
MIN_ANALYSED = 4800                                       # DRAFT: fewest windows analysed after losing whole machines
MACHINES = 50                                             # DRAFT: the owner's layout (windows per machine: 120)
PUSH_EVERY = 3000                                         # DRAFT: must equal the gate's PUSH_EVERY (2 segments of 60 per machine)
LOST_MACHINE_RULE = (
    "DRAFT lost-segment rule (F-statistics-2, F-rp13risk-6; changed after the phase B review H2, 2026-11-03). Every machine "
    "pushes two segments of 60 windows; SEGMENT_DEADLINE_H = (18, 30) hours after the launch line is the time by which "
    "segment 1 and segment 2 of every machine must be on origin/main (set by the gate, outcome-blind). A (machine, segment) "
    "window set that is not on origin/main when its deadline has passed is excluded WHOLE (a pushed segment is never "
    "split); the other segment of that machine is kept. The owner rule (i // 5) % machines gives every machine-segment all "
    "five ML seeds in equal number (12 per seed), so the seeds stay balanced under any such exclusion. The analysed n must "
    "be at least MIN_ANALYSED = 4800 (40 machine-pairs of segments); fewer is no analysis. MAX_EXCLUDED counts failed "
    "windows only. A machine that lost both segments is a lost machine (the old whole-machine rule is the special case). "
    "The rule is registered in advance and applied by the gate; it is an amendment-free rule.")
_DEFAULT = object()


def _p1203_mode(p1203: Any = _DEFAULT) -> Any:
    """None (the owner's family: primary = PRIMARY_METRICS) | 'r13' (claim13's decisive 10-test list; parity tests only).
    Default: the module's PRIMARY_P1203."""
    mode = PRIMARY_P1203 if p1203 is _DEFAULT else p1203
    if mode is None or mode == "r13":
        return mode
    raise ValueError(f"unknown P.1203 switch {mode!r}: None or 'r13' (the 'sup' / ('ni', margin) switches were removed: P.1203 is secondary)")


def test_list(p1203: Any = _DEFAULT) -> tuple[str, ...]:
    """The PRIMARY (decisive) tests per comparator: PRIMARY_METRICS; in the 'r13' parity mode claim13's ten, in its order."""
    if _p1203_mode(p1203) == "r13":
        return SUPERIOR_BASE + ("p1203",) + tuple(NI)
    return PRIMARY_METRICS


def secondary_test_list(p1203: Any = _DEFAULT) -> tuple[str, ...]:
    """The SECONDARY tests per comparator: reported with the same bootstrap, never decisive (none in the 'r13' parity mode)."""
    return () if _p1203_mode(p1203) == "r13" else SECONDARY_TESTS


TESTS = test_list(PRIMARY_P1203)


def comparators() -> tuple[str, ...]:
    """The pool (DRAFT, D2/D3): R13's six + TTP-MPC + the three stall-conservative fixed specs. Ten comparators."""
    return COMPARATORS


def _ni_for(comparator: str | None, m: str, p1203: Any = _DEFAULT) -> tuple[float, float] | None:
    """(share of |comparator mean|, floor) when metric m is a non-inferiority test against this comparator, else None.
    The primary metrics are superiority only (owner, 20:10Z), so no margin applies to them outside the 'r13' parity mode; the
    NI margins apply to the secondary tests (and to the decisive list of the 'r13' parity mode)."""
    if _p1203_mode(p1203) is None and m in PRIMARY_METRICS:
        return None
    if comparator is not None and (comparator, m) in NI_OVERRIDES:
        return NI_OVERRIDES[(comparator, m)]
    if m in NI_STALL and comparator in CONS_COMPARATORS:
        return (0.0, NI_STALL[m])
    return NI.get(m)


def holm(pvalues: dict[Any, float], alpha: float = ALPHA) -> dict[Any, dict[str, Any]]:
    """Holm's step-down procedure over ``pvalues`` {key: one-sided p}: ascending p (ties by key), threshold alpha / (m - rank),
    rank 0-based; the adjusted p is the running maximum of min(1, (m - rank) p) (so adjusted p <= alpha exactly when the test
    is rejected); the procedure stops at the first non-rejection. Returns {key: {"p", "p_holm", "reject", "rank", "threshold"}}."""
    m = len(pvalues)
    order = sorted(pvalues, key=lambda k: (pvalues[k], str(k)))
    out: dict[Any, dict[str, Any]] = {}
    run, alive = 0.0, True
    for rank, k in enumerate(order):
        thr = alpha / (m - rank)
        run = max(run, min(1.0, (m - rank) * pvalues[k]))
        alive = alive and pvalues[k] <= thr
        out[k] = {"p": float(pvalues[k]), "p_holm": float(run), "reject": bool(alive), "rank": rank, "threshold": float(thr)}
    return out


def signflip_p(diff: np.ndarray, cl: list[str], margin: float, seed: int, n: int = BOOT) -> float:
    """Cluster sign-flip randomisation p (statistics-2, a robustness co-report, not decisive): H0 mean(diff) <= -margin.
    The statistic is the sum of the cluster sums of diff + margin; under the boundary of H0 each cluster sum is
    symmetric about 0, so signs are flipped per cluster (``n`` flips, same seed convention as the bootstrap)."""
    ids = sorted(set(cl))
    arr = np.array(cl)
    s = np.array([float((diff[arr == c] + margin).sum()) for c in ids])
    obs = float(s.sum())
    rng = np.random.default_rng(seed)
    ge = 0
    done = 0
    while done < n:
        k = min(2000, n - done)
        eps = rng.integers(0, 2, size=(k, len(ids)), dtype=np.int8).astype(np.float64) * 2.0 - 1.0
        ge += int(np.sum(eps @ s >= obs - 1e-12))
        done += k
    return (1 + ge) / (n + 1)


def one(a: np.ndarray, b: np.ndarray, m: str, cl: list[str], alpha: float, seed: int,
        comparator: str | None = None, p1203: Any = _DEFAULT) -> dict[str, Any]:
    diff = (a - b) if HIGHER.get(m) else (b - a)
    ni = _ni_for(comparator, m, p1203)
    margin = max(ni[0] * abs(b.mean()), ni[1]) if ni else 0.0
    t = clustered_bootstrap(diff, cl, margin, alpha, seed)
    p = t.p_ni if ni else t.p_sup
    return {"test": "NI" if ni else "sup", "diff": float(diff.mean()), "margin": float(margin),
            "ci": [t.ci_low, t.ci_high], "ci_level": 1 - alpha, "p": float(p),
            "p_signflip": signflip_p(diff, cl, margin, seed),
            "pass": bool(p < alpha and diff.mean() > -margin)}


def secondary(a: np.ndarray, b: np.ndarray, m: str, cl: list[str], seed: int) -> dict[str, Any]:
    """A secondary metric: the ML's mean advantage (positive = ML better), its 95% CI and one-sided p."""
    diff = (a - b) if SECONDARY[m] else (b - a)
    t = clustered_bootstrap(diff, cl, 0.0, 0.05, seed)
    return {"diff": float(diff.mean()), "ci": [t.ci_low, t.ci_high], "ci_level": 0.95, "p": float(t.p_sup)}


def _secondary_keys(rows: list[dict[str, Any]], comp: str, p1203: Any = _DEFAULT) -> list[str]:
    """Secondary metrics that are not primary tests and exist in ML and comparator slots of every row."""
    prim = (*test_list(p1203), *secondary_test_list(p1203))
    return [m for m in SECONDARY if m not in prim and all(m in r["m"]["ml"] and m in r["m"][comp] for r in rows)]


def holm_decide(out: dict[str, Any], alpha: float) -> None:
    """Apply Holm over ALL primary (comparator, metric) tests of ``out`` (a ``tests`` result), in place: every primary test gets
    ``p_holm``, ``holm_reject``, ``holm_threshold``, ``pass_unadjusted`` (the old per-test verdict at alpha) and ``pass`` =
    Holm rejection with a positive estimate; each comparator's ``pass`` is recomputed."""
    ps = {(c, m): t["p"] for c, v in out.items() for m, t in v["tests"].items()}
    h = holm(ps, alpha)
    for c, v in out.items():
        for m, t in v["tests"].items():
            x = h[(c, m)]
            t.update({"pass_unadjusted": t["pass"], "p_holm": x["p_holm"], "holm_reject": x["reject"],
                      "holm_threshold": x["threshold"], "pass": bool(x["reject"] and t["diff"] > -t["margin"])})
        v["pass"] = all(t["pass"] for t in v["tests"].values())


def tests(rows: list[dict[str, Any]], seed: int, alpha: float, comparators: tuple[str, ...] = COMPARATORS,
          p1203: Any = _DEFAULT) -> dict[str, Any]:
    """Every test on ``rows`` ({"name", "m": {slot: metrics}}, slots "ml" and the comparators) at level alpha.

    Per comparator: ``tests`` = the PRIMARY tests (qoe_lin, rebuffer_s), decided by Holm over all 2 x len(comparators) of them
    at familywise ``alpha`` (``pass`` is the Holm verdict, ``pass_unadjusted`` the per-test one); ``secondary_tests`` = the
    secondary tests with the same bootstrap at ``alpha`` (their ``pass`` is informative only, never decisive); ``secondary`` =
    CI-only metrics. In the 'r13' parity mode ``tests`` is claim13's list, no Holm, no secondary tests."""
    cl = [recording_of(r["name"]) for r in rows]
    mode = _p1203_mode(p1203)
    out: dict[str, Any] = {}

    def col(slot: str, m: str) -> np.ndarray:
        return np.array([r["m"][slot][m] for r in rows])
    for c in comparators:
        res = {m: one(col("ml", m), col(c, m), m, cl, alpha, seed, c, p1203) for m in test_list(p1203)}
        sec_t = {m: one(col("ml", m), col(c, m), m, cl, alpha, seed, c, p1203) for m in secondary_test_list(p1203)
                 if all(m in r["m"]["ml"] and m in r["m"][c] for r in rows)}
        sec = {m: secondary(col("ml", m), col(c, m), m, cl, seed) for m in _secondary_keys(rows, c, p1203)}
        miss = [m for m in dict.fromkeys((*SECONDARY, *secondary_test_list(p1203))) if m not in test_list(p1203) and m not in sec and m not in sec_t]   # L7
        out[c] = {"tests": res, "pass": all(v["pass"] for v in res.values()), "secondary_tests": sec_t, "secondary": sec,
                  "secondary_missing": miss}
    if mode is None:
        holm_decide(out, alpha)
    return out


def counts(t: dict[str, Any]) -> dict[str, int]:
    """Superiority and non-inferiority counts, separately (statistics-4), over the PRIMARY tests of a ``tests`` result (after
    Holm: the owner's family is superiority only, so ni_of is 0 outside the 'r13' parity mode)."""
    c = {"sup_passed": 0, "sup_of": 0, "ni_passed": 0, "ni_of": 0}
    for v in t.values():
        for x in v["tests"].values():
            k = "sup" if x["test"] == "sup" else "ni"
            c[f"{k}_of"] += 1
            c[f"{k}_passed"] += int(x["pass"])
    return {"passed": c["sup_passed"] + c["ni_passed"], "of": c["sup_of"] + c["ni_of"], **c}


def secondary_counts(t: dict[str, Any]) -> dict[str, Any]:
    """Reported, never decisive: per secondary test, in how many comparators its criterion is met at the unadjusted alpha
    (``pass``: superiority, or non-inferiority at the secondary margin) out of the comparators tested, and the same over all."""
    per: dict[str, list[int]] = {}
    for v in t.values():
        for m, x in v.get("secondary_tests", {}).items():
            e = per.setdefault(m, [0, 0])
            e[0] += int(x["pass"])
            e[1] += 1
    return {"per_test": {m: {"passed": a, "of": b} for m, (a, b) in per.items()},
            "passed": sum(a for a, _ in per.values()), "of": sum(b for _, b in per.values()), "decisive": False}


def exclude_lost(lost: Any, machines: int | None = None, n_windows: int | None = None, n_seeds: int = N_SEEDS,
                 owner: Any = None, push_every: int | None = None) -> dict[str, Any]:
    """LOST_MACHINE_RULE as a function: the windows analysed when the (machine, segment) window sets in ``lost`` (pairs
    ``(k, s)``; segment s = window // push_every) are excluded whole. Raises if a pair is not valid, the seeds become
    unbalanced, or fewer than MIN_ANALYSED windows remain. Returns {"lost": [[k, s], ...], "lost_machines": [machines
    that lost every segment], "kept", "n", "seed_counts"}."""
    machines = MACHINES if machines is None else machines
    n_windows = RP_WINDOWS if n_windows is None else n_windows
    push_every = PUSH_EVERY if push_every is None else push_every
    own = owner or ff.owner14
    n_seg = max(1, n_windows // push_every)
    pairs = sorted({(int(k), int(s)) for k, s in lost})
    if any(not 0 <= k < machines or not 0 <= s < n_seg for k, s in pairs):
        raise ValueError(f"lost (machine, segment) pairs {pairs} are not all in 0..{machines - 1} x 0..{n_seg - 1}")
    dead = set(pairs)
    keep = [i for i in range(n_windows) if (own(i, machines), i // push_every) not in dead]
    seeds = [sum(1 for i in keep if i % n_seeds == s) for s in range(n_seeds)]
    if len(set(seeds)) != 1:
        raise ValueError(f"excluding {pairs} leaves the ML seeds unbalanced: {seeds}")
    if len(keep) < MIN_ANALYSED:
        raise ValueError(f"only {len(keep)} windows would be analysed, fewer than MIN_ANALYSED = {MIN_ANALYSED}")
    whole = [k for k in range(machines) if all((k, s) in dead for s in range(n_seg))]
    return {"lost": [list(p) for p in pairs], "lost_machines": whole, "kept": keep, "n": len(keep), "seed_counts": seeds}


def exclude_lost_machines(lost: list[int] | tuple[int, ...], machines: int | None = None, n_windows: int | None = None,
                          n_seeds: int = N_SEEDS, owner: Any = None) -> dict[str, Any]:
    """The old whole-machine rule (kept as a wrapper): every segment of each machine in ``lost``. Result as
    ``exclude_lost`` with the machines under "lost" (not the pairs)."""
    machines_ = MACHINES if machines is None else machines
    n_windows_ = RP_WINDOWS if n_windows is None else n_windows
    lost_s = sorted(set(int(m) for m in lost))
    if any(not 0 <= m < machines_ for m in lost_s):
        raise ValueError(f"lost machines {lost_s} are not all in 0..{machines_ - 1}")
    n_seg = max(1, n_windows_ // PUSH_EVERY)
    r = exclude_lost([(m, s) for m in lost_s for s in range(n_seg)], machines_, n_windows_, n_seeds, owner)
    return {**r, "lost": lost_s}


def _failed_index(f: Any) -> int:
    return int(f["i"]) if isinstance(f, dict) else int(f)


def failure_table(failed: list[Any]) -> dict[str, Any]:
    """Per-slot failure table from each failed row's ``tries`` ([{attempt, slot, class, err}], from_findings14.
    run_window_with_retry): per slot the number of failed windows it appears in, its failed tries and their classes;
    ``sunk_by`` counts the slot of each window's LAST try. A bare index has no tries ('unknown')."""
    slots: dict[str, dict[str, Any]] = {}
    sunk: dict[str, int] = {}
    unknown = 0
    for f in failed:
        tries = f.get("tries") if isinstance(f, dict) else None
        if not tries:
            unknown += 1
            continue
        for s in {t["slot"] for t in tries}:
            e = slots.setdefault(s, {"windows": 0, "tries": 0, "classes": {}})
            e["windows"] += 1
        for t in tries:
            e = slots.setdefault(t["slot"], {"windows": 0, "tries": 0, "classes": {}})
            e["tries"] += 1
            cls = str(t.get("class", "other"))
            e["classes"][cls] = e["classes"].get(cls, 0) + 1
        last = max(tries, key=lambda t: t.get("attempt", 0))["slot"]
        sunk[last] = sunk.get(last, 0) + 1
    return {"slots": dict(sorted(slots.items())), "sunk_by": dict(sorted(sunk.items())), "no_tries_recorded": unknown}


def _lost_pairs(lost_machines: Any, lost_segments: Any, push_every: int | None = None,
                n_windows: int | None = None) -> list[tuple[int, int]]:
    """Whole lost machines (every segment) and lost (machine, segment) pairs as one sorted list of pairs."""
    n_seg = max(1, (RP_WINDOWS if n_windows is None else n_windows) // (PUSH_EVERY if push_every is None else push_every))
    pairs = {(int(k), s) for k in (lost_machines or ()) for s in range(n_seg)} | {(int(k), int(s)) for k, s in (lost_segments or ())}
    return sorted(pairs)


def _check_accounting(n_rows: int, failed: list[Any], expected: int, lost_machines: Any, lost_segments: Any = (),
                      scored: Any = None) -> list[int]:
    """Counts, and (with ``scored`` = the window indices of the scored rows, L1) the sets: scored and failed are
    disjoint, duplicate-free, inside 0..RP_WINDOWS-1 and together exactly the windows the lost-segment rule keeps."""
    idx = [_failed_index(f) for f in failed]
    pairs = _lost_pairs(lost_machines, lost_segments)
    kept = None
    if pairs:
        r = exclude_lost(pairs)
        kept = set(r["kept"])
        if expected != r["n"]:
            raise ValueError(f"with lost {pairs} the analysed n is {r['n']}, not {expected}")
    elif expected != RP_WINDOWS:
        raise ValueError(f"expected {expected} windows but the registered sample is {RP_WINDOWS} (no lost machines or segments named)")
    if n_rows + len(idx) != expected:
        raise ValueError(f"the analysis needs all {expected} windows: {n_rows} scored + {len(idx)} excluded")
    if len(set(idx)) != len(idx):
        raise ValueError("an excluded window is listed twice")
    if scored is not None:
        sc = [int(i) for i in scored]
        if len(sc) != n_rows:
            raise ValueError(f"{len(sc)} scored indices were given for {n_rows} rows")
        if len(set(sc)) != len(sc):
            raise ValueError("a scored window is listed twice")
        universe = kept if kept is not None else set(range(RP_WINDOWS))
        if set(sc) & set(idx):
            raise ValueError(f"windows {sorted(set(sc) & set(idx))[:5]} are both scored and excluded")
        stray = sorted((set(sc) | set(idx)) - universe)
        if stray:
            raise ValueError(f"windows {stray[:5]} are outside the analysed sample (out of range or in a lost segment)")
        if (set(sc) | set(idx)) != universe:
            raise ValueError(f"the scored and excluded windows are not the analysed sample ({len(set(sc) | set(idx))} of {len(universe)})")
    if idx and MAX_EXCLUDED is None:
        raise ValueError("windows failed but PREREG_R14 D11 (MAX_EXCLUDED) is not set: amend before scoring")
    if MAX_EXCLUDED is not None and len(idx) > MAX_EXCLUDED:
        raise ValueError(f"{len(idx)} excluded windows exceed the registered maximum {MAX_EXCLUDED}")
    return sorted(idx)


def _analyse(rows: list[dict[str, Any]], seed: int, comparators: tuple[str, ...], p1203: Any) -> dict[str, Any]:
    t = tests(rows, seed, ALPHA, comparators, p1203)
    c = counts(t)
    sec = secondary_counts(t)
    return {"n_windows": len(rows), "alpha": ALPHA, "ci_level": CI_LEVEL, "seed": seed, "multiplicity": MULTIPLICITY, **c,
            "decision": "PASS" if c["passed"] == c["of"] else "FAIL", "secondary_summary": sec, "comparators": t}


def final(rows: list[dict[str, Any]], seed: int, expected: int = RP_WINDOWS, failed: Any = (),
          comparators: tuple[str, ...] = COMPARATORS, lost_machines: Any = (), p1203: Any = _DEFAULT,
          lost_segments: Any = (), scored: Any = None) -> dict[str, Any]:
    """The browser claim's one analysis: PASS only if every test passes at ALPHA.

    ``rows`` are the played windows that SUCCEEDED; ``failed`` are the windows that failed after the registered retries
    (an index, or a row {"i", "name", "tries"}; D11: they leave every slot, ML and comparators alike, and are listed with
    a per-slot failure table). ``expected`` = scored + failed; it is RP_WINDOWS unless whole machines ``lost_machines`` or
    (machine, segment) pairs ``lost_segments`` were excluded by LOST_MACHINE_RULE (then it is that rule's n). ``scored``
    (optional) = the window indices of ``rows``: the accounting then checks the sets, not only the counts (L1). Returns superiority and non-inferiority counts
    separately, the secondary P.1203 report under both seeds, and the sign-flip co-report inside every test."""
    failed = list(failed)
    idx = _check_accounting(len(rows), failed, expected, lost_machines, lost_segments, scored)
    res = _analyse(rows, seed, comparators, p1203)
    sec = {}
    for s in (SEED_DECIDE, SEED_REPORT):                           # P.1203 variants: CI under both seeds, no pass/fail
        ts = res["comparators"] if s == seed else tests(rows, s, ALPHA, comparators, p1203)
        sec[str(s)] = {c: {**v["secondary"], **{m: {k: x[k] for k in ("diff", "ci", "ci_level", "p")}
                                                  for m, x in v.get("secondary_tests", {}).items()}} for c, v in ts.items()}
    res.update({"n_excluded": len(idx), "excluded": idx, "failure_table": failure_table(failed),
                "lost_machines": sorted(lost_machines) if lost_machines else [],
                "lost_segments": [list(p) for p in sorted({(int(k), int(s_)) for k, s_ in (lost_segments or ())})],
                "secondary_by_seed": sec})
    return res


def impute_ml_worst(name: str, rows: list[dict[str, Any]]) -> dict[str, Any]:
    """DRAFT (D11 sensitivity, F-statistics-3): a failed window with the ML slot at its worst PLAYED value of every
    metric (``from_findings14.worst_played``) and every comparator slot at its mean over the played windows (neutral, so
    the imputation can only hurt the ML). Replaces the degenerate 1200 s failure-row imputation. A sensitivity only."""
    keys = [m for m in dict.fromkeys((*SUPERIOR, *NI, *SECONDARY)) if all(m in r["m"]["ml"] for r in rows)]
    ml = {m: ff.worst_played([r["m"]["ml"][m] for r in rows], HIGHER.get(m, SECONDARY.get(m, False))) for m in keys}
    comps = {c: {m: float(np.mean([r["m"][c][m] for r in rows])) for m in keys if m in rows[0]["m"][c]}
             for c in rows[0]["m"] if c != "ml"}
    return {"name": name, "m": {"ml": ml, **comps}, "imputed": True}


def tipping_point(rows: list[dict[str, Any]], seed: int, comparators: tuple[str, ...] = COMPARATORS,
                  max_k: int | None = None, p1203: Any = _DEFAULT) -> dict[str, Any]:
    """For each primary test that passes on ``rows``: the smallest number k of ML-worst-played windows (added, each in a
    recording of its own) at which the test no longer passes; None if it still passes at ``max_k`` (default
    MAX_EXCLUDED). "Passes" is the Holm decision over all primary tests re-run at each k (``verdicts``, cached per k:
    at most max_k + 1 families of bootstraps), bisection (monotone) over k."""
    kmax = MAX_EXCLUDED if max_k is None else max_k
    if not kmax:
        raise ValueError("tipping_point needs max_k >= 1 (MAX_EXCLUDED is unset)")
    base = tests(rows, seed, ALPHA, comparators, p1203)
    extra = [impute_ml_worst(f"imputed{j}#w0", rows) for j in range(kmax)]

    cache: dict[int, dict[tuple[str, str], bool]] = {}

    def verdicts(k: int) -> dict[tuple[str, str], bool]:
        """Pass/fail of every primary test with the first k imputations added: the SAME decision as ``tests`` (Holm over all
        primary tests re-run at this k; bootstrap p only, no secondary tests and no sign-flip, so it is cheap)."""
        if k not in cache:
            rr = rows + extra[:k]
            cl = [recording_of(r["name"]) for r in rr]
            res, ps = {}, {}
            for c in comparators:
                for m in test_list(p1203):
                    a_, b_ = np.array([r["m"]["ml"][m] for r in rr]), np.array([r["m"][c][m] for r in rr])
                    diff = (a_ - b_) if HIGHER.get(m) else (b_ - a_)
                    ni = _ni_for(c, m, p1203)
                    margin = max(ni[0] * abs(b_.mean()), ni[1]) if ni else 0.0
                    t = clustered_bootstrap(diff, cl, margin, ALPHA, seed)
                    ps[(c, m)] = t.p_ni if ni else t.p_sup
                    res[(c, m)] = bool(diff.mean() > -margin)
            if _p1203_mode(p1203) is None:
                h = holm(ps, ALPHA)
                cache[k] = {key: bool(h[key]["reject"] and res[key]) for key in ps}
            else:
                cache[k] = {key: bool(ps[key] < ALPHA and res[key]) for key in ps}
        return cache[k]

    def passes(c: str, m: str, k: int) -> bool:
        return verdicts(k)[(c, m)]
    out: dict[str, Any] = {"seed": seed, "max_k": kmax, "tests": {}}
    for c in comparators:
        for m, v in base[c]["tests"].items():
            if not v["pass"]:
                k: Any = "fails at k=0"
            elif passes(c, m, kmax):
                k = None
            else:
                k = ff.tipping_k(lambda kk, c=c, m=m: passes(c, m, kk), kmax)
            out["tests"][f"{c}|{m}"] = k
    flips = {k: v for k, v in out["tests"].items() if isinstance(v, int)}
    out["fewest"] = min(flips.items(), key=lambda kv: kv[1]) if flips else None
    out["robust_to_max_k"] = all(v is None for v in out["tests"].values())
    return out


def final_sensitivity(rows: list[dict[str, Any]], failed_names: list[str], seed: int,
                      comparators: tuple[str, ...] = COMPARATORS, p1203: Any = _DEFAULT) -> dict[str, Any]:
    """Reported next to ``final`` (never decisive): (a) the same analysis with every failed window imputed ML-worst-played,
    (b) the tipping point (how many such imputations flip each primary test, up to MAX_EXCLUDED)."""
    all_rows = rows + [impute_ml_worst(n, rows) for n in failed_names]
    return {"imputed": _analyse(all_rows, seed, comparators, p1203) | {"n_imputed": len(failed_names)},
            "tipping_point": tipping_point(rows, seed, comparators, p1203=p1203)}


def power_table(dev: dict[str, Any], set_name: str | None = None, arms: list[str] | None = None,
                ns: tuple[int, ...] = (4900, 6000, 12000), alpha: float = ALPHA, metrics: tuple[str, ...] | None = None,
                holm_m: int | None = None) -> dict[str, Any]:
    """Plug-in power (F-statistics-6) from a development score ({"n_windows", "sets": {set: {arm: {metric: {"diff", "p",
    "pass"}}}}}, pipeline/r14/results_from_findings/full/score.json). Per test: z0 = Phi^-1(1 - p) at the development n0
    (a p at the bootstrap floor 1/(BOOT+1) is censored: z0 is a lower bound, flagged '>='), z_n = z0 sqrt(n / n0), power
    = Phi(z_n - z_alpha). The point estimate is treated as the truth; joint power is bounded below by 1 - sum(1 - power)
    (no independence assumed). Output {"rows": [...], "md": str} for the PREREG writer to paste; descriptive only.

    ``metrics`` restricts the rows (e.g. ``PRIMARY_METRICS``); ``holm_m`` = the number of primary tests: the level is then
    alpha / holm_m, Holm's smallest threshold (the worst case for any one test). The full analysis (browser shrinkage, the
    recording-clustered covariance, the Holm Monte Carlo) is pipeline/r14/power14.py, which reads the D3 window rows."""
    from scipy.stats import norm
    n0 = int(dev["n_windows"])
    alpha = alpha / holm_m if holm_m else alpha
    za = float(norm.isf(alpha))
    floor = 1.0 / (BOOT + 1)
    sets = dev["sets"]
    sname = set_name or next(iter(sets))
    data = sets[sname]
    rows_out = []
    for arm in (arms or list(data)):
        for m, v in data[arm].items():
            if metrics is not None and m not in metrics:
                continue
            p = min(max(float(v["p"]), 1e-12), 1 - 1e-12)
            z0 = float(norm.isf(p))
            cens = p <= floor * 1.0000001
            rows_out.append({"arm": arm, "metric": m, "diff": float(v["diff"]), "p": float(v["p"]), "censored": cens,
                             "power": {str(n): float(norm.cdf(z0 * np.sqrt(n / n0) - za)) for n in ns}})
    lines = [f"Plug-in power from {sname} at n0 = {n0} windows (one-sided alpha {alpha}); '>=' = p at the bootstrap floor",
             "| arm | metric | diff | p | " + " | ".join(f"n={n}" for n in ns) + " |",
             "|---|---|---|---|" + "---|" * len(ns)]
    for r in rows_out:
        pw = " | ".join(("&ge; " if r["censored"] else "") + f"{r['power'][str(n)]:.3f}" for n in ns)
        lines.append(f"| {r['arm']} | {r['metric']} | {r['diff']:+.4f} | {format_p(r['p'])} | {pw} |")
    joint = {str(n): max(0.0, 1 - sum(1 - r["power"][str(n)] for r in rows_out)) for n in ns}
    lines.append("joint power, lower bound 1 - sum(1 - power): " + ", ".join(f"n={n}: {joint[str(n)]:.3f}" for n in ns))
    return {"n0": n0, "rows": rows_out, "joint_lower_bound": joint, "md": "\n".join(lines)}


def sim_target(rows: list[dict[str, Any]], ml: list[str], comps: dict[str, str], seed: int, alpha: float = 0.05,
               per_seed_rule: str | None = None) -> dict[str, Any]:
    """The simulator claim: units "mean" (5-seed mean) and s0..s4, each against each comparator.

    ``ml``: the five seed labels in order; ``comps``: {comparator: its row label}. Per unit, the PRIMARY tests (qoe_lin,
    rebuffer_s; superiority) of every comparator are decided by Holm at familywise ``alpha`` over all 2 x len(comps) of them
    (``unit['pass']``); ``unit['direction']`` = every primary estimate in the unit is positive (ML better). The secondary tests
    are computed with the same bootstrap and reported, never decisive. The look PASSES (``PASS``) iff the 5-seed-mean unit
    passes Holm AND the per-seed rule holds (``per_seed_rule``, default ``PER_SEED_RULE``): 'direction' = every seed unit
    has ``direction``; 'holm' = every seed unit has ``pass``; 'none' = no seed condition."""
    if len(ml) != N_SEEDS:
        raise SystemExit(f"the ML needs {N_SEEDS} seeds")
    rule = PER_SEED_RULE if per_seed_rule is None else per_seed_rule
    if rule not in ("direction", "holm", "none"):
        raise ValueError(f"unknown per-seed rule {rule!r}: 'direction', 'holm' or 'none'")
    cl = [recording_of(r["name"]) for r in rows]

    def col(lab: str, m: str) -> np.ndarray:
        return np.array([r["m"][lab][m] for r in rows])
    units = {"mean": ml} | {f"s{k}": [ml[k]] for k in range(N_SEEDS)}
    out: dict[str, Any] = {"n_windows": len(rows), "units": {}, "per_seed_rule": rule, "multiplicity": MULTIPLICITY}
    for u, labs in units.items():
        res: dict[str, Any] = {}
        for c, lab in comps.items():
            a_ = {m: np.mean([col(x, m) for x in labs], axis=0) for m in dict.fromkeys((*TESTS, *SECONDARY_TESTS, *SECONDARY))
                  if all(m in r["m"][x] for r in rows for x in labs)}
            t = {m: one(a_[m], col(lab, m), m, cl, alpha, seed, c) for m in TESTS}
            st = {m: one(a_[m], col(lab, m), m, cl, alpha, seed, c) for m in SECONDARY_TESTS
                  if m in a_ and all(m in r["m"][lab] for r in rows)}
            sec = {m: secondary(a_[m], col(lab, m), m, cl, seed) for m in SECONDARY
                   if m in a_ and m not in TESTS and m not in SECONDARY_TESTS and all(m in r["m"][lab] for r in rows)}
            res[c] = {"tests": t, "pass": all(v["pass"] for v in t.values()), "secondary_tests": st, "secondary": sec}
        holm_decide(res, alpha)
        out["units"][u] = {"comparators": res, "pass": all(v["pass"] for v in res.values()),
                           "direction": all(x["diff"] > 0 for v in res.values() for x in v["tests"].values()),
                           "secondary_summary": secondary_counts(res)}
    labs_all = [*ml, *comps.values()]
    out["secondary_missing"] = [m for m in dict.fromkeys((*SECONDARY_TESTS, *SECONDARY))
                                if m not in TESTS and not all(m in r["m"][x] for r in rows for x in labs_all)]   # L6: never dropped silently
    out["passed"] = sum(v["pass"] for u in out["units"].values() for c in u["comparators"].values() for v in c["tests"].values())
    out["of"] = len(units) * len(comps) * len(TESTS)
    out["mean_pass"] = out["units"]["mean"]["pass"]
    seeds = [out["units"][f"s{k}"] for k in range(N_SEEDS)]
    out["seeds_ok"] = True if rule == "none" else all(u["direction" if rule == "direction" else "pass"] for u in seeds)
    out["PASS"] = bool(out["mean_pass"] and out["seeds_ok"])
    return out


def format_p(p: float) -> str:
    """A bootstrap p with its resolution (statistics-5): at the floor it is 'p < 1/(BOOT+1)', not 'p = 0.0001'."""
    return ff.fmt_p(p, BOOT)


def report_lines(res: dict[str, Any]) -> list[str]:
    """One line per test of a ``final`` result: comparator, test, difference, 95% CI, margin, bootstrap p with its resolution,
    the sign-flip co-report p, and the verdict. PRIMARY tests also show the Holm-adjusted p and carry pass/FAIL; SECONDARY tests
    (``secondary_tests``) are marked 'secondary' and never carry pass/FAIL."""
    out = []
    lvl = f"{res.get('ci_level', CI_LEVEL):.0%}"
    for c, v in res["comparators"].items():
        for m, t in v["tests"].items():
            adj = f" Holm-adjusted p {t['p_holm']:.4f}" if "p_holm" in t else ""
            out.append(f"{c:18s} {m:16s} {t['test']:3s} diff {t['diff']:+.4f} {lvl} CI [{t['ci'][0]:+.4f}, {t['ci'][1]:+.4f}] "
                       f"margin {t['margin']:.4f} {format_p(t['p'])}{adj} (sign-flip p {t.get('p_signflip', float('nan')):.5f}) "
                       f"{'pass' if t['pass'] else 'FAIL'}")
        for m, t in v.get("secondary_tests", {}).items():
            out.append(f"{c:18s} {m:16s} {t['test']:3s} diff {t['diff']:+.4f} {lvl} CI [{t['ci'][0]:+.4f}, {t['ci'][1]:+.4f}] "
                       f"margin {t['margin']:.4f} {format_p(t['p'])} (sign-flip p {t.get('p_signflip', float('nan')):.5f}) "
                       f"secondary: criterion {'met' if t['pass'] else 'not met'} at the unadjusted alpha")
    return out


# ------------------------------------------------------------------------------------------------- self-test
def synthetic(n: int, comps: tuple[str, ...], seed: int = 3, ml_edge: float = 1.0) -> list[dict[str, Any]]:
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
    """The quick checks (the full suite is pipeline/test_claim14.py): parity with claim13, the pool, the NI stall tests,
    split counts, MAX_EXCLUDED, the tipping point, sign-flip, lost machines."""
    import claim13
    fails = 0

    def check(name: str, got: object, want: object) -> None:
        nonlocal fails
        ok = got == want
        fails += not ok
        print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": got {got!r} expected {want!r}"))

    def strip(t: dict[str, Any]) -> dict[str, Any]:       # claim13's numbers: drop what claim14 adds
        return {c: {"tests": {m: {k: v for k, v in x.items() if k not in ("p_signflip", "ci_level")}
                              for m, x in d["tests"].items()}, "pass": d["pass"],
                    "secondary": {m: {k: v for k, v in x.items() if k != "ci_level"} for m, x in d["secondary"].items()}}
                for c, d in t.items()}
    comps = COMPARATORS_R13[:3]
    rows = synthetic(150, comps)
    check("tests(p1203='r13') equals claim13.tests() on the same rows and seed",
          strip(tests(rows, 99, ALPHA, comps, p1203="r13")) == claim13.tests(rows, 99, ALPHA, comps), True)
    check("the R14 seeds differ from R13's", (SEED_DECIDE, SEED_REPORT) != (claim13.SEED_DECIDE, claim13.SEED_REPORT), True)
    check("pool: ten comparators, R13's six first", (len(comparators()), comparators()[:6] == claim13.COMPARATORS), (10, True))
    check("CONS_COMPARATORS equals from_findings14.CONS_ROSTER", CONS_COMPARATORS, tuple(ff.CONS_ROSTER))
    check("conservative specs match their labels", ff.conservative_consistent(), [])
    check("primary family: qoe_lin + rebuffer_s, P.1203 secondary", (PRIMARY_P1203, TESTS, "p1203" in SECONDARY_TESTS),
          (None, ("qoe_lin", "rebuffer_s"), True))
    allc = comparators()
    big = synthetic(150, allc)
    res = _final_n(big, 150, SEED_DECIDE, allc)
    check("20 primary tests, all superiority, all pass after Holm",
          (res["sup_passed"], res["sup_of"], res["ni_of"], res["passed"], res["of"], res["decision"]), (20, 20, 0, 20, 20, "PASS"))
    check("Holm: adjusted p is the running maximum", holm({"a": 0.001, "b": 0.02, "c": 0.04})["b"]["p_holm"], 0.04)
    bad = synthetic(150, allc)
    for r in bad:
        r["m"]["cons_mpc_h8"]["rebuffer_s"] = r["m"]["ml"]["rebuffer_s"] - 0.1     # the ML loses on rebuffer time
    rb = _final_n(bad, 150, SEED_DECIDE, allc)
    failing = sorted((c, m) for c, v in rb["comparators"].items() for m, t in v["tests"].items() if not t["pass"])
    check("a rebuffer_s regression vs cons_mpc_h8 fails that primary test only", failing, [("cons_mpc_h8", "rebuffer_s")])
    check("... and rebuffer_s is a superiority test there", rb["comparators"]["cons_mpc_h8"]["tests"]["rebuffer_s"]["test"], "sup")
    for r in big:                            # a secondary metric where the ML loses never decides
        r["m"]["ml"]["stall_count"] += 5.0
    rs = _final_n(big, 150, SEED_DECIDE, allc)
    check("a secondary loss does not change the verdict", (rs["decision"], rs["secondary_summary"]["per_test"]["stall_count"]["passed"]), ("PASS", 0))
    t1 = rb["comparators"]["fugu"]["tests"]["qoe_lin"]
    check("sign-flip p is in [0,1] and agrees in direction on a clear win", (0 <= t1["p_signflip"] <= 1, t1["p_signflip"] < 0.05, t1["p"] < 0.05), (True, True, True))
    check("a missing window is refused", "the analysis needs all 150 windows" in _raises(lambda: _final_n(big[:-2], 150, SEED_DECIDE, allc)), True)
    global MAX_EXCLUDED
    old = MAX_EXCLUDED
    MAX_EXCLUDED = 3
    try:
        fl = [{"i": 7, "name": "rec1#w2", "tries": [{"attempt": 0, "slot": "ml", "class": "timeout"}, {"attempt": 1, "slot": "bba", "class": "init_fetch"}]}, 9]
        check("4 exclusions exceed MAX_EXCLUDED=3", "4 excluded windows exceed" in _raises(lambda: _with_failed(big[:-4], 150, [1, 2, 3, 4], allc)), True)
        okr = _with_failed(big[:-2], 150, fl, ("fugu", "bba"))
        check("2 failed windows: excluded, listed, per-slot table", (okr["n_windows"], okr["excluded"], okr["failure_table"]["slots"]["bba"]["classes"], okr["failure_table"]["sunk_by"], okr["failure_table"]["no_tries_recorded"]), (148, [7, 9], {"init_fetch": 1}, {"bba": 1}, 1))
    finally:
        MAX_EXCLUDED = old
    tp = tipping_point(synthetic(150, ("bba",)), SEED_DECIDE, ("bba",), max_k=30)
    kq = tp["tests"]["bba|qoe_lin"]
    check("tipping point: bba qoe_lin flips at some k in 1..30", isinstance(kq, int) and 1 <= kq <= 30, True)
    lm = exclude_lost_machines([3, 17])
    check("lost machines 3 and 17: 5760 windows, seeds balanced", (lm["n"], len(set(lm["seed_counts"]))), (5760, 1))
    check("losing 11 machines (< MIN_ANALYSED) is refused", "fewer than MIN_ANALYSED" in _raises(lambda: exclude_lost_machines(list(range(11)))), True)
    ls = exclude_lost([(7, 1)])
    check("one lost segment: 5940 windows, seeds balanced, machine 7's segment 1 kept", (ls["n"], len(set(ls["seed_counts"])), ls["lost_machines"]), (5940, 1, []))
    check("the old whole-machine name is a wrapper", exclude_lost_machines([3, 17])["n"], 5760)
    check("format_p at the floor", format_p(1.0 / (BOOT + 1)), "p < 0.00010")
    print("claim14 self-test OK" if not fails else f"claim14 self-test FAILED: {fails}")
    return 1 if fails else 0


def _raises(fn: Any) -> str:
    try:
        fn()
    except ValueError as e:
        return str(e)
    return "no error"


def _with_failed(rows: list[dict[str, Any]], n: int, failed: list[Any], comps: tuple[str, ...]) -> dict[str, Any]:
    global RP_WINDOWS
    old, RP_WINDOWS = RP_WINDOWS, n
    try:
        return final(rows, SEED_DECIDE, expected=n, failed=failed, comparators=comps)
    finally:
        RP_WINDOWS = old


def _final_n(rows: list[dict[str, Any]], n: int, seed: int, comps: tuple[str, ...]) -> dict[str, Any]:
    """``final`` on a small synthetic sample (tests only): the registered sample size is patched for the call."""
    global RP_WINDOWS
    old, RP_WINDOWS = RP_WINDOWS, n
    try:
        return final(rows, seed, expected=n, comparators=comps)
    finally:
        RP_WINDOWS = old


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    print(__doc__)
