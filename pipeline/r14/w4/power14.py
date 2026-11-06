#!/usr/bin/env python3
"""R14 sample size: smallest N (windows) at which ALL 10 primary tests pass (Holm) with probability >= 0.99 (owner
target DECISIONS 15:00Z, was 0.9 / 6000), capped at 3000 windows for R14 (DECISIONS 2026-11-05 14:10Z; the cap was
12000 under 15:00Z). Here "N" = min(cap, P), P = N_joint = the smallest grid N (multiples of 500 up to 3000) at which
the joint power reaches the target and stays there up to the cap; if no grid N does, N = the cap and the result carries
"power_below_target": true (N_joint / N_all_per_test stay None). The frozen N (DECISIONS 2026-11-05 14:09Z) is
min(3000, P, T), with T the time cap of freeze14.json; freeze14 takes it from this result's curve and records the
achieved joint power at the frozen N; no refusal on power.

Family (DECISIONS 2026-11-05 14:10Z; analysis14.default_tests): 10 SUPERIORITY tests, Holm over the 10 (narrowed from
the 14:50Z 12; fugu:vmaf_mean and dashjs_bola:rebuffer_ratio are reported descriptively, outside Holm, and are not
powered here). The earlier NI margins are superseded; NI support stays for explicit margins=... An NI test uses the same simulated mean advantage and cluster-robust
SE with the margin added: z = (mean + margin) / se (H0: advantage <= -margin), exactly as analysis14 shifts the
bootstrap distribution. The joint power (all 10 pass, Holm over the 10) is the criterion. margins: Pop(...,
margins={"c:m": delta}) / plan(..., margins=...); default = the analysis14 family's margins by test key, else 0.

    python pipeline/r14/w4/power14.py ROWS.jsonl --source browser|confirm|simulator [--effect-scale S] [--sd-scale T]
                                      [--criterion joint|per_test] [--sims 2000] [--step 500] [--cap 3000]
    python pipeline/r14/w4/power14.py --diffs diffs.json --source ...   # {"clusters": [...], "tests": {"c:m": [...]}}
    python pipeline/r14/w4/power14.py --selftest

DECISIONS 02:45Z / 15:00Z: criterion "joint" (default) = the smallest N on the grid step, 2*step, ..., cap (500, ..., 3000) at which the
share of simulated tests with all 10 rejected is >= 0.99 and stays >= 0.99 at every larger grid N. "per_test" (every
test's own power >= the target) is reported alongside. DECISIONS 17:20Z item 5: the freeze accepts only browser /
confirm rows with the RP13-style browser shrinkage applied (--effect-scale < 1); freeze14 refuses simulator rows at any
effect scale and an effect scale >= 1 for any source (--source simulator stays usable for exploration only). The ML row of window i is seed i mod 5 (analysis14.windows, ml_seed_rule "imod").

Input: development (burned-week) windows scored for all 5 arms, in analysis14's row format; the per-window ML
advantages of the 10 tests are taken with analysis14.advantage (positive = ML better), so the power analysis and the
final analysis use the same differences. Or the advantages directly (--diffs).

Method: the dev windows' recordings (clusters) are the population. For a planned N, one simulated test draws
recordings with replacement until it holds >= N windows (whole recordings, so within-recording correlation is kept),
computes for each of the 10 tests the mean advantage and its cluster-robust standard error, the one-sided p-value
from the normal approximation of the bootstrap (validated against analysis14's bootstrap in the self-test), and
applies Holm at alpha 0.05 across the 10. Power of a test = share of simulated tests in which it is rejected.
--effect-scale s < 1 shrinks each test's mean advantage to s times its dev value (variance kept) for a conservative
plan; --sd-scale t > 1 widens each test's per-window deviations from its mean by t (mean kept). Grid: N = step,
2*step, ..., cap (R14: step 500, cap 3000, so the grid is 500, 1000, ..., 3000; DECISIONS 2026-11-05 14:09Z). Common random numbers across N. Tests that do not
reach the target at the cap are listed.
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

TARGET = 0.99       # DECISIONS 15:00Z (owner: every test won with ~99-100% probability); was 0.90
CAP = 3000          # DECISIONS 2026-11-05 14:10Z: R14 schedule cap (was 12000 under 15:00Z, 6000 before)
STEP = 500          # DECISIONS 2026-11-05 14:09Z: grid of multiples of 500 (draw14.N_UNIT; was 3000)
SIMS = 2000
SEED = 14060
CRITERIA = ("joint", "per_test")
SOURCES = ("browser", "confirm", "simulator", "synthetic")


def dev_strata(rows: list[dict[str, Any]]) -> list[str]:
    """Stratum label per complete window (row["stratum"], e.g. "slow" / "normal"), in dev_diffs order."""
    ws = [w for w in A.windows(rows, "imod") if A.complete(w)]
    return [str(w.get("stratum")) for w in ws]


def dev_diffs(rows: list[dict[str, Any]]) -> tuple[list[str], dict[str, np.ndarray]]:
    ws_all = A.windows(rows, "imod")
    ws = [w for w in ws_all if A.complete(w)]
    dr = A.drop_report(ws_all)
    if dr["n_windows_dropped"]:
        print(f"power14: dropped {dr['n_windows_dropped']} incomplete windows: {json.dumps(dr['by_arm_and_cause'])}",
              file=sys.stderr)
    tests = {A.test_key(t): A.advantage(A.column(ws, A.ML, t["metric"]), A.column(ws, t["comparator"], t["metric"]),
                                        t["metric"]) for t in A.norm_tests(None)}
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
    def __init__(self, clusters: list[str], tests: dict[str, np.ndarray], effect_scale: float = 1.0,
                 sd_scale: float = 1.0, strata: list[str] | None = None, mix: dict[str, float] | None = None,
                 margins: dict[str, float] | None = None):
        self.names = list(tests)
        fam = {A.test_key(t): t["margin"] for t in A.norm_tests(None)}
        mg = fam if margins is None else margins
        self.margin = np.array([float(mg.get(t, 0.0)) for t in self.names])     # NI margin per test (0 = superiority)
        ids = sorted(set(clusters))
        pos = {c: j for j, c in enumerate(ids)}
        cl = np.array([pos[c] for c in clusters])
        D = np.column_stack([tests[t] for t in self.names]).astype(float)
        if np.isnan(D).any():
            raise ValueError("NaN advantage in dev data")
        self.dev_mean = D.mean(0)
        D = self.dev_mean + sd_scale * (D - self.dev_mean)
        D = D - (1.0 - effect_scale) * self.dev_mean
        self.k = len(ids)
        self.n = np.bincount(cl, minlength=self.k).astype(float)
        self.s = np.column_stack([np.bincount(cl, weights=D[:, j], minlength=self.k) for j in range(D.shape[1])])
        self.n_windows = len(clusters)
        self.mix = None
        if mix:
            if strata is None or len(strata) != len(clusters):
                raise ValueError("mix needs one stratum label per window")
            lab: dict[int, str] = {}
            for c, g in zip(cl, strata):
                if lab.setdefault(int(c), g) != g:
                    raise ValueError(f"cluster {ids[c]} spans strata")
            if abs(sum(mix.values()) - 1.0) > 1e-9 or set(mix) - set(lab.values()):
                raise ValueError(f"mix {mix} must sum to 1 over strata present {sorted(set(lab.values()))}")
            self.mix = {g: (w, np.array([j for j in range(self.k) if lab[j] == g])) for g, w in mix.items() if w > 0}

    def simulate(self, N: int, sims: int, seed: int, alpha: float = A.ALPHA) -> np.ndarray:
        """Boolean (sims, K) rejections at N windows."""
        rng = np.random.default_rng(seed)
        if self.mix is None:
            W = self._draw(np.arange(self.k), N, sims, rng)
        else:                                           # stratified: share w of the N windows from each stratum
            W = sum(self._draw(pool, max(1, int(round(w * N))), sims, rng) for w, pool in self.mix.values())
        sn, sn2 = W @ self.n, W @ (self.n ** 2)
        S, S2, SN = W @ self.s, W @ (self.s ** 2), W @ (self.s * self.n[:, None])
        kk = W.sum(1)
        mean = S / sn[:, None]
        rss = S2 - 2 * mean * SN + mean ** 2 * sn2[:, None]
        se = np.sqrt(np.maximum(rss, 0) * (kk / np.maximum(kk - 1, 1))[:, None]) / sn[:, None]
        shifted = mean + self.margin                      # NI: H0 advantage <= -margin (superiority: margin 0)
        z = np.where(se > 0, shifted / np.where(se > 0, se, 1), np.where(shifted > 0, np.inf, -np.inf))
        p = _phi_sf(z)
        return holm_matrix(p, alpha)


def _draw_impl(self: "Pop", pool: np.ndarray, N: int, sims: int, rng: np.random.Generator) -> np.ndarray:
    """(sims, k) cluster multiplicities: clusters of `pool` drawn with replacement until >= N windows."""
    n = self.n[pool]
    kmax = min(int(math.ceil(N / n.min())), int(math.ceil(4 * N / n.mean())) + 50)
    while True:
        pick = pool[rng.integers(0, pool.size, size=(sims, kmax))]
        cum = np.cumsum(self.n[pick], axis=1)
        if (cum[:, -1] >= N).all():
            break
        kmax *= 2                                         # rare: draw again with a longer sequence
    use = np.concatenate([np.ones((sims, 1), bool), cum[:, :-1] < N], axis=1)
    W = np.zeros((sims, self.k))
    rows = np.repeat(np.arange(sims), kmax)
    np.add.at(W, (rows[use.ravel()], pick.ravel()[use.ravel()]), 1.0)
    return W


Pop._draw = _draw_impl


def _first_stable(grid: list[int], ok: list[bool]) -> int | None:
    """Smallest grid N with ok there and at every larger grid N."""
    for j, N in enumerate(grid):
        if all(ok[j:]):
            return N
    return None


def plan(clusters: list[str], tests: dict[str, np.ndarray], sims: int = SIMS, step: int = STEP, cap: int = CAP,
         target: float = TARGET, effect_scale: float = 1.0, seed: int = SEED, sd_scale: float = 1.0,
         criterion: str = "joint", source: str = "unspecified", strata: list[str] | None = None,
         mix: dict[str, float] | None = None, margins: dict[str, float] | None = None) -> dict[str, Any]:
    if criterion not in CRITERIA:
        raise ValueError(f"criterion {criterion!r} not in {CRITERIA}")
    pop = Pop(clusters, tests, effect_scale, sd_scale, strata, mix, margins)
    grid = list(range(step, cap + 1, step))
    curve = {}
    for N in grid:
        rej = pop.simulate(N, sims, seed)
        curve[N] = {"per_test": dict(zip(pop.names, map(float, rej.mean(0)))), "all": float(rej.all(1).mean())}
    n_joint = _first_stable(grid, [curve[N]["all"] >= target for N in grid])
    n_per = _first_stable(grid, [all(v >= target for v in curve[N]["per_test"].values()) for N in grid])
    n_crit = n_joint if criterion == "joint" else n_per
    below = n_crit is None                      # target not reached at the cap -> N = cap, flagged
    n_req = grid[-1] if below else n_crit
    at_cap = curve[grid[-1]]["per_test"]
    unreachable = [{"test": t, "power_at_cap": at_cap[t], "dev_mean_advantage": float(pop.dev_mean[j])}
                   for j, t in enumerate(pop.names) if at_cap[t] < target]
    per_test_n = {t: _first_stable(grid, [curve[M]["per_test"][t] >= target for M in grid]) for t in pop.names}
    return {"criterion": criterion, "source": source, "target": target, "cap": cap, "step": step, "sims": sims,
            "seed": seed, "effect_scale": effect_scale, "sd_scale": sd_scale, "ml_seed_rule": "imod", "mix": mix,
            "n_tests": len(pop.names), "margins": dict(zip(pop.names, map(float, pop.margin))), "dev_windows": pop.n_windows, "dev_recordings": pop.k,
            "dev_mean_advantage": dict(zip(pop.names, map(float, pop.dev_mean))),
            "N": n_req, "power_below_target": below, "N_joint": n_joint, "N_all_per_test": n_per, "N_per_test": per_test_n,
            "unreachable_at_cap": unreachable,
            "joint_power_at_N": curve[n_req]["all"],
            "joint_power_at_cap": curve[grid[-1]]["all"],
            "curve": {str(N): curve[N] for N in grid}}


def bootstrap_power(clusters: list[str], tests: dict[str, np.ndarray], N: int, sims: int, b: int, seed: int) -> np.ndarray:
    """Check of the normal approximation: the same simulated samples scored with analysis14's bootstrap + Holm."""
    pop = Pop(clusters, tests)
    mg = pop.margin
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
        p = [(1 + int(np.sum(m + g <= 0))) / (b + 1) for m, g in zip(bm, mg)]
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
    # (c) 10 tests from synthetic 5-arm rows: plan finds an N, wrong-sign test reported unreachable
    rows = A.synthetic(1200, {"yin_qoe_bitrate": 0.25, "rebuffer_ratio": 0.25, "vmaf_mean": 0.3}, 5)
    c, t = dev_diffs(rows)
    r = plan(c, t, sims=500, step=100, cap=2000, criterion="per_test")
    assert r["N"] is not None and not r["unreachable_at_cap"], r["N"]
    out["plan_N"] = r["N"]
    # (c2) joint criterion: N on the 500 grid, joint power >= target there and above, and never below the
    # per-test N (all 10 at once is harder than each alone); a larger sd needs a larger N; effect scale shrinks
    rj = plan(c, t, sims=500, step=500, cap=6000)
    assert rj["criterion"] == "joint" and rj["N"] is not None and rj["N"] % 500 == 0, rj["N"]
    assert all(rj["curve"][str(N)]["all"] >= rj["target"] for N in range(rj["N"], 6001, 500)), rj["curve"]
    assert rj["N"] - 500 < 500 or rj["curve"][str(rj["N"] - 500)]["all"] < rj["target"]
    assert rj["N_all_per_test"] is None or rj["N"] >= rj["N_all_per_test"], (rj["N"], rj["N_all_per_test"])
    rs = plan(c, t, sims=500, step=500, cap=6000, sd_scale=2.0)
    assert rs["N"] >= rj["N"], (rs["N"], rj["N"])
    pe = Pop(c, t, effect_scale=0.5, sd_scale=1.0)
    p0 = Pop(c, t)
    assert np.allclose(pe.s.sum(0) / pe.n.sum(), 0.5 * p0.dev_mean)
    out["plan_N_joint"], out["plan_N_joint_sd2"] = rj["N"], rs["N"]
    # (c3) stratified mix: a test whose effect lives only in the "slow" stratum (5% of rows) is far better
    # powered on a 50/50 mix than on the natural rows; draws keep the shares
    m = 4000
    lab = ["slow" if i < m // 20 else "normal" for i in range(m)]
    dd = np.where(np.array(lab) == "slow", rng.normal(0.5, 1, m), rng.normal(0.0, 1, m))
    clm = [f"c{i}" for i in range(m)]
    nat = float(Pop(clm, {"t": dd}).simulate(1000, 2000, 2).mean())
    p50 = Pop(clm, {"t": dd}, strata=lab, mix={"slow": 0.5, "normal": 0.5})
    enr = float(p50.simulate(1000, 2000, 2).mean())
    assert enr > 0.95 and nat < 0.6, (nat, enr)
    W = p50._draw(p50.mix["slow"][1], 500, 10, np.random.default_rng(0))
    assert (W @ p50.n >= 500).all() and (W[:, p50.mix["normal"][1]] == 0).all()
    out["mix_power_nat_vs_5050"] = [nat, enr]
    t2 = dict(t)
    t2["dashjs_throughput:vmaf_mean"] = t2["dashjs_throughput:vmaf_mean"] - t2["dashjs_throughput:vmaf_mean"].mean() - 0.05
    r2 = plan(c, t2, sims=300, step=500, cap=2000)
    assert r2["N"] == 2000 and r2["power_below_target"] and r2["N_joint"] is None, r2     # N = cap, flagged
    assert r2["joint_power_at_N"] == r2["joint_power_at_cap"] < r2["target"], r2
    assert [u["test"] for u in r2["unreachable_at_cap"]] == ["dashjs_throughput:vmaf_mean"], r2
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
    ap.add_argument("--cap", type=int, default=CAP,
                    help=f"largest N on the grid (default {CAP}: R14 schedule cap, DECISIONS 2026-11-05 14:10Z)")
    ap.add_argument("--target", type=float, default=TARGET)
    ap.add_argument("--effect-scale", type=float, default=1.0)
    ap.add_argument("--sd-scale", type=float, default=1.0)
    ap.add_argument("--criterion", choices=CRITERIA, default="joint")
    ap.add_argument("--mix", default="slow=0.5,normal=0.5",
                    help="stratum shares of the planned sample (rows need a 'stratum'; DECISIONS 02:35Z); 'none' = "
                         "draw from the rows as they are")
    ap.add_argument("--source", choices=SOURCES, help="where the rows come from (recorded; freeze14 refuses "
                    "effect scale 1.0 on simulator rows)")
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--out")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        print(json.dumps(selftest(), indent=1))
        return
    if not a.source:
        ap.error("--source required (browser, confirm, simulator or synthetic)")
    strata = None
    if a.diffs:
        j = json.loads(Path(a.diffs).read_text())
        cl, tests = j["clusters"], {k: np.asarray(v, float) for k, v in j["tests"].items()}
        strata = j.get("strata")
    elif a.rows:
        rows = A.read_jsonl(Path(a.rows))
        cl, tests = dev_diffs(rows)
        strata = dev_strata(rows)
    else:
        ap.error("DEV_ROWS.jsonl or --diffs required")
    mix = None if a.mix == "none" else {k: float(v) for k, v in (x.split("=") for x in a.mix.split(","))}
    r = plan(cl, tests, a.sims, a.step, a.cap, a.target, a.effect_scale, a.seed, a.sd_scale, a.criterion, a.source,
             strata, mix)
    js = json.dumps(r, indent=1)
    if a.out:
        Path(a.out).write_text(js + "\n")
    summary = {k: r[k] for k in ("criterion", "source", "effect_scale", "sd_scale", "N", "power_below_target", "N_joint", "N_all_per_test",
                                 "N_per_test", "unreachable_at_cap", "n_tests", "cap", "joint_power_at_N", "mix",
                                 "joint_power_at_cap", "dev_windows")}
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
