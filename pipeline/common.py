"""Shared, frozen machinery of the research loop: paths, the test-set loader, the scenario rule, the
baseline roster and the section 1 statistics of PREREG.md.

Nothing here prints window-level numbers. sealed_eval.py is the only caller that may pass test windows to
``gate``; dev_eval.py passes dev rows.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

REPO = Path(__file__).resolve().parent.parent
PIPE = REPO / "pipeline"
ABR = REPO / "abr_v2"
sys.path.insert(0, str(ABR / "src"))
sys.path.insert(0, str(ABR))

# ----------------------------------------------------------------------------------- frozen constants
K_MAX = 4
ALPHA_FAMILY = 0.05
ALPHA_LOOK = ALPHA_FAMILY / K_MAX          # 0.0125, Bonferroni over the looks
ALPHA_DEV = 0.01                           # dev gate (section 2.5)
DELTA_NI = 0.02                            # non-inferiority margin, share of |best baseline mean QoE|
NI_MIN_WINDOWS = 20                        # a scenario with fewer windows may use non-inferiority
NI_SATURATION = 0.98                       # ... or one where the best baseline already reaches 98% of
#                                            the top-rung QoE bound (no headroom left to win)
N_SEEDS = 5
BOOT = 10000
MU = 16.0                                  # faithful linear QoE, startup priced, unchanged
WINDOW_S = 240

# The sealed test set: Lumos5G Verizon 4G/5G traces as published in the SIGCOMM'21 artifact repository
# (Narayanan et al.), pinned to one commit. Never acquired by this project before 2026-10-09.
LUMOS_REPO = "https://github.com/SIGCOMM21-5G/artifact"
LUMOS_COMMIT = "35aaf2857550c7f4c736fe9b01e894253a777e4e"
LUMOS_SUBDIR = "Video-Streaming/Network-Traces/Lumous5G"
LUMOS_DIR = REPO / "datasets" / "real_traces" / "lumos5g_artifact"
LUMOS_RTT_MS = 45.0      # the technology-typical LTE / NR value used for the Belgian and Irish sets (not tuned)

# Scenario rule for the test pool (bandwidth only, fixed before any controller runs on it): every window
# gets a difficulty index; the 10 scenarios are difficulty-percentile bands, 2 easy, 3 medium, 5 hard,
# with the hard bands concentrated in the upper tail.
BANDS = [("L1", "easy", 0, 10), ("L2", "easy", 10, 20),
         ("L3", "medium", 20, 40), ("L4", "medium", 40, 60), ("L5", "medium", 60, 75),
         ("L6", "hard", 75, 80), ("L7", "hard", 80, 85), ("L8", "hard", 85, 90),
         ("L9", "hard", 90, 95), ("L10", "hard", 95, 100)]
LOWEST_KBPS = 200.0
TOP_MBPS = 16.0


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


# ------------------------------------------------------------------------------------ test-set loader
def lumos_recordings() -> list[Any]:
    """Every Lumos5G trace as a Trace (1 s goodput, technology-typical RTT, neutral other fields)."""
    from abr.data.traces import Trace, TraceSample
    root = LUMOS_DIR / LUMOS_SUBDIR
    if not root.exists():
        raise SystemExit(f"test data missing: run pipeline/fetch_test.sh (expects {root})")
    out = []
    for net in ("4G", "5G"):
        for f in sorted((root / net).iterdir()):
            a = np.loadtxt(f, ndmin=2)
            samples = tuple(TraceSample(bandwidth_kbps=max(50.0, float(mbps) * 1000.0), rtt_ms=LUMOS_RTT_MS,
                                        queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                            for _, mbps in a)
            out.append(Trace(name=f"lumos5g/{net}/{f.name}", seed=0, samples=samples))
    return out


def windows_of(recs: list[Any]) -> list[Any]:
    from abr.data.real_traces import windows
    return windows(recs, WINDOW_S)


def recording_of(window_name: str) -> str:
    return window_name.split("#")[0]


def difficulty_features(tr: Any) -> tuple[float, float, float, float]:
    """eb0711a's four bandwidth-only features: dead share, collapses/min, CoV, -log median Mb/s."""
    bw = np.array([s.bandwidth_kbps for s in tr.samples])
    dead = float(np.mean(bw < LOWEST_KBPS))
    coll = 0
    i = 0
    while i < len(bw):
        if bw[i] >= 2000.0 and np.any(bw[i + 1:i + 5] < 500.0):
            coll += 1
            i += 5
        else:
            i += 1
    cv = float(np.std(bw) / max(np.mean(bw), 1e-9))
    low = -math.log(max(float(np.median(bw)) / 1000.0, 1e-6))
    return dead, coll / (len(bw) / 60.0), cv, low


def _pct_ranks(v: list[float]) -> np.ndarray:
    from scipy.stats import rankdata
    return (rankdata(v) - 1) / max(len(v) - 1, 1)


def assign_scenarios(wins: list[Any]) -> dict[str, dict[str, str]]:
    """window name -> {scenario, level}: difficulty = mean of the four percentile ranks over the pool."""
    feats = [difficulty_features(w) for w in wins]
    ranks = np.mean([_pct_ranks([f[k] for f in feats]) for k in range(4)], axis=0)
    pct = _pct_ranks(list(ranks)) * 100.0
    out = {}
    for w, p in zip(wins, pct):
        for sc, lvl, lo, hi in BANDS:
            if (lo <= p < hi) or (hi == 100 and p == 100):
                out[w.name] = {"scenario": sc, "level": lvl}
                break
    return out


# ----------------------------------------------------------------------------------------- baselines
def mpc_policy(lad: Any, horizon: int) -> Any:
    """MPC (Yin et al. 2015, the non-robust variant): RobustMPC's planner on the plain harmonic mean."""
    from abr.policy.classics import RobustMPCPolicy

    class MPCPolicy(RobustMPCPolicy):
        @property
        def name(self) -> str:
            return "mpc"

        def _robust_throughput(self, state: Any) -> float:
            hist = [x for x in (state.throughput_history_kbps or ()) if x > 1e-9]
            if not hist:
                hist = [state.throughput_kbps] if state.throughput_kbps > 1e-9 else []
            return len(hist) / sum(1.0 / x for x in hist) if hist else 0.0

    return MPCPolicy(lad, horizon=horizon, mu=MU)


BASELINES = ("dashjs_throughput", "bola", "dashjs_dynamic", "bba0", "hlsjs", "festive", "robustmpc", "mpc",
             "pensieve_v12", "pensieve_ctrl13")


# Every tunable baseline gets a dev grid (PREREG.md, Baselines). Before each test look the candidate file
# freezes, per baseline, the grid point with the best dev pool mean QoE (dev_eval.py tune-baselines).
# Defaults (first entry) are the published / dash.js values used in every earlier study.
BASELINE_GRIDS: dict[str, dict[str, list[Any]]] = {
    "dashjs_throughput": {"safety": [0.9, 0.7, 0.8, 1.0], "window": [5, 3, 8]},
    "bola": {"buffer_target_s": [12.0, 6.0, 8.0, 10.0, 15.0]},
    "dashjs_dynamic": {"bola_target_s": [12.0, 8.0, 15.0]},
    "bba0": {"reservoir_s": [None, 3.0, 5.0, 8.0]},
    "hlsjs": {"factor": [0.95, 0.8, 0.9], "up_factor": [0.7, 0.5, 0.9]},
    "festive": {"p": [0.85, 0.7, 0.95]},
    "robustmpc": {"horizon": [5, 3, 8]},
    "mpc": {"horizon": [5, 3, 8]},
    "pensieve_v12": {},
    "pensieve_ctrl13": {},
}


def baseline_roster(params: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    """Every baseline at the given grid point (default: the published values of earlier studies)."""
    from abr.config import Config
    from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
    from abr.policy.pensieve import PensievePolicy
    from abr.policy.realworld import BBA0Policy, DynamicPolicy, FestivePolicy, HlsJsPolicy
    from abr.training.pensieve_rl import load_pensieve
    params = params or {}
    for b, kv in params.items():
        for k, v in kv.items():
            assert v in BASELINE_GRIDS[b][k], f"{b}.{k}={v} is outside its pre-registered grid"
    P = {b: {k: params.get(b, {}).get(k, g[0]) for k, g in grid.items()} for b, grid in BASELINE_GRIDS.items()}
    cfg = Config()
    lad = cfg.ladder
    pols: dict[str, Any] = {
        "dashjs_throughput": EWMAPolicy(lad, **P["dashjs_throughput"]),
        "bola": BOLAPolicy(lad, **P["bola"]),
        "dashjs_dynamic": DynamicPolicy(lad, **P["dashjs_dynamic"]),
        "bba0": BBA0Policy(lad, **P["bba0"]),
        "hlsjs": HlsJsPolicy(lad, **P["hlsjs"]),
        "festive": FestivePolicy(lad, **P["festive"]),
        "robustmpc": RobustMPCPolicy(lad, horizon=P["robustmpc"]["horizon"], mu=MU),
        "mpc": mpc_policy(lad, P["mpc"]["horizon"]),
    }
    for n in ("pensieve_v12", "pensieve_ctrl13"):
        net, _ = load_pensieve(str(ABR / "evidence" / "real10" / "models" / f"{n}.pt"))
        pols[n] = PensievePolicy(net, lad, name=n)
    assert tuple(sorted(pols)) == tuple(sorted(BASELINES)), sorted(pols)
    return pols


def ml_roster(candidate: dict[str, Any]) -> dict[str, Any]:
    """The candidate's N_SEEDS controllers, one per pre-declared seed."""
    import scripts_real10_v4 as V4
    seeds = candidate["seeds"]
    assert len(seeds) == N_SEEDS, f"a candidate must carry exactly {N_SEEDS} seeds"
    return {f"ml_s{i}": V4.policy(f"ml_s{i}", s["spec"]) for i, s in enumerate(seeds)}


def qoe_of(session: Any) -> float:
    from abr.eval.metrics import faithful_qoe
    return float(faithful_qoe(session, MU).qoe)


# -------------------------------------------------------------------------------------- statistics
@dataclass
class Test:
    mean_diff: float
    ci_low: float
    ci_high: float
    p_sup: float          # one-sided p, H1: mean diff > 0
    p_ni: float           # one-sided p, H1: mean diff > -DELTA_NI * |best mean|
    n_windows: int
    n_clusters: int


def clustered_bootstrap(diff: np.ndarray, clusters: list[str], ni_margin: float, alpha: float, seed: int
                        ) -> Test:
    """Recording-clustered paired bootstrap of the mean window difference (ML minus best baseline)."""
    ids = sorted(set(clusters))
    idx = {c: np.flatnonzero(np.array(clusters) == c) for c in ids}
    sums = np.array([diff[idx[c]].sum() for c in ids])
    cnts = np.array([len(idx[c]) for c in ids])
    rng = np.random.default_rng(seed)
    pick = rng.integers(0, len(ids), size=(BOOT, len(ids)))
    means = sums[pick].sum(1) / cnts[pick].sum(1)
    obs = float(diff.mean())
    lo, hi = np.quantile(means, [alpha / 2, 1 - alpha / 2])
    p_sup = (1 + int(np.sum(means <= 0.0))) / (BOOT + 1)
    p_ni = (1 + int(np.sum(means <= -ni_margin))) / (BOOT + 1)
    return Test(obs, float(lo), float(hi), p_sup, p_ni, len(diff), len(ids))


def bh(p: list[float]) -> list[float]:
    """Benjamini-Hochberg adjusted p-values."""
    n = len(p)
    order = sorted(range(n), key=lambda i: p[i])
    adj = [0.0] * n
    run = 1.0
    for rank in range(n, 0, -1):
        i = order[rank - 1]
        run = min(run, p[i] * n / rank)
        adj[i] = run
    return adj


# ------------------------------------------------------------------------- Amendment 1 (AMENDMENT_1.md)
# key, +1 if higher is better / -1 if lower, test kind, margin rule (None for a superiority test)
A1_TESTS = (("p1203", +1, "pooled", None),
            ("rebuffer_s", -1, "pooled", "rebuffer"),
            ("rebuffer_s", -1, "hard", "rebuffer"),
            ("bitrate_mbps", +1, "pooled", "bitrate"),
            ("switches", -1, "pooled", "switches"))
HARD_SCENARIOS = ("L6", "L7", "L8", "L9", "L10")


def a1_margin(rule: str | None, best_mean: float) -> float:
    if rule is None:
        return 0.0
    if rule == "rebuffer":
        return max(0.10 * best_mean, 0.5)
    if rule == "bitrate":
        return 0.05 * best_mean
    if rule == "switches":
        return max(0.20 * best_mean, 1.0)
    raise ValueError(rule)


def amendment1(rows: list[dict[str, Any]], best: str, alpha: float, seed: int = 0) -> dict[str, Any]:
    """The four added metrics of Amendment 1 against the PREREG best baseline (5 seeds' mean)."""
    if not rows or "m" not in rows[0]:
        return {"evaluated": False, "pass": False, "note": "rows carry no per-metric values"}
    clusters = [recording_of(r["name"]) for r in rows]
    res, pvals = {}, []
    for k, (key, sign, scope, rule) in enumerate(A1_TESTS):
        sel = np.array([scope == "pooled" or r["scenario"] in HARD_SCENARIOS for r in rows])
        ml = np.array([np.mean([r["m"][f"ml_s{i}"][key] for i in range(N_SEEDS)]) for r in rows])[sel]
        bv = np.array([r["m"][best][key] for r in rows])[sel]
        good = sign * (ml - bv)                      # the difference in the metric's good direction
        best_mean = float(bv.mean()) if len(bv) else 0.0
        margin = a1_margin(rule, best_mean)
        t = clustered_bootstrap(good, [c for c, m in zip(clusters, sel) if m], margin, 2 * alpha, seed + 100 + k)
        p = t.p_sup if rule is None else t.p_ni
        pvals.append(p)
        res[f"{key}:{scope}"] = {"kind": "superiority" if rule is None else "non-inferiority",
                                 "ml_mean": round(float(ml.mean()), 4), "best_mean": round(best_mean, 4),
                                 "good_direction_diff": round(t.mean_diff, 4),
                                 "ci": [round(t.ci_low, 4), round(t.ci_high, 4)], "margin": round(margin, 4),
                                 "p": round(p, 5), "n_windows": t.n_windows}
    adj = bh(pvals)
    for (key, sign, scope, rule), a in zip(A1_TESTS, adj):
        r = res[f"{key}:{scope}"]
        r["p_bh"] = round(a, 5)
        ok_dir = r["good_direction_diff"] > 0 if rule is None else r["good_direction_diff"] > -r["margin"]
        r["pass"] = bool(ok_dir and a < alpha)
    return {"evaluated": True, "tests": res, "pass": all(v["pass"] for v in res.values())}


def gate(rows: list[dict[str, Any]], alpha: float, seed: int = 0) -> dict[str, Any]:
    """The section 1 win criterion on scored rows.

    rows: one per window: {"name", "scenario", "q": {controller: QoE}} with ml_s0..ml_s4 and every
    baseline. Returns only gate-level numbers (no window or recording values).
    """
    names = [r["name"] for r in rows]
    clusters = [recording_of(n) for n in names]
    ml = np.array([np.mean([r["q"][f"ml_s{i}"] for i in range(N_SEEDS)]) for r in rows])
    base_means = {b: float(np.mean([r["q"][b] for r in rows])) for b in BASELINES}
    best = max(base_means, key=lambda b: base_means[b])
    bq = np.array([r["q"][best] for r in rows])
    pool = clustered_bootstrap(ml - bq, clusters, DELTA_NI * abs(base_means[best]), 2 * alpha, seed)
    pool_pass = pool.mean_diff > 0 and pool.p_sup < alpha

    scen = sorted({r["scenario"] for r in rows}, key=lambda s: int(s[1:]))
    tests, ni_allowed = {}, {}
    for k, s in enumerate(scen):
        sel = np.array([r["scenario"] == s for r in rows])
        cl = [c for c, m in zip(clusters, sel) if m]
        best_mean = float(bq[sel].mean())
        tests[s] = clustered_bootstrap((ml - bq)[sel], cl, DELTA_NI * abs(best_mean), 2 * alpha, seed + 1 + k)
        ni_allowed[s] = bool(sel.sum() < NI_MIN_WINDOWS or best_mean >= NI_SATURATION * TOP_MBPS)
    p_sup_adj = dict(zip(scen, bh([tests[s].p_sup for s in scen])))
    ni_scen = [s for s in scen if ni_allowed[s]]
    p_ni_adj = dict(zip(ni_scen, bh([tests[s].p_ni for s in ni_scen]))) if ni_scen else {}
    per = {}
    for s in scen:
        sup = tests[s].mean_diff > 0 and p_sup_adj[s] < alpha
        ni = s in p_ni_adj and p_ni_adj[s] < alpha
        per[s] = {"pass": bool(sup or ni), "by": "superiority" if sup else ("non-inferiority" if ni else "fail"),
                  "mean_diff": round(tests[s].mean_diff, 4),
                  "ci": [round(tests[s].ci_low, 4), round(tests[s].ci_high, 4)],
                  "p_sup_bh": round(p_sup_adj[s], 5), "p_ni_bh": (round(p_ni_adj[s], 5) if s in p_ni_adj else None),
                  "ni_allowed": ni_allowed[s], "n_windows": tests[s].n_windows, "n_recordings": tests[s].n_clusters}
    a1 = amendment1(rows, best, alpha, seed)
    return {"alpha": alpha, "best_baseline": best, "baseline_pool_means": {b: round(v, 4) for b, v in base_means.items()},
            "pool": {"pass": bool(pool_pass), "mean_diff": round(pool.mean_diff, 4),
                     "ci": [round(pool.ci_low, 4), round(pool.ci_high, 4)], "p_sup": round(pool.p_sup, 5),
                     "n_windows": pool.n_windows, "n_recordings": pool.n_clusters},
            "scenarios": per, "scenarios_passed": sum(v["pass"] for v in per.values()),
            "PASS_prereg": bool(pool_pass and all(v["pass"] for v in per.values())),
            "amendment1": a1,
            "PASS": bool(pool_pass and all(v["pass"] for v in per.values()) and a1["pass"])}


def load_json(p: Path) -> Any:
    return json.loads(Path(p).read_text())


# ------------------------------------------------------------------------------------------ scoring
_G: dict[str, Any] = {}


def _init(candidate: dict[str, Any] | None, wins: list[Any]) -> None:
    import torch
    torch.set_num_threads(1)
    pols = baseline_roster((candidate or {}).get("baseline_params"))
    if candidate is not None:
        pols.update(ml_roster(candidate))
    _G["pols"], _G["wins"] = pols, wins


def _one(i: int) -> dict[str, Any]:
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    cfg = Config()
    w = _G["wins"][i]
    q, m = {}, {}
    for name, pol in _G["pols"].items():
        s = simulate(pol, w, cfg.ladder, SimConfig(policy=cfg.policy))
        q[name] = qoe_of(s)
        m[name] = metrics_of(s)
    return {"name": w.name, "q": q, "m": m}


def metrics_of(session: Any) -> dict[str, float]:
    """Amendment 1's five headline metrics and the reported extras for one session."""
    from abr.eval.extra_metrics import benchmark_metrics, session_metrics
    sm = session_metrics(session, None, with_p1203=True)
    bm = benchmark_metrics(session)
    return {"qoe": float(sm["qoe"]), "p1203": float(sm.get("p1203_o46", float("nan"))),
            "rebuffer_s": float(sm["rebuffer_s"] + session.startup_s),
            "bitrate_mbps": float(sm["bitrate_mbps"]), "switches": float(sm["switches"]),
            "any_stall": float(sm["any_stall"]), "longest_stall_s": float(bm.get("longest_stall_s", 0.0)),
            "startup_s": float(session.startup_s)}


def score_windows(wins: list[Any], candidate: dict[str, Any] | None, workers: int) -> list[dict[str, Any]]:
    """QoE of every baseline (and the candidate's seeds) on every window. Rows stay in memory of the
    caller; sealed_eval.py never writes or prints them."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(candidate, wins)) as ex:
        return list(ex.map(_one, range(len(wins)), chunksize=1))


def candidate_hash(candidate: dict[str, Any]) -> str:
    return sha256_text(json.dumps(candidate, sort_keys=True))


def verify_candidate(candidate: dict[str, Any]) -> None:
    """Every checkpoint the candidate names must exist with the declared sha256."""
    for s in candidate["seeds"]:
        for path, digest in s["checkpoints"].items():
            got = sha256_file(ABR / path)
            if got != digest:
                raise SystemExit(f"checkpoint {path} sha256 {got[:12]} != declared {digest[:12]}")
