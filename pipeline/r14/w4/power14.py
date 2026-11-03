#!/usr/bin/env python3
"""R14 sample size: smallest N (windows) with >= 90% Holm-adjusted power on all 12 primary tests (cap 6000).

    python pipeline/r14/w4/power14.py DEV_ROWS.jsonl [--sims 2000] [--step 100] [--cap 6000] [--effect-scale 1.0]
    python pipeline/r14/w4/power14.py --diffs diffs.json ...     # {"clusters": [...], "tests": {"c:m": [...]}}
    python pipeline/r14/w4/power14.py --selftest

Input: development (burned-week) windows scored for all 5 arms, in analysis14's row format; the per-window ML
advantages of the 12 tests are taken with analysis14.advantage (positive = ML better), so the power analysis and the
final analysis use the same differences. Or the advantages directly (--diffs).

Method: the dev windows' recordings (clusters) are the population. For a planned N, one simulated test draws
recordings with replacement until it holds >= N windows (whole recordings, so within-recording correlation is kept),
computes for each of the 12 tests the mean advantage and its cluster-robust standard error, the one-sided p-value
from the normal approximation of the bootstrap (validated against analysis14's bootstrap in the self-test), and
applies Holm at alpha 0.05 across the 12. Power of a test = share of simulated tests in which it is rejected.
--effect-scale s < 1 shrinks each test's mean advantage to s times its dev value (variance kept) for a conservative
plan. Grid: N = step, 2*step, ..., cap (step = 100 = 50 machines x 2 segments). Reported N = the smallest grid N at
which every test has power >= target AND which stays so at every larger grid N (robust to simulation noise; common
random numbers across N). Tests that do not reach the target at the cap are listed.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analysis14 as A  # noqa: E402

TARGET = 0.90
CAP = 6000
STEP = 100          # 50 machines x 2 segments
SIMS = 2000
SEED = 14060


def dev_diffs(rows: list[dict[str, Any]]) -> tuple[list[str], dict[str, np.ndarray]]:
    ws = [w for w in A.windows(rows) if A.complete(w)]
    tests = {f"{c}:{m}": A.advantage(A.column(ws, A.ML, m), A.column(ws, c, m), m)
             for c in A.COMPARATORS for m in A.PRIMARY}
    return [w["recording"] for w in ws], tests


def _phi_sf(z: np.ndarray) -> np.ndarray:
    return 0.5 * np.vectorize(math.erfc)(z / math.sqrt(2.0))


def holm_matrix(p: np.ndarray, alpha: float) -> np.ndarray:
    """p: (sims, K) -> boolean rejections under Holm step-down, row by row."""
    s, k = p.shape
    order = np.argsort(p, axis=1, kind="stable")
    ps = np.take_along_axis(p, order, axis=1)
    ok = ps <= alpha / (k - np.arange(k))
    run = np.cumprod(ok, axis=1).astype(bool)          # step-down: stop at the first non-rejection
    rej = np.zeros_like(run)
    np.put_along_axis(rej, order, run, axis=1)
    return rej


class Pop:
    def __init__(self, clusters: list[str], tests: dict[str, np.ndarray], effect_scale: float = 1.0):
        self.names = list(tests)
        ids = sorted(set(clusters))
        pos = {c: j for j, c in enumerate(ids)}
        cl = np.array([pos[c] for c in clusters])
        D = np.column_stack([tests[t] for t in self.names]).astype(float)
        if np.isnan(D).any():
            raise ValueError("NaN advantage in dev data")
        self.dev_mean = D.mean(0)
        D = D - (1.0 - effect_scale) * self.dev_mean
        self.k = len(ids)
        self.n = np.bincount(cl, minlength=self.k).astype(float)
        self.s = np.column_stack([np.bincount(cl, weights=D[:, j], minlength=self.k) for j in range(D.shape[1])])
        self.n_windows = len(clusters)

    def simulate(self, N: int, sims: int, seed: int, alpha: float = A.ALPHA) -> np.ndarray:
        """Boolean (sims, K) rejections at N windows."""
        rng = np.random.default_rng(seed)
        kmax = min(int(math.ceil(N / self.n.min())), int(math.ceil(4 * N / self.n.mean())) + 50)
        while True:
            pick = rng.integers(0, self.k, size=(sims, kmax))
            cum = np.cumsum(self.n[pick], axis=1)
            if (cum[:, -1] >= N).all():
                break
            kmax *= 2                                     # rare: draw again with a longer sequence
        use = np.concatenate([np.ones((sims, 1), bool), cum[:, :-1] < N], axis=1)
        W = np.zeros((sims, self.k))
        rows = np.repeat(np.arange(sims), kmax)
        np.add.at(W, (rows[use.ravel()], pick.ravel()[use.ravel()]), 1.0)
        sn, sn2 = W @ self.n, W @ (self.n ** 2)
        S, S2, SN = W @ self.s, W @ (self.s ** 2), W @ (self.s * self.n[:, None])
        kk = W.sum(1)
        mean = S / sn[:, None]
        rss = S2 - 2 * mean * SN + mean ** 2 * sn2[:, None]
        se = np.sqrt(np.maximum(rss, 0) * (kk / np.maximum(kk - 1, 1))[:, None]) / sn[:, None]
        z = np.where(se > 0, mean / np.where(se > 0, se, 1), np.where(mean > 0, np.inf, -np.inf))
        p = _phi_sf(z)
        return holm_matrix(p, alpha)


def plan(clusters: list[str], tests: dict[str, np.ndarray], sims: int = SIMS, step: int = STEP, cap: int = CAP,
         target: float = TARGET, effect_scale: float = 1.0, seed: int = SEED) -> dict[str, Any]:
    pop = Pop(clusters, tests, effect_scale)
    grid = list(range(step, cap + 1, step))
    curve = {}
    for N in grid:
        rej = pop.simulate(N, sims, seed)
        curve[N] = {"per_test": dict(zip(pop.names, map(float, rej.mean(0)))), "all_12": float(rej.all(1).mean())}
    ok = [all(v >= target for v in curve[N]["per_test"].values()) for N in grid]
    n_req = None
    for j, N in enumerate(grid):
        if all(ok[j:]):
            n_req = N
            break
    at_cap = curve[grid[-1]]["per_test"]
    unreachable = [{"test": t, "power_at_cap": at_cap[t], "dev_mean_advantage": float(pop.dev_mean[j])}
                   for j, t in enumerate(pop.names) if at_cap[t] < target]
    per_test_n = {}
    for t in pop.names:
        per_test_n[t] = next((N for j, N in enumerate(grid) if all(curve[M]["per_test"][t] >= target for M in grid[j:])), None)
    return {"target": target, "cap": cap, "step": step, "sims": sims, "seed": seed, "effect_scale": effect_scale,
            "dev_windows": pop.n_windows, "dev_recordings": pop.k,
            "dev_mean_advantage": dict(zip(pop.names, map(float, pop.dev_mean))),
            "N": n_req, "N_per_test": per_test_n, "unreachable_at_cap": unreachable,
            "all_12_joint_power_at_N": None if n_req is None else curve[n_req]["all_12"],
            "curve": {str(N): curve[N] for N in grid}}


def bootstrap_power(clusters: list[str], tests: dict[str, np.ndarray], N: int, sims: int, b: int, seed: int) -> np.ndarray:
    """Check of the normal approximation: the same simulated samples scored with analysis14's bootstrap + Holm."""
    pop = Pop(clusters, tests)
    rng = np.random.default_rng(seed)
    ids = sorted(set(clusters))
    member = {c: [i for i, x in enumerate(clusters) if x == c] for c in ids}
    D = np.column_stack([tests[t] for t in pop.names])
    rej = np.zeros((sims, len(pop.names)), bool)
    for s in range(sims):
        idx, cl, tot, r = [], [], 0, 0
        while tot < N:
            c = ids[rng.integers(0, len(ids))]
            idx += member[c]
            cl += [f"{r}"] * len(member[c])
            tot += len(member[c])
            r += 1
        boot = A.Boot(cl, b, seed + s)
        bm = boot.means_many([D[idx, j] for j in range(D.shape[1])])
        p = [(1 + int(np.sum(m <= 0))) / (b + 1) for m in bm]
        rej[s] = A.holm(p)[1]
    return rej


def selftest() -> dict[str, Any]:
    rng = np.random.default_rng(0)
    # (a) one test, iid windows (one window per recording): power = Phi(delta*sqrt(N)/sigma - z_0.95)
    n, delta = 4000, 0.05
    cl = [f"r{i}" for i in range(n)]
    d = rng.normal(delta, 1.0, n)
    d = d - d.mean() + delta
    pop = Pop(cl, {"t": d})
    out: dict[str, Any] = {}
    for N in (1000, 3000):
        pw = float(pop.simulate(N, 4000, 1).mean())
        th = 0.5 * math.erfc(-(delta * math.sqrt(N) - 1.6448536) / math.sqrt(2))
        out[f"iid_N{N}"] = [pw, th]
        assert abs(pw - th) < 0.035, out
    # (b) clustering lowers power: 4 identical windows per recording ~ N/4 effective windows
    cl4 = [f"r{i // 4}" for i in range(n)]
    d4 = np.repeat(d[: n // 4], 4)
    d4 = d4 - d4.mean() + delta
    pw4 = float(Pop(cl4, {"t": d4}).simulate(2000, 4000, 1).mean())
    th4 = 0.5 * math.erfc(-(delta * math.sqrt(2000 / 4) - 1.6448536) / math.sqrt(2))
    out["clustered_N2000"] = [pw4, th4]
    assert abs(pw4 - th4) < 0.04, out
    # (c) 12 tests from synthetic 5-arm rows: plan finds an N, wrong-sign test reported unreachable
    rows = A.synthetic(1200, {"yin_qoe_bitrate": 0.25, "rebuffer_ratio": 0.25, "vmaf_mean": 0.3}, 5)
    c, t = dev_diffs(rows)
    r = plan(c, t, sims=500, step=100, cap=2000)
    assert r["N"] is not None and not r["unreachable_at_cap"], r["N"]
    out["plan_N"] = r["N"]
    t2 = dict(t)
    t2["fugu:vmaf_mean"] = t2["fugu:vmaf_mean"] - t2["fugu:vmaf_mean"].mean() - 0.05
    r2 = plan(c, t2, sims=300, step=500, cap=2000)
    assert r2["N"] is None and [u["test"] for u in r2["unreachable_at_cap"]] == ["fugu:vmaf_mean"], r2
    # (d) normal approximation vs analysis14's bootstrap on the same design
    Nv = 400
    approx = Pop(c, t).simulate(Nv, 2000, 3).mean(0)
    boot = bootstrap_power(c, t, Nv, 150, 499, 9).mean(0)
    out["approx_vs_bootstrap_max_abs_diff"] = float(np.abs(approx - boot).max())
    assert np.abs(approx - boot).max() < 0.15, (approx, boot)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("rows", nargs="?")
    ap.add_argument("--diffs")
    ap.add_argument("--sims", type=int, default=SIMS)
    ap.add_argument("--step", type=int, default=STEP)
    ap.add_argument("--cap", type=int, default=CAP)
    ap.add_argument("--target", type=float, default=TARGET)
    ap.add_argument("--effect-scale", type=float, default=1.0)
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--out")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        print(json.dumps(selftest(), indent=1))
        return
    if a.diffs:
        j = json.loads(Path(a.diffs).read_text())
        cl, tests = j["clusters"], {k: np.asarray(v, float) for k, v in j["tests"].items()}
    elif a.rows:
        cl, tests = dev_diffs(A.read_jsonl(Path(a.rows)))
    else:
        ap.error("DEV_ROWS.jsonl or --diffs required")
    r = plan(cl, tests, a.sims, a.step, a.cap, a.target, a.effect_scale, a.seed)
    js = json.dumps(r, indent=1)
    if a.out:
        Path(a.out).write_text(js + "\n")
    summary = {k: r[k] for k in ("N", "N_per_test", "unreachable_at_cap", "all_12_joint_power_at_N", "dev_windows")}
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
