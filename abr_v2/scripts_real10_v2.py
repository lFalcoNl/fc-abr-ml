#!/usr/bin/env python3
"""RC-ABR v2 on the real scenarios (evidence/real10/v2). Runs in CI, where the datasets can be fetched.

  pool               list every candidate scenario the v1 study did NOT choose (bandwidth numbers only,
                     no controller runs) and pre-register them as the external test set
  replay             the locked v1 controllers and the 7 competitors on the v1 TEST windows again, with the
                     extended benchmark metrics (post hoc, descriptive; the primary QoE must reproduce the
                     committed v1 rows exactly, else the stage fails)
  dev <spec.json>    learn the cell allocation on TRAIN windows, certify it on VALIDATION windows, score every
                     variant and competitor on VALIDATION (development only)
  test <lock.json>   score the locked v2 once: primary on the external scenarios, secondary on the v1 test

The v1 files (scripts_real10.py, policy/riskctl.py) are imported, never changed: their digests are in
evidence/real10/lock.json.

Env: WORKERS (default: all cores)
"""
from __future__ import annotations

import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from pathlib import Path
from typing import Any

import numpy as np
import scripts_real10 as V1  # noqa: N812
from scipy import stats

from abr.config import Config
from abr.data.real_scenarios import (
    DESCRIPTIONS,
    MIN_RECORDINGS,
    MIN_WINDOWS,
    WINDOW_S,
    all_recordings,
    candidates,
    select,
)
from abr.data.real_traces import recording_digest, recording_of, windows
from abr.data.traces import Trace
from abr.eval.extra_metrics import BENCH_TABLE, METRIC_TABLE, session_metrics, tail_stats
from abr.eval.simulator import SimConfig, simulate

OUT = V1.OUT / "v2"
COMPETITORS = V1.COMPETITORS
_G: dict[str, Any] = {}


# --------------------------------------------------------------------------------------- policies

def _predictor(spec: dict[str, Any]) -> Any:
    from abr.policy.riskctl import EmpiricalPredictor, NetPredictor
    from abr.training.capacity import load_capacity
    if spec["net"] == "emp":
        return EmpiricalPredictor()
    if isinstance(spec["net"], list):          # a seed ensemble: quantile averaging (Vincentization)
        return EnsemblePredictor([_predictor({**spec, "net": n}) for n in spec["net"]])
    key = (spec["net"], spec.get("use_rtt", False))
    cache = _G.setdefault("preds", {})
    if key not in cache:
        cache[key] = NetPredictor(load_capacity(spec["net"])[0], spec.get("use_rtt", False))
    return cache[key]


class EnsemblePredictor:
    """Mean of the members' sorted quantile tables (quantile averaging of independently trained seeds)."""

    def __init__(self, members: list[Any]) -> None:
        self.members = members
        self.use_rtt = members[0].use_rtt

    def __call__(self, feats: Any, hist: list[float], lvl: float) -> Any:
        """Averaged quantile table (still sorted, as an average of sorted tables)."""
        return np.mean([m(feats, hist, lvl) for m in self.members], axis=0)


def policy(name: str, spec: dict[str, Any]) -> Any:
    """A v2 controller ({"net", "cfg"}), or a v1 one when spec["kind"] == "v1"."""
    if spec.get("kind") == "v1":
        return V1.ml_policy(name, spec)
    from abr.policy.riskctl2 import CellRiskConfig, CellRiskMPC
    cfg = dict(spec["cfg"])
    if "z0_cells" in cfg:
        cfg["z0_cells"] = tuple(float(z) for z in cfg["z0_cells"])
    return CellRiskMPC(_predictor(spec), Config().ladder, replace(CellRiskConfig(), **cfg), name=name)


def with_cells(spec: dict[str, Any], z0: tuple[float, ...], **extra: Any) -> dict[str, Any]:
    """A copy of a v2 spec with the given start levels."""
    return {**spec, "cfg": {**spec["cfg"], "z0_cells": [float(z) for z in z0], **extra}}


# --------------------------------------------------------------------------------------- scoring

def _score_init(specs: dict[str, dict[str, Any]], suite: list[tuple[str, Trace]]) -> None:
    import torch
    torch.set_num_threads(1)
    pols = V1.competitors()
    for name, spec in specs.items():
        pols[name] = policy(name, spec)
    _G["pols"], _G["suite"] = pols, suite


def _score_ep(i: int) -> dict[str, Any]:
    cfg = Config()
    group, tr = _G["suite"][i]
    row: dict[str, Any] = {"group": group, "name": tr.name, "m": {}}
    for name, pol in _G["pols"].items():
        s = simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
        row["m"][name] = session_metrics(s, tr, extended=True)
        if hasattr(pol, "losses"):
            row["m"][name]["stall_share_played"] = float(np.mean(pol.losses)) if pol.losses else 0.0
        if getattr(pol, "recal_hits", None):
            cov = np.mean(pol.recal_hits, axis=0)
            row["m"][name]["recal_cov"] = [float(x) for x in cov]          # realised coverage per level
            row["m"][name]["recal_pit_mean"] = float(np.mean(pol.recal_pit))
            row["m"][name]["recal_triggered"] = 0.0 if pol.recal_trigger is None else 1.0
    return row


def score(specs: dict[str, dict[str, Any]], suite: list[tuple[str, Trace]]) -> list[dict[str, Any]]:
    """Every competitor and every spec on every window, with the full benchmark."""
    with ProcessPoolExecutor(V1.workers(), initializer=_score_init, initargs=(specs, suite)) as ex:
        return list(ex.map(_score_ep, range(len(suite)), chunksize=1))


# --------------------------------------------------------------------------------------- allocation and CRC

def _eval_init(spec: dict[str, Any], wins: list[Trace]) -> None:
    import torch
    torch.set_num_threads(1)
    _G["spec"], _G["wins"] = spec, wins


def _eval_run(args: tuple[tuple[float, ...], int]) -> tuple[float, float]:
    """(QoE, stall share of played segments) of one window under start levels z0."""
    z0, i = args
    pol = policy("eval", with_cells(_G["spec"], z0))
    tr = _G["wins"][i]
    cfg = Config()
    s = simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
    return session_metrics(s, tr, with_p1203=False)["qoe"], (float(np.mean(pol.losses)) if pol.losses else 0.0)


class Evaluator:
    """Mean QoE and per-session stall shares of a start-level vector over a fixed set of windows (cached)."""

    def __init__(self, spec: dict[str, Any], wins: list[Trace]) -> None:
        self.n = len(wins)
        self.ex = ProcessPoolExecutor(V1.workers(), initializer=_eval_init, initargs=(spec, wins))
        self.cache: dict[tuple[float, ...], tuple[float, np.ndarray]] = {}

    def many(self, zs: list[tuple[float, ...]]) -> list[tuple[float, np.ndarray]]:
        """(mean QoE, per-session stall shares) of each start-level vector."""
        todo = [z for z in dict.fromkeys(zs) if z not in self.cache]
        jobs = [(z, i) for z in todo for i in range(self.n)]
        res = list(self.ex.map(_eval_run, jobs, chunksize=2))
        for k, z in enumerate(todo):
            part = res[k * self.n:(k + 1) * self.n]
            self.cache[z] = (float(np.mean([q for q, _ in part])), np.asarray([s for _, s in part]))
        return [self.cache[z] for z in zs]

    def close(self) -> None:
        """Stop the workers."""
        self.ex.shutdown()


def allocate(ev: Evaluator, grid: list[float], start: tuple[float, ...], alpha: float, sweeps: int,
             log: list[str]) -> tuple[float, ...]:
    """Coordinate search on TRAIN windows: maximise mean QoE subject to mean session stall share <= alpha.

    Each step evaluates every grid value of one cell's start level (others fixed) in one parallel batch and
    keeps the best feasible one; ties keep the current value. Starts at ``start`` (v1's levels).
    """
    cur = tuple(start)
    (q0, s0), = ev.many([cur])
    log.append(f"start {cur}: QoE {q0:.4f}, stall share {s0.mean():.4f}")
    best_q = q0 if s0.mean() <= alpha else -np.inf
    for sw in range(sweeps):
        changed = False
        for c in range(len(cur)):
            cands = [tuple(g if j == c else x for j, x in enumerate(cur)) for g in grid]
            res = ev.many(cands)
            for z, (q, s) in zip(cands, res, strict=True):
                if s.mean() <= alpha and q > best_q + 1e-4:
                    best_q, cur, changed = q, z, True
            log.append(f"sweep {sw} cell {c}: " + ", ".join(f"{z[c]:g}:{q:.3f}/{s.mean():.3f}"
                                                            for z, (q, s) in zip(cands, res, strict=True))
                       + f" -> {cur} QoE {best_q:.4f}")
            print(log[-1], flush=True)
        if not changed:
            break
    return cur


def certify(ev: Evaluator, o: tuple[float, ...], lams: list[float], alpha: float, z_max: float
            ) -> tuple[float, dict[str, Any]]:
    """Conformal risk control of the shift lam along z0(lam) = clip(o + lam) on VALIDATION sessions.

    Loss of a session: its stall share of played segments, in [0, 1] (B = 1). With R(lam) the running
    maximum over lam' <= lam of the mean loss (monotone, as CRC needs), the chosen lam is the largest with
    (n R(lam) + 1) / (n + 1) <= alpha; if none, the smallest lam (the most cautious member).
    """
    from abr.policy.riskctl2 import shifted
    lams = sorted(lams)
    res = ev.many([shifted(o, lam, z_max) for lam in lams])
    risk = np.maximum.accumulate(np.asarray([s.mean() for _, s in res]))
    n = ev.n
    bound = (n * risk + 1.0) / (n + 1.0)
    ok = [lam for lam, b in zip(lams, bound, strict=True) if b <= alpha]
    lam = max(ok) if ok else lams[0]
    return lam, {"lams": lams, "mean_qoe": [q for q, _ in res], "risk": [float(s.mean()) for _, s in res],
                 "bound": bound.tolist(), "chosen": lam, "feasible": bool(ok)}


# --------------------------------------------------------------------------------------- streams

def _stream_run(args: tuple[dict[str, Any], list[Trace]]) -> dict[str, Any]:
    """One client's stream with the levels carried across sessions: global and per-cell bounds."""
    import torch

    from abr.policy.riskctl import Z_MIN
    from abr.policy.riskctl2 import CELL_NAMES
    torch.set_num_threads(1)
    spec, wins = args
    spec = {**spec, "cfg": {**spec["cfg"], "carry_z": True}}
    pol = policy("stream", spec)
    cfg = Config()
    glob: list[float] = []
    cells: dict[str, list[float]] = {c: [] for c in CELL_NAMES}
    floor = {c: 0 for c in ("global", *CELL_NAMES)}
    qoe = []
    for tr in wins:
        s = simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
        qoe.append(session_metrics(s, tr, with_p1203=False)["qoe"])
        glob += pol.losses
        floor["global"] += pol.floor_stalls["global"]
        for c in CELL_NAMES:
            cells[c] += pol.cell_losses[c]
            floor[c] += pol.cell_floor[c]
    pc = pol.cfg
    z0g = min(pc.z_max, max(pc.z0_cells))
    out: dict[str, Any] = {}
    for g, ls in [("global", glob), *cells.items()]:
        if not ls:
            continue
        n = len(ls)
        if g == "global":
            z0, eta = z0g, pc.eta
        else:
            z0, eta = min(pc.z_max, max(Z_MIN, pc.z0_cells[CELL_NAMES.index(g)])), pol._eta_g
        slack = (z0 - Z_MIN) / (eta * n)
        share = float(np.mean(ls))
        bound = pc.alpha + slack + floor[g] / n
        out[g] = {"segments": n, "stall_share": share, "alpha": pc.alpha, "start_slack": slack,
                  "floor_stalls": floor[g], "bound": bound, "holds": share <= bound + 1e-12}
    out["global"]["mean_qoe"] = float(np.mean(qoe))
    return out


def stream_check(spec: dict[str, Any], streams: dict[str, list[Trace]]) -> tuple[dict[str, Any], str]:
    """Realised stall share against its bound, per stream, globally and per cell."""
    with ProcessPoolExecutor(V1.workers()) as ex:
        res = dict(zip(streams, ex.map(_stream_run, [(spec, w) for w in streams.values()]), strict=True))
    lines = ["| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds "
             "| mean session QoE |", "|---|---|---|---|---|---|---|---|---|---|"]
    for k, gs in res.items():
        for g, r in gs.items():
            q = f"{r['mean_qoe']:.3f}" if "mean_qoe" in r else ""
            lines.append(f"| {k} | {g} | {r['segments']} | {r['stall_share']:.4f} | {r['alpha']:.3f} | "
                         f"{r['start_slack']:.4f} | {r['floor_stalls']} | {r['bound']:.4f} | "
                         f"{'yes' if r['holds'] else 'NO'} | {q} |")
    return res, "\n".join(lines)


# --------------------------------------------------------------------------------------- report

def bh(p: np.ndarray) -> np.ndarray:
    """Benjamini-Hochberg adjusted p-values."""
    o = np.argsort(p)
    adj = np.empty(len(p))
    run = 1.0
    for i in range(len(p) - 1, -1, -1):
        run = min(run, p[o[i]] * len(p) / (i + 1))
        adj[o[i]] = run
    return adj


def _vals(rows: list[dict[str, Any]], name: str, key: str, scope: str | None = None) -> np.ndarray:
    return np.asarray([r["m"][name].get(key, np.nan) for r in rows if scope is None or r["level"] == scope])


def _wilcoxon(d: np.ndarray) -> float:
    d = d[~np.isnan(d)]
    return float(stats.wilcoxon(d).pvalue) if len(d) and np.any(d != 0) else 1.0


def report(rows: list[dict[str, Any]], ml: str, others: list[str], title: str) -> tuple[str, dict[str, Any]]:
    """Primary QoE per level and scenario, the tests, the tails and every benchmark metric.

    rows carry "group" (scenario) and "level". Tests: ML minus each competitor, paired t-test with
    Benjamini-Hochberg over all scopes x competitors, Wilcoxon as a check, 95% bootstrap CI pooled.
    """
    names = list(COMPETITORS) + [ml] + others
    levels = [lv for lv in ("easy", "medium", "hard") if any(r["level"] == lv for r in rows)]
    scen = list(dict.fromkeys(r["group"] for r in rows))
    num: dict[str, Any] = {"n": len(rows), "levels": {lv: sum(r["level"] == lv for r in rows) for lv in levels}}
    counts = ", ".join(f"{lv} {num['levels'][lv]}" for lv in levels)
    lines = [f"# {title}\n", f"Sessions: {len(rows)} ({counts}), "
         f"{len(scen)} scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.\n"]

    # primary metric per level and pooled
    lines += ["## Primary metric: mean session QoE (bold = best)\n",
          "| controller | " + " | ".join(levels) + " | pooled |", "|---|" + "---|" * (len(levels) + 1)]
    mean = {n: {s: float(np.mean(_vals(rows, n, "qoe", s if s != "pooled" else None)))
                for s in [*levels, "pooled"]} for n in names}
    best = {s: max(names, key=lambda n: mean[n][s]) for s in [*levels, "pooled"]}
    for n in names:
        lines.append(f"| {n} | " + " | ".join(f"**{mean[n][s]:.3f}**" if best[s] == n else f"{mean[n][s]:.3f}"
                                          for s in [*levels, "pooled"]) + " |")
    num["qoe"] = mean

    # per scenario
    sm = {n: {k: float(np.mean([r["m"][n]["qoe"] for r in rows if r["group"] == k])) for k in scen} for n in names}
    lvl_of = {r["group"]: r["level"] for r in rows}
    cnt = {k: sum(r["group"] == k for r in rows) for k in scen}
    lines += ["\n## Mean QoE per scenario\n", "| controller | " + " | ".join(f"{k} ({lvl_of[k]}, n={cnt[k]})"
                                                                       for k in scen) + " |",
          "|---|" + "---|" * len(scen)]
    for n in names:
        lines.append(f"| {n} | " + " | ".join(f"{sm[n][k]:.3f}" for k in scen) + " |")
    best_comp = {k: max(COMPETITORS, key=lambda c: sm[c][k]) for k in scen}
    wins = {n: [k for k in scen if sm[n][k] > sm[best_comp[k]][k]] for n in [ml, *others]}
    lines.append("")
    for n in [ml, *others]:
        lines.append(f"{n}: above the best competitor in {len(wins[n])}/{len(scen)} scenarios"
                 + (f" (not in: {', '.join(k for k in scen if k not in wins[n])})" if len(wins[n]) < len(scen) else ""))
    num["scenario_qoe"], num["wins"] = sm, wins

    # tests
    tests = []
    for s in ["pooled", *levels]:
        for c in COMPETITORS:
            sc = None if s == "pooled" else s
            d = _vals(rows, ml, "qoe", sc) - _vals(rows, c, "qoe", sc)
            p = float(stats.ttest_1samp(d, 0.0).pvalue) if len(d) > 1 else 1.0
            lo, hi = V1.bootstrap_ci(d) if len(d) > 1 else (float("nan"),) * 2
            tests.append({"scope": s, "comp": c, "diff": float(d.mean()), "p": p, "pw": _wilcoxon(d),
                          "won": int((d > 0).sum()), "n": len(d), "ci": [lo, hi]})
    for t, pa, pw in zip(tests, bh(np.asarray([t["p"] for t in tests])), bh(np.asarray([t["pw"] for t in tests])),
                         strict=True):
        t["p_adj"], t["pw_adj"] = float(pa), float(pw)
        t["verdict"] = "BETTER" if t["diff"] > 0 and pa < 0.05 else "WORSE" if t["diff"] < 0 and pa < 0.05 else "tie"
    lines += [f"\n## {ml} minus each competitor (paired; t-test with BH over {len(tests)} tests; Wilcoxon as a check; "
          "95% bootstrap CI)\n",
          "| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |",
          "|---|---|---|---|---|---|---|---|"]
    for t in tests:
        lines.append(f"| {t['scope']} | {t['comp']} | {t['diff']:+.3f} | [{t['ci'][0]:+.3f}, {t['ci'][1]:+.3f}] | "
                 f"{t['won']}/{t['n']} | {t['p_adj']:.2g} | {t['pw_adj']:.2g} | {t['verdict']} |")
    by_scope: dict[str, list[str]] = {}
    for t in tests:
        by_scope.setdefault(t["scope"], []).append(t["verdict"])
    lines.append("\nSignificantly better than every competitor: " + ", ".join(
        f"{s}: {'YES' if all(v == 'BETTER' for v in vs) else 'no'}" for s, vs in by_scope.items()))
    num["tests"] = tests

    # tails of the session QoE distribution
    lines += ["\n## Session QoE distribution (pooled): the worst sessions matter\n",
          "| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |", "|---|---|---|---|---|"]
    num["tails"] = {}
    for n in names:
        t = tail_stats(_vals(rows, n, "qoe"))
        num["tails"][n] = t
        lines.append(f"| {n} | {t['mean']:.3f} | {t['median']:.3f} | {t['p10']:.3f} | {t['cvar10']:.3f} |")
    strongest = max(COMPETITORS, key=lambda c: mean[c]["pooled"])
    d_tail = {c: tail_stats(_vals(rows, ml, "qoe"))["cvar10"] - num["tails"][c]["cvar10"] for c in COMPETITORS}
    lines.append(f"\n{ml} CVaR10 minus each competitor's: " + ", ".join(f"{c} {v:+.3f}" for c, v in d_tail.items()))

    # every metric
    sec = []
    for key, label, sign in (*METRIC_TABLE, *BENCH_TABLE):
        v = _vals(rows, ml, key)
        if np.all(np.isnan(v)):
            continue
        d = v - _vals(rows, strongest, key)
        sec.append((key, label, sign, float(np.nanmean(d)), _wilcoxon(d)))
    sadj = bh(np.asarray([s[4] for s in sec]))
    lines += [f"\n## Every benchmark metric, pooled (mean per session; last columns: {ml} vs the strongest competitor "
          f"{strongest}, Wilcoxon, BH over metrics)\n",
          "| metric | " + " | ".join(names) + f" | diff vs {strongest} | p_adj | |",
          "|---|" + "---|" * (len(names) + 3)]
    num["metrics"] = {}
    for (key, label, sign, dm, _), pa in zip(sec, sadj, strict=True):
        cells = []
        num["metrics"][key] = {}
        for n in names:
            v = float(np.nanmean(_vals(rows, n, key)))
            num["metrics"][key][n] = v
            cells.append(f"{100 * v:.1f}%" if key in ("any_stall", "hd_share", "top_share", "lowest_share",
                                                       "low_buffer_share") else f"{v:.3f}")
        mark = "tie" if pa >= 0.05 else ("differs" if sign == 0 else ("better" if dm * sign > 0 else "worse"))
        lines.append(f"| {label} | " + " | ".join(cells) + f" | {dm:+.3f} | {pa:.2g} | {mark} |")
    num["strongest"] = strongest
    return "\n".join(lines), num


def _leveled(rows: list[dict[str, Any]], level: dict[str, str]) -> list[dict[str, Any]]:
    return [{**r, "level": level[r["group"]]} for r in rows]


def gate_table(rows: list[dict[str, Any]], tags: list[str]) -> tuple[str, dict[str, Any]]:
    """Each variant tested alone against the 7 competitors (paired t-test, BH over its own tests)."""
    gate: dict[str, Any] = {}
    scopes: list[str] = []
    for tag in tags:
        _, gnum = report(rows, tag, [], f"gate {tag}")
        by: dict[str, list[str]] = {}
        for t in gnum["tests"]:
            by.setdefault(t["scope"], []).append(t["verdict"])
        scopes = list(by)
        gate[tag] = {"pooled_qoe": gnum["qoe"][tag]["pooled"], "wins": len(gnum["wins"][tag]),
                     "n_scen": len(gnum["scenario_qoe"][tag]),
                     "better_than_all": {sc: all(v == "BETTER" for v in vs) for sc, vs in by.items()},
                     "tests": gnum["tests"], "tails": gnum["tails"][tag]}
    lines = ["## Each variant alone against the 7 competitors (paired t-test, BH over its own tests)\n",
             "| variant | pooled QoE | CVaR10 | scenarios above the best competitor | "
             + " | ".join(f"better than all 7: {sc}" for sc in scopes) + " |",
             "|---|---|---|---|" + "---|" * len(scopes)]
    for k, g in gate.items():
        lines.append(f"| {k} | {g['pooled_qoe']:.3f} | {g['tails']['cvar10']:.3f} | {g['wins']}/{g['n_scen']} | "
                     + " | ".join("YES" if g["better_than_all"][sc] else "no" for sc in scopes) + " |")
    return "\n".join(lines), gate


def pair_tests(rows: list[dict[str, Any]], pairs: list[list[str]]) -> tuple[str, list[dict[str, Any]]]:
    """Pre-registered paired comparisons a minus b (pooled; t-test with BH over the list, Wilcoxon, CI)."""
    out = []
    for a, b in pairs:
        d = _vals(rows, a, "qoe") - _vals(rows, b, "qoe")
        lo, hi = V1.bootstrap_ci(d)
        out.append({"a": a, "b": b, "diff": float(d.mean()), "ci": [lo, hi], "won": int((d > 0).sum()),
                    "n": len(d), "p": float(stats.ttest_1samp(d, 0.0).pvalue) if np.any(d != 0) else 1.0,
                    "pw": _wilcoxon(d)})
    for t, pa in zip(out, bh(np.asarray([t["p"] for t in out])), strict=True):
        t["p_adj"] = float(pa)
        t["verdict"] = "BETTER" if t["diff"] > 0 and pa < 0.05 else "WORSE" if t["diff"] < 0 and pa < 0.05 else "tie"
    lines = ["## Pre-registered paired comparisons (pooled; t-test with BH over this table)\n",
             "| a | b | a minus b | 95% CI | sessions a > b | p_adj (t) | p (Wilcoxon) | verdict |",
             "|---|---|---|---|---|---|---|---|"]
    for t in out:
        lines.append(f"| {t['a']} | {t['b']} | {t['diff']:+.3f} | [{t['ci'][0]:+.3f}, {t['ci'][1]:+.3f}] | "
                     f"{t['won']}/{t['n']} | {t['p_adj']:.2g} | {t['pw']:.2g} | {t['verdict']} |")
    return "\n".join(lines), out


def recal_summary(rows: list[dict[str, Any]], names: list[str]) -> str:
    """How often the recalibration gate fired, and the mean PIT, per controller."""
    lines = ["## Recalibration gate: sessions where it fired, mean PIT of the raw forecast\n",
             "| controller | sessions fired | mean PIT |", "|---|---|---|"]
    for n in names:
        t = [r["m"][n]["recal_triggered"] for r in rows if "recal_triggered" in r["m"][n]]
        p = [r["m"][n]["recal_pit_mean"] for r in rows if "recal_pit_mean" in r["m"][n]]
        if t:
            lines.append(f"| {n} | {int(sum(t))}/{len(t)} | {np.mean(p):.3f} |")
    return "\n".join(lines)


# --------------------------------------------------------------------------------------- pool

def external_pool() -> tuple[list[dict[str, Any]], dict[str, list[Trace]]]:
    """Every candidate scenario v1 did not choose, with its bandwidth-only numbers and a level.

    Level: the candidate's difficulty index (mean rank of outage share, CoV and minus the median, ranked with
    the eligible candidates) against the committed thresholds: at most the hardest easy scenario's index is
    easy, at least the easiest hard scenario's index is hard, otherwise medium.
    """
    committed = json.loads((V1.OUT / "scenarios.json").read_text())
    chosen_keys = {s["key"] for s in committed["scenarios"]}
    cands = candidates(all_recordings(V1.REPO))
    elig = [c for c in cands if len({recording_of(t.name) for t in c.recordings}) >= MIN_RECORDINGS
            and c.n_windows >= MIN_WINDOWS]
    elig_keys = {c.key for c in elig}
    chosen = select(list(elig))
    if {c.key for c in chosen} != chosen_keys:
        sys.exit("re-selected scenarios differ from the committed ones; refusing to run")
    used_digests = {d.split("|")[1] for s in committed["scenarios"] for v in s["split"].values() for d in v}
    pool, recs = [], {}
    for c in cands:
        if c.key in chosen_keys:
            continue
        group = [e for e in elig if e.key != c.key] + [c]
        r = [np.argsort(np.argsort(np.asarray(v))) for v in ([e.outage for e in group], [e.cov for e in group],
                                                             [-e.median_kbps for e in group])]
        idx = {e.key: float((r[0][i] + r[1][i] + r[2][i]) / 3.0) for i, e in enumerate(group)}
        easy_max = max(idx[e.key] for e in chosen if e.level == "easy")
        hard_min = min(idx[e.key] for e in chosen if e.level == "hard")
        lvl = "easy" if idx[c.key] <= easy_max else "hard" if idx[c.key] >= hard_min else "medium"
        n_rec = len({recording_of(t.name) for t in c.recordings})
        overlap = sum(1 for t in c.recordings if recording_digest(t)[:16] in used_digests)
        pool.append({"key": c.key, "description": DESCRIPTIONS.get(c.key, ""), "recordings": n_rec,
                     "windows": c.n_windows, "outage_share": c.outage, "cov": c.cov, "median_kbps": c.median_kbps,
                     "index": idx[c.key], "level": lvl, "eligible_v1": c.key in elig_keys, "overlap_with_v1": overlap,
                     "digests": sorted({f"{recording_of(t.name)}|{recording_digest(t)[:16]}" for t in c.recordings})})
        recs[c.key] = c.recordings
    return pool, recs


def cmd_pool() -> None:
    """Pre-register the external test set (no controller runs)."""
    pool, _ = external_pool()
    OUT.mkdir(parents=True, exist_ok=True)
    ext = [p for p in pool if p["windows"] >= 2 and p["overlap_with_v1"] == 0]
    (OUT / "pool.json").write_text(json.dumps({"window_s": WINDOW_S, "pool": pool,
                                               "external_test": [p["key"] for p in ext]}, indent=1))
    lines = ["# Scenarios the v1 study did not choose (bandwidth only; listed before any v2 controller ran)\n",
             "External test set: every one with at least 2 windows and no recording shared with v1. Every "
             "recording of these scenarios is unseen by the forecaster, the allocation and the calibration.\n",
             "| scenario | description | recordings | windows | outage share (< 300 kbit/s) | CoV | median kbit/s "
             "| index | level | eligible in v1 | external test |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for p in pool:
        lines.append(f"| {p['key']} | {p['description']} | {p['recordings']} | {p['windows']} | "
                     f"{100 * p['outage_share']:.1f}% | {p['cov']:.2f} | {p['median_kbps']:.0f} | {p['index']:.2f} | "
                     f"{p['level']} | {'yes' if p['eligible_v1'] else 'no'} | {'yes' if p in ext else 'no'} |")
    (OUT / "pool.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)


def external_suite() -> tuple[list[tuple[str, Trace]], dict[str, str]]:
    """(scenario, window) pairs of the pre-registered external set, checked against pool.json."""
    committed = json.loads((OUT / "pool.json").read_text())
    pool, recs = external_pool()
    for p, q in zip(pool, committed["pool"], strict=True):
        if p != q:
            sys.exit(f"rebuilt pool differs from pool.json at {p['key']}; refusing to run")
    keys = committed["external_test"]
    level = {p["key"]: p["level"] for p in pool}
    return [(k, w) for k in keys for w in windows(recs[k], WINDOW_S)], level


# --------------------------------------------------------------------------------------- replay

def cmd_replay() -> None:
    """v1's locked controllers on the v1 test windows with the extended metrics (descriptive)."""
    lock = json.loads((V1.OUT / "lock.json").read_text())
    old = json.loads((V1.OUT / "test" / "rows.json").read_text())["rows"]
    scen, splits = V1.load_split()
    suite = V1.suite_of(scen, splits, "test")
    specs = {lock["ml_name"]: {**lock["ml"], "kind": "v1"},
             **{k: {**v, "kind": "v1"} for k, v in lock.get("ablations", {}).items()}}
    rows = score(specs, suite)
    worst = 0.0
    for a, b in zip(rows, old, strict=True):
        assert a["name"] == b["name"]
        for n, m in b["m"].items():
            worst = max(worst, abs(a["m"][n]["qoe"] - m["qoe"]))
    if worst > 1e-9:
        sys.exit(f"replay does not reproduce the committed v1 QoE (max abs diff {worst:g}); refusing to report")
    level = {s["key"]: s["level"] for s in scen}
    txt, num = report(_leveled(rows, level), lock["ml_name"], list(lock.get("ablations", {})),
                      "v1 TEST windows replayed with the extended benchmark (post hoc, descriptive)")
    txt += (f"\n\nReplay check: the primary QoE of every controller on every window equals the committed v1 "
            f"test rows (max abs difference {worst:.1e}). The added metrics were defined after the v1 test; they "
            "describe the locked v1 result and select nothing.\n")
    out = OUT / "replay_v1"
    out.mkdir(parents=True, exist_ok=True)
    (out / "rows.json").write_text(json.dumps({"rows": rows, "numbers": num}, indent=0))
    (out / "report.md").write_text(txt)
    print(txt, flush=True)


# --------------------------------------------------------------------------------------- seeds

def cmd_seeds(arg: str) -> None:
    """More forecaster seeds with v1's exact recipe, saved as evidence/real10/models/rc_s<seed>.pt.

    TRAIN recordings of the 10 scenarios, 12 epochs, hidden 128, no RTT inputs. arg: comma-separated seeds.
    """
    seeds = [int(x) for x in arg.split(",")]
    for sd in seeds:
        if (V1.OUT / "models" / f"rc_s{sd}.pt").exists():
            sys.exit(f"rc_s{sd}.pt exists; refusing to overwrite a forecaster")
    scen, splits = V1.load_split()
    train = [t for s in scen for t in splits[s["key"]]["train"]]
    x, fut = V1.real_bank(train)
    print(f"[seeds] {len(train)} training recordings, {x.shape[0]} situations", flush=True)
    for sd in seeds:
        print("[seeds] saved", V1.train_forecaster("rc", x[:, :9], fut, sd, 12, 128), flush=True)


# --------------------------------------------------------------------------------------- dev

def train_shifted(tag: str, train: list[tuple[str, Trace]], prefixes: list[str]) -> str:
    """A forecaster trained only on the TRAIN recordings of scenarios whose key starts with a prefix.

    A deliberate deployment shift (e.g. trained on 3G, deployed on 4G and 5G); same recipe as v1.
    """
    recs = [t for k, t in train if any(k.startswith(p) for p in prefixes)]
    x, fut = V1.real_bank(recs)
    print(f"[v2 dev] {tag}: {len(recs)} training recordings, {x.shape[0]} situations", flush=True)
    return V1.train_forecaster(tag, x[:, :9], fut, 0, 12, 128)


def _bank_part_onpolicy(args: tuple[list[Trace], str]) -> tuple[Any, Any]:
    """v1's three behaviours plus the ML controller itself (net).

    The bank then also holds the situations the learned controller visits (one round of data aggregation,
    as in DAgger).
    """
    import torch

    from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
    from abr.policy.lookahead import build_bank
    torch.set_num_threads(1)
    traces, net = args
    cfg = Config()
    beh = [RobustMPCPolicy(cfg.ladder, horizon=cfg.policy.horizon, mu=16.0), BOLAPolicy(cfg.ladder),
           EWMAPolicy(cfg.ladder),
           V1.ml_policy("onpolicy", {"net": net, "use_rtt": False,
                                     "cfg": {"mode": "chance", "alpha": 0.03, "z0": 14.0}})]
    b = build_bank(traces, cfg.ladder, beh, True)
    return b.x, b.fut


_BANKS: dict[str, tuple[Any, Any]] = {}


def train_variant(tag: str, train: list[Trace], t: dict[str, Any]) -> str:
    """Train one forecaster for a variant: {"seed", "epochs", "hidden", "onpolicy": net path or null}."""
    key = t.get("onpolicy") or ""
    if key not in _BANKS:
        if key:
            w = V1.workers()
            with ProcessPoolExecutor(w) as ex:
                parts = list(ex.map(_bank_part_onpolicy, [(train[i::w], key) for i in range(w)]))
            _BANKS[key] = (np.concatenate([p[0] for p in parts]).astype(np.float32),
                           np.concatenate([p[1] for p in parts]).astype(np.float32))
        else:
            _BANKS[key] = V1.real_bank(train)
    x, fut = _BANKS[key]
    print(f"[v2 dev] {tag}: bank {x.shape[0]} situations (on-policy: {key or 'no'})", flush=True)
    return V1.train_forecaster(tag, x[:, :9], fut, int(t.get("seed", 0)), int(t.get("epochs", 12)),
                               int(t.get("hidden", 128)))


def build_variant(v: dict[str, Any], train: list[Trace], val: list[Trace], log: dict[str, Any],
                  train_recs: list[tuple[str, Trace]] | None = None) -> dict[str, Any]:
    """Allocation on TRAIN (if asked), then the CRC shift on VALIDATION (if asked); returns the final spec."""
    if "train_on" in v:
        v = {**v, "net": train_shifted(v["tag"], train_recs or [], v["train_on"])}
    if "train" in v:
        v = {**v, "net": train_variant(v["tag"], [t for _, t in train_recs or []], v["train"])}
    spec = {"net": v["net"], "use_rtt": v.get("use_rtt", False), "cfg": dict(v["cfg"])}
    z_max = float(spec["cfg"].get("z_max", 14.0))
    alpha = float(spec["cfg"].get("alpha", 0.03))
    o = tuple(float(z) for z in spec["cfg"].get("z0_cells", (14.0,) * 5))
    entry: dict[str, Any] = {}
    if "allocate" in v:
        a = v["allocate"]
        ev = Evaluator(spec, train)
        alog: list[str] = []
        t0 = time.time()
        o = allocate(ev, [float(g) for g in a["grid"]], o, float(a.get("alpha", alpha)), int(a.get("sweeps", 2)), alog)
        ev.close()
        entry["allocation"] = {"o": o, "log": alog, "seconds": time.time() - t0}
    if v.get("certify", True):
        ev = Evaluator(spec, val)
        lam, crc = certify(ev, o, [float(x) for x in v.get("lams", range(-30, 9))], alpha, z_max)
        ev.close()
        from abr.policy.riskctl2 import shifted
        entry["crc"] = crc
        o = shifted(o, lam, z_max)
    entry["z0_cells"] = list(o)
    log[v["tag"]] = entry
    return with_cells(spec, o)


def cmd_dev(spec_path: str) -> None:
    """Learn, certify and score v2 variants on VALIDATION (development only)."""
    spec = json.loads(Path(spec_path).read_text())
    scen, splits = V1.load_split()
    t0 = time.time()
    train = [w for _, w in V1.suite_of(scen, splits, "train")]
    val_suite = V1.suite_of(scen, splits, "val")
    val = [w for _, w in val_suite]
    print(f"[v2 dev] {len(train)} training windows, {len(val)} validation windows", flush=True)
    log: dict[str, Any] = {"spec": spec, "variants": {}}
    specs: dict[str, dict[str, Any]] = {}
    for v in spec["variants"]:
        if v.get("kind") == "v1":
            specs[v["tag"]] = {k: x for k, x in v.items() if k != "tag"}
            continue
        if "same_as" in v:          # reuse another variant's certified levels with a changed setting
            base = specs[v["same_as"]]
            specs[v["tag"]] = {**base, "cfg": {**base["cfg"], **v.get("cfg", {})}}
            continue
        specs[v["tag"]] = build_variant(v, train, val, log["variants"],
                                        [(s["key"], t) for s in scen for t in splits[s["key"]]["train"]])
        print(f"[v2 dev] {v['tag']}: z0_cells {specs[v['tag']]['cfg']['z0_cells']} ({time.time() - t0:.0f}s)",
              flush=True)
    rows = score(specs, val_suite)
    level = {s["key"]: s["level"] for s in scen}
    ml = spec.get("primary", next(iter(specs)))
    txt, num = report(_leveled(rows, level), ml, [k for k in specs if k != ml],
                      f"v2 development run {spec['name']} (VALIDATION windows only)")
    log["streams"] = {}
    for tag in spec.get("stream_check", []):
        log["streams"][tag], stxt = stream_check(specs[tag], {"all scenarios, one client": val})
        txt += f"\n\n## Stall budget, one client's validation stream: {tag}\n\n" + stxt
    if spec.get("gate"):
        gtxt, log["gate"] = gate_table(_leveled(rows, level), spec["gate"])
        txt += "\n\n" + gtxt
    out = OUT / "dev" / spec["name"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "rows.json").write_text(json.dumps({"rows": rows, "specs": specs, "log": log, "numbers": num}, indent=0))
    (out / "summary.md").write_text(txt + "\n\n## Allocation and certification\n\n```\n"
                                    + json.dumps(log["variants"], indent=1)[:60000] + "\n```\n")
    print(txt, flush=True)
    print(f"[v2 dev] done in {time.time() - t0:.0f}s", flush=True)


# --------------------------------------------------------------------------------------- test

def cmd_test(lock_path: str) -> None:
    """Score the locked v2 once: external scenarios (primary), v1 test windows (secondary)."""
    lock = json.loads(Path(lock_path).read_text())
    for path, digest in lock["sha256"].items():
        if V1.sha256(path) != digest:
            sys.exit(f"{path} does not match the committed digest; refusing to score")
    res = OUT / "test" / "rows.json"
    if res.exists():
        sys.exit("the v2 test has already been scored")
    t0 = time.time()
    ml = lock["ml_name"]
    specs = {ml: lock["ml"], **lock.get("ablations", {})}
    others = list(lock.get("ablations", {}))
    ext_suite, ext_level = external_suite()
    ext_rows = score(specs, ext_suite)
    txt_e, num_e = report(_leveled(ext_rows, ext_level), ml, others,
                          "v2 TEST, primary: external scenarios never used by v1 or v2 (scored once)")
    scen, splits = V1.load_split()
    v1_suite = V1.suite_of(scen, splits, "test")
    v1_rows = score(specs, v1_suite)
    level = {s["key"]: s["level"] for s in scen}
    txt_v, num_v = report(_leveled(v1_rows, level), ml, others,
                          "v2 TEST, secondary: the v1 test windows (already seen in the v1 report)")
    extra_e, extra_v = "", ""
    nums: dict[str, Any] = {}
    for key, rws, lvl in (("external", ext_rows, ext_level), ("v1test", v1_rows, level)):
        lr = _leveled(rws, lvl)
        t1, g = gate_table(lr, lock.get("seed_tests", [ml]))
        t2, pt = pair_tests(lr, lock.get("pairs", []))
        t3 = recal_summary(lr, [ml, *others])
        nums[key] = {"gate": g, "pairs": pt}
        block = "\n\n" + t1 + ("\n\n" + t2 if pt else "") + "\n\n" + t3
        if key == "external":
            extra_e = block
        else:
            extra_v = block
    txt_e += extra_e
    txt_v += extra_v
    streams = {"external, one client": [w for _, w in ext_suite], "v1 test, one client": [w for _, w in v1_suite]}
    sres: dict[str, Any] = {}
    txt_s = ""
    for name, sp in {ml: lock["ml"], **lock.get("stream_checks", {})}.items():
        sres[name], st = stream_check(sp, streams)
        txt_s += f"\n\n## Stall budget per client stream and per cell: {name}\n\n" + st
    res.parent.mkdir(parents=True, exist_ok=True)
    res.write_text(json.dumps({"lock": lock, "external_rows": ext_rows, "v1test_rows": v1_rows, "streams": sres,
                               "numbers": {"external": num_e, "v1test": num_v}, "tests": nums,
                               "seconds": time.time() - t0},
                              indent=0))
    (OUT / "test" / "report.md").write_text(txt_e + "\n\n" + txt_v.replace("# v2 TEST", "## v2 TEST", 1) + txt_s + "\n")
    print(txt_e + "\n\n" + txt_v + txt_s, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "pool":
        cmd_pool()
    elif cmd == "replay":
        cmd_replay()
    elif cmd == "seeds":
        cmd_seeds(sys.argv[2])
    elif cmd == "dev":
        cmd_dev(sys.argv[2])
    elif cmd == "test":
        cmd_test(sys.argv[2])
    else:
        sys.exit(f"unknown command {cmd}")
