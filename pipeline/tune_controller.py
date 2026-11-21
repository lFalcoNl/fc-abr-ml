#!/usr/bin/env python3
"""Learn the controller's settings by optimization on Puffer TRAIN windows (PREREG3; never dev or test).

    cd abr_v2 && python ../pipeline/tune_controller.py <candidate.json> <tag> [--windows 400] [--offset 4000]
                                                      [--generations 6] [--population 8] [--seed 0]

The candidate supplies the forecasters (its seed-0 ensemble) and the starting settings. The optimizer is a
cross-entropy method over SPACE: each generation samples settings, scores them on a fixed slice of TRAIN
windows (positions offset .. offset+windows in the PREREG3 hash order, disjoint from the windows the
forecasters were trained on), refits its sampling distribution to the best quarter, and checkpoints its state
to pipeline/dev_runs/p3/tune_ctl/<tag>/state.json (rerunning resumes). The objective is the PREREG3 goal set
measured against the tuned best baseline (MPC): see objective(). Output: the best settings and a candidate
file with them applied to every seed, pipeline/candidates/<candidate name>_tuned_<tag>.json.
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import os
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from typing import Any

import numpy as np

from common import PIPE, baseline_roster, load_json
from metrics3 import DIRECTION, WIN_METRICS, metrics14

BEST_BASELINE = "mpc"
T_CAP = 3.0            # a metric's t-statistic counts up to this (significance), no credit beyond
STARTUP_T_FLOOR = -2.0  # startup only has to be non-inferior: penalize a clearly worse startup


@dataclass(frozen=True)
class Param:
    """One tunable controller setting (a SessionConfig field) and its search range."""

    name: str
    low: float
    high: float
    integer: bool = False

    def clip(self, x: float) -> float | int:
        v = min(max(x, self.low), self.high)
        return int(round(v)) if self.integer else float(v)


SPACE: tuple[Param, ...] = (
    Param("sw_w", 0.3, 6.0),
    Param("low_sw_w", 0.0, 8.0),
    Param("q_log_w", 0.0, 2.0),
    Param("clean_z", 1.0, 14.0),
    Param("terminal_rel", 0.0, 2.0),
    Param("fast_terminal_rel", 0.0, 1.0),
    Param("slow_terminal_rel", 0.0, 1.0),
    Param("fast_free", 0.0, 1.5),
    Param("recover_buf", 0.0, 8.0),
    Param("up_hold", 0, 3, integer=True),
    Param("hold_bonus", 0.0, 4.0),
    Param("hold_rel", 0.0, 1.0),
    Param("max_step", 1, 3, integer=True),
    Param("few_switch", 0, 2, integer=True),
    Param("dwell", 0, 6, integer=True),           # spec-level: DwellGuard (mlp_policy), not a SessionConfig field
    Param("osc_hold", 0, 6, integer=True),        # spec-level: DwellGuard oscillation hold
    Param("safe_buf", 0.0, 30.0),                 # spec-level: DwellGuard buffer-safe hold of one-rung down-switches (s; 0 off)
    Param("osc_window", 4, 16, integer=True),     # spec-level: its lookback in decisions (8 when the spec has none)
)


SPEC_LEVEL = ("dwell", "osc_hold", "osc_window", "safe_buf")      # SPACE entries that live on the candidate spec, not in its cfg

# ----------------------------------------------------------------------------------------------- objective

AGGREGATES = ("mean", "softmin")


def aggregate(t: list[float], agg: str = "mean", tau: float = 0.5) -> float:
    """One score from the capped per-metric t-statistics.

    "mean": every metric counts equally. "softmin": the smooth minimum -tau * log(mean(exp(-t / tau))),
    which lies between min(t) and mean(t) and tends to min(t) as tau -> 0, so the weakest metrics dominate,
    as in the PREREG3 gate, which needs a win on every metric. Computed stably around the minimum.
    """
    x = np.minimum(np.asarray(t, dtype=float), T_CAP)
    if agg == "mean":
        return float(x.mean())
    if agg == "softmin":
        lo = float(x.min())
        return lo - tau * math.log(float(np.mean(np.exp(-(x - lo) / tau))))
    raise ValueError(f"unknown aggregate {agg!r}")


def objective(ml: list[dict[str, float]], base: list[dict[str, float]], agg: str = "mean",
              tau: float = 0.5, qoe_bonus: float = 0.0) -> tuple[float, dict[str, float]]:
    """Score one setting from per-window metrics of the ML and the baseline on the same windows.

    For each of the 13 PREREG3 win metrics, the paired t-statistic of the ML's advantage in the metric's
    better direction, capped at T_CAP (nothing is gained past significance); the score aggregates them
    (aggregate(): their mean, or a smooth minimum), plus qoe_bonus times the UNCAPPED t of qoe_lin (so quality
    beyond the significance cap still counts; 0: off), minus a penalty when startup is clearly worse.
    Returns (score, t per metric).
    """
    n = len(ml)
    t: dict[str, float] = {}
    for m in list(WIN_METRICS) + ["startup_s"]:
        d = np.array([DIRECTION[m] * (a[m] - b[m]) for a, b in zip(ml, base)], dtype=float)
        sd = float(d.std(ddof=1)) if n > 1 else 0.0
        t[m] = float(d.mean() / (sd / math.sqrt(n))) if sd > 1e-12 else (0.0 if abs(d.mean()) < 1e-12
                                                                          else math.copysign(10.0, d.mean()))
    score = aggregate([t[m] for m in WIN_METRICS], agg, tau) + qoe_bonus * t["qoe_lin"]
    score -= max(0.0, STARTUP_T_FLOOR - t["startup_s"])
    return score, t


# ----------------------------------------------------------------------------------------------- optimizer

class CrossEntropy:
    """Cross-entropy method over SPACE: independent normal per setting, refit to the elite each generation."""

    def __init__(self, space: tuple[Param, ...], start: dict[str, float], seed: int, elite_frac: float = 0.25,
                 smoothing: float = 0.7) -> None:
        self.space = space
        self.mean = np.array([float(start.get(p.name, (p.low + p.high) / 2)) for p in space])
        self.std = np.array([(p.high - p.low) / 4 for p in space])
        self.rng = np.random.default_rng(seed)
        self.elite_frac, self.smoothing = elite_frac, smoothing
        self.history: list[dict[str, Any]] = []

    def ask(self, n: int, include_mean: bool = True) -> list[dict[str, float | int]]:
        """n settings; the first is the current mean when include_mean (so the incumbent is always scored)."""
        out = []
        for i in range(n):
            x = self.mean if (include_mean and i == 0) else self.rng.normal(self.mean, self.std)
            out.append({p.name: p.clip(v) for p, v in zip(self.space, x)})
        return out

    def tell(self, scored: list[tuple[dict[str, float | int], float]]) -> None:
        """Refit the sampling distribution to the elite of one generation."""
        self.history.append({"generation": len(self.history), "scored": [[s, v] for s, v in scored]})
        k = max(1, int(round(len(scored) * self.elite_frac)))
        elite = sorted(scored, key=lambda sv: -sv[1])[:k]
        x = np.array([[float(s[p.name]) for p in self.space] for s, _ in elite])
        floor = np.array([(p.high - p.low) / 50 for p in self.space])
        self.mean = self.smoothing * x.mean(0) + (1 - self.smoothing) * self.mean
        self.std = np.maximum(self.smoothing * x.std(0) + (1 - self.smoothing) * self.std, floor)

    def best(self) -> tuple[dict[str, float | int], float]:
        allp = [(s, v) for h in self.history for s, v in h["scored"]]
        return max(allp, key=lambda sv: sv[1])

    def state(self) -> dict[str, Any]:
        return {"mean": self.mean.tolist(), "std": self.std.tolist(), "rng": self.rng.bit_generator.state,
                "history": self.history}

    def load(self, st: dict[str, Any]) -> None:
        self.mean, self.std = np.array(st["mean"]), np.array(st["std"])
        self.rng.bit_generator.state = st["rng"]
        self.history = st["history"]


# ----------------------------------------------------------------------------------------------- evaluation

_W: dict[str, Any] = {}


def _init(spec: dict[str, Any], wins: list[Any]) -> None:
    import torch
    torch.set_num_threads(1)
    _W["spec"], _W["wins"] = spec, wins


def _eval(job: tuple[int, dict[str, Any] | None]) -> dict[str, float]:
    """Metrics of one window under one setting (None: the best baseline)."""
    import scripts_real10_v4 as V4
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    i, setting = job
    sp = _W["spec"]
    if setting is None:
        pol = baseline_roster(sp["baseline_params"])[BEST_BASELINE]
    else:
        cfg_part = {k: v for k, v in setting.items() if k not in SPEC_LEVEL}     # the rest are spec-level
        pol = V4.policy("ml", {**sp["ml"], "cfg": {**sp["ml"]["cfg"], **cfg_part},
                               **{k: setting.get(k, sp["ml"].get(k, 0)) for k in SPEC_LEVEL}})
    cfg = Config()
    return metrics14(simulate(pol, _W["wins"][i], cfg.ladder, SimConfig(policy=cfg.policy)))


def evaluate(pool: ProcessPoolExecutor, n_wins: int, settings: list[dict[str, Any] | None]) -> list[list[dict]]:
    jobs = [(i, s) for s in settings for i in range(n_wins)]
    res = list(pool.map(_eval, jobs, chunksize=4))
    return [res[k * n_wins:(k + 1) * n_wins] for k in range(len(settings))]


# ----------------------------------------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("candidate")
    ap.add_argument("tag")
    ap.add_argument("--windows", type=int, default=400)
    ap.add_argument("--offset", type=int, default=4000)
    ap.add_argument("--generations", type=int, default=6)
    ap.add_argument("--population", type=int, default=8)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--aggregate", choices=AGGREGATES, default="mean")
    ap.add_argument("--tau", type=float, default=0.5)
    ap.add_argument("--qoe-bonus", type=float, default=0.0)
    a = ap.parse_args()

    from puffer_train import load_sample
    cand = load_json(a.candidate)
    wins = load_sample(a.offset + a.windows)[a.offset:]
    params = load_json(PIPE / "dev_runs" / "p3" / "tune" / "baseline_params.json")["baseline_params"]
    spec = {"ml": cand["seeds"][0]["spec"], "baseline_params": params}
    out = PIPE / "dev_runs" / "p3" / "tune_ctl" / a.tag
    out.mkdir(parents=True, exist_ok=True)
    st_path = out / "state.json"

    sp0 = cand["seeds"][0]["spec"]
    start = {**sp0["cfg"], **{k: sp0.get(k, 8 if k == "osc_window" else 0) for k in SPEC_LEVEL}}
    opt = CrossEntropy(SPACE, start, a.seed)
    base_rows: list[dict] | None = None
    best_rows: dict[str, list[dict]] = {}          # rows of each setting scored in this process, by its JSON
    if st_path.exists():
        st = json.loads(st_path.read_text())
        opt.load(st["optimizer"])
        base_rows = st["baseline_rows"]
    workers = int(os.environ.get("WORKERS", str(os.cpu_count() or 2)))
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(spec, wins)) as pool:
        if base_rows is None:
            base_rows = evaluate(pool, len(wins), [None])[0]
        while len(opt.history) < a.generations:
            g = len(opt.history)
            settings = opt.ask(a.population, include_mean=True)
            rows = evaluate(pool, len(wins), settings)
            scored = [(s, objective(r, base_rows, a.aggregate, a.tau, a.qoe_bonus)[0]) for s, r in zip(settings, rows)]
            best_rows.update({json.dumps(s, sort_keys=True): r for s, r in zip(settings, rows)})
            opt.tell(scored)
            b, v = opt.best()
            st_path.write_text(json.dumps({"optimizer": opt.state(), "baseline_rows": base_rows,
                                           "args": vars(a)}, indent=1))
            print(f"[tune {a.tag}] generation {g + 1}/{a.generations}: best so far {v:+.3f} {json.dumps(b)}",
                  flush=True)

    best, score = opt.best()
    key = json.dumps(best, sort_keys=True)
    rows_best = best_rows[key] if key in best_rows else evaluate_once(spec, wins, best, workers)
    _, t = objective(rows_best, base_rows, a.aggregate, a.tau, a.qoe_bonus)
    tuned = copy.deepcopy(cand)
    tuned["name"] = f"{cand['name']}_tuned_{a.tag}"
    tuned["description"] = (cand["description"] + f" Controller settings learned by tune_controller.py ({a.tag}): "
                            f"cross-entropy search on {len(wins)} Puffer TRAIN windows (hash positions "
                            f"{a.offset} to {a.offset + a.windows - 1}), objective ({a.aggregate}, qoe bonus {a.qoe_bonus}) score {score:+.3f}.")
    for s in tuned["seeds"]:
        s["spec"]["cfg"].update({k: v for k, v in best.items() if k not in SPEC_LEVEL})
        s["spec"].update({k: best[k] for k in SPEC_LEVEL if k in best})
    path = PIPE / "candidates" / f"{tuned['name']}.json"
    path.write_text(json.dumps(tuned, indent=1))
    (out / "result.json").write_text(json.dumps({"best": best, "score": score, "t_on_tuning_windows": t,
                                                 "candidate": str(path.relative_to(PIPE.parent))}, indent=1))
    print(json.dumps({"best": best, "score": round(score, 3), "t": {k: round(v, 2) for k, v in t.items()}}, indent=1))


def evaluate_once(spec: dict[str, Any], wins: list[Any], setting: dict[str, Any], workers: int) -> list[dict]:
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(spec, wins)) as pool:
        return evaluate(pool, len(wins), [setting])[0]


if __name__ == "__main__":
    main()
