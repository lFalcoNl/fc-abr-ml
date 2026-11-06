#!/usr/bin/env python3
"""R14 single-look analysis (PREREG_R14_REALWORLD.md section 5). The same code judges the dev gate and the final look.

    python pipeline/r14/w4/analysis14.py ROWS.jsonl [--seed 14050] [--out result.json] [--md result.md]
    python pipeline/r14/w4/analysis14.py --selftest

Input (JSONL, one object per line), either form:
  window row: {"i": 17, "name": "<recording>#<k>", "arms": {"ml": SCORE, "dashjs_throughput": SCORE, ...}}
  arm row:    {"i": 17, "name": "<recording>#<k>", "arm": "ml", "score": SCORE}
SCORE is the dict returned by pipeline/r14/metrics/score_session.score() (branch claude/r14-w2, ab26f35): it holds
"primary" = {yin_qoe_bitrate, rebuffer_ratio, vmaf_mean} and the secondary metrics as top-level keys. The cluster
(recording) of a window is row["recording"] if given, else name.split("#")[0] (common.recording_of). An optional
row["regime"] (network regime label) adds a per-regime secondary table. ML seeds (DECISIONS 02:45Z): if the ML arm is
given as seeds "ml_s0".."ml_s4" and no "ml" arm exists, the ML score of window i is seed i mod 5 (ml_seed_rule "imod",
the only rule used for the tests and the gate); giving both "ml" and "ml_sK" for one window is an error. The mean over
seeds is computed only as a descriptive table behind --seed-mean-descriptive. Comparator replicates "<arm>_rK" (if any)
are used only by the worst-case sensitivity.

Primary (the claim), AMENDED by DECISIONS 2026-11-04 04:50Z (Decision 2; supersedes "12 superiority tests"): 12
one-sided tests on the POOLED 50/50 sample (strata are reported, never gating), on the paired per-window difference
oriented so that positive = ML better (rebuffer ratio: comparator minus ML):
  - Yin QoE superiority vs each of the 4 comparators (4 tests), mean VMAF superiority vs each of the 4 (4 tests);
  - rebuffer ratio superiority (ML lower) vs fugu and dashjs_throughput (2 tests);
  - rebuffer ratio NON-INFERIORITY vs dashjs_bola and robustmpc with margin delta = 0.001 (0.1 s stall per 100 s of
    video): H0: mean(ML - comp) >= 0.001, H1: mean(ML - comp) < 0.001 (2 tests).
  AMENDED by DECISIONS 2026-11-04 14:35Z: mean VMAF vs fugu is NON-INFERIORITY with margin delta = 1.0 VMAF point.
  SUPERSEDED by DECISIONS 2026-11-04 14:50Z (owner brief pipeline/r14/W3_BRIEF_SUPERIORITY.md): ALL 12 primaries are
  SUPERIORITY tests (no NI margins), Holm over the 12; the earlier NI family is kept as ni_family() for reference and
  for the self-tests of the NI machinery only.
  AMENDED by DECISIONS 2026-11-05 14:10Z (owner; before any confirmatory data was read): the registered primary family
  is 10 one-sided SUPERIORITY tests, Holm over the 10: Yin QoE vs all 4 comparators; rebuffer ratio vs
  dashjs_throughput, robustmpc, fugu; mean VMAF vs dashjs_throughput, dashjs_bola, robustmpc. default_tests() returns
  these 10 (full_family() keeps the 14:50Z 12). The two cells the ML does not win on development data
  (EXCLUDED_CELLS: fugu:vmaf_mean, dashjs_bola:rebuffer_ratio) are reported descriptively with the same estimator,
  outside Holm (out["excluded_cells"]; p_holm / reject are None there). The freeze bar (z >= 4 on SEL/CONF, 2.5 in the
  browser re-check) applies to the 10.
Test family = TESTS (default; a list of dicts {"comparator", "metric", "type": "sup"|"ni", "margin"}; analyse(...,
tests=...) takes another one, margin 0 for "sup"). Statistic: the mean advantage a; recording-clustered paired
bootstrap (clusters resampled with replacement, B = 10000, numpy default_rng(seed)); superiority:
p = (1 + #{bootstrap means <= 0}) / (B + 1); non-inferiority: the same bootstrap distribution shifted by the margin,
p = (1 + #{bootstrap means + margin <= 0}) / (B + 1) (H0: a <= -margin); Holm step-down over all p-values of the family together
(10 since 14:10Z) at family-wise alpha 0.05. Each result row carries "type", "margin", "ci95" (two-sided, of the advantage) and
"lower95_one_sided" (5th percentile of the bootstrap advantage; NI passes at 0.05 unadjusted iff lower95 + margin > 0).
The registered test of a cell never changes after results (superiority of rebuffer vs bola / robustmpc is reportable
only descriptively, as the CI in the secondary block). Strata are reported in "strata_primary" (descriptive).
Every window must have all 5 arms with all 3 primary metrics (paired design); otherwise the analysis refuses unless
allow_incomplete=True, which drops such windows and reports how many (the prereg states which rule applies).

Drops: every dropped window is counted per arm and cause (missing arm, missing ML seed i mod 5, missing primary metric).

Secondary (reported, not part of the claim): for every secondary metric and arm the mean with a two-sided 95%
cluster-bootstrap CI, and the ML-minus-comparator difference (ML-better orientation) with its 95% CI; across-window
tails (p90/p99/max stall time, p90/p99/max startup) per arm with 95% CIs, and paired tail differences; per-regime
differences on every metric with 95% CIs. A secondary metric that is missing (NaN) for every window and arm is a hard
failure (a scorer or wiring fault), unless named in allow_missing_secondary.

Gate (dev gate, DECISIONS 22:35Z as worded 02:45Z; reported in the final look too): passes when all primary tests of the
registered family (10 since 14:10Z; see above) are rejected AND no comparator is significantly better than the ML (one-sided 0.05, same paired cluster bootstrap:
p_comp = (1 + #{bootstrap mean advantage >= 0}) / (B + 1) <= 0.05) on any secondary metric, on any metric within any
network regime, or on the p90/p99 tails of stall time and startup (CI-based: the one-sided 95% upper bound, i.e. the
95th percentile of the bootstrap distribution of the paired tail advantage comparator_q - ML_q, is below 0).
AMENDED by audit R3 A1 (DECISIONS 2026-11-05 14:34Z): the EXCLUDED_CELLS are skipped in every scan of the gate (pooled,
regime x metric, tails) and reported descriptively (gate["excluded_cells_descriptive"]); the output is split into
primary_all_rejected (all 10 Holm-rejected) and secondary_ok (no comparator significantly better after Holm on the
secondary / regime / tail family); gate_holds = both (gate["pass"] is kept and equals gate_holds). PREREG section 7
"the gate holds" means gate_holds. A3: every primary and excluded-cell row carries boot_sd (SD of the bootstrap means)
and z = advantage / boot_sd.
AMENDED by DECISIONS 2026-11-05 14:54Z (coordinator, consistent with the owner 14:10Z narrowing): EXCLUDED_SECONDARY,
the secondary / regime / tail cells measuring the same dimension as the excluded primaries (vs fugu: vmaf_p5,
worst_segment_vmaf, delivered_bitrate_kbps, worst_segment_bitrate_kbps, ssim_db_mean, p1203_o46, yin_qoe_vmaf; vs
dashjs_bola: stall_count, stall_duration_s, worst_stall_s, stall_duration_s p90/p99), are skipped by gate() the same way
and listed in gate["excluded_cells_descriptive"]; ssim_db_abs_change stays in the gate vs every comparator.
AMENDED by DECISIONS 2026-11-05 18:12Z (owner, "smoothness in the gate = real switching"; decided before any
confirmatory data, disclosed): ssim_db_abs_change mostly measures which rungs are played (W3 Stage 0, claude/r14-w3
138f64b5: the ML - Fugu gap is entirely the rung-mix part). The gate's smoothness cell is ssim_db_switch_part (lower
better): per session, mean |dSSIM dB| between consecutive played segments minus the same-rung content variation, i.e.
(1/(n-1)) * sum of |s_i - s_(i-1)| over consecutive played pairs whose rung differs (score_session.ssim_db_split, the
W3 stage0.py split(); switch + rung-mix part = ssim_db_abs_change exactly). switch_count and switch_magnitude_rungs
were already gate cells. ssim_db_abs_change stays in SECONDARY (reported vs every comparator, pooled and per regime)
but is outside the gate (DESCRIPTIVE_SECONDARY: its cells are listed in gate["excluded_cells_descriptive"]).
AMENDED by DECISIONS 2026-11-06 02:01Z (owner, "picture quality over data use"; decided on development data only, before
any confirmatory data, disclosed; reverses the 01:08Z choice to price total data): total_bytes vs every comparator is
DESCRIPTIVE_SECONDARY too (reported pooled and per regime, outside the gate in every scan; it is the cost of playing
higher quality). redownload_bytes (avoidable waste) stays a gate cell vs every comparator.

Worst-case sensitivity (descriptive): the primary tests again with, per window and metric, the ML's worst seed and each
comparator's best replicate (only differs from the main analysis when seeds / replicates are present).

DECISIONS 2026-11-04 17:20Z (hostile panel, items 4-7, 9, 10), all implemented here:
  - item 5: SECONDARY holds redownload_bytes and total_bytes; the family label is the 14:50Z all-superiority family.
  - item 6: SSIM dB mean, mean |dSSIM dB| and Puffer's own objective are secondaries; the registered Yin-weight
    sensitivity ("yin_weight_sensitivity": Yin Sec. 7 presets incl. mu = mu_s = 6000, and the delivered-bytes q) re-runs
    the 4 Yin tests per preset, descriptive, outside the Holm family.
  - item 7: the main table ("main_table") shows per primary test the pooled (claim population = the enriched 50/50
    sample) advantage, the slow and normal strata and the natural-mix estimate, each with a 95% CI, and interpretive
    smallest-effect-of-interest labels (SESOI): VMAF 2 points (about 6 points = 1 JND), rebuffer as stall seconds per
    hour, Yin as % of the comparator's mean. The labels never change a test.
  - item 4: the gate is the ML's pre-freeze acceptance gate, not part of the claim (the full table is reported).
  - item 9 / item 3: descriptive arms ("dashjs_dynamic") and the fastSwitch-off replicate (analyse_descriptive) are
    reported with CIs and unadjusted one-sided p, outside the Holm family.
  - item 10: with frozen_n (the final look) the analysis refuses unless the input holds exactly windows 0..N-1; a
    window may lack arms only if each missing session is recorded as failed after 3 attempts (row "failed_sessions":
    {arm: {"attempts": 3, "cause": ...}}); any other gap is an incomplete run, which is void. allow_incomplete is refused
    in that mode.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any, Iterable

import numpy as np

ARMS = ("ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
ML = "ml"
COMPARATORS = ARMS[1:]
PRIMARY = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")
SECONDARY = ("p1203_o46", "stall_count", "stall_duration_s", "startup_time_s", "delivered_bitrate_kbps",
             "switch_count", "switch_magnitude_rungs", "switch_magnitude_kbps", "yin_qoe_vmaf", "worst_stall_s",
             "worst_segment_vmaf", "vmaf_p5", "worst_segment_bitrate_kbps", "worst_switch_step_rungs",
             # DECISIONS 17:20Z item 5 (registered in PREREG section 5, was missing here) and item 6
             "redownload_bytes", "total_bytes", "ssim_db_mean", "ssim_db_abs_change", "puffer_objective",
             # DECISIONS 2026-11-05 18:12Z (owner): the gate's smoothness cell (switching part of |dSSIM dB|)
             "ssim_db_switch_part")
# DECISIONS 2026-11-05 18:12Z (owner): reported vs every comparator, never a gate cell (mostly rung mix, not switching).
# DECISIONS 2026-11-06 02:01Z (owner, "picture quality over data use"): total_bytes likewise (the cost of playing higher
# quality); redownload_bytes (avoidable waste) stays a gate cell vs every comparator.
DESCRIPTIVE_SECONDARY = ("ssim_db_abs_change", "total_bytes")
# DECISIONS 17:20Z item 6: registered Yin-weight sensitivity (score_session keys; Yin et al. 2015 Sec. 7 presets).
YIN_SENSITIVITY = {"yin_qoe_bitrate": "balanced (lambda 1, mu = mu_s = 3000; the primary)",
                   "yin_qoe_bitrate_avoid_instability": "avoid instability (lambda 3, mu = mu_s = 3000)",
                   "yin_qoe_bitrate_avoid_rebuffering": "avoid rebuffering (lambda 1, mu = mu_s = 6000)",
                   "yin_qoe_bitrate_delivered": "balanced weights, q = delivered bytes rate (pre-17:20Z form)"}
LOWER_BETTER = frozenset({"rebuffer_ratio", "stall_count", "stall_duration_s", "startup_time_s", "switch_count",
                          "switch_magnitude_rungs", "switch_magnitude_kbps", "worst_stall_s",
                          "worst_switch_step_rungs", "redownload_bytes", "total_bytes", "ssim_db_abs_change",
                          "ssim_db_switch_part"})
FAMILY = ("DECISIONS 2026-11-05 14:10Z: 10 one-sided SUPERIORITY tests (Yin QoE vs all 4; rebuffer ratio vs "
          "dashjs_throughput, robustmpc, fugu; mean VMAF vs dashjs_throughput, dashjs_bola, robustmpc), pooled enriched "
          "50/50 sample, Holm over the 10, no margins; fugu:vmaf_mean and dashjs_bola:rebuffer_ratio are reported "
          "descriptively (outside Holm). Narrowed from the 14:50Z 12-test family before any confirmatory data was read.")
# DECISIONS 2026-11-05 14:10Z (owner): the two cells the ML does not win on development data leave the registered family;
# they are reported with the same estimator, outside Holm, in out["excluded_cells"].
EXCLUDED_CELLS = frozenset({("fugu", "vmaf_mean"), ("dashjs_bola", "rebuffer_ratio")})
# DECISIONS 2026-11-05 14:54Z (coordinator, consistent with the owner 14:10Z narrowing): gate cells that measure the
# same dimension as the 2 excluded primary cells (fugu: picture-quality level; dashjs_bola: stalling) are skipped by
# gate() in every scan (pooled, regime x metric, tails) and listed descriptively; ssim_db_abs_change (switch smoothness,
# a different dimension) stays in the gate vs every comparator (SUPERSEDED 18:12Z: replaced by ssim_db_switch_part). stall_duration_s_max is not a GATE_TAILS cell (listed
# for completeness).
EXCLUDED_SECONDARY = frozenset(
    {("fugu", m) for m in ("vmaf_p5", "worst_segment_vmaf", "delivered_bitrate_kbps", "worst_segment_bitrate_kbps",
                           "ssim_db_mean", "p1203_o46", "yin_qoe_vmaf")}
    | {("dashjs_bola", m) for m in ("stall_count", "stall_duration_s", "worst_stall_s", "stall_duration_s_p90",
                                    "stall_duration_s_p99", "stall_duration_s_max")})
# DECISIONS 2026-11-05 18:12Z (owner): ssim_db_abs_change leaves the gate vs every comparator (descriptive only); the
# gate's smoothness cell is ssim_db_switch_part.
# DECISIONS 2026-11-06 02:01Z (owner): total_bytes leaves the gate vs every comparator too (descriptive only).
EXCLUDED_DESCRIPTIVE = frozenset((c, m) for c in COMPARATORS for m in DESCRIPTIVE_SECONDARY)
GATE_EXCLUDED = EXCLUDED_CELLS | EXCLUDED_SECONDARY | EXCLUDED_DESCRIPTIVE
# DECISIONS 17:20Z item 7: smallest effects of interest, interpretive labels only (never change a test).
SESOI_VMAF = 2.0        # VMAF points; about 6 points = 1 JND
JND_VMAF = 6.0
DESCRIPTIVE_ARMS = ("dashjs_dynamic",)   # DECISIONS 17:20Z item 9: outside Holm
FAILED_ATTEMPTS = 3                       # PREREG section 7: a session fails after 3 attempts
NI_MARGIN = 0.001       # rebuffer-ratio non-inferiority margin (DECISIONS 04:50Z): 0.1 s of stall per 100 s of video
SUP_REBUF = ("fugu", "dashjs_throughput")
NI_REBUF = ("dashjs_bola", "robustmpc")
NI_VMAF_MARGIN = 1.0    # VMAF non-inferiority margin vs fugu (DECISIONS 14:35Z): 1.0 VMAF point (~1/6 JND)
NI_TESTS = {**{(c, "rebuffer_ratio"): NI_MARGIN for c in NI_REBUF}, ("fugu", "vmaf_mean"): NI_VMAF_MARGIN}  # 14:35Z family (superseded)
DEFAULT_NI: dict = {}   # DECISIONS 14:50Z: no NI test in the registered family (12 superiority tests; 10 since 14:10Z)


def ni_family() -> list[dict[str, Any]]:
    """The superseded 14:35Z family (9 sup + 3 NI); reference / NI self-tests only, never the default."""
    return _family(NI_TESTS)


def default_tests() -> list[dict[str, Any]]:
    """The R14 primary family (DECISIONS 2026-11-05 14:10Z): 10 SUPERIORITY tests, Holm over the 10."""
    return [t for t in _family(DEFAULT_NI) if (t["comparator"], t["metric"]) not in EXCLUDED_CELLS]


def full_family() -> list[dict[str, Any]]:
    """The earlier 14:50Z 12-test superiority family (reference; the 2 excluded cells are reported from it)."""
    return _family(DEFAULT_NI)


def _family(ni: dict) -> list[dict[str, Any]]:
    out = []
    for c in COMPARATORS:
        for m in PRIMARY:
            if (c, m) in ni:
                out.append({"comparator": c, "metric": m, "type": "ni", "margin": ni[(c, m)]})
            else:
                out.append({"comparator": c, "metric": m, "type": "sup", "margin": 0.0})
    return out


def norm_tests(tests: Iterable[dict[str, Any]] | None) -> list[dict[str, Any]]:
    """Validate a test list; fills margin (0 for sup). A 'sup' test with a margin or an 'ni' test with margin <= 0 is an error."""
    out = []
    for t in (default_tests() if tests is None else tests):
        ty, mg = t.get("type", "sup"), float(t.get("margin", 0.0))
        if ty not in ("sup", "ni") or t["comparator"] not in COMPARATORS or t["metric"] not in PRIMARY:
            raise ValueError(f"bad test {t!r}")
        if (ty == "sup") != (mg == 0.0) or mg < 0:
            raise ValueError(f"test {t!r}: 'sup' needs margin 0, 'ni' needs margin > 0")
        out.append({"comparator": t["comparator"], "metric": t["metric"], "type": ty, "margin": mg})
    if len({(t["comparator"], t["metric"]) for t in out}) != len(out):
        raise ValueError("duplicate (comparator, metric) in tests")
    return out


def test_key(t: dict[str, Any]) -> str:
    return f"{t['comparator']}:{t['metric']}"


TAILS = (("stall_duration_s", 0.90), ("stall_duration_s", 0.99), ("stall_duration_s", 1.0),
         ("startup_time_s", 0.90), ("startup_time_s", 0.99), ("startup_time_s", 1.0))
GATE_TAILS = (("stall_duration_s", 0.90), ("stall_duration_s", 0.99), ("startup_time_s", 0.90),
              ("startup_time_s", 0.99))
ML_SEEDS = 5
ML_SEED_RULES = ("imod", "mean", "worst")
ALPHA = 0.05
B = 10000
SEED = 14050
CHUNK = 500
B_TAIL = 2000           # resamples for the tail-quantile CIs (secondary; sorting cost)


# ----------------------------------------------------------------------------------------------------- input
def recording_of(row: dict[str, Any]) -> str:
    return str(row.get("recording") or str(row["name"]).split("#")[0])


def _metric(score: dict[str, Any], m: str) -> float | None:
    v = score.get("primary", {}).get(m) if m in PRIMARY else None
    if v is None:
        v = score.get(m)
    return None if v is None else float(v)


def _seed_keys(arms: dict[str, Any]) -> list[str]:
    return sorted((k for k in arms if k.startswith("ml_s") and k[4:].isdigit()), key=lambda k: int(k[4:]))


def _combine(scores: list[dict[str, Any]], how: str, flip: bool = False) -> dict[str, Any]:
    """Per metric: mean, or worst (flip=False) / best (flip=True) over scores; None if any is None."""
    out: dict[str, Any] = {"primary": {}}
    for m in (*PRIMARY, *SECONDARY, *YIN_SENSITIVITY):
        vals = [_metric(s, m) for s in scores]
        if any(x is None for x in vals):
            v = None
        elif how == "mean":
            v = float(np.mean(vals))
        else:
            worst_is_max = (m in LOWER_BETTER) != flip
            v = float(max(vals) if worst_is_max else min(vals))
        (out["primary"] if m in PRIMARY else out)[m] = v
    return out


def _ml_from_seeds(i: int, arms: dict[str, Any], rule: str) -> dict[str, Any] | None:
    seeds = _seed_keys(arms)
    if not seeds:
        return None
    if rule == "imod":
        return arms.get(f"ml_s{i % ML_SEEDS}")
    return _combine([arms[k] for k in seeds], rule)


def windows(rows: Iterable[dict[str, Any]], ml_seed_rule: str = "imod") -> list[dict[str, Any]]:
    """Normalise arm rows / window rows to window rows {"i", "name", "recording", "regime", "arms": {arm: score}}.
    The seed / replicate arms stay in "arms" (ignored by the tests; used by the sensitivity)."""
    if ml_seed_rule not in ML_SEED_RULES:
        raise ValueError(f"ml_seed_rule {ml_seed_rule!r} not in {ML_SEED_RULES}")
    by: dict[int, dict[str, Any]] = {}
    for r in rows:
        w = by.setdefault(int(r["i"]), {"i": int(r["i"]), "name": r["name"], "recording": recording_of(r),
                                        "regime": r.get("regime"), "stratum": r.get("stratum"), "arms": {},
                                        "failed_sessions": {}})
        w["failed_sessions"].update(r.get("failed_sessions") or {})
        if w["name"] != r["name"]:
            raise ValueError(f"window {r['i']}: two names {w['name']!r} / {r['name']!r}")
        if "arms" in r:
            dup = set(r["arms"]) & set(w["arms"])
            w["arms"].update(r["arms"])
        else:
            dup = {r["arm"]} & set(w["arms"])
            w["arms"][r["arm"]] = r["score"]
        if dup:
            raise ValueError(f"window {r['i']}: arm(s) {sorted(dup)} given twice")
    any_seeds = any(_seed_keys(w["arms"]) for w in by.values())
    for w in by.values():
        has_seeds = bool(_seed_keys(w["arms"]))
        if ML in w["arms"] and has_seeds:
            raise ValueError(f"window {w['i']}: both an 'ml' arm and ML seed arms given (ambiguous)")
        w["ml_from_seeds"] = has_seeds or (any_seeds and ML not in w["arms"])   # cause label for a missing seed
        if has_seeds:
            sc = _ml_from_seeds(w["i"], w["arms"], ml_seed_rule)
            if sc is not None:
                w["arms"][ML] = sc
    return [by[i] for i in sorted(by)]


def complete(w: dict[str, Any]) -> bool:
    return not drop_causes(w)


def drop_causes(w: dict[str, Any]) -> list[tuple[str, str]]:
    """(arm, cause) for every reason window w cannot enter the paired analysis; empty = complete."""
    out = []
    for a in ARMS:
        if a not in w["arms"]:
            out.append((a, f"missing_seed_ml_s{w['i'] % ML_SEEDS}" if a == ML and w.get("ml_from_seeds")
                        else "missing_arm"))
            continue
        out += [(a, f"missing_{m}") for m in PRIMARY if _metric(w["arms"][a], m) is None]
    return out


def first_rung_mismatch(w: dict[str, Any]) -> bool:
    """True when the arms of a window did not all start at the same rung (the score rows carry per-arm 'first_rung' = rung of the first download of segment 0)."""
    fr = {a.get("first_rung") for k, a in w["arms"].items() if k in ARMS and isinstance(a, dict) and a.get("first_rung") is not None}
    return len(fr) > 1


def check_frozen(ws_all: list[dict[str, Any]], frozen_n: int) -> None:
    """DECISIONS 17:20Z item 10: the final look refuses any input other than exactly windows 0..N-1 of the frozen N,
    and any window that lacks an arm or a primary metric without a session recorded as failed after 3 attempts."""
    idx = [w["i"] for w in ws_all]
    if len(ws_all) != frozen_n or idx != list(range(frozen_n)):
        miss = sorted(set(range(frozen_n)) - set(idx))[:10]
        extra = sorted(set(idx) - set(range(frozen_n)))[:10]
        raise SystemExit(f"input has {len(ws_all)} windows, frozen N = {frozen_n} (missing e.g. {miss}, outside 0..N-1 "
                         f"e.g. {extra}): incomplete run, void (DECISIONS 17:20Z item 10): refusing")
    bad = []
    for w in ws_all:
        for a, _ in drop_causes(w):
            f = w["failed_sessions"].get(a) or {}
            if int(f.get("attempts", 0)) < FAILED_ATTEMPTS or not f.get("cause"):
                bad.append((w["i"], a))
    if bad:
        raise SystemExit(f"{len(bad)} (window, arm) gaps without a recorded {FAILED_ATTEMPTS}-attempt failure (first "
                         f"{bad[:10]}): incomplete run, void (DECISIONS 17:20Z item 10): refusing")


def drop_report(ws_all: list[dict[str, Any]]) -> dict[str, Any]:
    by: dict[str, dict[str, int]] = {}
    n = 0
    for w in ws_all:
        c = drop_causes(w)
        n += bool(c)
        for a, why in c:
            by.setdefault(a, {}).setdefault(why, 0)
            by[a][why] += 1
    return {"n_windows_dropped": n, "by_arm_and_cause": {a: by[a] for a in ARMS if a in by}}


def column(ws: list[dict[str, Any]], arm: str, m: str) -> np.ndarray:
    return np.array([np.nan if (v := _metric(w["arms"].get(arm, {}), m)) is None else v for w in ws], dtype=float)


def advantage(ml: np.ndarray, comp: np.ndarray, m: str) -> np.ndarray:
    """Per-window ML advantage: positive = ML better."""
    return comp - ml if m in LOWER_BETTER else ml - comp


# ------------------------------------------------------------------------------------------------- bootstrap
class Boot:
    """Cluster bootstrap weights, shared by every statistic of one analysis (same resamples for all tests)."""

    def __init__(self, clusters: list[str], b: int = B, seed: int = SEED):
        ids = sorted(set(clusters))
        pos = {c: k for k, c in enumerate(ids)}
        self.cl = np.array([pos[c] for c in clusters])
        self.k, self.b, self.seed = len(ids), b, seed

    def weights(self, b: int | None = None) -> Iterable[np.ndarray]:
        """Yields (chunk x k) cluster multiplicities (multinomial(k, 1/k) per resample = k clusters drawn with
        replacement); deterministic in (seed, b, k)."""
        rng = np.random.default_rng(self.seed)
        b = self.b if b is None else b
        done, pv = 0, np.full(self.k, 1.0 / self.k)
        while done < b:
            n = min(CHUNK, b - done)
            done += n
            yield rng.multinomial(self.k, pv, size=n).astype(float)

    def means_many(self, xs: list[np.ndarray], wt: np.ndarray | None = None) -> list[np.ndarray]:
        """Bootstrap distributions (shape (b,)) of the window means of each x (NaN windows excluded), all from the
        same resamples; with wt, the wt-weighted window means (natural-mix reweighting)."""
        s = np.zeros((self.k, len(xs)))
        c = np.zeros((self.k, len(xs)))
        for j, x in enumerate(xs):
            ok = ~np.isnan(x)
            ww = np.ones(ok.sum()) if wt is None else wt[ok]
            s[:, j] = np.bincount(self.cl[ok], weights=ww * x[ok], minlength=self.k)
            c[:, j] = np.bincount(self.cl[ok], weights=ww, minlength=self.k)
        out = np.concatenate([(w @ s) / np.maximum(w @ c, 1e-300) for w in self.weights()])
        return [out[:, j] for j in range(len(xs))]

    def means(self, x: np.ndarray) -> np.ndarray:
        return self.means_many([x])[0]

    def quantile(self, x: np.ndarray, q: float, b: int) -> np.ndarray:
        """Bootstrap distribution (first b resamples) of the across-window q-quantile of x (q = 1.0: max)."""
        return self.quantiles([x], q, b)[0]

    def quantile_pair(self, x: np.ndarray, y: np.ndarray, q: float, b: int) -> tuple[np.ndarray, np.ndarray]:
        """Bootstrap distributions of the q-quantiles of x and of y from the SAME resamples (paired windows)."""
        qx, qy = self.quantiles([x, y], q, b)
        return qx, qy

    def quantiles(self, xs: list[np.ndarray], q: float, b: int) -> list[np.ndarray]:
        """Bootstrap distributions of the q-quantile of each x, all from the same first b resamples; NaN windows
        excluded per series. Each x is sorted once; per resample chunk a vectorised weighted cumulative sum."""
        prep = []
        for v in xs:
            ok = ~np.isnan(v)
            o = np.argsort(v[ok], kind="stable")
            prep.append((v[ok][o], self.cl[ok][o]))
        out: list[list[np.ndarray]] = [[] for _ in xs]
        for w in self.weights(b):
            for j, (sx, cl) in enumerate(prep):
                ww = w[:, cl]                                   # (chunk, n) window weights, sorted order
                if q >= 1.0:
                    last = sx.size - 1 - np.argmax((ww > 0)[:, ::-1], axis=1)
                    out[j].append(sx[last])
                else:
                    cw = np.cumsum(ww, axis=1)
                    thr = q * cw[:, -1:] - 1e-9
                    out[j].append(sx[np.minimum((cw < thr).sum(axis=1), sx.size - 1)])
        return [np.concatenate(o) for o in out]


def _wquantile(x: np.ndarray, w: np.ndarray, q: float) -> float:
    keep = w > 0
    x, w = x[keep], w[keep]
    if q >= 1.0:
        return float(x.max())
    o = np.argsort(x, kind="stable")
    cw = np.cumsum(w[o])
    return float(x[o][np.searchsorted(cw, q * cw[-1] - 1e-9)])


def holm(p: list[float], alpha: float = ALPHA) -> tuple[list[float], list[bool]]:
    """Holm step-down: adjusted p-values and rejections at family-wise alpha."""
    n = len(p)
    order = sorted(range(n), key=lambda i: (p[i], i))
    adj, run = [0.0] * n, 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (n - rank) * p[i]))
        adj[i] = run
    return adj, [a <= alpha for a in adj]


def _ci(d: np.ndarray, level: float = 0.95) -> list[float]:
    lo, hi = np.quantile(d, [(1 - level) / 2, 1 - (1 - level) / 2])
    return [float(lo), float(hi)]


# -------------------------------------------------------------------------------------------------- analysis
def _primary_tests(ws: list[dict[str, Any]], boot: Boot, b: int, alpha: float,
                   tests_spec: list[dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    spec = norm_tests(tests_spec)
    tests = []
    diffs = [advantage(column(ws, ML, t["metric"]), column(ws, t["comparator"], t["metric"]), t["metric"])
             for t in spec]
    for sp, d, bm in zip(spec, diffs, boot.means_many(diffs)):
        c, m, mg = sp["comparator"], sp["metric"], sp["margin"]
        sd = float(np.std(bm, ddof=1)) if len(bm) > 1 else 0.0      # audit R3 A3: bootstrap SD and z = advantage / SD
        adv = float(d.mean())
        tests.append({"comparator": c, "metric": m, "type": sp["type"], "margin": mg,
                      "ml_mean": float(np.mean(column(ws, ML, m))),
                      "comparator_mean": float(np.mean(column(ws, c, m))), "advantage": adv,
                      "boot_sd": sd, "z": (adv / sd) if sd > 0 else (math.copysign(math.inf, adv) if adv else 0.0),
                      "ci95": _ci(bm), "lower95_one_sided": float(np.quantile(bm, 0.05)),
                      "p": (1 + int(np.sum(bm + mg <= 0.0))) / (b + 1)})
    adj, rej = holm([t["p"] for t in tests], alpha)
    for t, a, r in zip(tests, adj, rej):
        t["p_holm"], t["reject"] = a, r
    return tests


def _strata_primary(ws: list[dict[str, Any]], b: int, seed: int, spec: list[dict[str, Any]] | None) -> dict[str, Any]:
    """Descriptive: per stratum the advantage and 95% CI of each primary test (same orientation; not gating)."""
    spec = norm_tests(spec)
    out: dict[str, Any] = {}
    for g in sorted({w.get("stratum") for w in ws if w.get("stratum") is not None}, key=str):
        sub = [w for w in ws if w.get("stratum") == g]
        if len({w["recording"] for w in sub}) < 2:
            continue
        diffs = [advantage(column(sub, ML, t["metric"]), column(sub, t["comparator"], t["metric"]), t["metric"])
                 for t in spec]
        bms = Boot([w["recording"] for w in sub], b, seed).means_many(diffs)
        out[str(g)] = {"n_windows": len(sub), "tests": {
            test_key(t): {"type": t["type"], "margin": t["margin"], "advantage": float(d.mean()), "ci95": _ci(bm)}
            for t, d, bm in zip(spec, diffs, bms)}}
    return out


def analyse(rows: Iterable[dict[str, Any]], seed: int = SEED, b: int = B, alpha: float = ALPHA,
            allow_incomplete: bool = False, secondary: bool = True,
            allow_missing_secondary: Iterable[str] = (), seed_mean_descriptive: bool = False,
            natural_slow_share: float | None = None,
            tests: list[dict[str, Any]] | None = None, frozen_n: int | None = None,
            drop_first_rung_mismatch: bool = False) -> dict[str, Any]:
    rows = list(rows)
    spec = norm_tests(tests)
    ws_all = windows(rows, "imod")
    if frozen_n is not None:
        if allow_incomplete:
            raise SystemExit("frozen_n (final look) and allow_incomplete are exclusive (DECISIONS 17:20Z item 10)")
        if natural_slow_share is None:
            raise SystemExit("final look: natural_slow_share (the draw record's natural slow share) is required for "
                             "the natural-mix column of the main table (DECISIONS 17:20Z item 7)")
        check_frozen(ws_all, int(frozen_n))
        allow_incomplete = True          # only windows with recorded 3-attempt failures can be dropped now
    ws = [w for w in ws_all if complete(w)]
    mism_all = [w["i"] for w in ws if first_rung_mismatch(w)]
    if drop_first_rung_mismatch:                   # registered sensitivity (DECISIONS 20:35Z): windows whose arms did not start at the same rung, dropped for ALL arms
        ws = [w for w in ws if not first_rung_mismatch(w)]
    drops = drop_report(ws_all)
    dropped = drops["n_windows_dropped"]
    if dropped and not allow_incomplete:
        bad = [w["i"] for w in ws_all if not complete(w)][:10]
        raise SystemExit(f"{dropped} of {len(ws_all)} windows lack an arm or a primary metric (first {bad}; "
                         f"per arm and cause {json.dumps(drops['by_arm_and_cause'])}): refusing")
    if len(ws) < 2:
        raise SystemExit("fewer than 2 complete windows")
    boot = Boot([w["recording"] for w in ws], b, seed)
    tests = _primary_tests(ws, boot, b, alpha, spec)
    rej = [t["reject"] for t in tests]
    out: dict[str, Any] = {
        "analysis": "R14 analysis14", "analysis_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "seed": seed, "B": b, "alpha": alpha, "ml_seed_rule": "imod", "ml_seeds": ML_SEEDS,
        "n_windows": len(ws), "n_recordings": boot.k,
        "n_windows_input": len(ws_all), "n_windows_dropped_incomplete": dropped, "drops": drops,
        "first_rung_mismatch": {"dropped_for_all_arms": bool(drop_first_rung_mismatch), "n_windows_with_mismatch": len(mism_all), "windows": mism_all[:50]},
        "family": FAMILY if spec == default_tests() else "NON-DEFAULT test family (not the registered one)",
        "tests_spec": spec, "frozen_n": frozen_n,
        "drop_deviation_over_2pct": bool(frozen_n and dropped > 0.02 * frozen_n),
        "primary": tests, "passed": int(sum(rej)), "of": len(tests),
        "decision": "PASS" if all(rej) else "FAIL"}
    if spec == default_tests():
        ex = [t for t in full_family() if (t["comparator"], t["metric"]) in EXCLUDED_CELLS]
        ext = _primary_tests(ws, boot, b, alpha, ex)
        for t in ext:                    # outside Holm: no adjusted p, no rejection
            t["p_holm"], t["reject"] = None, None
        out["excluded_cells"] = {"note": "descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z)", "tests": ext}
    if secondary:
        out["secondary"] = _secondary(ws, boot, set(allow_missing_secondary))
        out["gate"] = gate(out)
        out["sensitivity_worst_case"] = sensitivity(ws, b, seed, alpha, spec)
    if natural_slow_share is not None:
        out["natural_mix"] = natural_mix(ws, boot, {"slow": float(natural_slow_share),
                                                    "normal": 1.0 - float(natural_slow_share)})
    out["strata_primary"] = _strata_primary(ws, b, seed, spec)
    out["strata_counts"] = {str(g): sum(1 for w in ws if w.get("stratum") == g)
                            for g in sorted({w.get("stratum") for w in ws}, key=str)}
    out["main_table"] = main_table(out)
    if secondary:
        out["yin_weight_sensitivity"] = yin_weight_sensitivity(ws, boot)
        out["descriptive_arms"] = descriptive_arms(ws, boot)
    if seed_mean_descriptive:
        wm = [w for w in windows(rows, "mean") if complete(w)]
        out["descriptive_seed_mean"] = {
            "note": "descriptive only (ML = mean over seeds); the tests and the gate use seed i mod 5",
            "n_windows": len(wm),
            "primary": _primary_tests(wm, Boot([w["recording"] for w in wm], b, seed), b, alpha, spec)}
    return out


def sesoi_label(metric: str, advantage: float, comparator_mean: float) -> dict[str, Any]:
    """Interpretive smallest-effect-of-interest label of an ML advantage (DECISIONS 17:20Z item 7; never a test)."""
    if metric == "vmaf_mean":
        return {"unit": "VMAF points", "value": advantage, "sesoi": SESOI_VMAF, "jnd_fraction": advantage / JND_VMAF,
                "clears_sesoi": advantage >= SESOI_VMAF}
    if metric == "rebuffer_ratio":
        return {"unit": "stall s per hour of session (ratio x 3600)", "value": advantage * 3600.0, "sesoi": None,
                "clears_sesoi": None}
    if metric.startswith("yin_qoe"):
        pct = 100.0 * advantage / abs(comparator_mean) if comparator_mean else None
        return {"unit": "% of the comparator's mean Yin QoE", "value": pct, "sesoi": None, "clears_sesoi": None}
    return {"unit": metric, "value": advantage, "sesoi": None, "clears_sesoi": None}


def main_table(res: dict[str, Any]) -> list[dict[str, Any]]:
    """DECISIONS 17:20Z item 7: per primary test the pooled estimate (claim population: the enriched 50/50 sample),
    the per-stratum estimates and the natural-mix estimate, each with a 95% CI, plus the SESOI label."""
    rows = []
    nm = (res.get("natural_mix") or {}).get("metrics", {})
    for t in res["primary"]:
        k = test_key(t)
        row = {"test": k, "pooled": {"advantage": t["advantage"], "ci95": t["ci95"], "boot_sd": t["boot_sd"], "z": t["z"], "p_holm": t["p_holm"],
                                     "reject": t["reject"]},
               "strata": {g: e["tests"].get(k) for g, e in res.get("strata_primary", {}).items()},
               "natural_mix": (nm.get(t["metric"]) or {}).get(t["comparator"]),
               "sesoi_label": sesoi_label(t["metric"], t["advantage"], t["comparator_mean"])}
        rows.append(row)
    return rows


def _adv_tests(ws: list[dict[str, Any]], boot: Boot, pairs: list[tuple[str, str, str]]) -> dict[str, Any]:
    """Descriptive one-sided tests (outside Holm): {key: advantage, 95% CI, p (bootstrap, ML better)}."""
    jobs = []
    for key, arm, m in pairs:
        d = advantage(column(ws, ML, m), column(ws, arm, m), m)
        if not np.isnan(d).all():
            jobs.append((key, m, arm, d))
    out: dict[str, Any] = {}
    for (key, m, arm, d), bm in zip(jobs, boot.means_many([j[3] for j in jobs]) if jobs else []):
        out[key] = {"metric": m, "comparator": arm, "advantage": float(np.nanmean(d)), "ci95": _ci(bm),
                    "p_one_sided": (1 + int(np.sum(bm <= 0.0))) / (len(bm) + 1), "n": int((~np.isnan(d)).sum())}
    return out


def yin_weight_sensitivity(ws: list[dict[str, Any]], boot: Boot) -> dict[str, Any]:
    """DECISIONS 17:20Z item 6: the 4 Yin tests under each registered weight preset (descriptive, outside Holm)."""
    out: dict[str, Any] = {"note": "registered sensitivity, descriptive, outside the Holm family", "presets": {}}
    for k, label in YIN_SENSITIVITY.items():
        r = _adv_tests(ws, boot, [(c, c, k) for c in COMPARATORS])
        out["presets"][k] = {"label": label, "tests": r} if r else {"label": label, "missing": True}
    return out


def descriptive_arms(ws: list[dict[str, Any]], boot: Boot) -> dict[str, Any]:
    """DECISIONS 17:20Z item 9: ML vs each descriptive arm present in every window (dashjs_dynamic), 3 primaries."""
    out: dict[str, Any] = {}
    for a in DESCRIPTIVE_ARMS:
        if ws and all(a in w["arms"] for w in ws):
            out[a] = {"note": "descriptive arm, outside the Holm family",
                      "tests": _adv_tests(ws, boot, [(f"{a}:{m}", a, m) for m in PRIMARY])}
    return out


def analyse_descriptive(rows: Iterable[dict[str, Any]], label: str, seed: int = SEED, b: int = B) -> dict[str, Any]:
    """A descriptive replicate (DECISIONS 17:20Z item 3: fastSwitchEnabled=false, 250 slow + 250 normal fixed windows,
    same look): ML advantage on the 3 primaries vs every comparator with 95% CIs and unadjusted one-sided p, per stratum
    too; never Holm, never part of the claim. Reported whatever it shows."""
    ws_all = windows(list(rows), "imod")
    ws = [w for w in ws_all if complete(w)]
    if len(ws) < 2:
        raise SystemExit(f"{label}: fewer than 2 complete windows")
    boot = Boot([w["recording"] for w in ws], b, seed)
    pairs = [(f"{c}:{m}", c, m) for c in COMPARATORS for m in PRIMARY]
    out = {"label": label, "note": "descriptive replicate, outside the Holm family, not part of the claim",
           "n_windows": len(ws), "n_windows_input": len(ws_all), "drops": drop_report(ws_all),
           "tests": _adv_tests(ws, boot, pairs), "strata": {}}
    for g in sorted({w.get("stratum") for w in ws if w.get("stratum") is not None}, key=str):
        sub = [w for w in ws if w.get("stratum") == g]
        if len({w["recording"] for w in sub}) >= 2:
            out["strata"][str(g)] = _adv_tests(sub, Boot([w["recording"] for w in sub], b, seed), pairs)
    return out


def _p_comp_better(bm: np.ndarray) -> float:
    """One-sided p that the comparator is better (mean ML advantage < 0)."""
    return (1 + int(np.sum(bm >= 0.0))) / (len(bm) + 1)


def _p_z(est: float, dist: np.ndarray) -> float:
    """One-sided p that the comparator is better, normal approximation with the bootstrap SD (resolves the small
    p-values the Holm family of the gate needs; DECISIONS 02:50Z)."""
    sd = float(np.std(dist, ddof=1)) if len(dist) > 1 else 0.0
    if sd == 0.0:
        return 0.0 if est < 0 else 1.0
    return 0.5 * math.erfc(-(est / sd) / math.sqrt(2.0))


def _adv_entry(d: np.ndarray, bm: np.ndarray, wt: np.ndarray | None = None) -> dict[str, Any]:
    ok = ~np.isnan(d)
    est = float(np.nanmean(d)) if wt is None else float(np.sum(wt[ok] * d[ok]) / np.sum(wt[ok]))
    return {"mean": est, "ci95": _ci(bm), "p_comparator_better": _p_comp_better(bm),
            "p_comparator_better_z": _p_z(est, bm), "n": int(ok.sum())}


def _metric_block(ws: list[dict[str, Any]], boot: Boot, allow_missing: set[str],
                  hard_fail: bool) -> dict[str, Any]:
    """Arm means and ML advantages of every metric, all bootstrap means from one batched pass."""
    per_metric: dict[str, Any] = {}
    jobs: list[tuple[str, str, str, np.ndarray]] = []           # (metric, kind, arm/comparator, vector)
    for m in (*PRIMARY, *SECONDARY):
        cols = {a: column(ws, a, m) for a in ARMS}
        if all(np.isnan(v).all() for v in cols.values()):
            if hard_fail and m not in allow_missing:
                raise SystemExit(f"secondary metric {m!r} is missing for every window and arm (scorer or wiring "
                                 "fault): refusing (pass allow_missing_secondary only if the prereg says so)")
            per_metric[m] = {"missing": True}
            continue
        per_metric[m] = {"lower_better": m in LOWER_BETTER, "arms": {}, "ml_advantage": {}}
        for a, v in cols.items():
            if np.isnan(v).all():
                per_metric[m]["arms"][a] = {"mean": None, "ci95": None, "n": 0}
            else:
                jobs.append((m, "arm", a, v))
        for c in COMPARATORS:
            d = advantage(cols[ML], cols[c], m)
            if np.isnan(d).all():
                per_metric[m]["ml_advantage"][c] = None
            else:
                jobs.append((m, "adv", c, d))
    for (m, kind, a, v), bm in zip(jobs, boot.means_many([j[3] for j in jobs]) if jobs else []):
        if kind == "arm":
            per_metric[m]["arms"][a] = {"mean": float(np.nanmean(v)), "ci95": _ci(bm), "n": int((~np.isnan(v)).sum())}
        else:
            per_metric[m]["ml_advantage"][a] = _adv_entry(v, bm)
    return per_metric


def _tail_key(m: str, q: float) -> str:
    return f"{m}_{'max' if q >= 1 else 'p%d' % round(q * 100)}"


def _secondary(ws: list[dict[str, Any]], boot: Boot, allow_missing: set[str] = frozenset()) -> dict[str, Any]:
    per_metric = _metric_block(ws, boot, allow_missing, hard_fail=True)
    bt = min(boot.b, B_TAIL)
    tails: dict[str, Any] = {}
    for m, q in TAILS:
        key = _tail_key(m, q)
        tails[key] = {"arms": {}, "ml_advantage": {}}
        cols = {a: column(ws, a, m) for a in ARMS}
        have = [a for a in ARMS if not np.isnan(cols[a]).all()]
        dist = dict(zip(have, boot.quantiles([cols[a] for a in have], q, bt)))   # same resamples for every arm
        val = {}
        for a in ARMS:
            if a not in dist:
                tails[key]["arms"][a] = None
                continue
            ok = ~np.isnan(cols[a])
            val[a] = _wquantile(cols[a][ok], np.ones(ok.sum()), q)
            tails[key]["arms"][a] = {"value": val[a], "ci95": _ci(dist[a])}
        for c in COMPARATORS:
            if c not in dist or ML not in dist:
                tails[key]["ml_advantage"][c] = None
                continue
            d = dist[c] - dist[ML]                        # lower is better for both tail metrics
            tails[key]["ml_advantage"][c] = {"value": val[c] - val[ML], "ci95": _ci(d),
                                             "upper95_one_sided": float(np.quantile(d, 0.95)), "B": bt,
                                             "p_comparator_better": _p_comp_better(d),
                                             "p_comparator_better_z": _p_z(val[c] - val[ML], d)}
    regimes: dict[str, Any] = {}
    labels = sorted({w["regime"] for w in ws if w["regime"] is not None})
    for g in labels:
        sub = [w for w in ws if w["regime"] == g]
        sb = Boot([w["recording"] for w in sub], boot.b, boot.seed)
        regimes[g] = {"n": len(sub), "metrics": _metric_block(sub, sb, allow_missing, hard_fail=False)}
    return {"metrics": per_metric, "tails": tails, "regimes": regimes}


def gate(res: dict[str, Any], alpha_secondary: float = ALPHA) -> dict[str, Any]:
    """Dev gate (DECISIONS 22:35Z, 02:45Z, 02:50Z; audit R3 A1 / DECISIONS 2026-11-05 14:34Z): all primaries of the family Holm-rejected, and no comparator significantly
    better after Holm across the whole secondary family (every secondary metric pooled, every regime x metric, the
    p90/p99 stall-time and startup tails) at family-wise one-sided alpha_secondary. Family p-values: normal
    approximation with the bootstrap SD (p_comparator_better_z); the uncorrected cells at 0.05 are listed too.
    The EXCLUDED_CELLS (comparator, metric) pairs are skipped in every scan (pooled, regime x metric, tails) and listed
    in excluded_cells_descriptive; so are the EXCLUDED_SECONDARY cells (same dimension as the excluded primaries;
    DECISIONS 2026-11-05 14:54Z), and the DESCRIPTIVE_SECONDARY cells (ssim_db_abs_change vs every comparator;
    DECISIONS 2026-11-05 18:12Z: the smoothness cell is ssim_db_switch_part; and total_bytes vs every comparator,
    DECISIONS 2026-11-06 02:01Z; redownload_bytes stays in the gate). Output: primary_all_rejected, secondary_ok, gate_holds = both ("pass" = gate_holds)."""
    sec = res["secondary"]
    cells: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []      # audit R3 A1: EXCLUDED_CELLS are skipped in every scan, reported only

    def scan(block: dict[str, Any], where: str, metrics: Iterable[str]) -> None:
        for m in metrics:
            e = block.get(m)
            if not e or e.get("missing"):
                continue
            for c, adv in e["ml_advantage"].items():
                if adv is not None:
                    (excluded if (c, m) in GATE_EXCLUDED else cells).append({"where": where, "metric": m, "comparator": c, "ml_advantage": adv["mean"],
                                  "p": adv["p_comparator_better_z"], "p_bootstrap": adv["p_comparator_better"]})

    scan(sec["metrics"], "pooled", SECONDARY)
    for g, e in sec["regimes"].items():
        scan(e["metrics"], f"regime:{g}", (*PRIMARY, *SECONDARY))
    for m, q in GATE_TAILS:
        for c, adv in sec["tails"][_tail_key(m, q)]["ml_advantage"].items():
            if adv is not None:
                (excluded if (c, _tail_key(m, q)) in GATE_EXCLUDED else cells).append({"where": "tail", "metric": _tail_key(m, q), "comparator": c,
                              "ml_advantage": adv["value"], "p": adv["p_comparator_better_z"],
                              "p_bootstrap": adv["p_comparator_better"],
                              "upper95_one_sided": adv["upper95_one_sided"]})
    adj, rej = holm([x["p"] for x in cells], alpha_secondary) if cells else ([], [])
    for x, a_, r in zip(cells, adj, rej):
        x["p_holm"], x["reject"] = a_, r
    viol = [x for x in cells if x["reject"]]
    primary_ok = all(t["reject"] for t in res["primary"])
    secondary_ok = not viol
    return {"primary_all_rejected": primary_ok, "secondary_ok": secondary_ok,
            "gate_holds": primary_ok and secondary_ok, "pass": primary_ok and secondary_ok,   # "pass" = gate_holds (kept for callers)
            "violations": viol, "n_violations": len(viol),
            "family_size": len(cells), "uncorrected_005": [x for x in cells if x["p"] <= alpha_secondary],
            "excluded_cells_descriptive": excluded,
            "rule": f"gate_holds = primary_all_rejected ({len(res['primary'])} Holm-rejected primaries) AND secondary_ok "
                    f"(no comparator significantly better after Holm, one-sided, family-wise {alpha_secondary}, across "
                    f"{len(cells)} cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the "
                    f"{len(excluded)} cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the "
                    f"family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z, 2026-11-06 02:01Z)"}


def natural_mix(ws: list[dict[str, Any]], boot: Boot, shares: dict[str, float]) -> dict[str, Any]:
    """Descriptive (DECISIONS 02:35Z): every metric's ML advantage reweighted from the enriched sample to the week's
    natural stratum shares; window weight = natural share / sample share of its stratum."""
    lab = [w.get("stratum") for w in ws]
    if set(lab) - set(shares):
        raise SystemExit(f"natural mix: windows with strata {sorted(set(map(str, lab)) - set(shares))} not in {shares}")
    n = len(ws)
    samp = {g: lab.count(g) / n for g in shares}
    if any(samp[g] == 0 for g, v in shares.items() if v > 0):
        raise SystemExit(f"natural mix: a stratum with natural share > 0 is absent from the sample ({samp})")
    wt = np.array([shares[g] / samp[g] for g in lab])
    out: dict[str, Any] = {"note": "descriptive: reweighted to the natural mix; the primary tests use the enriched sample",
                           "natural_shares": shares, "sample_shares": samp, "metrics": {}}
    jobs = []
    for m in (*PRIMARY, *SECONDARY):
        cols = {a: column(ws, a, m) for a in ARMS}
        if all(np.isnan(v).all() for v in cols.values()):
            continue
        for c in COMPARATORS:
            d = advantage(cols[ML], cols[c], m)
            if not np.isnan(d).all():
                jobs.append((m, c, d))
    for (m, c, d), bm in zip(jobs, boot.means_many([j[2] for j in jobs], wt) if jobs else []):
        out["metrics"].setdefault(m, {})[c] = _adv_entry(d, bm, wt)
    return out


def sensitivity(ws: list[dict[str, Any]], b: int, seed: int, alpha: float,
                spec: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """The primary tests with the ML's worst seed and each comparator's best replicate per window and metric."""
    sw = []
    n_seeded = n_rep = 0
    for w in ws:
        arms = dict(w["arms"])
        seeds = _seed_keys(arms)
        if seeds:
            arms[ML] = _combine([arms[k] for k in seeds], "worst")
            n_seeded += 1
        for c in COMPARATORS:
            reps = [k for k in arms if k.startswith(c + "_r") and k[len(c) + 2:].isdigit()]
            if reps:
                arms[c] = _combine([arms[c], *(arms[k] for k in reps)], "best", flip=True)
                n_rep += 1
        sw.append({**w, "arms": arms})
    sw = [w for w in sw if complete(w)]
    tests = _primary_tests(sw, Boot([w["recording"] for w in sw], b, seed), b, alpha, spec)
    return {"note": "descriptive: ML worst seed / comparator best replicate per window and metric",
            "windows_with_ml_seeds": n_seeded, "comparator_windows_with_replicates": n_rep, "n_windows": len(sw),
            "passed": int(sum(t["reject"] for t in tests)), "of": len(tests), "primary": tests}


# -------------------------------------------------------------------------------------------------- markdown
def markdown(res: dict[str, Any]) -> str:
    def f(x: float) -> str:
        return f"{x:.4g}"
    L = [f"# R14 analysis: {res['decision']} ({res['passed']} of {res['of']} primary tests)", "",
         f"{res['n_windows']} windows, {res['n_recordings']} recordings (dropped incomplete: "
         f"{res['n_windows_dropped_incomplete']}); cluster bootstrap B={res['B']}, seed {res['seed']}; "
         f"one-sided, Holm across {res['of']}, alpha {res['alpha']}; analysis14 sha256 {res['analysis_sha256'][:16]}.",
         "", "## Primary (ML advantage: positive = ML better)", "",
         "| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for t in res["primary"]:
        kind = "superiority" if t.get("type", "sup") == "sup" else f"non-inferiority (margin {t['margin']:g})"
        L.append(f"| {t['comparator']} | {t['metric']} | {kind} | {f(t['ml_mean'])} | {f(t['comparator_mean'])} | "
                 f"{f(t['advantage'])} | [{f(t['ci95'][0])}, {f(t['ci95'][1])}] | {f(t['boot_sd'])} | {f(t['z'])} | {t['p']:.5f} | "
                 f"{t['p_holm']:.5f} | {'yes' if t['reject'] else 'no'} |")
    ex = res.get("excluded_cells")
    if ex:
        L += ["", "## Excluded cells (descriptive, outside Holm)", "",
              f"{ex['note']}: same estimator as the primary tests; no Holm adjustment, no rejection.", "",
              "| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for t in ex["tests"]:
            kind = "superiority" if t.get("type", "sup") == "sup" else f"non-inferiority (margin {t['margin']:g})"
            L.append(f"| {t['comparator']} | {t['metric']} | {kind} | {f(t['ml_mean'])} | {f(t['comparator_mean'])} | "
                     f"{f(t['advantage'])} | [{f(t['ci95'][0])}, {f(t['ci95'][1])}] | {f(t['boot_sd'])} | {f(t['z'])} | {t['p']:.5f} | "
                     "n/a | n/a |")
    mt = res.get("main_table")
    if mt:
        L += ["", "## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs",
              "", "| test | pooled | " + " | ".join(f"stratum {g}" for g in res.get("strata_primary", {})) +
              (" | " if res.get("strata_primary") else "") + "natural mix | SESOI label |",
              "|---|---|" + "---|" * len(res.get("strata_primary", {})) + "---|---|"]
        for r in mt:
            def ci(e: dict[str, Any] | None, k: str = "advantage") -> str:
                return "n/a" if not e else f"{f(e[k])} [{f(e['ci95'][0])}, {f(e['ci95'][1])}]"
            lab = r["sesoi_label"]
            lv = "n/a" if lab["value"] is None else f(lab["value"])
            ls = f"{lv} {lab['unit']}" + ("" if lab["sesoi"] is None else
                                          f" (SESOI {lab['sesoi']:g}: {'clears' if lab['clears_sesoi'] else 'below'})")
            L.append(f"| {r['test']} | {ci(r['pooled'])} | " + "".join(f"{ci(v)} | " for v in r["strata"].values())
                     + f"{ci(r['natural_mix'], 'mean')} | {ls} |")
    if res.get("strata_primary"):
        L += ["", "## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]", "",
              "| stratum | n | " + " | ".join(f"{c}:{m}" for c, m in
                                                    ((t["comparator"], t["metric"]) for t in res["primary"])) + " |",
              "|---|---|" + "---|" * len(res["primary"])]
        for g, e in res["strata_primary"].items():
            L.append(f"| {g} | {e['n_windows']} | " + " | ".join(
                f"{f(v['advantage'])} [{f(v['ci95'][0])}, {f(v['ci95'][1])}]" for v in e["tests"].values()) + " |")
    sec = res.get("secondary")
    if sec:
        L += ["", "## Secondary (reported, not tested): arm means and ML advantage, 95% CIs", "",
              "| metric | " + " | ".join(ARMS) + " | " + " | ".join(f"adv vs {c}" for c in COMPARATORS) + " |",
              "|---|" + "---|" * (len(ARMS) + len(COMPARATORS))]
        for m, e in sec["metrics"].items():
            if e.get("missing"):
                L.append(f"| {m} | " + " | ".join(["n/a"] * (len(ARMS) + len(COMPARATORS))) + " |")
                continue
            cells = [("n/a" if e["arms"][a]["mean"] is None else
                      f"{f(e['arms'][a]['mean'])} [{f(e['arms'][a]['ci95'][0])}, {f(e['arms'][a]['ci95'][1])}]")
                     for a in ARMS]
            cells += [("n/a" if e["ml_advantage"][c] is None else
                       f"{f(e['ml_advantage'][c]['mean'])} [{f(e['ml_advantage'][c]['ci95'][0])}, "
                       f"{f(e['ml_advantage'][c]['ci95'][1])}]") for c in COMPARATORS]
            L.append(f"| {m}{' (lower better)' if e['lower_better'] else ''} | " + " | ".join(cells) + " |")
        L += ["", "### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)",
              "", "| tail | " + " | ".join(ARMS) + " | " + " | ".join(f"adv vs {c}" for c in COMPARATORS) + " |",
              "|---|" + "---|" * (len(ARMS) + len(COMPARATORS))]
        for k, e in sec["tails"].items():
            cells = ["n/a" if e["arms"][a] is None else
                     f"{f(e['arms'][a]['value'])} [{f(e['arms'][a]['ci95'][0])}, {f(e['arms'][a]['ci95'][1])}]"
                     for a in ARMS]
            cells += ["n/a" if e["ml_advantage"][c] is None else
                      f"{f(e['ml_advantage'][c]['value'])} (ub {f(e['ml_advantage'][c]['upper95_one_sided'])})"
                      for c in COMPARATORS]
            L.append(f"| {k} | " + " | ".join(cells) + " |")
        if sec["regimes"]:
            L += ["", "### Per regime: ML advantage on the primary metrics, 95% CIs (every metric in the JSON)", "",
                  "| regime | n | comparator | " + " | ".join(PRIMARY) + " |", "|---|---|---|" + "---|" * len(PRIMARY)]
            for g, e in sec["regimes"].items():
                for c in COMPARATORS:
                    cells = []
                    for m in PRIMARY:
                        adv = e["metrics"][m]["ml_advantage"][c] if not e["metrics"][m].get("missing") else None
                        cells.append("n/a" if adv is None else
                                     f"{f(adv['mean'])} [{f(adv['ci95'][0])}, {f(adv['ci95'][1])}]")
                    L.append(f"| {g} | {e['n']} | {c} | " + " | ".join(cells) + " |")
    g = res.get("gate")
    if g:
        L += ["", f"## Gate: {'PASS' if g['gate_holds'] else 'FAIL'} (gate_holds: {g['gate_holds']}; primary_all_rejected: "
              f"{g['primary_all_rejected']}; secondary_ok: {g['secondary_ok']}; violations: {g['n_violations']})", "",
              g["rule"] + "."]
        for v in g["violations"][:50]:
            L.append(f"- {v['where']} / {v['metric']} / {v['comparator']}: ML advantage {f(v['ml_advantage'])}, "
                     f"p {v['p']:.2g}, Holm {v['p_holm']:.2g}")
        L.append(f"(uncorrected one-sided 0.05 cells, descriptive: {len(g['uncorrected_005'])} of {g['family_size']})")
        exg = g.get("excluded_cells_descriptive") or []
        if exg:
            L.append(f"(excluded cells, outside the gate family, descriptive: {len(exg)} cells, "
                     f"{sum(x['p'] <= res['alpha'] for x in exg)} with uncorrected p <= {res['alpha']})")
    nm = res.get("natural_mix")
    if nm:
        L += ["", f"## Natural mix (descriptive; slow share {nm['natural_shares']['slow']:.4g}, sample "
              f"{nm['sample_shares']['slow']:.4g}): ML advantage [95% CI]", "",
              "| metric | " + " | ".join(COMPARATORS) + " |", "|---|" + "---|" * len(COMPARATORS)]
        for m, e in nm["metrics"].items():
            L.append(f"| {m} | " + " | ".join("n/a" if c not in e else
                     f"{f(e[c]['mean'])} [{f(e[c]['ci95'][0])}, {f(e[c]['ci95'][1])}]" for c in COMPARATORS) + " |")
    ys = res.get("yin_weight_sensitivity")
    if ys:
        L += ["", "## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p", "",
              "| preset | " + " | ".join(COMPARATORS) + " |", "|---|" + "---|" * len(COMPARATORS)]
        for k, e in ys["presets"].items():
            L.append(f"| {e['label']} | " + " | ".join(
                "n/a" if e.get("missing") or c not in e["tests"] else
                f"{f(e['tests'][c]['advantage'])} [{f(e['tests'][c]['ci95'][0])}, {f(e['tests'][c]['ci95'][1])}], "
                f"p {e['tests'][c]['p_one_sided']:.3g}" for c in COMPARATORS) + " |")
    for a, e in (res.get("descriptive_arms") or {}).items():
        L += ["", f"## Descriptive arm {a} (outside Holm): ML advantage [95% CI], p", ""]
        for k, v in e["tests"].items():
            L.append(f"- {k}: {f(v['advantage'])} [{f(v['ci95'][0])}, {f(v['ci95'][1])}], p {v['p_one_sided']:.3g}")
    fo = res.get("fastswitch_off_replicate")
    if fo:
        L += ["", f"## {fo['label']} ({fo['n_windows']} windows; descriptive, outside Holm): ML advantage [95% CI], p", ""]
        for k, v in fo["tests"].items():
            L.append(f"- {k}: {f(v['advantage'])} [{f(v['ci95'][0])}, {f(v['ci95'][1])}], p {v['p_one_sided']:.3g}")
    sv = res.get("sensitivity_worst_case")
    if sv:
        L += ["", f"## Worst-case sensitivity (descriptive): {sv['passed']} of {sv['of']} rejected "
              f"(ML worst seed on {sv['windows_with_ml_seeds']} windows, comparator best replicate on "
              f"{sv['comparator_windows_with_replicates']} arm-windows)"]
    dr = res.get("drops")
    if dr and dr["n_windows_dropped"]:
        L += ["", f"## Dropped windows: {dr['n_windows_dropped']}", "", "```", json.dumps(dr["by_arm_and_cause"]), "```"]
    return "\n".join(L) + "\n"


def read_jsonl(p: Path) -> list[dict[str, Any]]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]


# -------------------------------------------------------------------------------------------------- selftest
def synthetic(n: int, effect: dict[str, float], seed: int, per_rec: int = 4, rec_sd: float = 1.0,
              noise_sd: float = 1.0) -> list[dict[str, Any]]:
    """Window rows: per-recording random effect shared by all arms, plus noise; ML gets +effect[m] (in ML-better
    units, i.e. a lower rebuffer ratio for rebuffer_ratio)."""
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n):
        r = i // per_rec
        rows.append({"i": i, "name": f"rec{r}#{i % per_rec}", "arms": {}})
    base = {m: rng.normal(0, rec_sd, n // per_rec + 1) for m in PRIMARY}
    for a in ARMS:
        for w in rows:
            r = int(w["name"][3:].split("#")[0])
            p = {}
            for m in PRIMARY:
                v = base[m][r] + rng.normal(0, noise_sd)
                if a == ML:
                    v += -effect.get(m, 0.0) if m in LOWER_BETTER else effect.get(m, 0.0)
                p[m] = float(v)
            sc: dict[str, Any] = {"primary": p}
            for m in SECONDARY:                       # same distribution for every arm (no secondary effect)
                sc[m] = float(rng.poisson(1.0)) if m in ("stall_count", "switch_count") else float(rng.gamma(2, .5))
            w["arms"][a] = sc
    return rows


def selftest(sims: int = 400, n: int = 200) -> dict[str, Any]:
    """(a) known effect: every one of the 10 tests rejects; (b) null: per-test rejection rate of the unadjusted
    one-sided test is about alpha (within 3 binomial SEs), and the Holm family-wise rate is <= alpha (+3 SE)."""
    eff = {m: 0.6 for m in PRIMARY}
    r = analyse(synthetic(400, eff, 1), seed=7, b=2000)
    assert r["decision"] == "PASS" and r["passed"] == len(default_tests()) == 10, r["passed"]
    # (c) seeds: window i takes seed i mod 5; the seed-mean is descriptive only
    rs = synthetic(60, {}, 2)
    for w in rs:
        ml = w["arms"].pop(ML)
        for k in range(ML_SEEDS):
            w["arms"][f"ml_s{k}"] = {**ml, "primary": {m: v + k for m, v in ml["primary"].items()}}
    for w in windows(rs):
        assert w["arms"][ML]["primary"]["vmaf_mean"] == rs[w["i"]]["arms"][f"ml_s{w['i'] % 5}"]["primary"]["vmaf_mean"]
    # (d) gate: a comparator clearly better on a secondary metric is a violation
    rg = synthetic(400, eff, 3)
    for w in rg:
        w["arms"]["fugu"]["stall_count"] = max(0.0, w["arms"][ML]["stall_count"] - 1.0)
        w["arms"][ML]["stall_count"] += 1.0
    gg = analyse(rg, seed=7, b=999)["gate"]
    assert not gg["pass"] and any(v["metric"] == "stall_count" and v["comparator"] == "fugu"
                                  for v in gg["violations"]), gg
    rate_raw, fwer = [], 0
    for s in range(sims):
        rn = synthetic(n, {}, 1000 + s)
        for w in rn:                                  # NI tests sit at their own null: advantage = -margin
            for (c, m), mg in DEFAULT_NI.items():
                w["arms"][c]["primary"][m] += -mg if m in LOWER_BETTER else mg
        rr = analyse(rn, seed=s, b=999, secondary=False)
        rate_raw += [t["p"] <= ALPHA for t in rr["primary"]]
        fwer += rr["passed"] > 0
    raw = float(np.mean(rate_raw))
    se = math.sqrt(ALPHA * (1 - ALPHA) / sims)
    # the 10 indicators of a sim are correlated (shared ML arm): the sims-based SE is the conservative one
    out = {"known_effect_passed": r["passed"], "null_per_test_rate": raw, "null_fwer_holm": fwer / sims,
           "sims": sims, "tolerance": 3 * se}
    assert abs(raw - ALPHA) <= 3 * se, out
    assert fwer / sims <= ALPHA + 3 * se, out
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("rows", nargs="?")
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--B", type=int, default=B)
    ap.add_argument("--allow-incomplete", action="store_true")
    ap.add_argument("--allow-missing-secondary", default="", help="comma-separated secondary metrics allowed all-NaN")
    ap.add_argument("--natural-slow-share", type=float,
                    help="the week's natural share of slow windows (draw record): adds the reweighted natural-mix table")
    ap.add_argument("--seed-mean-descriptive", action="store_true",
                    help="add a descriptive table with ML = mean over seeds (never used for the tests or the gate)")
    ap.add_argument("--frozen-n", type=int,
                    help="final look: the frozen N (freeze/seed14.json); refuses any other N and an incomplete run")
    ap.add_argument("--freeze-seed-file", help="read the frozen N from this seed14.json (final look)")
    ap.add_argument("--drop-first-rung-mismatch", action="store_true",
                    help="sensitivity: drop windows whose arms did not start at the same rung, for all arms")
    ap.add_argument("--fastswitch-off", help="rows of the fastSwitchEnabled=false descriptive replicate (same look)")
    ap.add_argument("--out")
    ap.add_argument("--md")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        print(json.dumps(selftest(), indent=1))
        return
    if not a.rows:
        ap.error("ROWS.jsonl required")
    fn = a.frozen_n
    if a.freeze_seed_file:
        fs = int(json.loads(Path(a.freeze_seed_file).read_text())["N"])
        if fn is not None and fn != fs:
            raise SystemExit(f"--frozen-n {fn} != N {fs} in {a.freeze_seed_file}")
        fn = fs
    res = analyse(read_jsonl(Path(a.rows)), seed=a.seed, b=a.B, allow_incomplete=a.allow_incomplete,
                  allow_missing_secondary=[x for x in a.allow_missing_secondary.split(",") if x],
                  seed_mean_descriptive=a.seed_mean_descriptive, natural_slow_share=a.natural_slow_share,
                  frozen_n=fn, drop_first_rung_mismatch=a.drop_first_rung_mismatch)
    if a.fastswitch_off:
        res["fastswitch_off_replicate"] = analyse_descriptive(read_jsonl(Path(a.fastswitch_off)),
                                                              "fastSwitchEnabled=false replicate", a.seed, a.B)
    js = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).write_text(js + "\n")
    md = markdown(res)
    if a.md:
        Path(a.md).write_text(md)
    print(md if (a.out or a.md) else js)


if __name__ == "__main__":
    sys.exit(main())
