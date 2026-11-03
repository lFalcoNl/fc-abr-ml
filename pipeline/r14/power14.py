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


def dev_cells(dev: dict[str, dict[int, dict[str, Any]]], comps: tuple[str, ...], boot: int,
              seed: int = SEED_DEV) -> dict[str, Any]:
    """Per comparator and primary metric, in the D3 sample: the 5-seed-mean diff and SD; the single-seed-per-window ('browser
    design', window i plays seed i mod 5) diff and clustered SE; each seed unit's diff and clustered SE."""
    ml = [dev[f"full_ml_s{k}"] for k in range(5)]
    idx = sorted(ml[0])
    cl = Clusters([ml[0][i]["name"] for i in idx])
    n = len(idx)
    out: dict[str, Any] = {"n_windows": n, "n_recordings": cl.g, "cells": {}}
    for c in comps:
        arm = dev[DEV_ARM[c]]
        for m in PRIMARY:
            cp = np.array([arm[i]["m"][m] for i in idx])
            seeds = np.array([[ml[k][i]["m"][m] for i in idx] for k in range(5)])
            mean5 = seeds.mean(0)
            design = np.array([seeds[i % 5, j] for j, i in enumerate(idx)])
            d5, dd = better(m, mean5, cp), better(m, design, cp)
            per_seed = [better(m, seeds[k], cp) for k in range(5)]
            se = lambda x, s_=seed: cl.se(x, boot, s_)                                           # noqa: E731
            out["cells"][f"{c}|{m}"] = {
                "arm": DEV_ARM[c], "diff5": float(d5.mean()), "sd5": float(d5.std(ddof=1)), "se5": se(d5),
                "diff_design": float(dd.mean()), "sd_design": float(dd.std(ddof=1)), "se_design": se(dd),
                "diff_seed": [float(x.mean()) for x in per_seed], "se_seed": [se(x) for x in per_seed],
                "se_iid5": cl.se_iid(d5)}
    return out


def power_at(delta: float, se_ref: float, n_ref: int, n: int, za: float) -> float:
    return float(norm.cdf(delta / (se_ref * np.sqrt(n_ref / n)) - za))


def n_needed(delta: float, se_ref: float, n_ref: int, za: float, target: float = TARGET) -> float:
    if delta <= 0:
        return float("inf")
    return float(n_ref * ((za + norm.ppf(target)) * se_ref / delta) ** 2)


def power_tables(dev_c: dict[str, Any], shr: dict[str, Any], comps: tuple[str, ...], ns: tuple[int, ...] = NS,
                 alpha: float = claim14.ALPHA) -> dict[str, Any]:
    k = len(comps)
    a_adj = alpha / (len(PRIMARY) * k)
    za = float(norm.isf(a_adj))
    n_ref = dev_c["n_windows"]
    rows = []
    for c in comps:
        sc = SHRINK_FROM[c]
        for m in PRIMARY:
            d = dev_c["cells"][f"{c}|{m}"]
            s = shr["cells"][f"{sc}|{m}"]
            sh, lo = s["shrink"], s["shrink_ci"][0]
            seq = s["se_ratio"]
            delta_pt = d["diff_design"] * sh
            delta_lo = d["diff_design"] * max(lo, 0.0)
            se_real_ref = d["se_design"] * seq
            row = {"comparator": c, "metric": m, "dev_arm": d["arm"], "shrink_from": sc, "dev_diff": d["diff_design"],
                   "dev_diff5": d["diff5"], "dev_se_design": d["se_design"], "shrink": sh, "shrink_lo": lo, "se_ratio": seq,
                   "browser_delta": delta_pt, "browser_se_at_ref": se_real_ref, "power": {}, "power_pess": {},
                   "n90": n_needed(delta_pt, se_real_ref, n_ref, za), "n90_pess": n_needed(delta_lo, se_real_ref, n_ref, za),
                   "sim": {}}
            for n in ns:
                row["power"][str(n)] = power_at(delta_pt, se_real_ref, n_ref, n, za)
                row["power_pess"][str(n)] = power_at(delta_lo, se_real_ref, n_ref, n, za)
            # simulator looks: no shrinkage, simulator SE (mean unit; each seed)
            for n in (1500, 3000):
                row["sim"][str(n)] = {"mean": power_at(d["diff5"], d["se5"], n_ref, n, za),
                                      "seeds": [power_at(d["diff_seed"][s_], d["se_seed"][s_], n_ref, n, za) for s_ in range(5)],
                                      "seed_dir": [float(norm.cdf(d["diff_seed"][s_] / (d["se_seed"][s_] * np.sqrt(n_ref / n)))) for s_ in range(5)]}
            rows.append(row)
    out: dict[str, Any] = {"alpha": alpha, "alpha_holm_min": a_adj, "k": k, "n_ref": n_ref, "rows": rows, "ns": list(ns),
                           "joint": {}, "joint_pess": {}}
    for n in ns:
        out["joint"][str(n)] = max(0.0, 1 - sum(1 - r["power"][str(n)] for r in rows))
        out["joint_pess"][str(n)] = max(0.0, 1 - sum(1 - r["power_pess"][str(n)] for r in rows))
    for n in (1500, 3000):
        out["joint"][f"sim_mean_{n}"] = max(0.0, 1 - sum(1 - r["sim"][str(n)]["mean"] for r in rows))
        out["joint"][f"sim_allseeds_holm_{n}"] = max(0.0, 1 - sum(1 - p for r in rows for p in r["sim"][str(n)]["seeds"]))
        out["joint"][f"sim_allseeds_dir_{n}"] = max(0.0, 1 - sum(1 - p for r in rows for p in r["sim"][str(n)]["seed_dir"]))
    # n at which the joint lower bound reaches the target (browser look)
    def joint_n(key: str) -> float | None:
        for n in range(500, 60001, 100):
            pw = [power_at(r["browser_delta"] if key == "pt" else r["dev_diff"] * max(r["shrink_lo"], 0.0),
                           r["browser_se_at_ref"], n_ref, n, za) for r in rows]
            if 1 - sum(1 - x for x in pw) >= TARGET:
                return float(n)
        return None
    out["joint_n_target"] = {"pt": joint_n("pt"), "pess": joint_n("pess")}
    weakest = max(rows, key=lambda r: r["n90"])
    out["weakest"] = {"comparator": weakest["comparator"], "metric": weakest["metric"], "n90": weakest["n90"]}
    return out


def _fn(x: float) -> str:
    return "never" if not np.isfinite(x) else f"{x:,.0f}"


def power_md(p: dict[str, Any], shr: dict[str, Any], dev_c: dict[str, Any]) -> str:
    ns = p["ns"]
    L = ["# R14 power analysis (DRAFT; T3; development data only)", "",
         f"Primary tests: linear QoE and rebuffer time against each of K = {p['k']} comparators (2K = {2 * p['k']} one-sided superiority "
         f"tests), Holm-corrected at alpha {p['alpha']}. Smallest Holm threshold alpha/2K = {p['alpha_holm_min']:.4f}; power below is "
         "at that level (a lower bound for Holm's step-down on the same test).", "",
         f"Dev margins: D3 (`pipeline/r14/results_comparator_hardening/full/rows_rp9.tgz`, {dev_c['n_windows']} rp9 windows in "
         f"{dev_c['n_recordings']} recordings, r11c 5 seeds). Browser effect = D3 effect x RP13 shrinkage (matching comparator; "
         "ttp_mpc and cons_mpc_h8 use mpc, cons_robustmpc_h8 uses robustmpc, cons_bola_bt12 uses bola). Browser SE at n = D3 clustered "
         "SE of the single-seed-per-window diff (the browser plays seed i mod 5) x RP13 real/sim SE ratio x sqrt(n_ref / n). "
         "ICC assumption: the design effect (windows per recording, within-recording correlation) of the reference sample is held "
         "fixed as n grows, so SE scales as 1/sqrt(n); D3's SE is the recording-clustered bootstrap SE. Point estimates are treated as "
         "the truth. 'pess.' columns use the LOWER 95% limit of the shrinkage (floored at 0).", "",
         "## Browser look (rp14): shrunk effect", "",
         "| comparator | test | D3 diff (browser design) | shrink (CI lo) | browser diff | " + " | ".join(f"power n={n}" for n in ns)
         + " | n for 90% | n for 90% (pess.) |", "|---|---|---|---|---|" + "---|" * len(ns) + "---|---|"]
    for r in p["rows"]:
        L.append(f"| {r['comparator']} | {r['metric']} | {r['dev_diff']:+.4f} | {r['shrink']:.2f} ({r['shrink_lo']:.2f}) | "
                 f"{r['browser_delta']:+.4f} | " + " | ".join(f"{r['power'][str(n)]:.3f}" for n in ns)
                 + f" | {_fn(r['n90'])} | {_fn(r['n90_pess'])} |")
    L += ["", "Joint power, lower bound 1 - sum(1 - power): " + ", ".join(f"n={n}: {p['joint'][str(n)]:.3f}" for n in ns)
          + ". Pessimistic shrinkage: " + ", ".join(f"n={n}: {p['joint_pess'][str(n)]:.3f}" for n in ns) + ".",
          f"Smallest n at which the joint lower bound reaches {TARGET:.0%}: {_fn(p['joint_n_target']['pt'] or float('inf'))} (point shrinkage), "
          f"{_fn(p['joint_n_target']['pess'] or float('inf'))} (pessimistic shrinkage).",
          f"Weakest test (largest n for 90%): {p['weakest']['comparator']} {p['weakest']['metric']}, n = {_fn(p['weakest']['n90'])}.", "",
          "## Simulator looks (confirm14 n=1500, test14 n=3000): unshrunk D3 effect, simulator SE", "",
          "| comparator | test | 5-seed mean n=1500 | n=3000 | min over seeds, Holm, n=1500 | n=3000 | min over seeds, direction, n=1500 | n=3000 |",
          "|---|---|---|---|---|---|---|---|"]
    for r in p["rows"]:
        L.append(f"| {r['comparator']} | {r['metric']} | {r['sim']['1500']['mean']:.3f} | {r['sim']['3000']['mean']:.3f} | "
                 f"{min(r['sim']['1500']['seeds']):.3f} | {min(r['sim']['3000']['seeds']):.3f} | "
                 f"{min(r['sim']['1500']['seed_dir']):.3f} | {min(r['sim']['3000']['seed_dir']):.3f} |")
    j = p["joint"]
    L += ["", "Joint lower bounds (1 - sum(1 - power)): 5-seed-mean unit " + f"n=1500 {j['sim_mean_1500']:.3f}, n=3000 {j['sim_mean_3000']:.3f}; "
          "every seed passes every primary test after Holm (5 x 20 tests) " + f"n=1500 {j['sim_allseeds_holm_1500']:.3f}, n=3000 {j['sim_allseeds_holm_3000']:.3f}; "
          "every seed has the right sign on every primary test " + f"n=1500 {j['sim_allseeds_dir_1500']:.3f}, n=3000 {j['sim_allseeds_dir_3000']:.3f}."]
    return "\n".join(L) + "\n"


def main() -> int:
    a = sys.argv[1:]
    boot = int(a[a.index("--boot") + 1]) if "--boot" in a else BOOT
    out = Path(a[a.index("--out") + 1]) if "--out" in a else OUT
    out.mkdir(parents=True, exist_ok=True)
    shr = shrinkage(load_rp13(), boot)
    (out / "shrinkage_rp13.json").write_text(json.dumps(shr, indent=1))
    (out / "shrinkage_rp13.md").write_text(shrinkage_md(shr))
    comps = claim14.comparators()
    dev_c = dev_cells(load_dev(), comps, boot)
    p = power_tables(dev_c, shr, comps)
    (out / "power_r14.json").write_text(json.dumps({"dev": dev_c, "power": p}, indent=1))
    (out / "power_r14.md").write_text(power_md(p, shr, dev_c))
    print(f"wrote {out}/shrinkage_rp13.md and power_r14.md (boot {boot})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
