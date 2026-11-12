#!/usr/bin/env python3
"""R20 verdict (implements pipeline/r20/R20_PREREG.md sections 4 to 8; one script for the browser run and the simulator run).

    python realdash14/r20_verdict.py --report DIR --run browser|simulator --mode verify|unseal --out DIR
    python realdash14/r20_verdict.py --selftest [--r19-report DIR] [--r19-verdict FILE]

Input (the R19 report format, R19 rows plus the arm `r20b`): DIR/windows.json, DIR/scores.jsonl.gz, DIR/provenance.json.
  windows.json  [{"i", "name", "stratum": "slow"|"normal", "month", "recording"?, "arms": {slot: {"status": ok|ARM|HARNESS_PERSIST, ...}}}]
  scores.jsonl.gz  one line per window {"i", "arms": {slot: score dict}} (score_rows.py output; primary metrics under "primary")
  slots: r20b (R20 candidate), ml (R19n; the name `r19n` is accepted too), dashjs_throughput, dashjs_bola, robustmpc, fugu.
Nothing in this file has been run on R20 data (none exists at the time of writing).

Registered analysis (prereg section 4), per stratum s in {slow, normal}, never pooled for a decision:
  * PRIMARY FAMILY F-s (64 cells): for X in {R20b, R19n} and each comparator C in {ThroughputRule, BOLA, RobustMPC, Fugu}:
      superiority on 5 main metrics (share of sessions with a stall, mean VMAF, P.1203 O.46, stalls per session, Yin QoE bitrate form)
      and non-inferiority on 3 guards (start-up 0.25 s, switches per session 1.0, VMAF p5 1.0).
      V2 (pre-data): stalls per session vs BOLA (both strata, margin 0.05) and mean VMAF vs Fugu (normal, margin 1.0) are NI cells:
      sup cells per ML arm = 19 (slow) / 18 (normal); the family stays 64 cells.
    Holm over the 64 cells at two-sided alpha 0.05. A superiority cell is WON when Holm-rejected, advantage > 0 and
    z = advantage / bootstrap SD >= ZBAR (browser 2.81, simulator 4.0). An NI cell is MET when Holm-rejected.
  * SECONDARY S1-s: R20b vs R19n, 5 superiority + 5 NI cells (the 3 guards and share with a stall 0.02, stalls per session 0.05);
    Holm over its 10 cells, same rules.
  * SECONDARY T-s (tails, 54 cells): R20b vs each C, R20b vs R19n, R19n vs each C on start-up p90 (0.10 s) and p99 (0.50 s),
    stall time p90 (0.50 s) and p99 (1.0 s), share of sessions over 5 s of stall (0.01), longest single stall (0.50 s); NI, Holm.
  * Estimator: per-window paired advantage (positive = X better); recording-clustered bootstrap within the stratum, recordings
    resampled with replacement (multinomial weights, numpy default_rng, chunks of 500: the analysis14 Boot, re-implemented
    here byte-for-byte in arithmetic), B = 20000, seed 20090; the same resamples for every cell of a stratum.
    sup p = min(1, 2 min((1 + #{b <= 0}) / (B + 1), (1 + #{b >= 0}) / (B + 1))); NI p = min(1, 2 (1 + #{b + margin <= 0}) / (B + 1)).
  * Failed sessions, per contrast (X first-named, Y second): ARM failure of X -> per metric the WORST value over the arms that
    played the window; of Y -> the BEST value; HARNESS_PERSIST of either -> the window is dropped for that contrast.
Success levels (prereg section 4.5), per stratum and per ML arm X:
  * SUPERIORITY OVER COMPARATORS (s, X): all superiority cells of X won AND all NI cells of X met (32 cells). No exceptions.
  * BIG SUCCESS (X): slow stratum only: all 19 superiority cells of X won AND stalls vs BOLA NI met AND the Yin QoE gain of X over the best comparator
    (highest slow-stratum mean Yin QoE) is >= 20 % of that comparator's mean (point estimate).
  * R20b OVER R19n (s): Yin QoE and mean VMAF won in S1-s AND all 5 NI cells of S1-s met. Secondary.
Descriptive, never binding: natural-mix line, per-month table, sensitivities (complete case, symmetric worst imputation,
five other seeds 20091 to 20095), achieved power at the pre-named planning effects.
"""
from __future__ import annotations

import argparse, gzip, hashlib, json, math, subprocess, sys, time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ registered constants (prereg sections 4, 5, 9)
B = 20000
SEED = 20090
SENS_SEEDS = (20091, 20092, 20093, 20094, 20095)
ALPHA = 0.05
CHUNK = 500
ZBAR = {"browser": 2.81, "simulator": 4.0}
N_STRATUM = {"browser": 1000, "simulator": 4000}
STRATA = ("slow", "normal")
R20B = "r20b"
R19N = "ml"                                   # R19n slot name in the R19 row format; `r19n` is mapped to it on load
COMPARATORS = ("dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
ML_ARMS = (R20B, R19N)
ARMS = ML_ARMS + COMPARATORS
MAIN = ("any_stall", "vmaf_mean", "p1203_o46", "stall_count", "yin_qoe_bitrate")
GUARDS = {"startup_time_s": 0.25, "switch_count": 1.0, "vmaf_p5": 1.0}
R19N_EXTRA_NI = {"any_stall": 0.02, "stall_count": 0.05}
# V2 (pre-data; prereg 4.2): main-metric cells whose planning effect cannot support superiority are NI cells (as R19 for stalls vs BOLA)
CONVERTED_NI = {("slow", "dashjs_bola", "stall_count"): 0.05, ("normal", "dashjs_bola", "stall_count"): 0.05, ("normal", "fugu", "vmaf_mean"): 1.0}
TAILS = (("startup_time_s", 0.90, 0.10), ("startup_time_s", 0.99, 0.50), ("stall_duration_s", 0.90, 0.50),
         ("stall_duration_s", 0.99, 1.0), ("over5s_stall", None, 0.01), ("worst_stall_s", None, 0.50))
LOWER_BETTER = frozenset({"any_stall", "stall_count", "startup_time_s", "switch_count", "stall_duration_s", "over5s_stall",
                          "worst_stall_s", "rebuffer_ratio", "total_bytes"})
PRIMARY_KEYS = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")      # stored under score["primary"] in the R19 row format
BIG_YIN_GAIN = 0.20
OK_STATUSES = ("ok", "ARM", "HARNESS_PERSIST")
NI_REQUIRED = tuple(GUARDS) + tuple(R19N_EXTRA_NI)
SCORE_KEYS = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean", "p1203_o46", "stall_count", "stall_duration_s", "startup_time_s",
              "switch_count", "vmaf_p5", "worst_stall_s", "total_bytes")
# pre-named planning effects for achieved power (prereg section 9, power_final.json): read from that file at run time
POWER_FILE = ROOT / "pipeline" / "r20" / "power" / "power_final.json"


# ------------------------------------------------------------------ metrics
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
    return None if v is None else float(v)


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
    return R19N if s == "r19n" else s


def load_report(rep: Path):
    prov = json.loads((rep / "provenance.json").read_text())
    wins = json.loads((rep / "windows.json").read_text())
    scores = {}
    for r in map(json.loads, gzip.open(rep / "scores.jsonl.gz", "rt")):
        r["arms"] = {norm_slot(k): v for k, v in r["arms"].items()}
        scores[r["i"]] = r
    for w in wins:
        w["arms"] = {norm_slot(k): v for k, v in w["arms"].items()}
        w["recording"] = w.get("recording") or str(w["name"]).split("#")[0]
    return prov, wins, scores


def contrast_vectors(wins, scores, x, y, metrics, policy="asym"):
    """Per-window score pairs for contrast (x first-named, y second) under the failure policy.
    asym (binding): x ARM -> worst over played arms, y ARM -> best; sym: both worst; cc: complete case. HARNESS_PERSIST -> dropped.
    -> ({m: (vx, vy)} float arrays with NaN where dropped, accounting)."""
    acct = {"ok": 0, "x_imputed": 0, "y_imputed": 0, "dropped": 0}
    vals = {m: (np.full(len(wins), np.nan), np.full(len(wins), np.nan)) for m in metrics}
    for j, w in enumerate(wins):
        i = w["i"]; played = scores[i]["arms"]; sx, sy = w["arms"][x]["status"], w["arms"][y]["status"]
        if "HARNESS_PERSIST" in (sx, sy) or (policy == "cc" and (sx != "ok" or sy != "ok")):
            acct["dropped"] += 1; continue
        if not played:
            raise ValueError(f"window {i}: no arm has a score (cannot impute)")
        scx = played[x] if sx == "ok" else impute(played, True)
        scy = played[y] if sy == "ok" else impute(played, policy == "sym")
        acct["ok" if (sx == "ok" and sy == "ok") else ("x_imputed" if sx != "ok" else "y_imputed")] += 1
        for m in metrics:
            a, b_ = metric(scx, m), metric(scy, m)
            if a is not None and b_ is not None:
                vals[m][0][j], vals[m][1][j] = a, b_
    return vals, acct


class NIIncomplete(ValueError):
    pass


def run_family(wins, scores, cells, boot, sided, zbar, policy="asym", alpha=ALPHA):
    """cells: [(x, y, metric, kind, margin)]. Holm over the given cells. -> list of cell dicts."""
    out, diffs = [], []
    cache = {}
    for x, y, m, kind, mg in cells:
        if (x, y) not in cache:
            cache[(x, y)] = contrast_vectors(wins, scores, x, y, sorted({c[2] for c in cells if c[:2] == (x, y)}), policy)
        vals, acct = cache[(x, y)]
        vx, vy = vals[m]
        if kind == "NI":
            exp = np.array([not ("HARNESS_PERSIST" in (w["arms"][x]["status"], w["arms"][y]["status"]) or
                                 (policy == "cc" and (w["arms"][x]["status"] != "ok" or w["arms"][y]["status"] != "ok"))) for w in wins])
            if np.any(exp & np.isnan(vx - vy)):
                raise NIIncomplete(f"{x} vs {y} {m}: missing value on {int(np.sum(exp & np.isnan(vx - vy)))} windows")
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
    """Secondary T-s: 54 NI cells on tails. Quantile metrics: difference of the stratum quantiles (paired windows, same resamples)."""
    contrasts = [(R20B, c) for c in COMPARATORS] + [(R20B, R19N)] + [(R19N, c) for c in COMPARATORS]
    res = []
    mean_cells, mean_d = [], []
    for x, y in contrasts:
        vals, _ = contrast_vectors(wins, scores, x, y, ["startup_time_s", "stall_duration_s", "over5s_stall", "worst_stall_s"])
        for m, q, mg in TAILS:
            vx, vy = vals[m]
            ok = ~np.isnan(vx - vy)
            if q is None:
                mean_cells.append((x, y, m, q, mg, vx, vy)); mean_d.append(adv(vx, vy, m)); continue
            sub = Boot([w["recording"] for w, k in zip(wins, ok) if k], boot.b, boot.seed)
            bm = sub.quantile_diffs([(vx[ok], vy[ok])], q)[0]
            bm = -bm if m in LOWER_BETTER else bm
            a = wquantile(vy[ok], q) - wquantile(vx[ok], q) if m in LOWER_BETTER else wquantile(vx[ok], q) - wquantile(vy[ok], q)
            c = cell_stats(np.array([a]), bm, "NI", mg, sided)
            c["advantage"] = a
            c["z"] = a / c["boot_sd"] if c["boot_sd"] > 0 else c["z"]
            c.update(x=x, y=y, metric=f"{m}_p{int(round(q * 100))}", n_windows=int(ok.sum()))
            res.append(c)
    for (x, y, m, q, mg, vx, vy), d, bm in zip(mean_cells, mean_d, boot.means_many(mean_d)):
        c = cell_stats(d, bm, "NI", mg, sided); c.update(x=x, y=y, metric=m); res.append(c)
    adj, rej = holm([c["p"] for c in res], alpha)
    for c, a, r in zip(res, adj, rej):
        c["p_holm"], c["met"] = a, bool(r)
    return res


def primary_cells(stratum):
    cells = []
    for x in ML_ARMS:
        for c in COMPARATORS:
            cells += [(x, c, m, "NI", CONVERTED_NI[(stratum, c, m)]) if (stratum, c, m) in CONVERTED_NI else (x, c, m, "sup", 0.0) for m in MAIN]
            cells += [(x, c, m, "NI", mg) for m, mg in GUARDS.items()]
    return cells


def n_sup(stratum):
    return sum(1 for x, c, m, k, mg in primary_cells(stratum) if x == R20B and k == "sup")


def secondary_cells():
    return [(R20B, R19N, m, "sup", 0.0) for m in MAIN] + [(R20B, R19N, m, "NI", mg) for m, mg in {**GUARDS, **R19N_EXTRA_NI}.items()]


def levels(prim, sec, stratum):
    out = {}
    for x in ML_ARMS:
        sup = [c for c in prim if c["x"] == x and c["type"] == "sup"]
        ni = [c for c in prim if c["x"] == x and c["type"] == "NI"]
        out[x] = {"superiority_over_comparators": all(c["won"] for c in sup) and all(c["met"] for c in ni) and len(sup) == n_sup(stratum) and len(ni) == 32 - n_sup(stratum),
                  "sup_cells_won": sum(c["won"] for c in sup), "ni_cells_met": sum(c["met"] for c in ni),
                  "failed_cells": sorted(f"{c['y']}:{c['metric']}:{c['type']}" for c in sup + ni if not c.get("won", c.get("met"))),
                  "significant_losses": sorted(f"{c['y']}:{c['metric']}" for c in sup if c["significant_loss"])}
    won = {c["metric"]: c["won"] for c in sec if c["type"] == "sup"}
    out["r20b_over_r19n"] = {"pass": bool(won.get("yin_qoe_bitrate") and won.get("vmaf_mean") and all(c["met"] for c in sec if c["type"] == "NI")),
                             "sup_won": sorted(k for k, v in won.items() if v), "ni_failed": sorted(c["metric"] for c in sec if c["type"] == "NI" and not c["met"])}
    return out


def big_success(prim):
    """Slow stratum: every superiority cell of X won (19 cells after V2) AND every converted NI cell of X met (stalls vs BOLA)
    AND Yin QoE gain over the best comparator >= 20 %."""
    out = {}
    for x in ML_ARMS:
        sup = [c for c in prim if c["x"] == x and c["type"] == "sup"]
        yin = {c["y"]: c for c in sup if c["metric"] == "yin_qoe_bitrate"}
        best = max(yin, key=lambda k: yin[k]["comparator_mean"])
        g = yin[best]["advantage"] / yin[best]["comparator_mean"]
        g_lo = yin[best]["ci95"][0] / yin[best]["comparator_mean"]
        conv = [c for c in prim if c["x"] == x and ("slow", c["y"], c["metric"]) in CONVERTED_NI]
        all_won = len(sup) == n_sup("slow") and all(c["won"] for c in sup) and all(c["met"] for c in conv)
        out[x] = {"big_success": bool(all_won and g >= BIG_YIN_GAIN), "all_sup_won_and_converted_ni_met": all_won, "best_comparator_yin": best,
                  "yin_gain_vs_best": g, "yin_gain_vs_best_lower95_descriptive": g_lo, "threshold": BIG_YIN_GAIN,
                  "ni_all_met_descriptive": all(c["met"] for c in prim if c["x"] == x and c["type"] == "NI")}
    return out


def analyse_stratum(wins, scores, run, b=B, seed=SEED, policy="asym", with_tails=True):
    boot = Boot([w["recording"] for w in wins], b, seed)
    st = {w["stratum"] for w in wins}
    if len(st) != 1:
        raise ValueError(f"analyse_stratum needs one stratum, got {st}")
    st = st.pop()
    prim = run_family(wins, scores, primary_cells(st), boot, 2, ZBAR[run], policy)
    sec = run_family(wins, scores, secondary_cells(), boot, 2, ZBAR[run], policy)
    res = {"n_windows": len(wins), "n_recordings": boot.k, "primary": prim, "secondary_r20b_vs_r19n": sec, "levels": levels(prim, sec, st)}
    if with_tails:
        res["secondary_tails"] = tail_family(wins, scores, boot, 2)
        res["tail_cells_not_shown_noninferior"] = sorted(f"{c['x']}>{c['y']}:{c['metric']}" for c in res["secondary_tails"] if not c["met"])
    return res


def natural_mix(by_stratum, share):
    """One descriptive line per contrast and main metric: share x slow mean + (1 - share) x normal mean. No test."""
    out = {}
    for c in by_stratum["slow"]["primary"] + by_stratum["slow"]["secondary_r20b_vs_r19n"]:
        if c["metric"] not in MAIN or (c["type"] == "NI" and c["y"] == R19N):   # main metrics only, one line per contrast and metric
            continue
        n = next(o for o in by_stratum["normal"]["primary"] + by_stratum["normal"]["secondary_r20b_vs_r19n"]
                 if (o["x"], o["y"], o["metric"]) == (c["x"], c["y"], c["metric"]) and not (o["type"] == "NI" and o["y"] == R19N))
        out[f"{c['x']}>{c['y']}:{c['metric']}"] = share * c["advantage"] + (1 - share) * n["advantage"]
    return out


def per_month(wins, scores):
    out = {}
    for mo in sorted({str(w.get("month")) for w in wins}):
        for st in STRATA:
            sub = [w for w in wins if str(w.get("month")) == mo and w["stratum"] == st]
            if not sub:
                continue
            for x in ML_ARMS:
                for y in COMPARATORS + ((R19N,) if x == R20B else ()):
                    vals, _ = contrast_vectors(sub, scores, x, y, MAIN)
                    out.setdefault(f"{mo}:{st}", {})[f"{x}>{y}"] = {m: float(np.nanmean(adv(*vals[m], m))) for m in MAIN} | {"n": len(sub)}
    return out


def achieved_power(by_stratum, run):
    """Power at the PRE-NAMED planning effects of power_final.json with this run's bootstrap SD: Phi(effect / sd - zcrit). No observed-effect power."""
    if not POWER_FILE.exists():
        return None
    name = {"thr": "dashjs_throughput", "bola": "dashjs_bola", "rmpc": "robustmpc", "fugu": "fugu", "R19n": R19N}
    mkey = {"any_stall": "any_stall", "vmaf_mean": "vmaf_mean", "p1203": "p1203_o46", "stall_count": "stall_count", "yin_qoe": "yin_qoe_bitrate",
            "startup_s": "startup_time_s", "switches": "switch_count", "vmaf_p5": "vmaf_p5"}
    Phi = lambda v: 0.5 * math.erfc(-v / math.sqrt(2.0))  # noqa: E731
    out = {}
    for p in json.load(open(POWER_FILE)):
        if p["run"] != {"browser": "browser", "simulator": "sim"}[run]:
            continue
        xa, ya = p["contrast"].split(" vs ")
        x, y = (R20B if xa == "R20b" else R19N), name[ya]
        fam = by_stratum[p["stratum"]]["primary" if p["family"] == "primary" else "secondary_r20b_vs_r19n"]
        c = next((o for o in fam if (o["x"], o["y"], o["metric"], o["type"]) == (x, y, mkey[p["metric"]], p["type"])), None)
        if c and c["boot_sd"] > 0:
            out[f"{p['stratum']}:{x}>{y}:{c['metric']}:{c['type']}"] = float(Phi(p["effect"] / c["boot_sd"] - p["z_crit"]))
    return out


# ------------------------------------------------------------------ checks and main
def check_report(prov, wins, scores, run, n_stratum):
    reasons = []
    if prov.get("verdict_input") != "OK":
        reasons.append(f"report is {prov.get('verdict_input')}: {prov.get('refusal_reasons')}")
    arms = [norm_slot(a) for a in prov.get("arms", [])]
    if sorted(arms) != sorted(ARMS):
        reasons.append(f"arm list {arms} != {list(ARMS)}")
    for st in STRATA:
        n = sum(1 for w in wins if w["stratum"] == st)
        if n != n_stratum:
            reasons.append(f"stratum {st}: {n} windows != {n_stratum}")
    if len(wins) != 2 * n_stratum:
        reasons.append(f"{len(wins)} windows != {2 * n_stratum}")
    bad = [(w["i"], s) for w in wins for s in ARMS if w["arms"].get(s, {}).get("status") not in OK_STATUSES]
    if bad:
        reasons.append(f"{len(bad)} (window, arm) pairs neither a row nor a classified failure, first {bad[:5]}")
    if run == "browser":
        if len(prov.get("env_values", [])) != 1 or "null" in prov.get("env_values", []):
            reasons.append("browser environment identity not single-valued")
        if not prov.get("env_hardware"):
            reasons.append("no worker hardware record (env_hardware) in the provenance (prereg section 12)")
    if prov.get("natural_slow_share") is None:
        reasons.append("no natural_slow_share")
    if set(scores) != {w["i"] for w in wins}:
        reasons.append("scores.jsonl.gz does not cover exactly the windows")
    else:
        for w in wins:
            if any(w["arms"][s]["status"] == "ok" and s not in scores[w["i"]]["arms"] for s in ARMS):
                reasons.append(f"window {w['i']}: ok session without a score"); break
            if not scores[w["i"]]["arms"]:
                reasons.append(f"window {w['i']}: no arm has a score"); break
    return reasons


def verdict(prov, wins, scores, run, b=B, seed=SEED, sensitivities=True):
    by = {st: analyse_stratum([w for w in wins if w["stratum"] == st], scores, run, b, seed) for st in STRATA}
    persist = {w["i"] for w in wins if any(w["arms"][s]["status"] == "HARNESS_PERSIST" for s in ARMS)}
    res = {"run": run, "B": b, "seed": seed, "zbar": ZBAR[run], "alpha_two_sided_per_family": ALPHA, "strata": by,
           "big_success_slow": big_success(by["slow"]["primary"]),
           "natural_mix_descriptive": natural_mix(by, prov["natural_slow_share"]), "natural_slow_share": prov["natural_slow_share"],
           "per_month_descriptive": per_month(wins, scores), "achieved_power": achieved_power(by, run),
           "harness_persist_windows": len(persist), "harness_persist_over_2pct": len(persist) > 0.02 * len(wins)}
    res["result_void"] = res["harness_persist_over_2pct"]
    if sensitivities:
        sens = {}
        for pol in ("cc", "sym"):
            sens[pol] = {st: {x: v for x, v in analyse_stratum([w for w in wins if w["stratum"] == st], scores, run, b, seed, pol, False)["levels"].items()} for st in STRATA}
        for sd in SENS_SEEDS:
            sens[f"seed_{sd}"] = {}
            for st in STRATA:
                r = analyse_stratum([w for w in wins if w["stratum"] == st], scores, run, b, sd, "asym", False)
                sens[f"seed_{sd}"][st] = {"levels": r["levels"], "min_z_sup": {x: min(c["z"] for c in r["primary"] if c["x"] == x and c["type"] == "sup") for x in ML_ARMS}}
        res["sensitivities_descriptive"] = sens
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--report"); ap.add_argument("--run", choices=["browser", "simulator"]); ap.add_argument("--out")
    ap.add_argument("--mode", choices=["verify", "unseal"], default="verify")
    ap.add_argument("--selftest", action="store_true"); ap.add_argument("--r19-report"); ap.add_argument("--r19-verdict")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest(a.r19_report, a.r19_verdict)
    if not (a.report and a.run and a.out):
        ap.error("--report, --run and --out are required (or --selftest)")
    for g in ("sealed_guard.py", "r20_sealed_check.py"):
        gp = ROOT / "realdash14" / g
        if not gp.exists():
            print(f"REFUSED: {gp} missing"); return 2
        if subprocess.run([sys.executable, "-I", str(gp)]).returncode:
            print(f"REFUSED: {g}"); return 2
    prov, wins, scores = load_report(Path(a.report))
    reasons = check_report(prov, wins, scores, a.run, N_STRATUM[a.run])
    if reasons:
        print("REFUSED (no reduced-N or partial analysis exists):", *reasons, sep="\n  "); return 2
    print(f"{len(wins)} windows x {len(ARMS)} arms accounted (VERIFY: no outcome value computed)")
    if a.mode == "verify":
        print("VERIFY PASS (nothing scored)"); return 0
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    marker = out / "R20_UNSEAL_ONCE_MARKER.json"
    if marker.exists() or (out / "r20_verdict.json").exists():
        print(f"UNSEAL REFUSED: {marker} or an earlier r20_verdict.json exists (single look)"); return 3
    marker.write_text(json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "command": " ".join(sys.argv), "run": a.run}))
    res = verdict(prov, wins, scores, a.run)
    res["provenance"] = {k: prov.get(k) for k in ("report_commit", "tips", "identity_table_sha256", "draw_files_sha256", "natural_slow_share")}
    res["code"] = {"commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
                   "r20_verdict_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (out / "r20_verdict.json").write_text(json.dumps(res, indent=1, default=float))
    for st in STRATA:
        lv = res["strata"][st]["levels"]
        print(f"[{a.run} {st}] R20b over comparators {lv[R20B]['superiority_over_comparators']} | R19n over comparators {lv[R19N]['superiority_over_comparators']} | R20b over R19n (secondary) {lv['r20b_over_r19n']['pass']}")
    print("big success (slow):", {x: v["big_success"] for x, v in res["big_success_slow"].items()}, "| void" if res["result_void"] else "")
    return 0


# ------------------------------------------------------------------ self-test
def _synthetic(n_per=60, effect=1.0, seed=1, fail=None):
    """Synthetic report: 2 strata x n_per windows, 3 windows per recording. r20b/ml better than comparators by `effect` x a base step."""
    rng = np.random.default_rng(seed)
    wins, scores = [], {}
    for st in STRATA:
        for k in range(n_per):
            i = len(wins)
            w = {"i": i, "name": f"{st}rec{k // 3}#{k % 3}", "stratum": st, "month": "2026-01" if k % 2 else "2026-02",
                 "arms": {s: {"status": "ok"} for s in ARMS}}
            base = rng.normal(0, 1)
            sc = {}
            for s in ARMS:
                g = effect if s in ML_ARMS else 0.0
                stalls = max(0, int(round(2 - 2 * g + rng.normal(0, 0.3)))) if st == "slow" else max(0, int(round(0.6 - 0.6 * g + rng.normal(0, 0.2))))
                sc[s] = {"primary": {"yin_qoe_bitrate": 2000 + 800 * g + 50 * base + rng.normal(0, 30), "rebuffer_ratio": 0.0, "vmaf_mean": 85 + 4 * g + base + rng.normal(0, 0.5)},
                         "p1203_o46": 3.2 + 0.5 * g + rng.normal(0, 0.05), "stall_count": stalls, "stall_duration_s": 1.5 * stalls + abs(rng.normal(0, 0.2)),
                         "startup_time_s": 1.0 + rng.normal(0, 0.05), "switch_count": 10 - 5 * g + rng.normal(0, 0.5), "vmaf_p5": 70 + 5 * g + rng.normal(0, 1),
                         "worst_stall_s": 1.0 * stalls, "total_bytes": 1e7}
            if fail:
                for s, kind in fail.get(i, {}).items():
                    w["arms"][s]["status"] = kind; sc.pop(s)
            wins.append(w); scores[i] = {"i": i, "arms": sc}
            w["recording"] = w["name"].split("#")[0]
    prov = {"verdict_input": "OK", "arms": list(ARMS), "natural_slow_share": 0.04, "env_values": ["x"], "env_hardware": {"cpu": "x"}}
    return prov, wins, scores


def selftest(r19_report=None, r19_verdict=None):
    ok = True

    def check(cond, msg):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + msg)
        ok = ok and bool(cond)

    # 1. Holm against a hand computation
    adj, rej = holm([0.01, 0.04, 0.03, 0.005])
    check(np.allclose(adj, [0.03, 0.06, 0.06, 0.02]) and rej == [True, False, False, True], "holm step-down")
    # 2. metric derivations and imputation direction
    sA = {"primary": {"vmaf_mean": 80.0}, "stall_count": 2, "stall_duration_s": 6.0}
    sB = {"primary": {"vmaf_mean": 90.0}, "stall_count": 0, "stall_duration_s": 0.0}
    check(metric(sA, "any_stall") == 1.0 and metric(sB, "any_stall") == 0.0 and metric(sA, "over5s_stall") == 1.0, "derived metrics")
    wv, bv = impute({"a": sA, "b": sB}, True), impute({"a": sA, "b": sB}, False)
    check(wv["primary"]["vmaf_mean"] == 80 and wv["stall_count"] == 2 and bv["primary"]["vmaf_mean"] == 90 and bv["stall_count"] == 0, "imputation worst/best")
    # 3. strong synthetic effect: every level reached, deterministic
    prov, wins, scores = _synthetic(effect=1.0)
    check(not check_report(prov, wins, scores, "browser", 60), "synthetic report passes the checks")
    r1 = verdict(prov, wins, scores, "browser", sensitivities=False)
    r2 = verdict(prov, wins, scores, "browser", sensitivities=False)
    check(json.dumps(r1, default=float) == json.dumps(r2, default=float), "deterministic in (B, seed)")
    lv = r1["strata"]["slow"]["levels"]
    check(len(r1["strata"]["slow"]["primary"]) == 64 and len(r1["strata"]["slow"]["secondary_r20b_vs_r19n"]) == 10 and len(r1["strata"]["slow"]["secondary_tails"]) == 54, "family sizes 64 / 10 / 54")
    check(lv[R20B]["sup_cells_won"] == 19 and lv[R19N]["sup_cells_won"] == 19 and lv[R20B]["ni_cells_met"] == 13, "strong effect: all 19 superiority and 13 NI cells won/met for both ML arms (slow)")
    check(lv[R20B]["superiority_over_comparators"] and r1["strata"]["normal"]["levels"][R20B]["superiority_over_comparators"], "strong effect: superiority over comparators in both strata")
    kinds = {(st, c["y"], c["metric"]): c["type"] for st in STRATA for c in r1["strata"][st]["primary"] if c["x"] == R20B}
    check(kinds[("slow", "dashjs_bola", "stall_count")] == "NI" and kinds[("normal", "dashjs_bola", "stall_count")] == "NI" and kinds[("normal", "fugu", "vmaf_mean")] == "NI"
          and kinds[("slow", "fugu", "vmaf_mean")] == "sup" and kinds[("slow", "dashjs_throughput", "stall_count")] == "sup", "V2 converted cells are NI, others unchanged")
    check(r1["big_success_slow"][R20B]["big_success"] and r1["big_success_slow"][R20B]["yin_gain_vs_best"] > 0.2, "strong effect: big success")
    check(not lv["r20b_over_r19n"]["pass"], "R20b = R19n in distribution: no superiority over R19n")
    # 4. null effect: no superiority won, Holm controls (identical arms)
    prov0, wins0, scores0 = _synthetic(effect=0.0, seed=2)
    r0 = verdict(prov0, wins0, scores0, "browser", sensitivities=False)
    check(all(not c["won"] for st in STRATA for c in r0["strata"][st]["primary"] if c["type"] == "sup"), "null effect: no superiority cell won")
    check(not r0["big_success_slow"][R20B]["big_success"], "null effect: no big success")
    # 5. imputation per contrast: an ARM failure of r20b is imputed as the worst, of a comparator as the best
    provf, winsf, scoresf = _synthetic(effect=1.0, fail={0: {R20B: "ARM"}, 1: {"fugu": "ARM"}, 2: {"dashjs_bola": "HARNESS_PERSIST"}})
    vals, acct = contrast_vectors(winsf, scoresf, R20B, "fugu", ["vmaf_mean"])
    played0 = scoresf[0]["arms"]
    check(vals["vmaf_mean"][0][0] == min(metric(s, "vmaf_mean") for s in played0.values()), "ARM failure of the first-named arm -> worst value")
    check(vals["vmaf_mean"][1][1] == max(metric(s, "vmaf_mean") for s in scoresf[1]["arms"].values()), "ARM failure of the second-named arm -> best value")
    v2, a2 = contrast_vectors(winsf, scoresf, R20B, "dashjs_bola", ["vmaf_mean"])
    check(np.isnan(v2["vmaf_mean"][0][2]) and a2["dropped"] == 1, "HARNESS_PERSIST -> dropped for that contrast")
    # 6. refusals
    provb, winsb, scoresb = _synthetic(); winsb[3]["arms"]["fugu"]["status"] = "MISSING"
    check(any("neither a row" in r for r in check_report(provb, winsb, scoresb, "browser", 60)), "refuses an unclassified session")
    check(any("windows !=" in r for r in check_report(prov, wins, scores, "browser", 1000)), "refuses a wrong N")
    provm, winsm, scoresm = _synthetic(); del scoresm[5]["arms"][R20B]["switch_count"]
    try:
        verdict(provm, winsm, scoresm, "browser", b=200, sensitivities=False); check(False, "NI incomplete refused")
    except NIIncomplete:
        check(True, "NI incomplete refused")
    # 7. R19 browser rows: reproduce the R19 verdict numbers for the matching cells
    if r19_report:
        ok = selftest_r19(Path(r19_report), r19_verdict, check) and ok
    else:
        print("SKIP R19 reproduction (no --r19-report)")
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def selftest_r19(rep, verdict_file, check):
    """R19 browser rows (arms ml + the four comparators only). The R20 engine in the R19 configuration (pooled, one-sided, B 10000,
    seed 19050, ML-worst / comparator-best imputation = the R20 per-contrast rule with X = ml) must reproduce r19_verdict.json:
    the 10 pooled primaries (advantage, boot SD, z, CI, p, Holm p), the 12 pooled NI cells, and the per-stratum cells of
    strata_primary (advantage, CI) and ni_by_stratum_descriptive (lower95)."""
    if verdict_file:
        v19 = json.loads(Path(verdict_file).read_text())
    else:
        v19 = json.loads(subprocess.run(["git", "show", "origin/claude/r19-results:pipeline/r19/results/browser/r19_verdict.json"], cwd=ROOT,
                                        capture_output=True, check=True).stdout)
    ml = v19["arms"]["ml"]
    prov, wins, scores = load_report(rep)
    r19arms = (R19N,) + COMPARATORS
    for w in wins:
        w["arms"] = {s: w["arms"][s] for s in r19arms}
    tol = 1e-9

    def close(a, b):
        return abs(a - b) <= tol * max(1.0, abs(b))

    boot = Boot([w["recording"] for w in wins], 10000, 19050)
    cells = [(R19N, t["comparator"], t["metric"], "sup", 0.0) for t in ml["primary"]]
    got = run_family(wins, scores, cells, boot, 1, 2.81)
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
    gn = run_family(wins, scores, nic, boot, 1, 2.81)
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
        gs = run_family(sub, scores, cs, bs, 1, 2.81)
        for key, g in zip(keys, gs):
            t = blk["tests"][key]
            if not (close(g["advantage"], t["advantage"]) and close(g["ci95"][0], t["ci95"][0]) and close(g["ci95"][1], t["ci95"][1])):
                bads.append((st, key))
        nb = (ml.get("ni_by_stratum_descriptive") or {}).get(st)
        if nb:
            gsn = run_family(sub, scores, nic, bs, 1, 2.81)
            for (x, y, m, k, mg), g in zip(nic, gsn):
                key = f"{ {'robustmpc': 'robustmpc', 'fugu': 'fugu'}.get(y, y)}:{m}"
                ref = nb["lower95"].get(key)
                if ref is not None and not close(g["lower95_onesided"], ref):
                    bads.append((st, "NI", key))
    check(not bads and bool(ml.get("strata_primary")), f"R19 reproduction: per-stratum primaries and per-stratum NI lower95 {bads[:3]}")
    return not bad and not badn and not bads


if __name__ == "__main__":
    sys.exit(main())
