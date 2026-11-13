#!/usr/bin/env python3
"""R20 verdict, prereg V4.1 (implements pipeline/r20/R20_PREREG.md sections 3 to 9 and 11; one script for the browser and the simulator run).

    python realdash14/r20_verdict.py --report DIR --run browser|simulator --mode verify|unseal --out DIR --launch-shas FILE --draw-json PATH
    python realdash14/r20_verdict.py --combine BROWSER_JSON SIM_JSON [--out DIR]
    python realdash14/r20_verdict.py --selftest [--r19-report DIR] [--r19-verdict FILE]

--launch-shas FILE  {"draw20.json": sha256, "draw20_windows.npz": sha256} copied from the DECISIONS launch line (mandatory).
--draw-json PATH    pipeline/r20/draw/draw20.json (mandatory; its sha256 must equal the launch line).
--mode unseal       first pipeline/r20/r20_unseal.py guard (DECISIONS "## ... R20 <run> verdict unblocked ..." header on origin/main, no earlier
                    output, marker committed and pushed to claude/r20-unsealed-<run>), then the verdict -> DIR/r20_verdict_<run>.json.
--combine           ANDs each level of the browser and the simulator verdict (prereg 3 / 4.6) -> DIR/r20_combined.json.

REPORT CONTRACT (what check_report requires; the report builder realdash14/r20_report.py and the simulator scorer must write exactly this):
  DIR/provenance.json, a dict with
    verdict_input        "OK" (anything else refuses; refusal_reasons is printed)
    arms                 list of the 7 registered slots: ml, r15, dashjs_throughput, dashjs_bola, robustmpc, fugu, pensieve (`r19n` accepted for ml;
                         no other slot, e.g. no pensieve_norepl)
    identity_table       {"ml": {"tree_sha256": <R19n frozen tree 4c6f982e...>, ...}, ...}  (identity_table.ml.tree_sha256 is checked)
    natural_slow_share   number (DRAW20.json natural share)
    draw_files_sha256    {"draw20.json": sha256, "draw20_windows.npz": sha256}  (must equal --launch-shas)
    env_values           browser run: a list with exactly one value, not "null" (Chrome/torch environment identity)
    env_hardware         browser run: non-empty worker hardware record (CPU, cores, RAM, OS and kernel, Python, image digest; prereg 12)
    report_commit, tips, identity_table_sha256   copied into the verdict output (not checked)
  DIR/windows.json, a list of {"i", "name", "stratum": "slow"|"normal", "month", "recording"?, "arms": {slot: {"status": ok|ARM|HARNESS_PERSIST}}}
    the window set must equal draw20.json: browser run = the windows with "browser": true, simulator run = all windows; (i, stratum, month, name)
    of every window equal to draw20.json; ids unique; every registered slot present with a final status.
  DIR/scores.jsonl.gz  one line per window {"i", "arms": {slot: score dict}} (score_rows.py format; yin_qoe_bitrate, rebuffer_ratio, vmaf_mean under
    "primary"); a score exactly for every ok session and for nothing else (no score of an ARM / HARNESS_PERSIST session, no slot outside the 7);
    every ok score carries finite values of REQUIRED_METRICS (yin_qoe_bitrate, vmaf_mean, p1203_o46, stall_count, startup_time_s, switch_count,
    vmaf_p5, stall_duration_s, worst_stall_s).
R20b is NOT an arm (DECISIONS 2026-11-13 11:37 "pilot 3 NOT passed"). Nothing in this file has been run on R20 data (none exists).

Registered analysis (prereg V4.1), per stratum, never pooled for a decision:
  * PRIMARY F-slow (46 cells): R19n vs each of the 6 other arms. Cell types (V4 rule, power_v4.py cell_types, applied to the planning values before any R20 data):
      vs ThroughputRule, RobustMPC, Fugu: superiority on the 5 main metrics (share of sessions with a stall, mean VMAF, P.1203 O.46, stalls
        per session, Yin QoE) + 3 guard NI cells (start-up 0.25 s, switches 1.0, VMAF p5 1.0);
      vs BOLA: superiority on 4 main metrics, stalls per session NI 0.05 (as R19), + 3 guards;
      vs Pensieve: superiority on the 5 main metrics + start-up and VMAF p5 NI (switches: expected loss, secondary S1);
      vs R15: NI on share with a stall 0.02, mean VMAF 0.5, P.1203 0.05, Yin QoE 50 and the 3 guards (stalls per session: secondary S1).
    Holm at two-sided 0.05. A superiority cell is WON when Holm-rejected, advantage > 0 and z = advantage / bootstrap SD >= ZBAR
    (browser 2.81, simulator 4.0). An NI cell is MET when Holm-rejected.
  * PRIMARY F-normal (48 cells, do no harm): R19n vs each of the 6 other arms, NI on all 8 metrics. Holm at two-sided 0.05.
  * SECONDARY: S1 (slow: R19n vs R15 stalls per session NI 0.05; R19n vs Pensieve switches NI 1.0, an expected loss; 2 cells),
    T (tails: R19n vs each other arm, 36 cells per stratum).
  * Estimator: per-window paired advantage (positive = R19n better); recording-clustered bootstrap within the stratum (analysis14 Boot
    arithmetic, re-implemented exactly), B = 20000, seed 20090, the same resamples for every cell of a stratum.
    sup p = min(1, 2 min((1 + #{b <= 0}) / (B + 1), (1 + #{b >= 0}) / (B + 1))); NI p = min(1, 2 (1 + #{b + margin <= 0}) / (B + 1)).
  * Failed sessions, per contrast (R19n first-named, the other arm second): ARM failure of R19n -> per metric the WORST value over the arms
    that played the window (the registered arms with status ok); of the other arm -> the BEST value; HARNESS_PERSIST of either -> the window
    is dropped for that contrast. Any other missing or non-finite value on a window that should have one refuses the verdict (every cell,
    superiority, NI and tails; prereg 3 and 4.5). A window with no scored arm refuses. HARNESS_PERSIST on > 2 % of the windows = run void.
  * ARM failure rate per stratum and arm, with a > 5 % flag, shown next to every cell that uses the arm (prereg 11).
Levels (prereg 3 / 4.6), per run, stored as *_reached_this_run: SLOW WIN = every F-slow cell won/met; DO NO HARM = every F-normal cell met;
R19n WINS (headline) = SLOW WIN and DO NO HARM; BIG SUCCESS = SLOW WIN and R19n's slow Yin QoE gain over the best of the 5 released
comparators >= 20 % of its mean. A level is CLAIMED only when reached in both runs (--combine); a level reached in one run only is reported
as "reached in the browser only" / "reached in the simulator only". A void run reaches no level.
Descriptive, never binding: natural-mix line, per-month table, sensitivities (complete case, symmetric worst imputation, seeds
20091 to 20095), achieved power at the pre-named planning effects (power_v4.json).
"""
from __future__ import annotations

import argparse, gzip, hashlib, json, math, subprocess, sys, time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ registered constants (prereg V4.1)
B = 20000
SEED = 20090
SENS_SEEDS = (20091, 20092, 20093, 20094, 20095)
ALPHA = 0.05
CHUNK = 500
ZBAR = {"browser": 2.81, "simulator": 4.0}
_P20 = json.loads((Path(__file__).resolve().parent.parent / "pipeline" / "r20" / "draw" / "DRAW20_PARAMS.json").read_text())   # the registered sizes
N_STRATUM = {"browser": {"slow": _P20["browser_slow"], "normal": _P20["browser_normal"]},                 # prereg V4 section 9.1 (from DRAW20_PARAMS.json)
             "simulator": {"slow": _P20["sim_slow"], "normal": _P20["sim_normal"]}}
STRATA = ("slow", "normal")
R19N = "ml"
CAND = R19N                  # the tested arm (V4: R19n is the only ML arm)
R19N_TREE = "4c6f982ecdcc8a99330939899b80acb277128995a89a6f8f9666ae1e4b026a93"   # R19n frozen tree (R19 identity table)
R15 = "r15"
R19_COMPARATORS = ("dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
COMPARATORS = R19_COMPARATORS + ("pensieve",)
OTHERS = (R15,) + COMPARATORS
ARMS = (CAND,) + OTHERS
MAIN = ("any_stall", "vmaf_mean", "p1203_o46", "stall_count", "yin_qoe_bitrate")
GUARDS = {"startup_time_s": 0.25, "switch_count": 1.0, "vmaf_p5": 1.0}
MAIN_MARGIN = {"any_stall": 0.02, "stall_count": 0.05, "vmaf_mean": 0.5, "p1203_o46": 0.05, "yin_qoe_bitrate": 50.0}
# F-slow cell types of R19n vs each other arm (prereg V4 4.2; power_v4.py cell_types(), fixed before any R20 data).
# Default: main metrics superiority, guards NI. Exceptions:
SLOW_NI_MAIN = {("dashjs_bola", "stall_count")} | {(R15, m) for m in ("any_stall", "vmaf_mean", "p1203_o46", "yin_qoe_bitrate")}
SLOW_SECONDARY = {(R15, "stall_count"), ("pensieve", "switch_count")}   # cannot be met at the planned size / expected loss
TAILS = (("startup_time_s", 0.90, 0.10), ("startup_time_s", 0.99, 0.50), ("stall_duration_s", 0.90, 0.50),
         ("stall_duration_s", 0.99, 1.0), ("over5s_stall", None, 0.01), ("worst_stall_s", None, 0.50))
LOWER_BETTER = frozenset({"any_stall", "stall_count", "startup_time_s", "switch_count", "stall_duration_s", "over5s_stall",
                          "worst_stall_s", "rebuffer_ratio", "total_bytes"})
PRIMARY_KEYS = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")      # stored under score["primary"] in the R19 row format
BIG_YIN_GAIN = 0.20
OK_STATUSES = ("ok", "ARM", "HARNESS_PERSIST")
SCORE_KEYS = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean", "p1203_o46", "stall_count", "stall_duration_s", "startup_time_s",
              "switch_count", "vmaf_p5", "worst_stall_s", "total_bytes")
REQUIRED_METRICS = ("yin_qoe_bitrate", "vmaf_mean", "p1203_o46", "stall_count", "startup_time_s", "switch_count", "vmaf_p5",
                    "stall_duration_s", "worst_stall_s")     # every metric a registered cell reads (any_stall / over5s_stall are derived)
LEVELS = ("slow_win", "do_no_harm", "r19n_wins", "big_success")
ARM_FAIL_FLAG = 0.05
LAUNCH_KEYS = ("draw20.json", "draw20_windows.npz")
POWER_FILE = ROOT / "pipeline" / "r20" / "power" / "power_v4.json"
sys.path.insert(0, str(ROOT / "pipeline" / "r20"))
import r20_unseal as UN  # noqa: E402


# ------------------------------------------------------------------ metrics
class Incomplete(ValueError):
    """A value is missing or non-finite where the prereg requires one: the verdict is refused."""


NIIncomplete = Incomplete      # old name


class NonFinite(Incomplete):
    pass


def metric(sc: dict | None, m: str) -> float | None:
    """Per-session value of metric m from a score dict (R19 row format). any_stall and over5s_stall are derived."""
    if sc is None:
        return None
    if m == "any_stall":
        v = metric(sc, "stall_count")
        return None if v is None else float(v > 0)
    if m == "over5s_stall":
        v = metric(sc, "stall_duration_s")
        return None if v is None else float(v > 5.0)
    v = (sc.get("primary") or {}).get(m) if m in PRIMARY_KEYS else None
    v = sc.get(m) if v is None else v
    if v is None:
        return None
    v = float(v)
    if not math.isfinite(v):
        raise NonFinite(f"metric {m}: non-finite value {v}")
    return v


def adv(x: np.ndarray, y: np.ndarray, m: str) -> np.ndarray:
    """Per-window advantage of the first-named arm: positive = first-named arm better."""
    return y - x if m in LOWER_BETTER else x - y


def impute(played: dict, worst: bool, keys=SCORE_KEYS) -> dict:
    """Score dict for a failed session: per metric the WORST (worst=True) or BEST value over the arms that played the window."""
    out = {"primary": {}, "imputed": "worst" if worst else "best"}
    for m in keys:
        v = [x for x in (metric(sc, m) for sc in played.values()) if x is not None]
        r = None if not v else (max(v) if (m in LOWER_BETTER) == worst else min(v))
        out[m] = r
        if m in PRIMARY_KEYS:
            out["primary"][m] = r
    return out


# ------------------------------------------------------------------ bootstrap (arithmetic identical to analysis14.Boot)
class Boot:
    def __init__(self, clusters, b=B, seed=SEED):
        ids = sorted(set(clusters))
        pos = {c: k for k, c in enumerate(ids)}
        self.cl = np.array([pos[c] for c in clusters])
        self.k, self.b, self.seed = len(ids), b, seed

    def weights(self, b=None):
        rng = np.random.default_rng(self.seed)
        b = self.b if b is None else b
        done, pv = 0, np.full(self.k, 1.0 / self.k)
        while done < b:
            n = min(CHUNK, b - done)
            done += n
            yield rng.multinomial(self.k, pv, size=n).astype(float)

    def means_many(self, xs):
        s = np.zeros((self.k, len(xs)))
        c = np.zeros((self.k, len(xs)))
        for j, x in enumerate(xs):
            ok = ~np.isnan(x)
            s[:, j] = np.bincount(self.cl[ok], weights=x[ok], minlength=self.k)
            c[:, j] = np.bincount(self.cl[ok], weights=np.ones(ok.sum()), minlength=self.k)
        out = np.concatenate([(w @ s) / np.maximum(w @ c, 1e-300) for w in self.weights()])
        return [out[:, j] for j in range(len(xs))]

    def quantile_diffs(self, pairs, q):
        """Bootstrap distributions of quantile_q(x) - quantile_q(y) for each (x, y) pair (paired windows, no NaN), same resamples."""
        prep = []
        for x, y in pairs:
            ox, oy = np.argsort(x, kind="stable"), np.argsort(y, kind="stable")
            prep.append(((x[ox], self.cl[ox]), (y[oy], self.cl[oy])))
        out = [[] for _ in pairs]
        for w in self.weights():
            for j, sides in enumerate(prep):
                qs = []
                for sx, cl in sides:
                    cw = np.cumsum(w[:, cl], axis=1)
                    thr = q * cw[:, -1:] - 1e-9
                    qs.append(sx[np.minimum((cw < thr).sum(axis=1), sx.size - 1)])
                out[j].append(qs[0] - qs[1])
        return [np.concatenate(o) for o in out]


def wquantile(x: np.ndarray, q: float) -> float:
    """Inverse of the empirical distribution (same convention as the bootstrap quantile)."""
    o = np.sort(x, kind="stable")
    return float(o[min(int(np.ceil(q * len(o) - 1e-9)) - 1, len(o) - 1)]) if len(o) else float("nan")


def holm(p, alpha=ALPHA):
    n = len(p)
    order = sorted(range(n), key=lambda i: (p[i], i))
    adj, run = [0.0] * n, 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (n - rank) * p[i]))
        adj[i] = run
    return adj, [a <= alpha for a in adj]


def ci(bm, level=0.95):
    lo, hi = np.quantile(bm, [(1 - level) / 2, 1 - (1 - level) / 2])
    return [float(lo), float(hi)]


def p_value(bm, kind, margin, sided):
    nb = len(bm)
    if kind == "NI":
        p1 = (1 + int(np.sum(bm + margin <= 0.0))) / (nb + 1)
        return p1 if sided == 1 else min(1.0, 2.0 * p1)
    p_lo = (1 + int(np.sum(bm <= 0.0))) / (nb + 1)
    if sided == 1:
        return p_lo
    p_hi = (1 + int(np.sum(bm >= 0.0))) / (nb + 1)
    return min(1.0, 2.0 * min(p_lo, p_hi))


def cell_stats(d, bm, kind, margin, sided, comp_mean=None, x_mean=None):
    a = float(np.nanmean(d))
    sd = float(np.std(bm, ddof=1)) if len(bm) > 1 else 0.0
    z = (a / sd) if sd > 0 else (math.copysign(math.inf, a) if a else 0.0)
    out = {"type": kind, "margin": margin, "advantage": a, "boot_sd": sd, "z": z, "ci95": ci(bm),
           "lower95_onesided": float(np.quantile(bm, 0.05)), "lower_two_sided95": float(np.quantile(bm, 0.025)),
           "p": p_value(bm, kind, margin, sided), "n_windows": int(np.sum(~np.isnan(d)))}
    if kind == "NI":
        out["headroom_two_sided95"] = out["lower_two_sided95"] + margin
    if comp_mean is not None:
        out["x_mean"], out["comparator_mean"] = x_mean, comp_mean
    return out


# ------------------------------------------------------------------ data assembly
def norm_slot(s):
    return {"r19n": R19N}.get(s, s)


def load_report(rep: Path):
    prov = json.loads((rep / "provenance.json").read_text())
    wins = json.loads((rep / "windows.json").read_text())
    scores, dup = {}, []
    for r in map(json.loads, gzip.open(rep / "scores.jsonl.gz", "rt")):
        r["arms"] = {norm_slot(k): v for k, v in r["arms"].items()}
        if r["i"] in scores:
            dup.append(r["i"])
        scores[r["i"]] = r
    if dup:
        prov["_duplicate_score_ids"] = dup                  # refused by check_report
    for w in wins:
        w["arms"] = {norm_slot(k): v for k, v in w["arms"].items()}
        w["recording"] = w.get("recording") or str(w["name"]).split("#")[0]
    return prov, wins, scores


def dropped(sx, sy, policy):
    """The only registered reason a window has no value for a contrast: HARNESS_PERSIST of either arm (cc sensitivity: any failure)."""
    return "HARNESS_PERSIST" in (sx, sy) or (policy == "cc" and (sx != "ok" or sy != "ok"))


def require_complete(wins, x, y, m, vx, vy, policy):
    """Refuse when a window that is not dropped for this contrast has no finite value (prereg 3: only HARNESS_PERSIST drops a window)."""
    exp = np.array([not dropped(w["arms"][x]["status"], w["arms"][y]["status"], policy) for w in wins], dtype=bool)
    miss = exp & ~np.isfinite(vx - vy)
    if np.any(miss):
        raise Incomplete(f"{x} vs {y} {m}: missing value on {int(miss.sum())} windows that should have one, first i {[w['i'] for w, k in zip(wins, miss) if k][:5]}")


def contrast_vectors(wins, scores, x, y, metrics, policy="asym"):
    """Per-window score pairs for contrast (x first-named, y second) under the failure policy.
    asym (binding): x ARM -> worst over played arms, y ARM -> best; sym: both worst; cc: complete case. HARNESS_PERSIST -> dropped.
    played arms = the registered ARMS whose session on this window has status ok (prereg 3 "over the arms that played it").
    -> ({m: (vx, vy)} float arrays with NaN where dropped, accounting). x_imputed and y_imputed are counted independently."""
    acct = {"ok": 0, "x_imputed": 0, "y_imputed": 0, "dropped": 0}
    vals = {m: (np.full(len(wins), np.nan), np.full(len(wins), np.nan)) for m in metrics}
    for j, w in enumerate(wins):
        i = w["i"]; sx, sy = w["arms"][x]["status"], w["arms"][y]["status"]
        played = {s: v for s, v in scores[i]["arms"].items() if s in ARMS and (w["arms"].get(s) or {}).get("status") == "ok"}
        if dropped(sx, sy, policy):
            acct["dropped"] += 1; continue
        if not played:
            raise Incomplete(f"window {i}: no arm has a score (cannot impute)")
        scx = played[x] if sx == "ok" else impute(played, True)
        scy = played[y] if sy == "ok" else impute(played, policy == "sym")
        if sx == "ok" and sy == "ok":
            acct["ok"] += 1
        acct["x_imputed"] += sx != "ok"
        acct["y_imputed"] += sy != "ok"
        for m in metrics:
            a, b_ = metric(scx, m), metric(scy, m)
            if a is not None and b_ is not None:
                vals[m][0][j], vals[m][1][j] = a, b_
    return vals, acct


def run_family(wins, scores, cells, boot, sided, zbar, policy="asym", alpha=ALPHA, complete=True):
    """cells: [(x, y, metric, kind, margin)]. Holm over the given cells. -> list of cell dicts.
    complete=True (every R20 use): a missing value on a window not dropped for the contrast refuses, in EVERY cell (superiority and NI).
    complete=False only for the R19 reproduction check of the self-test (R19 configuration)."""
    out, diffs = [], []
    cache = {}
    for x, y, m, kind, mg in cells:
        if (x, y) not in cache:
            cache[(x, y)] = contrast_vectors(wins, scores, x, y, sorted({c[2] for c in cells if c[:2] == (x, y)}), policy)
        vals, acct = cache[(x, y)]
        vx, vy = vals[m]
        if complete:
            require_complete(wins, x, y, m, vx, vy, policy)
        diffs.append(adv(vx, vy, m))
    for (x, y, m, kind, mg), d, bm in zip(cells, diffs, boot.means_many(diffs)):
        vx, vy = cache[(x, y)][0][m]
        c = cell_stats(d, bm, kind, mg, sided, float(np.nanmean(vy)), float(np.nanmean(vx)))
        c.update(x=x, y=y, metric=m, accounting=cache[(x, y)][1])
        out.append(c)
    adj, rej = holm([c["p"] for c in out], alpha)
    for c, a, r in zip(out, adj, rej):
        c["p_holm"], c["holm_reject"] = a, bool(r)
        if c["type"] == "sup":
            c["won"] = bool(r and c["advantage"] > 0 and c["z"] >= zbar)
            c["significant_loss"] = bool(r and c["advantage"] < 0)
        else:
            c["met"] = bool(r)
    return out


def tail_family(wins, scores, boot, sided, alpha=ALPHA):
    """Secondary T: R19n vs each other arm, 6 tail NI cells each (36). Quantile cells: difference of the two quantiles per resample.
    Same completeness refusal as the primary cells (only HARNESS_PERSIST drops a window)."""
    res, mean_cells, mean_d = [], [], []
    for y in OTHERS:
        x = CAND
        vals, _ = contrast_vectors(wins, scores, x, y, ["startup_time_s", "stall_duration_s", "over5s_stall", "worst_stall_s"])
        for m, q, mg in TAILS:
            vx, vy = vals[m]
            require_complete(wins, x, y, m, vx, vy, "asym")
            ok = ~np.isnan(vx - vy)
            if q is None:
                mean_cells.append((x, y, m, mg)); mean_d.append(adv(vx, vy, m)); continue
            sub = Boot([w["recording"] for w, k in zip(wins, ok) if k], boot.b, boot.seed)
            bm = sub.quantile_diffs([(vx[ok], vy[ok])], q)[0]
            bm = -bm if m in LOWER_BETTER else bm
            a = wquantile(vy[ok], q) - wquantile(vx[ok], q) if m in LOWER_BETTER else wquantile(vx[ok], q) - wquantile(vy[ok], q)
            c = cell_stats(np.array([a]), bm, "NI", mg, sided)
            c["advantage"] = a
            c["z"] = a / c["boot_sd"] if c["boot_sd"] > 0 else c["z"]
            c.update(x=x, y=y, metric=f"{m}_p{int(round(q * 100))}", n_windows=int(ok.sum()))
            res.append(c)
    for (x, y, m, mg), d, bm in zip(mean_cells, mean_d, boot.means_many(mean_d)):
        c = cell_stats(d, bm, "NI", mg, sided); c.update(x=x, y=y, metric=m); res.append(c)
    adj, rej = holm([c["p"] for c in res], alpha)
    for c, a, r in zip(res, adj, rej):
        c["p_holm"], c["met"] = a, bool(r)
    return res


def primary_cells(stratum):
    cells = []
    for y in OTHERS:
        for m in MAIN:
            if stratum == "normal":
                cells.append((CAND, y, m, "NI", MAIN_MARGIN[m]))
            elif (y, m) in SLOW_SECONDARY:
                continue
            elif (y, m) in SLOW_NI_MAIN:
                cells.append((CAND, y, m, "NI", MAIN_MARGIN[m]))
            else:
                cells.append((CAND, y, m, "sup", 0.0))
        cells += [(CAND, y, m, "NI", mg) for m, mg in GUARDS.items() if not (stratum == "slow" and (y, m) in SLOW_SECONDARY)]
    return cells


def s1_cells():
    return [(CAND, y, m, "NI", GUARDS.get(m, MAIN_MARGIN.get(m))) for (y, m) in sorted(SLOW_SECONDARY)]


def passed(c):
    return c["won"] if c["type"] == "sup" else c["met"]


def family_summary(cells, n_expected):
    return {"all_pass": len(cells) == n_expected and all(passed(c) for c in cells), "n_cells": len(cells),
            "sup_won": sum(1 for c in cells if c["type"] == "sup" and c["won"]), "n_sup": sum(1 for c in cells if c["type"] == "sup"),
            "ni_met": sum(1 for c in cells if c["type"] == "NI" and c["met"]), "n_ni": sum(1 for c in cells if c["type"] == "NI"),
            "failed_cells": sorted(f"{c['x']}>{c['y']}:{c['metric']}:{c['type']}" for c in cells if not passed(c)),
            "significant_losses": sorted(f"{c['x']}>{c['y']}:{c['metric']}" for c in cells if c["type"] == "sup" and c["significant_loss"])}


def big_success(prim):
    """Slow (this run): every F-slow cell won/met AND R19n's Yin QoE gain over the best of the 5 released comparators >= 20 % of its mean."""
    yin = {c["y"]: c for c in prim if c["metric"] == "yin_qoe_bitrate" and c["y"] in COMPARATORS}
    best = max(yin, key=lambda k: yin[k]["comparator_mean"])
    g = yin[best]["advantage"] / yin[best]["comparator_mean"]
    win = len(prim) == len(primary_cells("slow")) and all(passed(c) for c in prim)
    return {"big_success_reached_this_run": bool(win and g >= BIG_YIN_GAIN), "slow_win_reached_this_run": win, "best_released_comparator_yin": best, "yin_gain_vs_best": g,
            "yin_gain_vs_best_lower95_descriptive": yin[best]["ci95"][0] / yin[best]["comparator_mean"], "threshold": BIG_YIN_GAIN}


def analyse_stratum(wins, scores, run, b=B, seed=SEED, policy="asym", with_secondary=True):
    st = {w["stratum"] for w in wins}
    if len(st) != 1:
        raise ValueError(f"analyse_stratum needs one stratum, got {st}")
    st = st.pop()
    boot = Boot([w["recording"] for w in wins], b, seed)
    afr = arm_failure_rate(wins)
    prim = run_family(wins, scores, primary_cells(st), boot, 2, ZBAR[run], policy)
    res = {"n_windows": len(wins), "n_recordings": boot.k, "arm_failure_rate": afr, "primary": prim,
           "primary_summary": family_summary(prim, len(primary_cells(st)))}
    if with_secondary:
        if st == "slow":
            res["secondary_s1"] = run_family(wins, scores, s1_cells(), boot, 2, ZBAR[run], policy)
        res["secondary_tails"] = tail_family(wins, scores, boot, 2)
        res["tail_cells_not_shown_noninferior"] = sorted(f"{c['x']}>{c['y']}:{c['metric']}" for c in res["secondary_tails"] if not c["met"])
    for fam in ("primary", "secondary_s1", "secondary_tails"):
        for c in res.get(fam, []):                     # prereg 11: the arm's failure rate next to every contrast that uses it
            c["arm_failure_rate"], c["arm_failure_over_5pct"] = afr[c["y"]]["rate"], afr[c["y"]]["over_5pct"]
            c["arm_failure_rate_x"], c["arm_failure_over_5pct_x"] = afr[c["x"]]["rate"], afr[c["x"]]["over_5pct"]
    return res


def arm_failure_rate(wins):
    """Per arm, on the windows given (one stratum): share of its sessions with class ARM; over_5pct = rate > 5 % (prereg 11)."""
    n = len(wins)
    out = {}
    for s in ARMS:
        k = sum(1 for w in wins if w["arms"][s]["status"] == "ARM")
        r = k / n if n else 0.0
        out[s] = {"n_arm_failures": k, "n_sessions": n, "rate": r, "over_5pct": bool(r > ARM_FAIL_FLAG)}
    return out


def natural_mix(by, share):
    """One descriptive line per contrast R19n vs other arm and main metric: share x slow advantage + (1 - share) x normal advantage."""
    def advs(blk):
        out = {}
        for c in blk.get("primary", []) + blk.get("secondary_s1", []):
            if c["metric"] in MAIN:
                out[(c["y"], c["metric"])] = c["advantage"]
        return out
    s, n = advs(by["slow"]), advs(by["normal"])
    return {f"{CAND}>{y}:{m}": share * s[(y, m)] + (1 - share) * n[(y, m)] for (y, m) in s if (y, m) in n}


def per_month(wins, scores):
    out = {}
    for mo in sorted({str(w.get("month")) for w in wins}):
        for st in STRATA:
            sub = [w for w in wins if str(w.get("month")) == mo and w["stratum"] == st]
            for y in OTHERS if sub else ():
                vals, _ = contrast_vectors(sub, scores, CAND, y, MAIN)
                out.setdefault(f"{mo}:{st}", {})[f"{CAND}>{y}"] = {m: float(np.nanmean(adv(*vals[m], m))) for m in MAIN} | {"n": len(sub)}
    return out


def achieved_power(by, run):
    """Power at the PRE-NAMED planning effects of power_v4.json with this run's bootstrap SD: Phi(effect / sd - zcrit). No observed-effect power."""
    if not POWER_FILE.exists():
        return None
    name = {"r19n": R19N, "r15": R15, "thr": "dashjs_throughput", "bola": "dashjs_bola", "rmpc": "robustmpc", "fugu": "fugu", "pensieve": "pensieve"}
    mkey = {"any_stall": "any_stall", "vmaf_mean": "vmaf_mean", "p1203": "p1203_o46", "stall_count": "stall_count", "yin_qoe": "yin_qoe_bitrate",
            "startup_s": "startup_time_s", "switches": "switch_count", "vmaf_p5": "vmaf_p5"}
    Phi = lambda v: 0.5 * math.erfc(-v / math.sqrt(2.0))  # noqa: E731
    out, pr = {}, {"browser": "browser", "simulator": "sim"}[run]
    for p in json.load(open(POWER_FILE))["cells"]:
        if p["run"] != pr or p["n"] != N_STRATUM[run][p["stratum"]]:
            continue
        c = next((o for o in by[p["stratum"]]["primary"] if (o["y"], o["metric"], o["type"]) == (name[p["other"]], mkey[p["metric"]], p["type"])), None)
        if c and c["boot_sd"] > 0:
            out[f"{p['stratum']}:{CAND}>{c['y']}:{c['metric']}:{c['type']}"] = float(Phi(p["effect"] / c["boot_sd"] - p["z_crit"]))
    return out


# ------------------------------------------------------------------ checks and main
def launch_mismatch(prov, launch):
    """prov.draw_files_sha256 must equal the launch line {"draw20.json": sha, "draw20_windows.npz": sha} (--launch-shas FILE); mandatory."""
    if not isinstance(launch, dict) or any(not isinstance(launch.get(k), str) or len(launch[k]) != 64 for k in LAUNCH_KEYS):
        return [f"no usable launch-line shas (--launch-shas FILE with {LAUNCH_KEYS}, 64-hex each)"]
    got = prov.get("draw_files_sha256") or {}
    return [f"draw file sha256 differs from the launch line: {k} report {got.get(k)} != launch {launch[k]}" for k in LAUNCH_KEYS if got.get(k) != launch[k]]


def draw_mismatch(wins, run, draw):
    """The report window set must be the registered one: browser = draw20.json windows with browser true, simulator = all; (i, stratum, month,
    name) equal for every window; ids unique."""
    if not isinstance(draw, dict) or not isinstance(draw.get("windows"), list):
        return ["no usable draw20.json (--draw-json PATH)"]
    reasons = []
    ids = [w.get("i") for w in wins]
    if len(set(ids)) != len(ids):
        dup = sorted({i for i in ids if ids.count(i) > 1})
        reasons.append(f"duplicate window ids in windows.json: {dup[:5]}")
    exp = {d["i"]: d for d in draw["windows"] if run == "simulator" or d.get("browser") is True}
    got = {w.get("i"): w for w in wins}
    if set(got) != set(exp):
        reasons.append(f"window set differs from draw20.json ({run}): {len(set(exp) - set(got))} missing, {len(set(got) - set(exp))} not in the draw, "
                       f"first missing {sorted(set(exp) - set(got))[:5]}, first extra {sorted(set(got) - set(exp), key=str)[:5]}")
    bad = [i for i in sorted(set(got) & set(exp)) if tuple(str(got[i].get(k)) for k in ("stratum", "month", "name")) != tuple(str(exp[i].get(k)) for k in ("stratum", "month", "name"))]
    if bad:
        reasons.append(f"{len(bad)} windows whose (stratum, month, name) differ from draw20.json, first {bad[:5]}")
    return reasons


def check_report(prov, wins, scores, run, n_stratum, launch=None, draw=None):
    """n_stratum: {"slow": N, "normal": N}; launch: the --launch-shas dict; draw: the parsed draw20.json. -> list of refusal reasons."""
    reasons = []
    if prov.get("verdict_input") != "OK":
        reasons.append(f"report is {prov.get('verdict_input')}: {prov.get('refusal_reasons')}")
    arms = [norm_slot(a) for a in prov.get("arms", [])]
    if sorted(arms) != sorted(ARMS):
        reasons.append(f"arm list {arms} != {list(ARMS)}")
    for st in STRATA:
        n = sum(1 for w in wins if w["stratum"] == st)
        if n != n_stratum[st]:
            reasons.append(f"stratum {st}: {n} windows != {n_stratum[st]}")
    if len(wins) != sum(n_stratum.values()):
        reasons.append(f"{len(wins)} windows != {sum(n_stratum.values())}")
    reasons += launch_mismatch(prov, launch)
    reasons += draw_mismatch(wins, run, draw)
    bad = [(w["i"], s) for w in wins for s in ARMS if w["arms"].get(s, {}).get("status") not in OK_STATUSES]
    if bad:
        reasons.append(f"{len(bad)} (window, arm) pairs neither a row nor a classified failure, first {bad[:5]}")
    extra = [(w["i"], s) for w in wins for s in w["arms"] if s not in ARMS]
    if extra:
        reasons.append(f"{len(extra)} sessions of a slot outside the registered arms in windows.json, first {extra[:5]}")
    if run == "browser":
        if len(prov.get("env_values", [])) != 1 or "null" in prov.get("env_values", []):
            reasons.append("browser environment identity not single-valued")
        if not prov.get("env_hardware"):
            reasons.append("no worker hardware record (env_hardware) in the provenance (prereg section 12)")
    tree = ((prov.get("identity_table") or {}).get(R19N) or (prov.get("identity_table") or {}).get("r19n") or {}).get("tree_sha256")
    if tree != R19N_TREE:
        reasons.append(f"identity table: ml tree_sha256 {tree} != R19n {R19N_TREE[:12]}... (prereg 1)")
    if prov.get("natural_slow_share") is None:
        reasons.append("no natural_slow_share")
    if prov.get("_duplicate_score_ids"):
        reasons.append(f"duplicate window ids in scores.jsonl.gz: {prov['_duplicate_score_ids'][:5]}")
    if bad or extra:
        return reasons
    if set(scores) != {w["i"] for w in wins}:
        reasons.append("scores.jsonl.gz does not cover exactly the windows")
        return reasons
    for w in wins:
        sc = scores[w["i"]]["arms"]
        if not sc:
            reasons.append(f"window {w['i']}: no arm has a score (prereg 3: refuses)"); break
        out = [s for s in sc if s not in ARMS]
        nok = [s for s in sc if s in ARMS and w["arms"][s]["status"] != "ok"]
        if out:
            reasons.append(f"window {w['i']}: score of a slot outside the registered arms {out}")
        if nok:
            reasons.append(f"window {w['i']}: score for a session that is not ok {[(s, w['arms'][s]['status']) for s in nok]}")
        if out or nok:
            break
        if any(w["arms"][s]["status"] == "ok" and s not in sc for s in ARMS):
            reasons.append(f"window {w['i']}: ok session without a score"); break
        miss = []
        for s in sc:
            for m in REQUIRED_METRICS:
                try:
                    if metric(sc[s], m) is None:
                        miss.append((s, m, "missing"))
                except NonFinite:
                    miss.append((s, m, "non-finite"))
        if miss:
            reasons.append(f"window {w['i']}: ok session with a missing or non-finite registered metric {miss[:4]}"); break
    return reasons


def verdict(prov, wins, scores, run, b=B, seed=SEED, sensitivities=True):
    by = {st: analyse_stratum([w for w in wins if w["stratum"] == st], scores, run, b, seed) for st in STRATA}
    persist = {w["i"] for w in wins if any(w["arms"][s]["status"] == "HARNESS_PERSIST" for s in ARMS)}
    void = len(persist) > 0.02 * len(wins)
    slow_win = by["slow"]["primary_summary"]["all_pass"]
    dnh = by["normal"]["primary_summary"]["all_pass"]
    bs = big_success(by["slow"]["primary"])
    if void:
        bs["big_success_reached_this_run"] = False; bs["slow_win_reached_this_run"] = False
    res = {"run": run, "B": b, "seed": seed, "zbar": ZBAR[run], "alpha_two_sided_per_family": ALPHA,
           "strata": by,
           "levels": {"slow_win_reached_this_run": slow_win and not void, "do_no_harm_reached_this_run": dnh and not void,
                      "r19n_wins_reached_this_run": slow_win and dnh and not void,
                      "big_success_reached_this_run": bs["big_success_reached_this_run"],
                      "note": "this run only; a level is claimed only when reached in BOTH runs (prereg 3 / 4.6; r20_verdict.py --combine)"},
           "big_success_slow": bs,
           "arm_failure_rate": {st: by[st]["arm_failure_rate"] for st in STRATA},
           "natural_mix_descriptive": natural_mix(by, prov["natural_slow_share"]), "natural_slow_share": prov["natural_slow_share"],
           "per_month_descriptive": per_month(wins, scores), "achieved_power": achieved_power(by, run),
           "harness_persist_windows": len(persist), "harness_persist_over_2pct": void, "result_void": void}
    if sensitivities:
        sens = {}
        for label, pol, sd in [("cc", "cc", seed), ("sym", "sym", seed)] + [(f"seed_{x}", "asym", x) for x in SENS_SEEDS]:
            sens[label] = {}
            for st in STRATA:
                r = analyse_stratum([w for w in wins if w["stratum"] == st], scores, run, b, sd, pol, False)
                sens[label][st] = {"all_pass": r["primary_summary"]["all_pass"], "failed_cells": r["primary_summary"]["failed_cells"],
                                   "min_z_sup": min((c["z"] for c in r["primary"] if c["type"] == "sup"), default=None)}
        res["sensitivities_descriptive"] = sens
    return res


def _jd(o):
    return float(o) if isinstance(o, (np.floating, np.integer)) else bool(o) if isinstance(o, np.bool_) else str(o)


def level_line(res):
    lv = res["levels"]
    return (f"[{res['run']}] (this run; a claim needs both runs) slow win {lv['slow_win_reached_this_run']} | do no harm {lv['do_no_harm_reached_this_run']}"
            f" | R19n wins {lv['r19n_wins_reached_this_run']} | big success {lv['big_success_reached_this_run']}"
            + (" | VOID (HARNESS_PERSIST > 2 %)" if res.get("result_void") else ""))


def combine(browser, simulator):
    """Prereg 3 / 4.6: a level is claimed only when reached in both runs. -> combined record with one label per level."""
    if browser.get("run") != "browser" or simulator.get("run") != "simulator":
        raise ValueError(f"--combine needs the browser verdict first and the simulator verdict second (got {browser.get('run')}, {simulator.get('run')})")
    out = {"levels": {}, "inputs": {"browser_code": browser.get("code"), "simulator_code": simulator.get("code"),
                                    "browser_void": bool(browser.get("result_void")), "simulator_void": bool(simulator.get("result_void"))}}
    for k in LEVELS:
        key = f"{k}_reached_this_run"
        rb = bool(browser["levels"][key]) and not browser.get("result_void")
        rs = bool(simulator["levels"][key]) and not simulator.get("result_void")
        label = "reached in both" if rb and rs else "reached in the browser only" if rb else "reached in the simulator only" if rs else "not reached"
        out["levels"][k] = {"claimed": rb and rs, "browser": rb, "simulator": rs, "label": label}
    return out


def main(argv=None, *, _guard=True, _unseal_guard=None, _root=ROOT, _n_stratum=None, _b=B, _sensitivities=True):
    ap = argparse.ArgumentParser()
    ap.add_argument("--report"); ap.add_argument("--run", choices=["browser", "simulator"]); ap.add_argument("--out")
    ap.add_argument("--mode", choices=["verify", "unseal"], default="verify")
    ap.add_argument("--launch-shas"); ap.add_argument("--draw-json")
    ap.add_argument("--combine", nargs=2, metavar=("BROWSER_JSON", "SIM_JSON"))
    ap.add_argument("--selftest", action="store_true"); ap.add_argument("--r19-report"); ap.add_argument("--r19-verdict")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest(a.r19_report, a.r19_verdict)
    if a.combine:
        cb = combine(json.loads(Path(a.combine[0]).read_text()), json.loads(Path(a.combine[1]).read_text()))
        cb["inputs"].update(browser_json=a.combine[0], simulator_json=a.combine[1],
                            browser_json_sha256=hashlib.sha256(Path(a.combine[0]).read_bytes()).hexdigest(),
                            simulator_json_sha256=hashlib.sha256(Path(a.combine[1]).read_bytes()).hexdigest())
        if a.out:
            Path(a.out).mkdir(parents=True, exist_ok=True)
            (Path(a.out) / "r20_combined.json").write_text(json.dumps(cb, indent=1))
        for k, v in cb["levels"].items():
            print(f"{k}: {v['label']} (claimed {v['claimed']})")
        return 0
    if not (a.report and a.run and a.out and a.launch_shas and a.draw_json):
        ap.error("--report, --run, --out, --launch-shas and --draw-json are required (or --combine / --selftest)")
    if _guard:
        for g in ("sealed_guard.py", "r20_sealed_check.py"):
            gp = ROOT / "realdash14" / g
            if not gp.exists():
                print(f"REFUSED: {gp} missing"); return 2
            if subprocess.run([sys.executable, "-I", str(gp)]).returncode:
                print(f"REFUSED: {g}"); return 2
    try:
        launch = json.loads(Path(a.launch_shas).read_text())
    except Exception as e:                                         # noqa: BLE001
        launch = None; print(f"(launch shas unreadable: {e})")
    try:
        draw_bytes = Path(a.draw_json).read_bytes(); draw = json.loads(draw_bytes)
    except Exception as e:                                         # noqa: BLE001
        draw_bytes, draw = b"", None; print(f"(draw20.json unreadable: {e})")
    prov, wins, scores = load_report(Path(a.report))
    reasons = check_report(prov, wins, scores, a.run, _n_stratum or N_STRATUM[a.run], launch, draw)
    if isinstance(launch, dict) and draw is not None and hashlib.sha256(draw_bytes).hexdigest() != launch.get("draw20.json"):
        reasons.append(f"--draw-json sha256 {hashlib.sha256(draw_bytes).hexdigest()[:12]}... != launch line draw20.json")
    if reasons:
        print("REFUSED (no reduced-N or partial analysis exists):", *reasons, sep="\n  "); return 2
    print(f"{len(wins)} windows x {len(ARMS)} arms accounted (VERIFY: no outcome value computed)")
    if a.mode == "verify":
        print("VERIFY PASS (nothing scored)"); return 0
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    # single look (prereg 11): unblock header on origin/main, no earlier output anywhere, marker committed and pushed BEFORE any value is computed
    un = (_unseal_guard or UN.guard)(a.run, _root, out, " ".join(sys.argv if argv is None else ["r20_verdict.py", *argv]))
    res = verdict(prov, wins, scores, a.run, b=_b, sensitivities=_sensitivities)
    res["unseal"] = un
    res["launch_shas"] = launch
    res["provenance"] = {k: prov.get(k) for k in ("report_commit", "tips", "identity_table_sha256", "draw_files_sha256", "natural_slow_share", "identity_table", "env_hardware")}
    res["code"] = {"commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
                   "r20_verdict_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   "r20_unseal_sha256": hashlib.sha256(Path(UN.__file__).read_bytes()).hexdigest()}
    (out / UN.verdict_name(a.run)).write_text(json.dumps(res, indent=1, default=_jd))
    print(level_line(res))
    return 0


# ------------------------------------------------------------------ self-test
GAIN = {R19N: 1.0, R15: 0.97}


def _synthetic(n_per=60, effect=1.0, seed=1, fail=None):
    """Synthetic report: 2 strata x n_per windows, 3 windows per recording. Gains (x effect): R19n 1.0, R15 0.97, comparators 0."""
    rng = np.random.default_rng(seed)
    wins, scores = [], {}
    for st in STRATA:
        for k in range(n_per):
            i = len(wins)
            w = {"i": i, "name": f"{st}rec{k // 3}#{k % 3}", "stratum": st, "month": "2026-01" if k % 2 else "2026-02",
                 "arms": {s: {"status": "ok"} for s in ARMS}}
            base = rng.normal(0, 1)
            ml_noise = rng.normal(0, 0.3 if st == "slow" else 0.2)   # one stall draw shared by R19n and R15 (equal stall behaviour)
            sc = {}
            for s in ARMS:
                g = effect * GAIN.get(s, 0.0)
                st_g = effect * (1.0 if s in GAIN else 0.0)                 # stalls: R19n and R15 equal; comparators worse
                nz = ml_noise if s in GAIN else rng.normal(0, 0.3 if st == "slow" else 0.2)
                stalls = max(0, int(round(2 - 2 * st_g + nz))) if st == "slow" else max(0, int(round(0.6 - 0.6 * st_g + nz)))
                sc[s] = {"primary": {"yin_qoe_bitrate": 2000 + 800 * g + 50 * base + rng.normal(0, 30), "rebuffer_ratio": 0.0, "vmaf_mean": 85 + 4 * g + base + rng.normal(0, 0.1)},
                         "p1203_o46": 3.2 + 0.5 * g + rng.normal(0, 0.01), "stall_count": stalls, "stall_duration_s": 1.5 * stalls + abs(rng.normal(0, 0.2)),
                         "startup_time_s": 1.0 + rng.normal(0, 0.02), "switch_count": 10 - 5 * g + rng.normal(0, 0.2), "vmaf_p5": 70 + 5 * g + rng.normal(0, 0.3),
                         "worst_stall_s": 1.0 * stalls, "total_bytes": 1e7}
            if fail:
                for s, kind in fail.get(i, {}).items():
                    w["arms"][s]["status"] = kind; sc.pop(s)
            w["recording"] = w["name"].split("#")[0]
            wins.append(w); scores[i] = {"i": i, "arms": sc}
    prov = {"verdict_input": "OK", "arms": list(ARMS), "natural_slow_share": 0.04, "env_values": ["x"], "env_hardware": {"cpu": "x"},
            "identity_table": {R19N: {"config": "r19n", "tree_sha256": R19N_TREE}}, "draw_files_sha256": dict(SYN_LAUNCH)}
    return prov, wins, scores


SYN_LAUNCH = {"draw20.json": "a" * 64, "draw20_windows.npz": "b" * 64}


def _syn_draw(wins, extra_sim=2):
    """A draw20.json for a synthetic report: its windows (browser true) plus extra_sim simulator-only windows."""
    d = [{"i": w["i"], "name": w["name"], "stratum": w["stratum"], "month": w["month"], "browser": True} for w in wins]
    d += [{"i": len(wins) + k, "name": f"simonly{k}#0", "stratum": "slow", "month": "2026-01", "browser": False} for k in range(extra_sim)]
    return {"windows": d}


def _write_report(d: Path, prov, wins, scores, rename_ml=None):
    d.mkdir(parents=True, exist_ok=True)
    (d / "provenance.json").write_text(json.dumps(prov))
    ws = [dict(w, arms={(rename_ml if (rename_ml and k == R19N) else k): v for k, v in w["arms"].items()}) for w in wins]
    (d / "windows.json").write_text(json.dumps(ws))
    with gzip.open(d / "scores.jsonl.gz", "wt") as f:
        for w in wins:
            r = scores[w["i"]]
            f.write(json.dumps({"i": r["i"], "arms": {(rename_ml if (rename_ml and k == R19N) else k): v for k, v in r["arms"].items()}}) + "\n")
    return d


class _FakeGit:
    """Injectable git runner for the unseal-guard self-test: nothing is fetched, committed or pushed for real."""
    def __init__(self, decisions, branches=None, url="https://github.com/lfalconl/fc-abr-ml.git"):
        self.decisions, self.branches, self.url, self.calls = decisions, dict(branches or {}), url, []

    def __call__(self, root, *a, check=True):
        import types
        self.calls.append(a)
        r = types.SimpleNamespace(returncode=0, stdout="", stderr="")
        if a[:1] == ("show",):
            r.stdout = self.decisions
        elif a[:2] == ("ls-remote", "--heads"):
            pat = a[3].replace("refs/heads/", "")
            hit = {b: t for b, t in self.branches.items() if (b.startswith(pat[:-1]) if pat.endswith("*") else b == pat)}
            r.stdout = "".join(f"{t}\trefs/heads/{b}\n" for b, t in hit.items())
        elif a[:2] == ("remote", "get-url"):
            r.stdout = self.url
        elif a[:1] == ("rev-parse",):
            r.stdout = "f" * 40
        elif a[:1] == ("push",):
            self.branches[a[2].split("refs/heads/")[1]] = "f" * 40
        return r


def selftest(r19_report=None, r19_verdict=None):
    import os, tempfile
    ok = True

    def check(cond, msg):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + msg)
        ok = ok and bool(cond)

    def raises(fn, exc, text=""):
        try:
            fn()
        except exc as e:                                            # noqa: PERF203
            return text in str(e)
        return False

    N60 = {"slow": 60, "normal": 60}
    tmp = Path(tempfile.mkdtemp(prefix="r20v_selftest_"))
    adj, rej = holm([0.01, 0.04, 0.03, 0.005])
    check(np.allclose(adj, [0.03, 0.06, 0.06, 0.02]) and rej == [True, False, False, True], "holm step-down")
    sA = {"primary": {"vmaf_mean": 80.0}, "stall_count": 2, "stall_duration_s": 6.0}
    sB = {"primary": {"vmaf_mean": 90.0}, "stall_count": 0, "stall_duration_s": 0.0}
    check(metric(sA, "any_stall") == 1.0 and metric(sB, "any_stall") == 0.0 and metric(sA, "over5s_stall") == 1.0, "derived metrics")
    check(raises(lambda: metric({"primary": {"vmaf_mean": float("nan")}}, "vmaf_mean"), NonFinite)
          and raises(lambda: metric({"stall_count": float("inf")}, "any_stall"), NonFinite), "metric() refuses NaN / inf (defect 1)")
    wv, bv = impute({"a": sA, "b": sB}, True), impute({"a": sA, "b": sB}, False)
    check(wv["primary"]["vmaf_mean"] == 80 and wv["stall_count"] == 2 and bv["primary"]["vmaf_mean"] == 90 and bv["stall_count"] == 0, "imputation worst/best")
    # registered cell lists
    ps, pn = primary_cells("slow"), primary_cells("normal")
    check(len(ps) == 46 and len(pn) == 48 and len(s1_cells()) == 2, "family sizes 46 / 48 / 2")
    kind = {(y, m): k for x, y, m, k, mg in ps}
    check(kind[("dashjs_bola", "stall_count")] == "NI" and kind[(R15, "yin_qoe_bitrate")] == "NI" and kind[(R15, "switch_count")] == "NI"
          and (R15, "stall_count") not in kind and ("pensieve", "switch_count") not in kind and kind[("pensieve", "stall_count")] == "sup"
          and kind[("fugu", "vmaf_mean")] == "sup" and all(k == "NI" for *_, k, mg in pn) and all(x == R19N for x, *_ in ps), "V4 cell types")

    # ---- the synthetic report goes through the file format: _write_report -> load_report -> check_report / main(--mode verify)
    prov, wins, scores = _synthetic(effect=1.0)
    draw = _syn_draw(wins)
    (tmp / "draw20.json").write_text(json.dumps(draw))
    launch = dict(SYN_LAUNCH, **{"draw20.json": hashlib.sha256((tmp / "draw20.json").read_bytes()).hexdigest()})
    (tmp / "launch.json").write_text(json.dumps(launch))
    prov["draw_files_sha256"] = dict(launch)

    def verify(rep_dir, run="browser", draw_path=tmp / "draw20.json", launch_path=tmp / "launch.json", n=N60):
        return main(["--report", str(rep_dir), "--run", run, "--mode", "verify", "--out", str(tmp / "vout"), "--launch-shas", str(launch_path),
                     "--draw-json", str(draw_path)], _guard=False, _n_stratum=n)

    good = _write_report(tmp / "good", prov, wins, scores, rename_ml="r19n")
    lp, lw, ls = load_report(good)
    check(all(CAND in w["arms"] and "r19n" not in w["arms"] for w in lw) and all(CAND in r["arms"] for r in ls.values()),
          "row name r19n is read as the ml slot (through load_report)")
    check(not check_report(lp, lw, ls, "browser", N60, launch, draw), "synthetic report (written and re-loaded) passes the checks")
    check(verify(good) == 0, "main(--mode verify) on the written synthetic report: VERIFY PASS")
    rs = check_report(lp, lw, ls, "simulator", N60, launch, draw)
    check(any("window set differs" in r for r in rs), "simulator run: the report must hold ALL draw20.json windows, not the browser tier")
    rb = check_report(lp, lw, ls, "browser", N60, launch, {"windows": [dict(d, browser=d["i"] % 2 == 0) for d in draw["windows"]]})
    check(any("window set differs" in r for r in rb), "browser run: the report must hold exactly the browser:true windows")

    # defect 4: duplicate id, relabelled stratum, wrong sha, wrong draw file
    wd = json.loads(json.dumps(wins)); sd = {k: dict(v) for k, v in scores.items()}
    wd[1] = dict(json.loads(json.dumps(wd[0]))); sd.pop(1)
    check(verify(_write_report(tmp / "dup", prov, wd, sd)) == 2 and any("duplicate window ids" in r for r in check_report(prov, wd, sd, "browser", N60, launch, draw)),
          "refuses a duplicated window id (window 0 twice, window 1 missing) (defect 4)")
    wr = json.loads(json.dumps(wins)); wr[0]["stratum"], wr[60]["stratum"] = "normal", "slow"
    check(verify(_write_report(tmp / "relabel", prov, wr, scores)) == 2 and any("(stratum, month, name) differ" in r for r in check_report(prov, wr, scores, "browser", N60, launch, draw)),
          "refuses relabelled strata (counts unchanged) (defect 4)")
    pw = dict(prov, draw_files_sha256=dict(launch, **{"draw20_windows.npz": "c" * 64}))
    check(verify(_write_report(tmp / "badsha", pw, wins, scores)) == 2 and any("differs from the launch line" in r for r in check_report(pw, wins, scores, "browser", N60, launch, draw)),
          "refuses a report whose draw-file sha differs from the launch line (defect 4)")
    (tmp / "draw_other.json").write_text(json.dumps(draw) + " ")
    check(verify(good, draw_path=tmp / "draw_other.json") == 2, "refuses a --draw-json whose sha256 differs from the launch line (defect 4)")
    check(any("launch-line" in r for r in check_report(prov, wins, scores, "browser", N60, None, draw)) and
          any("draw20.json" in r for r in check_report(prov, wins, scores, "browser", N60, launch, None)), "launch shas and draw20.json are mandatory")

    r1 = verdict(prov, wins, scores, "browser", sensitivities=False)
    r2 = verdict(prov, wins, scores, "browser", sensitivities=False)
    check(json.dumps(r1, default=_jd) == json.dumps(r2, default=_jd), "deterministic in (B, seed)")
    lv = r1["levels"]
    check(lv["slow_win_reached_this_run"], f"strong effect: slow win {r1['strata']['slow']['primary_summary']['failed_cells'][:4]}")
    check(lv["do_no_harm_reached_this_run"], f"strong effect: do no harm {r1['strata']['normal']['primary_summary']['failed_cells'][:4]}")
    check(lv["big_success_reached_this_run"] and r1["big_success_slow"]["big_success_reached_this_run"] and lv["r19n_wins_reached_this_run"],
          "strong effect: R19n wins and big success (this run)")
    check(len(r1["strata"]["slow"]["secondary_tails"]) == 36 and len(r1["strata"]["slow"]["secondary_s1"]) == 2, "secondary sizes 36 / 2")
    check(all("arm_failure_rate" in c and "arm_failure_rate_x" in c for st in STRATA for f in ("primary", "secondary_tails") for c in r1["strata"][st][f])
          and r1["arm_failure_rate"]["slow"]["fugu"]["rate"] == 0.0, "arm failure rate next to every cell (defect 6)")
    check("this run; a claim needs both runs" in level_line(r1), "level line says 'this run; a claim needs both runs' (defect 5)")
    prov0, wins0, scores0 = _synthetic(effect=0.0, seed=2)
    r0 = verdict(prov0, wins0, scores0, "browser", sensitivities=False)
    check(all(not c["won"] for c in r0["strata"]["slow"]["primary"] if c["type"] == "sup") and not r0["levels"]["slow_win_reached_this_run"], "null effect: no superiority cell won, no slow win")
    check(not r0["big_success_slow"]["big_success_reached_this_run"], "null effect: no big success")

    # ---- failed sessions
    provf, winsf, scoresf = _synthetic(effect=1.0, fail={0: {CAND: "ARM"}, 1: {"fugu": "ARM"}, 2: {"dashjs_bola": "HARNESS_PERSIST"}, 3: {CAND: "ARM", "fugu": "ARM"}})
    vals, acct = contrast_vectors(winsf, scoresf, CAND, "fugu", ["vmaf_mean"])
    check(vals["vmaf_mean"][0][0] == min(metric(s, "vmaf_mean") for s in scoresf[0]["arms"].values()), "ARM failure of the first-named arm -> worst value")
    check(vals["vmaf_mean"][1][1] == max(metric(s, "vmaf_mean") for s in scoresf[1]["arms"].values()), "ARM failure of the second-named arm -> best value")
    check(acct["x_imputed"] == 2 and acct["y_imputed"] == 2 and acct["ok"] == len(winsf) - 3, f"x_imputed and y_imputed counted independently {acct} (defect 6)")
    v2, a2 = contrast_vectors(winsf, scoresf, CAND, "dashjs_bola", ["vmaf_mean"])
    check(np.isnan(v2["vmaf_mean"][0][2]) and a2["dropped"] == 1, "HARNESS_PERSIST -> dropped for that contrast")
    afr = arm_failure_rate([w for w in winsf if w["stratum"] == "slow"])
    check(abs(afr["fugu"]["rate"] - 2 / 60) < 1e-12 and not afr["fugu"]["over_5pct"], "arm failure rate per stratum and arm")
    provg, winsg, scoresg = _synthetic(effect=1.0, fail={k: {"fugu": "ARM"} for k in range(4)})
    rg = analyse_stratum([w for w in winsg if w["stratum"] == "slow"], scoresg, "browser", b=200, with_secondary=False)
    check(rg["arm_failure_rate"]["fugu"]["over_5pct"] and all(c["arm_failure_over_5pct"] for c in rg["primary"] if c["y"] == "fugu")
          and not any(c["arm_failure_over_5pct"] for c in rg["primary"] if c["y"] == "robustmpc"), "ARM > 5 % in a stratum flagged on every cell using that arm (defect 6)")

    # defect 7: imputation pool = registered arms with status ok; check_report refuses stray scores
    provp, winsp, scoresp = _synthetic(effect=1.0, fail={1: {"fugu": "ARM"}})
    scoresp[1]["arms"]["fugu"] = {"primary": {"vmaf_mean": 999.0}}                 # score row of the failed session
    scoresp[1]["arms"]["pensieve_norepl"] = {"primary": {"vmaf_mean": 999.0}}      # unregistered slot
    vp, _ = contrast_vectors(winsp, scoresp, CAND, "fugu", ["vmaf_mean"])
    ref = max(metric(scoresp[1]["arms"][s_], "vmaf_mean") for s_ in ARMS if s_ != "fugu")
    check(vp["vmaf_mean"][1][1] == ref, "imputation pool = registered arms that played with status ok (no 999 from a failed / unregistered slot) (defect 7)")
    provp["draw_files_sha256"] = dict(launch)
    rp = check_report(provp, winsp, scoresp, "browser", N60, launch, draw)
    check(any("not ok" in r for r in rp), "refuses a score for a session that is not ok (defect 7)")
    scoresp[1]["arms"].pop("fugu")
    check(any("outside the registered arms" in r for r in check_report(provp, winsp, scoresp, "browser", N60, launch, draw)), "refuses a score of a slot outside the 7 arms (defect 7)")

    provb, winsb, scoresb = _synthetic(); winsb[3]["arms"]["pensieve"]["status"] = "MISSING"; provb["draw_files_sha256"] = dict(launch)
    check(any("neither a row" in r for r in check_report(provb, winsb, scoresb, "browser", N60, launch, draw)), "refuses an unclassified session")
    check(any("windows !=" in r for r in check_report(prov, wins, scores, "browser", N_STRATUM["browser"], launch, draw)), "refuses a wrong N")
    provc = dict(prov, identity_table={R19N: {"config": "r19n", "tree_sha256": "0" * 64}})
    check(any("tree_sha256" in r for r in check_report(provc, wins, scores, "browser", N60, launch, draw)), "refuses a report whose ml slot is not the R19n tree")

    # defect 1 / 8: missing or NaN value in a superiority cell, an NI cell, a tail cell
    provm, winsm, scoresm = _synthetic(); del scoresm[5]["arms"][CAND]["switch_count"]
    check(raises(lambda: verdict(provm, winsm, scoresm, "browser", b=200, sensitivities=False), Incomplete), "NI incomplete refused")
    provs, winss, scoress = _synthetic()
    for k in (3, 7, 11):
        scoress[k]["arms"]["dashjs_throughput"]["primary"]["vmaf_mean"] = None      # superiority cell ml > Thr vmaf_mean, status still ok
    check(raises(lambda: verdict(provs, winss, scoress, "browser", b=200, sensitivities=False), Incomplete, "dashjs_throughput vmaf_mean"),
          "superiority cell with a missing value on ok windows refused (defect 1)")
    check(any("missing or non-finite" in r for r in check_report(dict(provs, draw_files_sha256=launch), winss, scoress, "browser", N60, launch, draw)),
          "check_report refuses the missing superiority value before any unseal (defect 1)")
    check(verify(_write_report(tmp / "supmiss", dict(provs, draw_files_sha256=launch), winss, scoress)) == 2, "main(--mode verify) refuses it (defect 1)")
    provn, winsn, scoresn = _synthetic(); scoresn[4]["arms"]["fugu"]["p1203_o46"] = float("nan")
    check(raises(lambda: verdict(provn, winsn, scoresn, "browser", b=200, sensitivities=False), Incomplete)
          and any("non-finite" in r for r in check_report(dict(provn, draw_files_sha256=launch), winsn, scoresn, "browser", N60, launch, draw)),
          "NaN in a superiority cell refused (defect 1)")
    provt, winst, scorest = _synthetic(); del scorest[8]["arms"]["robustmpc"]["worst_stall_s"]
    slow_t = [w for w in winst if w["stratum"] == "slow"]
    check(raises(lambda: tail_family(slow_t, scorest, Boot([w["recording"] for w in slow_t], 200, SEED), 2), Incomplete, "worst_stall_s"),
          "tail cell with a missing value refused (defect 8)")

    # defect 5: void run reaches no level, big success slow_win False
    provv, winsv, scoresv = _synthetic(effect=1.0, fail={k: {"dashjs_bola": "HARNESS_PERSIST"} for k in (0, 1, 60, 61)})
    rv = verdict(provv, winsv, scoresv, "browser", b=2000, sensitivities=False)
    check(rv["result_void"] and not any(rv["levels"][f"{k}_reached_this_run"] for k in LEVELS) and not rv["big_success_slow"]["slow_win_reached_this_run"]
          and not rv["big_success_slow"]["big_success_reached_this_run"], "void run (HARNESS_PERSIST > 2 %): no level, big_success slow_win False (defect 5)")

    # defect 9: a superiority cell with 2.81 <= z < 4.0: won in the browser, not in the simulator; --combine labels
    provz, winsz, scoresz = _synthetic(effect=1.0)
    slow = [w for w in winsz if w["stratum"] == "slow"]
    e = np.random.default_rng(7).normal(0, 1.0, len(slow)); e -= e.mean()
    sdz = float(np.std(Boot([w["recording"] for w in slow], B, SEED).means_many([e])[0], ddof=1))
    for w, ek in zip(slow, e):
        scoresz[w["i"]]["arms"]["fugu"]["primary"]["vmaf_mean"] = scoresz[w["i"]]["arms"][CAND]["primary"]["vmaf_mean"] - (ek + 3.4 * sdz)
    zb = verdict(provz, winsz, scoresz, "browser", sensitivities=False)
    zs = verdict(provz, winsz, scoresz, "simulator", sensitivities=False)
    cb = next(c for c in zb["strata"]["slow"]["primary"] if (c["y"], c["metric"]) == ("fugu", "vmaf_mean"))
    cs = next(c for c in zs["strata"]["slow"]["primary"] if (c["y"], c["metric"]) == ("fugu", "vmaf_mean"))
    check(2.81 <= cb["z"] < 4.0 and cb["holm_reject"] and cb["won"] and not cs["won"], f"z bar: cell at z {cb['z']:.3f} won in the browser (2.81), not in the simulator (4.0) (defect 9)")
    check(zb["levels"]["slow_win_reached_this_run"] and not zs["levels"]["slow_win_reached_this_run"]
          and zs["strata"]["slow"]["primary_summary"]["failed_cells"] == [f"{CAND}>fugu:vmaf_mean:sup"], "z bar: slow win in the browser only, the one failed simulator cell is that cell")
    cmb = combine(zb, zs)["levels"]
    check(cmb["slow_win"]["label"] == "reached in the browser only" and not cmb["slow_win"]["claimed"] and cmb["do_no_harm"]["label"] == "reached in both"
          and cmb["do_no_harm"]["claimed"] and not cmb["r19n_wins"]["claimed"], "--combine ANDs the levels; 'reached in the browser only' / 'reached in both' (defect 5)")
    check(combine(dict(zs, run="browser"), dict(zb, run="simulator"))["levels"]["slow_win"]["label"] == "reached in the simulator only", "--combine: 'reached in the simulator only'")
    check(raises(lambda: combine(zs, zb), ValueError), "--combine refuses swapped inputs")

    # ---- defect 2: unseal guard (injected git runner; nothing is pushed for real) and its call from main(--mode unseal)
    groot = tmp / "groot"; (groot / "pipeline" / "r20").mkdir(parents=True)
    old_home = os.environ.get("R20_HOME_MARKER_DIR"); os.environ["R20_HOME_MARKER_DIR"] = str(tmp / "home")
    try:
        hdr = "## 2026-12-01 10:00 (UTC+1) R20 browser verdict unblocked\n- text\n"
        g0 = _FakeGit("## 2026-12-01 R20 verdict prep\n- R20 browser verdict unblocked (not a header)\n")
        check(raises(lambda: UN.guard("browser", groot, tmp / "u1", "cmd", git=g0), SystemExit, "no DECISIONS header"), "guard: refuses without the '## ... R20 browser verdict unblocked' header (defect 2)")
        g1 = _FakeGit("## 2026-12-01 R20 simulator verdict unblocked\n")
        check(raises(lambda: UN.guard("browser", groot, tmp / "u1", "cmd", git=g1), SystemExit, "no DECISIONS header"), "guard: the simulator unblock line does not unblock the browser verdict")
        g2 = _FakeGit(hdr, {"claude/r20-unsealed-simulator": "1" * 40})
        check(raises(lambda: UN.guard("browser", groot, tmp / "u1", "cmd", git=g2, dry_run=True), SystemExit, "dry run")
              and not any(c[:1] in (("push",), ("commit",), ("add",)) or "commit" in c for c in g2.calls)
              and not (groot / UN.MARKER_DIR).exists() and not UN.home_marker("browser").exists(), "guard dry run: checks pass, nothing written, committed or pushed (defect 2)")
        (tmp / "u0").mkdir(); (tmp / "u0" / UN.verdict_name("browser")).write_text("{}")
        check(raises(lambda: UN.guard("browser", groot, tmp / "u0", "cmd", git=g2), SystemExit, "already exists"), "guard: refuses when an output exists in --out")
        (groot / "pipeline" / "r20" / "old").mkdir(); (groot / "pipeline" / "r20" / "old" / UN.marker_name("browser")).write_text("{}")
        check(raises(lambda: UN.guard("browser", groot, tmp / "u1", "cmd", git=g2), SystemExit, "already exists"), "guard: repo-wide search under pipeline/r20 finds an earlier marker")
        (groot / "pipeline" / "r20" / "old" / UN.marker_name("browser")).unlink()
        g3 = _FakeGit(hdr, {"claude/r20-unsealed-browser": "2" * 40})
        check(raises(lambda: UN.guard("browser", groot, tmp / "u1", "cmd", git=g3), SystemExit, "origin already has claude/r20-unsealed-browser"), "guard: refuses when claude/r20-unsealed-browser exists")
        g4 = _FakeGit(hdr, {"claude/r20-unsealed-simulator": "1" * 40}, url="https://example.org/other.git")
        check(raises(lambda: UN.guard("browser", groot, tmp / "u1", "cmd", git=g4), SystemExit, "not the project remote"), "guard: refuses a non-project origin")
        g5 = _FakeGit(hdr, {"claude/r20-unsealed-simulator": "1" * 40})
        rec = UN.guard("browser", groot, tmp / "u1", "cmd", git=g5)
        pushes = [c for c in g5.calls if c[:1] == ("push",)]
        check(pushes == [("push", "origin", "HEAD:refs/heads/claude/r20-unsealed-browser")] and (groot / UN.MARKER_DIR / UN.marker_name("browser")).exists()
              and (tmp / "u1" / UN.marker_name("browser")).exists() and UN.home_marker("browser").exists()
              and any(m["ref"] == "claude/r20-unsealed-simulator" and m["sha"] == "1" * 40 for m in rec["earlier_markers"]),
              "guard: marker committed, plain push to claude/r20-unsealed-browser (fake runner), out + home marker, earlier markers listed with sha")
        check(raises(lambda: UN.guard("browser", groot, tmp / "u2", "cmd", git=g5), SystemExit, "UNSEAL REFUSED"), "guard: a second browser unseal (other --out) is refused")
        g6 = _FakeGit("## x R20 simulator verdict unblocked\n", dict(g5.branches))
        check(raises(lambda: UN.guard("simulator", groot, tmp / "u3", "cmd", git=g6, dry_run=True), SystemExit, "origin already has"),
              "guard: per-run markers (the browser marker does not block the simulator check; the existing simulator branch does)")

        # main(--mode unseal): the guard is called before computing; a refusing guard leaves no verdict
        calls = []

        def deny(*a, **k):
            calls.append(a); raise SystemExit("UNSEAL REFUSED: test")
        uargs = ["--report", str(good), "--run", "browser", "--mode", "unseal", "--out", str(tmp / "uo"), "--launch-shas", str(tmp / "launch.json"),
                 "--draw-json", str(tmp / "draw20.json")]
        check(raises(lambda: main(uargs, _guard=False, _unseal_guard=deny, _n_stratum=N60, _b=200), SystemExit) and calls and calls[0][0] == "browser"
              and not (tmp / "uo" / UN.verdict_name("browser")).exists(), "main(--mode unseal) calls the guard first; a refusing guard computes nothing (defect 2)")
        allow = lambda run, root, out, cmd: {"run": run, "test": True, "earlier_markers": []}  # noqa: E731
        rc = main(uargs, _guard=False, _unseal_guard=allow, _n_stratum=N60, _b=200, _sensitivities=False)
        vj = tmp / "uo" / UN.verdict_name("browser")
        check(rc == 0 and vj.exists() and json.loads(vj.read_text())["unseal"]["test"] is True, "main(--mode unseal) writes r20_verdict_browser.json with the guard record")
        (tmp / "sim.json").write_text(json.dumps(dict(json.loads(vj.read_text()), run="simulator")))
        check(main(["--combine", str(vj), str(tmp / "sim.json"), "--out", str(tmp / "cmb")]) == 0 and (tmp / "cmb" / "r20_combined.json").exists(), "main(--combine) writes r20_combined.json")
    finally:
        if old_home is None:
            os.environ.pop("R20_HOME_MARKER_DIR", None)
        else:
            os.environ["R20_HOME_MARKER_DIR"] = old_home
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)

    if r19_report:
        ok = selftest_r19(Path(r19_report), r19_verdict, check) and ok
    else:
        print("SKIP R19 reproduction (no --r19-report)")
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def selftest_r19(rep, verdict_file, check):
    """R19 browser rows (arms ml + the four comparators only). The R20 engine in the R19 configuration (pooled, one-sided, B 10000,
    seed 19050, ML-worst / comparator-best imputation = the R20 per-contrast rule with X = ml; complete=False = R19's handling of a missing
    value in a superiority cell) must reproduce r19_verdict.json:
    the 10 pooled primaries (advantage, boot SD, z, CI, p, Holm p), the 12 pooled NI cells, and the per-stratum cells of
    strata_primary (advantage, CI) and ni_by_stratum_descriptive (lower95)."""
    if verdict_file:
        v19 = json.loads(Path(verdict_file).read_text())
    else:
        v19 = json.loads(subprocess.run(["git", "show", "origin/claude/r19-results:pipeline/r19/results/browser/r19_verdict.json"], cwd=ROOT,
                                        capture_output=True, check=True).stdout)
    ml = v19["arms"]["ml"]
    prov, wins, scores = load_report(rep)
    r19arms = (R19N,) + R19_COMPARATORS
    for w in wins:
        w["arms"] = {s: w["arms"][s] for s in r19arms}
    tol = 1e-9

    def close(a, b):
        return abs(a - b) <= tol * max(1.0, abs(b))

    boot = Boot([w["recording"] for w in wins], 10000, 19050)
    cells = [(R19N, t["comparator"], t["metric"], "sup", 0.0) for t in ml["primary"]]
    got = run_family(wins, scores, cells, boot, 1, 2.81, complete=False)
    bad = []
    for g, t in zip(got, ml["primary"]):
        for k in ("advantage", "boot_sd", "z", "p", "p_holm"):
            if not close(g[k], t[k]):
                bad.append((t["comparator"], t["metric"], k, g[k], t[k]))
        if not (close(g["ci95"][0], t["ci95"][0]) and close(g["ci95"][1], t["ci95"][1])):
            bad.append((t["comparator"], t["metric"], "ci95", g["ci95"], t["ci95"]))
        if g["holm_reject"] != t["reject"]:
            bad.append((t["comparator"], t["metric"], "reject"))
    check(not bad and len(got) == 10, f"R19 reproduction: 10 pooled primaries (advantage, SD, z, CI, p, Holm p) {bad[:3]}")
    check(close(min(g["z"] for g in got), ml["min_z"]), f"R19 reproduction: min z {min(g['z'] for g in got):.6f} = {ml['min_z']:.6f}")
    nic = [(R19N, o["comparator"], o["metric"], "NI", o["margin"]) for o in ml["ni"]["cells"]]
    nic = [(x, {"released_robustmpc": "robustmpc", "released_fugu": "fugu"}.get(y, y), m, k, mg) for x, y, m, k, mg in nic]
    gn = run_family(wins, scores, nic, boot, 1, 2.81, complete=False)
    badn = [(o["comparator"], o["metric"]) for g, o in zip(gn, ml["ni"]["cells"])
            if not (close(g["lower95_onesided"], o["lower95_onesided"]) and close(g["p"], o["p_inferior"]) and close(g["p_holm"], o["p_holm"]) and g["met"] == o["noninferior_holm"])]
    check(not badn and len(gn) == 12, f"R19 reproduction: 12 pooled NI cells (lower95, p, Holm p, decision) {badn[:3]}")
    bads = []
    for st, blk in (ml.get("strata_primary") or {}).items():
        sub = [w for w in wins if w["stratum"] == st]
        bs = Boot([w["recording"] for w in sub], 10000, 19050)
        keys = list(blk["tests"])
        cs = []
        for key in keys:
            c, m = key.split(":")[0], key.split(":")[1]
            cs.append((R19N, c, m, "sup", 0.0))
        gs = run_family(sub, scores, cs, bs, 1, 2.81, complete=False)
        for key, g in zip(keys, gs):
            t = blk["tests"][key]
            if not (close(g["advantage"], t["advantage"]) and close(g["ci95"][0], t["ci95"][0]) and close(g["ci95"][1], t["ci95"][1])):
                bads.append((st, key))
        nb = (ml.get("ni_by_stratum_descriptive") or {}).get(st)
        if nb:
            gsn = run_family(sub, scores, nic, bs, 1, 2.81, complete=False)
            for (x, y, m, k, mg), g in zip(nic, gsn):
                key = f"{ {'robustmpc': 'robustmpc', 'fugu': 'fugu'}.get(y, y)}:{m}"
                ref = nb["lower95"].get(key)
                if ref is not None and not close(g["lower95_onesided"], ref):
                    bads.append((st, "NI", key))
    check(not bads and bool(ml.get("strata_primary")), f"R19 reproduction: per-stratum primaries and per-stratum NI lower95 {bads[:3]}")
    return not bad and not badn and not bads


if __name__ == "__main__":
    sys.exit(main())
