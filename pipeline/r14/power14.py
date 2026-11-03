#!/usr/bin/env python3
"""R14 power analysis (T3, DRAFT; nothing here is a result of a registered look).

Two tables for PREREG_R14 section 3:

1. ``results_power/shrinkage_rp13.md``: from RP13's per-window rows (``pipeline/p13_runs/sealed_rp13/rows_final.jsonl``,
   OPEN development data since the owner's burn of 2026-11-03 20:10Z; RP13's RESULT is never re-analysed here) the paired
   per-window difference of every comparator against the ML in the real browser (``real``) and in the simulator (``sim``)
   for the SAME windows, the shrinkage = mean real diff / mean sim diff with a recording-clustered bootstrap CI
   (recording = ``common.recording_of(name)``, exactly claim13's clusters, ``claim13.py:41`` / ``common.py:225``), the
   variance ratio real/sim of the window differences and the ratio of the clustered standard errors.
2. ``results_power/power_r14.md``: power per primary test (qoe_lin, rebuffer_s) x comparator from the D3 development rows
   (``pipeline/r14/results_comparator_hardening/full/rows_rp9.tgz``: 2500 rp9 windows, the r11c 5 seeds against every
   comparator arm), with the browser effect = D3 effect x the matching RP13 shrinkage and the browser standard error
   = D3 clustered SE x RP13's real/sim SE ratio x sqrt(n_ref / n).

Assumptions (stated in the tables):
- ICC / design effect: the clustered SE of the mean difference scales as 1/sqrt(n) with the design effect (windows per
  recording, within-recording correlation) of the reference sample held fixed. D3: 2500 windows in 1991 recordings;
  RP13: 4900 in 3142. The design effect of each is printed.
- The browser plays ONE seed per window (window i plays seed i mod 5), so its SE is computed from the single-seed-per-window
  difference, not the 5-seed mean.
- The multiplicity level of the weakest test is Holm's smallest threshold alpha / (2K) (K comparators); power at that level
  lower-bounds the power of Holm's step-down for the same test. Joint power is bounded below by 1 - sum(1 - power_i).

    python3 pipeline/r14/power14.py [--boot N] [--out DIR]

Reads only development data. Run with --boot 2000 for exploration; the tables use common.BOOT.
"""
from __future__ import annotations

import json
import sys
import tarfile
from pathlib import Path
from typing import Any

import numpy as np
from scipy.stats import norm

HERE = Path(__file__).resolve().parent
PIPE = HERE.parent
for _p in (str(PIPE), str(PIPE.parent)):
    if _p not in sys.path:
        sys.path.append(_p)

import claim14  # noqa: E402
from common import BOOT, recording_of  # noqa: E402

RP13_ROWS = PIPE / "p13_runs" / "sealed_rp13" / "rows_final.jsonl"
D3_TGZ = PIPE / "r14" / "results_comparator_hardening" / "full" / "rows_rp9.tgz"
OUT = HERE / "results_power"
SEED_SHRINK, SEED_DEV = 14060, 14061                   # exploration seeds of this script (not claim seeds)
R13_COMPS = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")
# comparator (claim14 name) -> D3 row file (rows_rp9.tgz). ttp_mpc is D3's 'ttpmpc_a1'; cons_* are D3's *_h8 / bola_bt12.
DEV_ARM = {"fugu": "pool_fugu", "bba": "pool_bba", "mpc": "pool_mpc", "robustmpc": "pool_robustmpc", "bola": "pool_bola",
           "pensieve_puffer": "pool_pensieve_puffer", "ttp_mpc": "ttpmpc_a1", "cons_robustmpc_h8": "robustmpc_h8",
           "cons_mpc_h8": "mpc_h8", "cons_bola_bt12": "bola_bt12"}
# comparator -> the RP13 comparator whose shrinkage is borrowed (nearest planner family)
SHRINK_FROM = {**{c: c for c in R13_COMPS}, "ttp_mpc": "mpc", "cons_robustmpc_h8": "robustmpc", "cons_mpc_h8": "mpc",
               "cons_bola_bt12": "bola"}
PRIMARY = ("qoe_lin", "rebuffer_s")
SHRINK_METRICS = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "p1203",
                  "startup_s", "bitrate_mbps", "ssim_db")
NS = (1500, 3000, 4800, 6000)
TARGET = 0.90
# --- the 8-hour cap on the browser look (owner's addendum 2026-11-03 20:34Z). Lane-time per slot-window is calibrated on RP13:
# 6.7 h per machine for 120 windows x 7 slots on LANES = 8 lanes (coordinator's figure; audit_operations.md section 7.3 plans
# ~5.5 h for 100 windows, the same 226 s) = 6.7*3600*8/(120*7) = 230 s per slot-window per lane, of which the median playback
# t_end in the RP13 browser logs is ~183 s (measured below) and the rest is init / teardown / lane waiting.
CAP_H, LANES, MACHINES = 8.0, 8, 50
SLOT_LANE_S = 6.7 * 3600 * LANES / (120 * 7)
N_GRID = 250                                   # N must be a multiple of 250: owner (i // 5) % 50 then gives each machine equal seeds


def better(m: str, a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Paired difference with a positive sign when ``a`` (the ML) is better (claim14.HIGHER)."""
    return (a - b) if claim14.HIGHER.get(m) else (b - a)


class Clusters:
    """Per-recording sums of a vector of window values; resampling recordings with replacement (common.clustered_bootstrap)."""

    def __init__(self, names: list[str]):
        self.ids, self.inv = np.unique([recording_of(n) for n in names], return_inverse=True)
        self.g = len(self.ids)
        self.cnt = np.bincount(self.inv, minlength=self.g).astype(float)

    def sums(self, x: np.ndarray) -> np.ndarray:
        return np.bincount(self.inv, weights=x, minlength=self.g)

    def picks(self, boot: int, seed: int, chunk: int = 500):
        rng = np.random.default_rng(seed)
        done = 0
        while done < boot:
            k = min(chunk, boot - done)
            yield rng.integers(0, self.g, size=(k, self.g))
            done += k

    def se(self, x: np.ndarray, boot: int, seed: int) -> float:
        """Bootstrap SD of the mean of x over recording resamples (the SE the decision bootstrap uses)."""
        s, c = self.sums(x), self.cnt
        means = np.concatenate([s[p].sum(1) / c[p].sum(1) for p in self.picks(boot, seed)])
        return float(means.std(ddof=1))

    def se_iid(self, x: np.ndarray) -> float:
        return float(x.std(ddof=1) / np.sqrt(len(x)))


# ------------------------------------------------------------------------------------------------ 1. shrinkage
def load_rp13(path: Path = RP13_ROWS) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def shrinkage(rows: list[dict[str, Any]], boot: int, seed: int = SEED_SHRINK) -> dict[str, Any]:
    """Per comparator and metric: mean real diff, mean sim diff, shrinkage = real / sim with a clustered-bootstrap 95% CI,
    the variance ratio real/sim of the window diffs and the ratio of the clustered SEs (point and bootstrap CI)."""
    cl = Clusters([r["name"] for r in rows])
    out: dict[str, Any] = {"n_windows": len(rows), "n_recordings": cl.g, "boot": boot, "seed": seed, "cells": {}}
    picks = np.concatenate(list(cl.picks(boot, seed)))                      # (boot, G) recording indices
    cnt_b = cl.cnt[picks].sum(1)                                              # windows per resample
    for c in R13_COMPS:
        for m in SHRINK_METRICS:
            ml_r = np.array([r["real"]["ml"][m] for r in rows]); cp_r = np.array([r["real"][c][m] for r in rows])
            ml_s = np.array([r["sim"]["ml"][m] for r in rows]); cp_s = np.array([r["sim"][c][m] for r in rows])
            dr, ds = better(m, ml_r, cp_r), better(m, ml_s, cp_s)
            n = len(rows)
            sr, ss, sr2, ss2, cnt = cl.sums(dr), cl.sums(ds), cl.sums(dr ** 2), cl.sums(ds ** 2), cl.cnt
            a_, b_ = sr[picks].sum(1), ss[picks].sum(1)                       # resampled sums of the real / sim diffs
            with np.errstate(divide="ignore", invalid="ignore"):
                ratio = np.where(np.abs(b_) > 1e-12, a_ / b_, np.nan)
                va = sr2[picks].sum(1) / cnt_b - (a_ / cnt_b) ** 2
                vb = ss2[picks].sum(1) / cnt_b - (b_ / cnt_b) ** 2
                vratio = np.where(vb > 1e-18, va / vb, np.nan)
                # clustered SE of the resampled mean: sqrt(sum_c (S_c - m N_c)^2) / N
                ser = np.sqrt((((sr[picks] - (a_ / cnt_b)[:, None] * cnt[picks]) ** 2).sum(1))) / cnt_b
                ses = np.sqrt((((ss[picks] - (b_ / cnt_b)[:, None] * cnt[picks]) ** 2).sum(1))) / cnt_b
                seratio = np.where(ses > 1e-12, ser / ses, np.nan)
            q = lambda v: [float(x) for x in np.nanquantile(v, [0.025, 0.975])] if np.isfinite(v).any() else [None, None]   # noqa: E731
            se_r = float(np.sqrt(((sr - dr.mean() * cnt) ** 2).sum()) / n)
            se_s = float(np.sqrt(((ss - ds.mean() * cnt) ** 2).sum()) / n)
            flat = abs(ds.mean()) < 1e-9 and ds.std() < 1e-9                  # the simulator difference is identically 0
            out["cells"][f"{c}|{m}"] = {
                "real": float(dr.mean()), "sim": float(ds.mean()),
                "shrink": None if flat or abs(ds.mean()) < 1e-12 else float(dr.mean() / ds.mean()), "shrink_ci": [None, None] if flat else q(ratio),
                "var_ratio": float(dr.var(ddof=1) / ds.var(ddof=1)) if ds.var() > 1e-18 else None, "var_ratio_ci": [None, None] if flat else q(vratio),
                "se_real": se_r, "se_sim": se_s, "se_ratio": se_r / se_s if se_s > 1e-12 else None,
                "se_ratio_ci": [None, None] if flat else q(seratio),
                "deff_real": (se_r / dr.std(ddof=1) * np.sqrt(n)) ** 2 if dr.std() > 0 else None,
                "deff_sim": (se_s / ds.std(ddof=1) * np.sqrt(n)) ** 2 if ds.std() > 0 else None}
    return out


def shrinkage_md(s: dict[str, Any]) -> str:
    f = lambda x, d=3: "n/a" if x is None or (isinstance(x, float) and not np.isfinite(x)) else f"{x:.{d}f}"          # noqa: E731
    L = [f"# Browser-vs-simulator shrinkage from RP13 (DRAFT; T3)", "",
         f"Source: `pipeline/p13_runs/sealed_rp13/rows_final.jsonl` ({s['n_windows']} windows, {s['n_recordings']} recordings), the "
         "RP13 look the owner BURNED on 2026-11-03 20:10Z (open development data; RP13's result is not re-analysed or changed, "
         "its week can never again be a test week). For each window the ML slot (seed i mod 5) and each of the six R13 comparators "
         "have a `real` (browser) and a `sim` (simulator replay of the same window) metric vector.", "",
         "diff = paired per-window difference, positive = ML better (comparator minus ML for lower-is-better metrics, claim14.HIGHER). "
         "**shrink = mean real diff / mean sim diff**; the 95% CI is the percentile CI of that ratio over "
         f"{s['boot']:,} recording-clustered resamples (the clusters of `claim13.tests`, `common.recording_of`). "
         "var ratio = variance of the real window diffs / variance of the sim window diffs; SE ratio = clustered SE real / sim "
         "(the quantity used by the power table). Ratios with a sim mean near zero are unstable; read the CI.", ""]
    for title, ms in (("Primary metrics (qoe_lin, rebuffer_s)", PRIMARY),
                      ("Secondary metrics", tuple(m for m in SHRINK_METRICS if m not in PRIMARY))):
        L += [f"## {title}", "", "| comparator | metric | real diff | sim diff | shrink | 95% CI | var ratio | SE ratio | 95% CI |",
              "|---|---|---|---|---|---|---|---|---|"]
        for c in R13_COMPS:
            for m in ms:
                x = s["cells"][f"{c}|{m}"]
                L.append(f"| {c} | {m} | {x['real']:+.4f} | {x['sim']:+.4f} | {f(x['shrink'])} | [{f(x['shrink_ci'][0], 2)}, "
                         f"{f(x['shrink_ci'][1], 2)}] | {f(x['var_ratio'], 2)} | {f(x['se_ratio'], 2)} | [{f(x['se_ratio_ci'][0], 2)}, "
                         f"{f(x['se_ratio_ci'][1], 2)}] |")
        L.append("")
    deffr = [x["deff_real"] for k, x in s["cells"].items() if k.endswith("|qoe_lin") and x["deff_real"]]
    L += [f"Design effect of the real qoe_lin diffs (clustered SE^2 / iid SE^2): {min(deffr):.2f} to {max(deffr):.2f} over the six "
          f"comparators (RP13: {s['n_windows']} windows in {s['n_recordings']} recordings = {s['n_windows'] / s['n_recordings']:.2f} windows per recording)."]
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------------------------------------ 2. power
def load_dev(tgz: Path = D3_TGZ) -> dict[str, dict[int, dict[str, Any]]]:
    """{arm: {window i: row}} for the D3 rows (the r11c seeds as full_ml_s0..4 and every comparator arm)."""
    out: dict[str, dict[int, dict[str, Any]]] = {}
    with tarfile.open(tgz) as tf:
        for mem in tf.getmembers():
            if mem.isfile() and mem.name.endswith(".jsonl") and "/" in mem.name:
                arm = Path(mem.name).stem
                if arm in ("pairs", "timing"):
                    continue
                out[arm] = {}
                for line in tf.extractfile(mem).read().decode().splitlines():                     # type: ignore[union-attr]
                    if line.strip():
                        r = json.loads(line)
                        out[arm][int(r["i"])] = r
    return out


def cov_of_means(cl: Clusters, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Mean vector and recording-clustered (sandwich) covariance of the mean of the columns of x (windows x p):
    cov = sum_c (S_c - m N_c)(S_c - m N_c)' / N^2, the plug-in version of the bootstrap covariance."""
    n = x.shape[0]
    sums = np.stack([cl.sums(x[:, j]) for j in range(x.shape[1])], axis=1)
    mean = x.mean(0)
    r = sums - cl.cnt[:, None] * mean[None, :]
    return mean, r.T @ r / n ** 2


def dev_model(dev: dict[str, dict[int, dict[str, Any]]], comps: tuple[str, ...]) -> dict[str, Any]:
    """The D3 sample as a Gaussian model of the test statistics. keys = [comparator|metric] (K x 2). Three blocks of diffs:
    ``design`` (window i plays seed i mod 5, as the browser does), ``mean5`` (the 5-seed mean, the simulator's primary unit)
    and ``seed0..4``; the joint covariance of mean5 + the five seed units (6 x 2K columns) is kept for the per-seed rules."""
    ml = [dev[f"full_ml_s{k}"] for k in range(5)]
    idx = sorted(ml[0])
    cl = Clusters([ml[0][i]["name"] for i in idx])
    keys = [f"{c}|{m}" for c in comps for m in PRIMARY]
    cols: dict[str, list[np.ndarray]] = {"design": [], "mean5": [], **{f"s{k}": [] for k in range(5)}}
    for c in comps:
        arm = dev[DEV_ARM[c]]
        for m in PRIMARY:
            cp = np.array([arm[i]["m"][m] for i in idx])
            seeds = np.array([[ml[k][i]["m"][m] for i in idx] for k in range(5)])
            cols["mean5"].append(better(m, seeds.mean(0), cp))
            cols["design"].append(better(m, np.array([seeds[i % 5, j] for j, i in enumerate(idx)]), cp))
            for k in range(5):
                cols[f"s{k}"].append(better(m, seeds[k], cp))
    order = ["mean5", *[f"s{k}" for k in range(5)]]
    big = np.stack([v for b in order for v in cols[b]], axis=1)                        # n x (6 * 2K)
    mean_b, cov_b = cov_of_means(cl, big)
    mean_d, cov_d = cov_of_means(cl, np.stack(cols["design"], axis=1))
    boot_se = {}                                                                          # check: bootstrap SD of the design means
    return {"n": len(idx), "recordings": cl.g, "keys": keys, "order": order, "mean_big": mean_b, "cov_big": cov_b,
            "mean_design": mean_d, "cov_design": cov_d, "boot_se_check": boot_se, "cl": cl, "design_cols": cols["design"],
            "arms": {c: DEV_ARM[c] for c in comps}}


def holm_all(p: np.ndarray, alpha: float) -> np.ndarray:
    """Rows of one-sided p-values (draws x m): True where Holm's step-down rejects EVERY hypothesis, i.e. the j-th smallest
    p is <= alpha / (m - j + 1) for all j."""
    m = p.shape[1]
    ps = np.sort(p, axis=1)
    return np.all(ps <= alpha / (m - np.arange(m)), axis=1)


def mc_joint(mu: np.ndarray, cov: np.ndarray, scale: float, alpha: float, draws: int, seed: int) -> np.ndarray:
    """Draws of the estimate vector ~ N(mu, cov * scale) (scale = n_ref / n)."""
    rng = np.random.default_rng(seed)
    w, v = np.linalg.eigh(cov * scale)
    a = v * np.sqrt(np.clip(w, 0, None))
    return mu[None, :] + rng.standard_normal((draws, len(mu))) @ a.T


def joint_power(mu: np.ndarray, cov: np.ndarray, n_ref: int, n: int, alpha: float, draws: int, seed: int,
                blocks: int = 1, rule: str = "mean") -> float:
    """P(the look passes) by Monte Carlo from the Gaussian model. ``mu``/``cov`` hold ``blocks`` consecutive blocks of 2K
    statistics (block 0 = the 5-seed mean unit or the browser's one analysis). rule: 'mean' (block 0 passes all 2K tests after
    Holm), 'mean+seedsHolm' (and every seed block passes all after its own Holm) or 'mean+seedsDir' (and every seed block has
    every estimate > 0)."""
    m = len(mu) // blocks
    x = mc_joint(mu, cov, n_ref / n, alpha, draws, seed)
    se = np.sqrt(np.diag(cov) * n_ref / n)
    z = x / se
    p = norm.sf(z)
    ok = holm_all(p[:, :m], alpha)
    if rule == "mean+seedsHolm":
        for b in range(1, blocks):
            ok &= holm_all(p[:, b * m:(b + 1) * m], alpha)
    elif rule == "mean+seedsDir":
        for b in range(1, blocks):
            ok &= np.all(x[:, b * m:(b + 1) * m] > 0, axis=1)
    return float(ok.mean())


def power_at(delta: float, se_ref: float, n_ref: int, n: int, za: float) -> float:
    return float(norm.cdf(delta / (se_ref * np.sqrt(n_ref / n)) - za))


def n_needed(delta: float, se_ref: float, n_ref: int, za: float, target: float = TARGET) -> float:
    if delta <= 0:
        return float("inf")
    return float(n_ref * ((za + norm.ppf(target)) * se_ref / delta) ** 2)


def browser_model(model: dict[str, Any], shr: dict[str, Any], comps: tuple[str, ...], mode: str = "capped") -> dict[str, Any]:
    """Browser mean vector and covariance. mode: 'capped' = D3 diff x min(shrink, 1) (no credit for the browser doing better than
    the simulator; DEFAULT), 'raw' = x shrink, 'pess' = x min(lower 95% CI limit of the shrinkage, 1) floored at 0.
    The browser covariance = D3 design covariance with each statistic's SD multiplied by the matching RP13 SE ratio."""
    keys = model["keys"]
    f, ratio = [], []
    for k in keys:
        c, m = k.split("|")
        s = shr["cells"][f"{SHRINK_FROM[c]}|{m}"]
        sh = s["shrink"]
        f.append({"capped": min(sh, 1.0), "raw": sh, "pess": max(min(s["shrink_ci"][0], 1.0), 0.0)}[mode])
        ratio.append(s["se_ratio"])
    f, ratio = np.array(f), np.array(ratio)
    mu = model["mean_design"] * f
    cov = model["cov_design"] * np.outer(ratio, ratio)
    return {"mu": mu, "cov": cov, "shrink_used": f, "se_ratio": ratio}


def power_tables(model: dict[str, Any], shr: dict[str, Any], comps: tuple[str, ...], ns: tuple[int, ...] = NS,
                 alpha: float = claim14.ALPHA, draws: int = 200000, seed: int = 14062) -> dict[str, Any]:
    k = len(comps)
    m2 = len(PRIMARY) * k
    a_adj = alpha / m2
    za = float(norm.isf(a_adj))
    n_ref = model["n"]
    keys = model["keys"]
    out: dict[str, Any] = {"alpha": alpha, "alpha_holm_min": a_adj, "k": k, "n_ref": n_ref, "ns": list(ns), "rows": [],
                           "joint": {}, "draws": draws}
    modes = {md: browser_model(model, shr, comps, md) for md in ("capped", "raw", "pess")}
    se_dev = np.sqrt(np.diag(model["cov_design"]))
    seeds_se = np.sqrt(np.diag(model["cov_big"]))
    for j, key in enumerate(keys):
        c, m = key.split("|")
        row = {"comparator": c, "metric": m, "dev_arm": DEV_ARM[c], "shrink_from": SHRINK_FROM[c],
               "dev_diff": float(model["mean_design"][j]), "dev_se": float(se_dev[j]), "power": {}, "n90": {}, "sim": {}}
        for md, b in modes.items():
            se_b = np.sqrt(b["cov"][j, j])
            row["shrink_" + md] = float(b["shrink_used"][j])
            row["power"][md] = {str(n): power_at(b["mu"][j], se_b, n_ref, n, za) for n in ns}
            row["n90"][md] = n_needed(b["mu"][j], se_b, n_ref, za)
            if md == "capped":
                z05 = float(norm.isf(alpha))
                row["power05"] = {str(n): power_at(b["mu"][j], se_b, n_ref, n, z05) for n in ns}
                row["n90_05"] = n_needed(b["mu"][j], se_b, n_ref, z05)
        mj = model["mean_big"][j]
        row["sim"] = {str(n): {"mean": power_at(mj, seeds_se[j], n_ref, n, za),
                               "seeds": [power_at(model["mean_big"][(s_ + 1) * m2 + j], seeds_se[(s_ + 1) * m2 + j], n_ref, n, za) for s_ in range(5)]}
                      for n in (1500, 3000)}
        row["mean5_diff"] = float(mj)
        out["rows"].append(row)
    # joint power. Boole lower bound and the Monte Carlo (Gaussian, D3 clustered covariance, actual Holm step-down)
    for md in modes:
        for n in ns:
            out["joint"][f"boole_{md}_{n}"] = max(0.0, 1 - sum(1 - r["power"][md][str(n)] for r in out["rows"]))
            out["joint"][f"mc_{md}_{n}"] = joint_power(modes[md]["mu"], modes[md]["cov"], n_ref, n, alpha, draws, seed)
    for n in (1500, 3000):
        out["joint"][f"sim_mean_{n}"] = joint_power(model["mean_big"][:m2], model["cov_big"][:m2, :m2], n_ref, n, alpha, draws, seed)
        out["joint"][f"sim_seedsHolm_{n}"] = joint_power(model["mean_big"], model["cov_big"], n_ref, n, alpha, draws, seed, 6, "mean+seedsHolm")
        out["joint"][f"sim_seedsDir_{n}"] = joint_power(model["mean_big"], model["cov_big"], n_ref, n, alpha, draws, seed, 6, "mean+seedsDir")
        out["joint"][f"sim_seedsHolm_only_{n}"] = joint_power(model["mean_big"][m2:], model["cov_big"][m2:, m2:], n_ref, n, alpha, draws, seed, 5, "mean+seedsHolm")
    keep0 = [i for i, kk in enumerate(keys) if not kk.startswith("cons_")]
    keep_big = [b_ * m2 + i for b_ in range(6) for i in keep0]
    for n in (1500, 3000):
        out["joint"][f"sim_mean_nocons_{n}"] = joint_power(model["mean_big"][keep0], model["cov_big"][np.ix_(keep0, keep0)], n_ref, n, alpha, draws, seed)
        out["joint"][f"sim_seedsDir_nocons_{n}"] = joint_power(model["mean_big"][keep_big], model["cov_big"][np.ix_(keep_big, keep_big)], n_ref, n, alpha, draws, seed, 6, "mean+seedsDir")
    for tag, kk in (("", list(range(m2))), ("_nocons", keep0)):
        found = None
        for n in range(1000, 30001, 500):
            if joint_power(model["mean_big"][kk], model["cov_big"][np.ix_(kk, kk)], n_ref, n, alpha, 40000, seed) >= TARGET:
                found = n
                break
        out["joint"][f"sim_n_target{tag}"] = found
    # n at which the browser MC joint power reaches the target (point = capped, and pessimistic)
    for md in ("capped", "pess"):
        found = None
        for n in list(range(1500, 30001, 500)):
            if joint_power(modes[md]["mu"], modes[md]["cov"], n_ref, n, alpha, 40000, seed) >= TARGET:
                found = n
                break
        out["joint"][f"n_target_{md}"] = found
    # the same without the cons_* trio (T2 is redesigning the pool): joint over the rest, capped shrinkage
    keep = [i for i, kk in enumerate(keys) if not kk.startswith("cons_")]
    b = modes["capped"]
    sub_mu, sub_cov = b["mu"][keep], b["cov"][np.ix_(keep, keep)]
    sub_alpha = alpha
    out["joint"]["no_cons_mc"] = {str(n): joint_power(sub_mu, sub_cov, n_ref, n, sub_alpha, draws, seed) for n in ns}
    # chain confirm14 -> test14 -> rp14 (independent weeks, each look gates the next): product of the look powers
    # (sim looks: mean unit + rule B, the recommended per-seed rule)
    for n in ns:
        out["joint"][f"chain_{n}"] = out["joint"]["sim_seedsDir_1500"] * out["joint"]["sim_seedsDir_3000"] * out["joint"][f"mc_capped_{n}"]
        out["joint"][f"chain_nocons_{n}"] = (out["joint"]["sim_seedsDir_nocons_1500"] * out["joint"]["sim_seedsDir_nocons_3000"]
                                             * out["joint"]["no_cons_mc"][str(n)])
    wk = {md: max((r for r in out["rows"]), key=lambda r: r["n90"][md]) for md in modes}
    out["weakest"] = {md: {"comparator": r["comparator"], "metric": r["metric"], "n90": r["n90"][md]} for md, r in wk.items()}
    nc = [r for r in out["rows"] if not r["comparator"].startswith("cons_")]
    out["weakest_no_cons"] = {md: {"comparator": r["comparator"], "metric": r["metric"], "n90": r["n90"][md]}
                              for md in modes for r in [max(nc, key=lambda r: r["n90"][md])]}
    return out


def cap_windows(k: int, slots_per_window: int | None = None, cap_h: float = CAP_H) -> dict[str, Any]:
    """Windows per machine and N that fit in ``cap_h`` hours: a window plays 1 ML slot (seed i mod 5) + k comparator slots."""
    slots = k + 1 if slots_per_window is None else slots_per_window
    w = int(cap_h * 3600 * LANES // (SLOT_LANE_S * slots))
    return {"k": k, "slots": slots, "w_machine": w, "n_raw": w * MACHINES, "n": (w * MACHINES) // N_GRID * N_GRID}


def measured_t_end() -> dict[str, float]:
    """Playback wall time of every slot session in the RP13 browser logs (``t_end``, seconds)."""
    import glob
    import gzip
    t = []
    for f in glob.glob(str(PIPE / "p13_runs" / "sealed_rp13" / "shards" / "m*.logs.jsonl.gz")):
        for line in gzip.open(f, "rt"):
            for v in json.loads(line)["logs"].values():
                t.append(v["t_end"])
    a = np.array(t)
    return {"sessions": len(a), "median": float(np.median(a)), "mean": float(a.mean()), "p99": float(np.quantile(a, 0.99))}


def cap_table(model: dict[str, Any], shr: dict[str, Any], comps: tuple[str, ...], alpha: float, draws: int, seed: int,
              ks: tuple[int, ...] = (10, 9, 8, 7, 6, 5, 4)) -> list[dict[str, Any]]:
    """N(K) and the power at N(K) (capped shrinkage). The pool for K is the first K of ``comps`` (the last are dropped first)."""
    b = browser_model(model, shr, comps, "capped")
    keys, n_ref = model["keys"], model["n"]
    out = []
    for k in ks:
        cap = cap_windows(k)
        keep = [i for i, kk in enumerate(keys) if kk.split("|")[0] in comps[:k]]
        za = float(norm.isf(alpha / len(keep)))
        pw = [power_at(b["mu"][i], np.sqrt(b["cov"][i, i]), n_ref, cap["n"], za) for i in keep]
        w = int(np.argmin(pw))
        out.append({**cap, "pool": list(comps[:k]), "weakest": keys[keep[w]], "weakest_power": float(pw[w]),
                    "weakest_power_alpha05": power_at(b["mu"][keep[w]], np.sqrt(b["cov"][keep[w], keep[w]]), n_ref, cap["n"], float(norm.isf(alpha))),
                    "joint_mc": joint_power(b["mu"][keep], b["cov"][np.ix_(keep, keep)], n_ref, cap["n"], alpha, draws, seed),
                    "joint_mc_pess": joint_power(browser_model(model, shr, comps, "pess")["mu"][keep],
                                                 browser_model(model, shr, comps, "pess")["cov"][np.ix_(keep, keep)],
                                                 n_ref, cap["n"], alpha, draws, seed)})
    return out


def _fn(x: float | None) -> str:
    return "none up to 30,000" if x is None else ("never" if not np.isfinite(x) else f"{x:,.0f}")


def power_md(p: dict[str, Any], model: dict[str, Any]) -> str:
    ns = p["ns"]
    j = p["joint"]
    L = ["# R14 power analysis (DRAFT; T3; development data only)", "",
         f"Primary tests: linear QoE and rebuffer time against each of K = {p['k']} comparators (2K = {2 * p['k']} one-sided superiority "
         f"tests), Holm-corrected at familywise alpha {p['alpha']}. Smallest Holm threshold alpha/2K = {p['alpha_holm_min']:.4f}; per-test "
         "power below is at that level (a lower bound for the same test under Holm's step-down).", "",
         f"**Dev margins.** D3 (`pipeline/r14/results_comparator_hardening/full/rows_rp9.tgz`): {model['n']} rp9 windows in "
         f"{model['recordings']} recordings, the r11c 5 seeds against every comparator arm. D3 arm names: "
         + ", ".join(f"{c} = {a}" for c, a in model["arms"].items()) + ". ttp_mpc is D3's `ttpmpc_a1` (TTP-MPC with rule A1).", "",
         "**Browser effect** = D3 diff x min(shrinkage, 1) of the matching RP13 comparator (ttp_mpc and cons_mpc_h8 use `mpc`, "
         "cons_robustmpc_h8 `robustmpc`, cons_bola_bt12 `bola`); a shrinkage above 1 (the browser favouring the ML more than the "
         "simulator) is NOT credited (`raw` in the sensitivity row uses it). 'pess.' = the LOWER 95% limit of the shrinkage "
         "(capped at 1, floored at 0). **Browser SE** at n = the recording-clustered SE of the D3 single-seed-per-window difference "
         "(the browser plays seed i mod 5 on window i) x RP13's real/sim SE ratio x sqrt(2500 / n). **ICC assumption:** the design effect "
         "(windows per recording and within-recording correlation) of the D3 sample is held fixed as n grows, so every SE scales as "
         "1/sqrt(n); D3 has 1.26 windows per recording, RP13 1.56. SEs are the plug-in clustered covariance, which matches the "
         "bootstrap SD. Point estimates are treated as the truth (no uncertainty in the D3 margin is propagated: that is the "
         "optimism of any plug-in power).", "",
         "## Browser look (rp14): per-test power", "",
         "| comparator | test | D3 diff | shrink used | browser diff | " + " | ".join(f"n={n}" for n in ns) + " | n for 90% | n for 90% (pess.) | power n=6000 at alpha 0.05 | n for 90% at alpha 0.05 |",
         "|---|---|---|---|---|" + "---|" * len(ns) + "---|---|---|---|"]
    for r in p["rows"]:
        L.append(f"| {r['comparator']} | {r['metric']} | {r['dev_diff']:+.4f} | {r['shrink_capped']:.2f} | {r['dev_diff'] * r['shrink_capped']:+.4f} | "
                 + " | ".join(f"{r['power']['capped'][str(n)]:.3f}" for n in ns) + f" | {_fn(r['n90']['capped'])} | {_fn(r['n90']['pess'])} | {r['power05']['6000']:.3f} | {_fn(r['n90_05'])} |")
    L += ["", "Columns n=... and 'n for 90%' are at the smallest Holm threshold alpha/2K = " + f"{p['alpha_holm_min']:.4f}" + " (worst case, every other test "
          "unrejected); the last two columns are at alpha 0.05, the level Holm gives the last remaining test once all others have rejected. "
          "The joint table below is the actual Holm procedure.", "", "## Browser look: joint power (all 20 tests must reject under Holm)", "",
          "| n | Boole lower bound 1 - sum(1 - power) | Monte Carlo, Holm step-down, D3 covariance | pess. shrinkage (MC) | raw shrinkage (MC) | without cons_* (MC) |",
          "|---|---|---|---|---|---|"]
    for n in ns:
        L.append(f"| {n} | {j[f'boole_capped_{n}']:.3f} | {j[f'mc_capped_{n}']:.3f} | {j[f'mc_pess_{n}']:.3f} | {j[f'mc_raw_{n}']:.3f} | {j['no_cons_mc'][str(n)]:.3f} |")
    w, wp, wn = p["weakest"]["capped"], p["weakest"]["pess"], p["weakest_no_cons"]["capped"]
    L += ["", f"Monte Carlo: {p['draws']:,} Gaussian draws from the D3 recording-clustered covariance (correlations between the 20 statistics "
              "included), the actual Holm step-down; Monte Carlo SE about 0.001. The Boole bound ignores the correlations and is nearly "
              "useless with 20 tests, the Monte Carlo value is the one to read.",
          f"Weakest test (largest n for 90%): **{w['comparator']} {w['metric']}, n = {_fn(w['n90'])}** (pess. shrinkage: {wp['comparator']} "
          f"{wp['metric']}, n = {_fn(wp['n90'])}). Without the three cons_* comparators the weakest is {wn['comparator']} {wn['metric']}, "
          f"n = {_fn(wn['n90'])}.",
          f"Smallest n (step 500) at which the Monte Carlo joint power reaches {TARGET:.0%}: {_fn(j['n_target_capped'])} (capped shrinkage), "
          f"{_fn(j['n_target_pess'])} (pess. shrinkage).", "",
          "## Simulator looks (confirm14 n = 1500, test14 n = 3000): unshrunk D3 effect, simulator SE, 5-seed-mean unit", "",
          "| comparator | test | D3 5-seed-mean diff | power n=1500 | n=3000 | worst single seed n=1500 | n=3000 |", "|---|---|---|---|---|---|---|"]
    for r in p["rows"]:
        L.append(f"| {r['comparator']} | {r['metric']} | {r['mean5_diff']:+.4f} | {r['sim']['1500']['mean']:.3f} | {r['sim']['3000']['mean']:.3f} | "
                 f"{min(r['sim']['1500']['seeds']):.3f} | {min(r['sim']['3000']['seeds']):.3f} |")
    L += ["", "Joint power of a simulator look (Monte Carlo, Holm within each unit):", "",
          "| rule | n=1500 | n=3000 |", "|---|---|---|",
          f"| 5-seed-mean unit passes all 20 after Holm | {j['sim_mean_1500']:.3f} | {j['sim_mean_3000']:.3f} |",
          f"| ... and every seed passes all 20 after its own Holm (rule A) | {j['sim_seedsHolm_1500']:.3f} | {j['sim_seedsHolm_3000']:.3f} |",
          f"| ... and every seed has a positive estimate on all 20 tests (rule B) | {j['sim_seedsDir_1500']:.3f} | {j['sim_seedsDir_3000']:.3f} |",
          f"| (the five seed units alone under rule A) | {j['sim_seedsHolm_only_1500']:.3f} | {j['sim_seedsHolm_only_3000']:.3f} |",
          f"| mean unit + rule B, without the three cons_* comparators | {j['sim_seedsDir_nocons_1500']:.3f} | {j['sim_seedsDir_nocons_3000']:.3f} |", "",
          f"Smallest simulator-look n (step 500) with joint power >= {TARGET:.0%} for the 5-seed-mean unit: {_fn(j['sim_n_target'])} "
          f"(all 20 tests), {_fn(j['sim_n_target_nocons'])} (without cons_*).", "",
          "## Three looks in sequence (confirm14 -> test14 -> rp14; independent weeks; each look gates the next)", "",
          "P(all three looks pass) = product of the look powers (mean unit + rule B at 1500 and 3000, browser Monte Carlo, capped shrinkage):", "",
          "| rp14 n | all 20 tests | without cons_* |", "|---|---|---|"]
    for n in ns:
        L.append(f"| {n} | {j[f'chain_{n}']:.3f} | {j[f'chain_nocons_{n}']:.3f} |")
    L.append("")
    return "\n".join(L) + "\n"


def cap_md(p: dict[str, Any]) -> str:
    c, t = p["cap"], p["cap"]["t_end"]
    L = ["", f"## The 8-hour cap on the browser look: N(K) and power at N (owner's addendum 20:34Z)", "",
         f"Calibration: RP13 took ~6.7 h per machine for 120 windows x 7 slots (6 comparators + 1 ML slot) on {LANES} lanes "
         f"(coordinator's figure for the RP13 relaunch; `pipeline/r14/audit_operations.md` section 7.3 plans ~5.5 h for 100 windows, the same "
         f"226 s), i.e. 6.7 x 3600 x {LANES} / 840 = **{c['slot_lane_s']:.0f} s of lane-time per slot-window**. Measured in the RP13 browser "
         f"logs (`pipeline/p13_runs/sealed_rp13/shards/m*.logs.jsonl.gz`, field `t_end`, {t['sessions']:,} sessions): median {t['median']:.0f} s, "
         f"mean {t['mean']:.0f} s, 99th percentile {t['p99']:.0f} s of playback per slot; the other ~45 s per slot is init, teardown and lane "
         f"waiting. Windows per machine W(K) = floor({CAP_H:g} h x 3600 x {LANES} / ({c['slot_lane_s']:.0f} s x (K + 1))), N = 50 x W rounded "
         f"DOWN to a multiple of {N_GRID} (so (i // 5) % 50 gives each machine equal seeds). **A window plays 1 ML slot (seed i mod 5) + K "
         "comparator slots = K + 1 slots**, as in the drafted design and in RP13 (7 slots = 6 + 1); the addendum's wording '5 ML seeds + K' "
         "would be K + 5 slots (K = 10: 15 slots, W = 61, N = 3,000) and is NOT what the gate plays. Pool for K = the first K of "
         "`claim14.comparators()`, the last dropped first (so the three cons_* go first, then ttp_mpc). Power = capped shrinkage, Holm "
         "family 2K, same model as above.", "",
         "| K | slots | windows / machine | N raw (50 x W) | N (multiple of 250) | weakest primary test | its power at alpha/2K | at alpha 0.05 | joint (MC, Holm) | joint, pess. shrinkage |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for r in c["rows"]:
        L.append(f"| {r['k']} | {r['slots']} | {r['w_machine']} | {r['n_raw']:,} | {r['n']:,} | {r['weakest'].replace('|', ' ')} | "
                 f"{r['weakest_power']:.3f} | {r['weakest_power_alpha05']:.3f} | {r['joint_mc']:.3f} | {r['joint_mc_pess']:.3f} |")
    return "\n".join(L) + "\n"


def main() -> int:
    a = sys.argv[1:]
    boot = int(a[a.index("--boot") + 1]) if "--boot" in a else BOOT
    draws = int(a[a.index("--draws") + 1]) if "--draws" in a else 200000
    out = Path(a[a.index("--out") + 1]) if "--out" in a else OUT
    out.mkdir(parents=True, exist_ok=True)
    shr = shrinkage(load_rp13(), boot)
    (out / "shrinkage_rp13.json").write_text(json.dumps(shr, indent=1))
    (out / "shrinkage_rp13.md").write_text(shrinkage_md(shr))
    comps = claim14.comparators()
    model = dev_model(load_dev(), comps)
    p = power_tables(model, shr, comps, draws=draws)
    p["cap"] = {"t_end": measured_t_end(), "slot_lane_s": SLOT_LANE_S, "rows": cap_table(model, shr, comps, claim14.ALPHA, draws, 14063)}
    (out / "power_r14.json").write_text(json.dumps(p, indent=1, default=float))
    (out / "power_r14.md").write_text(power_md(p, model) + cap_md(p))
    print(f"wrote {out}/shrinkage_rp13.md and power_r14.md (boot {boot}, draws {draws})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
