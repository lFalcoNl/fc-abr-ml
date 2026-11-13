#!/usr/bin/env python3
"""R20 verdict, prereg V3 (implements pipeline/r20/R20_PREREG.md sections 3 to 9; one script for the browser and the simulator run).

    python realdash14/r20_verdict.py --report DIR --run browser|simulator --mode verify|unseal --out DIR
    python realdash14/r20_verdict.py --selftest [--r19-report DIR] [--r19-verdict FILE]

Input (the R19 report format with 8 arms): DIR/windows.json, DIR/scores.jsonl.gz, DIR/provenance.json.
  windows.json  [{"i", "name", "stratum": "slow"|"normal", "month", "recording"?, "arms": {slot: {"status": ok|ARM|HARNESS_PERSIST, ...}}}]
  scores.jsonl.gz  one line per window {"i", "arms": {slot: score dict}} (score_rows.py output; primary metrics under "primary")
  slots: r20 (the R20 candidate; its overlay is named in the freeze entry; `r20b` is accepted as its row name), ml (R19n; `r19n`
  accepted), r15, dashjs_throughput, dashjs_bola, robustmpc, fugu, pensieve.
Nothing in this file has been run on R20 data (none exists at the time of writing).

Registered analysis (prereg V3), per stratum, never pooled for a decision:
  * PRIMARY F-slow (51 cells): r20 (= overlay r20b_5) vs each of the 7 other arms.
      vs ThroughputRule, BOLA, RobustMPC, Fugu, Pensieve: superiority on the 5 main metrics (share of sessions with a stall, mean VMAF,
        P.1203 O.46, stalls per session, Yin QoE), except stalls per session vs BOLA = NI 0.05 (V2), + 3 guard NI cells (vs Pensieve only
        start-up and VMAF p5: switches vs Pensieve is an expected loss, secondary S1, V3.2).
      vs R19n and R15: superiority on mean VMAF and Yin QoE; P.1203 NI 0.05; + 3 guard NI cells. (Their stall-share and stalls cells
        are secondary S1: neither superiority nor a powered NI cell is possible at the registered size.)
    Holm at two-sided 0.05. A superiority cell is WON when Holm-rejected, advantage > 0 and z = advantage / bootstrap SD >= ZBAR
    (browser 2.81, simulator 4.0). An NI cell is MET when Holm-rejected.
  * PRIMARY F-normal (56 cells, do no harm): r20 vs each of the 7 other arms, NI on all 8 metrics. Holm at two-sided 0.05.
  * SECONDARY: S1 (slow: r20 vs R19n and R15, NI on share with a stall 0.02 and stalls per session 0.05; r20 vs Pensieve, switches
    NI 1.0; 5 cells), R (replication:
    R19n vs the 5 released comparators per stratum, 40 cells, V2 cell types), T (tails: r20 vs each other arm, 42 cells per stratum).
  * Estimator: per-window paired advantage (positive = first-named arm better); recording-clustered bootstrap within the stratum
    (analysis14 Boot arithmetic, re-implemented exactly), B = 20000, seed 20090, the same resamples for every cell of a stratum.
    sup p = min(1, 2 min((1 + #{b <= 0}) / (B + 1), (1 + #{b >= 0}) / (B + 1))); NI p = min(1, 2 (1 + #{b + margin <= 0}) / (B + 1)).
  * Failed sessions, per contrast (X first-named, Y second): ARM failure of X -> per metric the WORST value over the arms that played
    the window; of Y -> the BEST value; HARNESS_PERSIST of either -> the window is dropped for that contrast.
Levels (prereg 4.6), per run: SLOW WIN = every F-slow cell won/met; DO NO HARM = every F-normal cell met; R20 WINS (headline) =
SLOW WIN and DO NO HARM, claimed only when reached in both runs; BIG SUCCESS = SLOW WIN and r20's slow Yin QoE gain over the best of
the 5 released comparators >= 20 % of its mean.
Descriptive, never binding: natural-mix line, per-month table, sensitivities (complete case, symmetric worst imputation, seeds
20091 to 20095), achieved power at the pre-named planning effects (power_v3.json).
"""
from __future__ import annotations

import argparse, gzip, hashlib, json, math, subprocess, sys, time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ registered constants (prereg V3)
B = 20000
SEED = 20090
SENS_SEEDS = (20091, 20092, 20093, 20094, 20095)
ALPHA = 0.05
CHUNK = 500
ZBAR = {"browser": 2.81, "simulator": 4.0}
N_STRATUM = {"browser": {"slow": 3250, "normal": 2000}, "simulator": {"slow": 8000, "normal": 4000}}   # prereg V3.2 section 9.1
STRATA = ("slow", "normal")
CAND = "r20"
CAND_OVERLAY = "r20b_5"      # prereg V3.2 section 1.1 (DECISIONS 2026-11-13 05:59 "candidate stays R20b")
R19N = "ml"
R15 = "r15"
R19_COMPARATORS = ("dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
COMPARATORS = R19_COMPARATORS + ("pensieve",)
EARLIER = (R19N, R15)
OTHERS = EARLIER + COMPARATORS
ARMS = (CAND,) + OTHERS
MAIN = ("any_stall", "vmaf_mean", "p1203_o46", "stall_count", "yin_qoe_bitrate")
GUARDS = {"startup_time_s": 0.25, "switch_count": 1.0, "vmaf_p5": 1.0}
MAIN_MARGIN = {"any_stall": 0.02, "stall_count": 0.05, "vmaf_mean": 0.5, "p1203_o46": 0.05, "yin_qoe_bitrate": 50.0}
# F-slow: main-metric cell types of r20 vs each other arm (prereg 4.2; from the V3 power rule, fixed before any R20 data)
SLOW_NI_MAIN = {("dashjs_bola", "stall_count")} | {(e, "p1203_o46") for e in EARLIER}
SLOW_SECONDARY = {(e, m) for e in EARLIER for m in ("any_stall", "stall_count")} | {("pensieve", "switch_count")}   # V3.2: expected loss vs Pensieve
# Replication (R19n vs released comparators): V2 cell types
REPL_NI = {("slow", "dashjs_bola", "stall_count"): 0.05, ("normal", "dashjs_bola", "stall_count"): 0.05,
           ("normal", "fugu", "vmaf_mean"): 1.0, ("normal", "pensieve", "vmaf_mean"): 1.0}
TAILS = (("startup_time_s", 0.90, 0.10), ("startup_time_s", 0.99, 0.50), ("stall_duration_s", 0.90, 0.50),
         ("stall_duration_s", 0.99, 1.0), ("over5s_stall", None, 0.01), ("worst_stall_s", None, 0.50))
LOWER_BETTER = frozenset({"any_stall", "stall_count", "startup_time_s", "switch_count", "stall_duration_s", "over5s_stall",
                          "worst_stall_s", "rebuffer_ratio", "total_bytes"})
PRIMARY_KEYS = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")      # stored under score["primary"] in the R19 row format
BIG_YIN_GAIN = 0.20
OK_STATUSES = ("ok", "ARM", "HARNESS_PERSIST")
SCORE_KEYS = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean", "p1203_o46", "stall_count", "stall_duration_s", "startup_time_s",
              "switch_count", "vmaf_p5", "worst_stall_s", "total_bytes")
POWER_FILE = ROOT / "pipeline" / "r20" / "power" / "power_v3.json"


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
    return {"r19n": R19N, "r20b": CAND}.get(s, s)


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
    """Secondary T: r20 vs each other arm, 6 tail NI cells each (42). Quantile cells: difference of the two quantiles per resample."""
    res, mean_cells, mean_d = [], [], []
    for y in OTHERS:
        x = CAND
        vals, _ = contrast_vectors(wins, scores, x, y, ["startup_time_s", "stall_duration_s", "over5s_stall", "worst_stall_s"])
        for m, q, mg in TAILS:
            vx, vy = vals[m]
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
            elif y in EARLIER and m not in ("vmaf_mean", "yin_qoe_bitrate"):
                raise AssertionError(f"unregistered slow cell {y} {m}")
            else:
                cells.append((CAND, y, m, "sup", 0.0))
        cells += [(CAND, y, m, "NI", mg) for m, mg in GUARDS.items() if not (stratum == "slow" and (y, m) in SLOW_SECONDARY)]
    return cells


def s1_cells():
    return [(CAND, y, m, "NI", GUARDS.get(m, MAIN_MARGIN.get(m))) for (y, m) in sorted(SLOW_SECONDARY)]


def replication_cells(stratum):
    cells = []
    for c in COMPARATORS:
        cells += [(R19N, c, m, "NI", REPL_NI[(stratum, c, m)]) if (stratum, c, m) in REPL_NI else (R19N, c, m, "sup", 0.0) for m in MAIN]
        cells += [(R19N, c, m, "NI", mg) for m, mg in GUARDS.items()]
    return cells


def passed(c):
    return c["won"] if c["type"] == "sup" else c["met"]


def family_summary(cells, n_expected):
    return {"all_pass": len(cells) == n_expected and all(passed(c) for c in cells), "n_cells": len(cells),
            "sup_won": sum(1 for c in cells if c["type"] == "sup" and c["won"]), "n_sup": sum(1 for c in cells if c["type"] == "sup"),
            "ni_met": sum(1 for c in cells if c["type"] == "NI" and c["met"]), "n_ni": sum(1 for c in cells if c["type"] == "NI"),
            "failed_cells": sorted(f"{c['x']}>{c['y']}:{c['metric']}:{c['type']}" for c in cells if not passed(c)),
            "significant_losses": sorted(f"{c['x']}>{c['y']}:{c['metric']}" for c in cells if c["type"] == "sup" and c["significant_loss"])}


def big_success(prim):
    """Slow: every F-slow cell won/met AND r20's Yin QoE gain over the best of the 5 released comparators >= 20 % of its mean."""
    yin = {c["y"]: c for c in prim if c["metric"] == "yin_qoe_bitrate" and c["y"] in COMPARATORS}
    best = max(yin, key=lambda k: yin[k]["comparator_mean"])
    g = yin[best]["advantage"] / yin[best]["comparator_mean"]
    win = len(prim) == len(primary_cells("slow")) and all(passed(c) for c in prim)
    return {"big_success": bool(win and g >= BIG_YIN_GAIN), "slow_win": win, "best_released_comparator_yin": best, "yin_gain_vs_best": g,
            "yin_gain_vs_best_lower95_descriptive": yin[best]["ci95"][0] / yin[best]["comparator_mean"], "threshold": BIG_YIN_GAIN}


def analyse_stratum(wins, scores, run, b=B, seed=SEED, policy="asym", with_secondary=True):
    st = {w["stratum"] for w in wins}
    if len(st) != 1:
        raise ValueError(f"analyse_stratum needs one stratum, got {st}")
    st = st.pop()
    boot = Boot([w["recording"] for w in wins], b, seed)
    prim = run_family(wins, scores, primary_cells(st), boot, 2, ZBAR[run], policy)
    res = {"n_windows": len(wins), "n_recordings": boot.k, "primary": prim, "primary_summary": family_summary(prim, len(primary_cells(st)))}
    if with_secondary:
        if st == "slow":
            res["secondary_s1"] = run_family(wins, scores, s1_cells(), boot, 2, ZBAR[run], policy)
        res["secondary_replication"] = run_family(wins, scores, replication_cells(st), boot, 2, ZBAR[run], policy)
        res["replication_summary"] = family_summary(res["secondary_replication"], 40)
        res["secondary_tails"] = tail_family(wins, scores, boot, 2)
        res["tail_cells_not_shown_noninferior"] = sorted(f"{c['x']}>{c['y']}:{c['metric']}" for c in res["secondary_tails"] if not c["met"])
    return res


def natural_mix(by, share):
    """One descriptive line per contrast r20 vs other arm and main metric: share x slow advantage + (1 - share) x normal advantage."""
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
    """Power at the PRE-NAMED planning effects of power_v3.json with this run's bootstrap SD: Phi(effect / sd - zcrit). No observed-effect power."""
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
def check_report(prov, wins, scores, run, n_stratum):
    """n_stratum: {"slow": N, "normal": N}."""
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
    bad = [(w["i"], s) for w in wins for s in ARMS if w["arms"].get(s, {}).get("status") not in OK_STATUSES]
    if bad:
        reasons.append(f"{len(bad)} (window, arm) pairs neither a row nor a classified failure, first {bad[:5]}")
    if run == "browser":
        if len(prov.get("env_values", [])) != 1 or "null" in prov.get("env_values", []):
            reasons.append("browser environment identity not single-valued")
        if not prov.get("env_hardware"):
            reasons.append("no worker hardware record (env_hardware) in the provenance (prereg section 12)")
    co = prov.get("candidate_overlay") or {}
    if co.get("name") != CAND_OVERLAY or len(str(co.get("sha256", ""))) != 64:
        reasons.append(f"candidate_overlay {co} is not {{name: {CAND_OVERLAY}, sha256: <64 hex>}} (prereg 1.1)")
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
    void = len(persist) > 0.02 * len(wins)
    slow_win = by["slow"]["primary_summary"]["all_pass"]
    dnh = by["normal"]["primary_summary"]["all_pass"]
    res = {"run": run, "B": b, "seed": seed, "zbar": ZBAR[run], "alpha_two_sided_per_family": ALPHA, "candidate_overlay": prov.get("candidate_overlay"),
           "strata": by, "levels": {"slow_win": slow_win and not void, "do_no_harm": dnh and not void, "r20_wins_this_run": slow_win and dnh and not void,
                                    "note": "the headline 'R20 wins' needs r20_wins_this_run in BOTH runs (prereg 4.6)"},
           "big_success_slow": big_success(by["slow"]["primary"]),
           "natural_mix_descriptive": natural_mix(by, prov["natural_slow_share"]), "natural_slow_share": prov["natural_slow_share"],
           "per_month_descriptive": per_month(wins, scores), "achieved_power": achieved_power(by, run),
           "harness_persist_windows": len(persist), "harness_persist_over_2pct": void, "result_void": void}
    if void:
        res["big_success_slow"]["big_success"] = False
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
    res["provenance"] = {k: prov.get(k) for k in ("report_commit", "tips", "identity_table_sha256", "draw_files_sha256", "natural_slow_share", "candidate_overlay")}
    res["code"] = {"commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
                   "r20_verdict_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (out / "r20_verdict.json").write_text(json.dumps(res, indent=1, default=float))
    lv = res["levels"]
    print(f"[{a.run}] slow win {lv['slow_win']} | do no harm {lv['do_no_harm']} | r20 wins (this run) {lv['r20_wins_this_run']} | big success {res['big_success_slow']['big_success']}"
          + (" | VOID (HARNESS_PERSIST > 2 %)" if res["result_void"] else ""))
    return 0


# ------------------------------------------------------------------ self-test
GAIN = {CAND: 1.0, R19N: 0.85, R15: 0.8}


def _synthetic(n_per=60, effect=1.0, seed=1, fail=None):
    """Synthetic report: 2 strata x n_per windows, 3 windows per recording. Gains (x effect): r20 1.0, R19n 0.85, R15 0.8, comparators 0."""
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
                g = effect * GAIN.get(s, 0.0)
                st_g = effect * (1.0 if s in GAIN else 0.0)                 # stalls: r20, R19n, R15 equal; comparators worse
                stalls = max(0, int(round(2 - 2 * st_g + rng.normal(0, 0.3)))) if st == "slow" else max(0, int(round(0.6 - 0.6 * st_g + rng.normal(0, 0.2))))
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
            "candidate_overlay": {"name": CAND_OVERLAY, "sha256": "0" * 64}}
    return prov, wins, scores


def selftest(r19_report=None, r19_verdict=None):
    ok = True

    def check(cond, msg):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + msg)
        ok = ok and bool(cond)

    adj, rej = holm([0.01, 0.04, 0.03, 0.005])
    check(np.allclose(adj, [0.03, 0.06, 0.06, 0.02]) and rej == [True, False, False, True], "holm step-down")
    sA = {"primary": {"vmaf_mean": 80.0}, "stall_count": 2, "stall_duration_s": 6.0}
    sB = {"primary": {"vmaf_mean": 90.0}, "stall_count": 0, "stall_duration_s": 0.0}
    check(metric(sA, "any_stall") == 1.0 and metric(sB, "any_stall") == 0.0 and metric(sA, "over5s_stall") == 1.0, "derived metrics")
    wv, bv = impute({"a": sA, "b": sB}, True), impute({"a": sA, "b": sB}, False)
    check(wv["primary"]["vmaf_mean"] == 80 and wv["stall_count"] == 2 and bv["primary"]["vmaf_mean"] == 90 and bv["stall_count"] == 0, "imputation worst/best")
    # registered cell lists
    ps, pn = primary_cells("slow"), primary_cells("normal")
    check(len(ps) == 51 and len(pn) == 56 and len(s1_cells()) == 5 and len(replication_cells("slow")) == 40, "family sizes 51 / 56 / 5 / 40")
    kind = {(y, m): k for x, y, m, k, mg in ps}
    check(kind[("dashjs_bola", "stall_count")] == "NI" and kind[(R19N, "p1203_o46")] == "NI" and kind[(R15, "yin_qoe_bitrate")] == "sup"
          and kind[("pensieve", "stall_count")] == "sup" and (R19N, "any_stall") not in kind and ("pensieve", "switch_count") not in kind
          and ("dashjs_bola", "switch_count") in kind and all(k == "NI" for *_, k, mg in pn), "V3.2 cell types")
    prov, wins, scores = _synthetic(effect=1.0)
    check(not check_report(prov, wins, scores, "browser", {"slow": 60, "normal": 60}), "synthetic report passes the checks")
    r1 = verdict(prov, wins, scores, "browser", sensitivities=False)
    r2 = verdict(prov, wins, scores, "browser", sensitivities=False)
    check(json.dumps(r1, default=float) == json.dumps(r2, default=float), "deterministic in (B, seed)")
    check(r1["levels"]["slow_win"], f"strong effect: slow win {r1['strata']['slow']['primary_summary']['failed_cells'][:4]}")
    check(r1["levels"]["do_no_harm"], f"strong effect: do no harm {r1['strata']['normal']['primary_summary']['failed_cells'][:4]}")
    check(r1["big_success_slow"]["big_success"] and r1["levels"]["r20_wins_this_run"], "strong effect: r20 wins and big success")
    check(len(r1["strata"]["slow"]["secondary_tails"]) == 42 and len(r1["strata"]["slow"]["secondary_s1"]) == 5, "secondary sizes 42 / 5")
    prov0, wins0, scores0 = _synthetic(effect=0.0, seed=2)
    r0 = verdict(prov0, wins0, scores0, "browser", sensitivities=False)
    check(all(not c["won"] for c in r0["strata"]["slow"]["primary"] if c["type"] == "sup") and not r0["levels"]["slow_win"], "null effect: no superiority cell won, no slow win")
    check(not r0["big_success_slow"]["big_success"], "null effect: no big success")
    provf, winsf, scoresf = _synthetic(effect=1.0, fail={0: {CAND: "ARM"}, 1: {"fugu": "ARM"}, 2: {"dashjs_bola": "HARNESS_PERSIST"}})
    vals, acct = contrast_vectors(winsf, scoresf, CAND, "fugu", ["vmaf_mean"])
    check(vals["vmaf_mean"][0][0] == min(metric(s, "vmaf_mean") for s in scoresf[0]["arms"].values()), "ARM failure of the first-named arm -> worst value")
    check(vals["vmaf_mean"][1][1] == max(metric(s, "vmaf_mean") for s in scoresf[1]["arms"].values()), "ARM failure of the second-named arm -> best value")
    v2, a2 = contrast_vectors(winsf, scoresf, CAND, "dashjs_bola", ["vmaf_mean"])
    check(np.isnan(v2["vmaf_mean"][0][2]) and a2["dropped"] == 1, "HARNESS_PERSIST -> dropped for that contrast")
    provb, winsb, scoresb = _synthetic(); winsb[3]["arms"]["pensieve"]["status"] = "MISSING"
    check(any("neither a row" in r for r in check_report(provb, winsb, scoresb, "browser", {"slow": 60, "normal": 60})), "refuses an unclassified session")
    check(any("windows !=" in r for r in check_report(prov, wins, scores, "browser", N_STRATUM["browser"])), "refuses a wrong N")
    provc, winsc, scoresc = _synthetic(); provc["candidate_overlay"] = {"name": "other", "sha256": "0" * 64}
    check(any("candidate_overlay" in r for r in check_report(provc, winsc, scoresc, "browser", {"slow": 60, "normal": 60})), "refuses a report without the candidate overlay record")
    provr, winsr, scoresr = _synthetic()
    for w in winsr:
        w["arms"]["r20b"] = w["arms"].pop(CAND)
    provr2, winsr2, scoresr2 = provr, [dict(w, arms={norm_slot(k): v for k, v in w["arms"].items()}) for w in winsr], scoresr
    check(all(CAND in w["arms"] for w in winsr2), "row name r20b is read as the r20 slot")
    provm, winsm, scoresm = _synthetic(); del scoresm[5]["arms"][CAND]["switch_count"]
    try:
        verdict(provm, winsm, scoresm, "browser", b=200, sensitivities=False); check(False, "NI incomplete refused")
    except NIIncomplete:
        check(True, "NI incomplete refused")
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
    r19arms = (R19N,) + R19_COMPARATORS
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
