#!/usr/bin/env python3
"""PREREG4 harness: physics v4 scoring, baseline tuning, comparator selection and the claim (PREREG4.md).

    cd abr_v2 && python ../pipeline/p4.py tune [baseline ...]          # tune baselines on dev-select
    cd abr_v2 && python ../pipeline/p4.py baselines <tag>              # tuned roster on dev-select -> rows
    cd abr_v2 && python ../pipeline/p4.py claim <rows.jsonl> [<ml rows.jsonl>]   # comparator + claim on dev-select

Physics: SimConfig(physics="v4"), plus the player abandonment rule A1 when a run is made with --abandon
(PREREG4 section 3.6). Metrics: metrics3.metrics14, fail-loud (section 4). Statistics: abr.eval.clustered.
Outputs under pipeline/p4_runs/. dev-confirm and test windows are never read here (gate4 / sealed_eval4 only).
"""
from __future__ import annotations

import json
import math
import os
import sys
from collections.abc import Callable, Iterable
from itertools import product
from pathlib import Path
from typing import Any

import numpy as np
from common import BASELINE_GRIDS, PIPE, REPO, baseline_roster, recording_of
from metrics3 import DIRECTION, metrics14

OUT = PIPE / "p4_runs"
MODELS = PIPE / "p4_models"
STALL_METRICS = ("rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled")
QOE_NI_SHARE = 0.02                  # section 6: QoE non-inferiority margin, share of |B mean|
NEAR_BEST_SHARE = 0.02               # section 6: near-best set
ALPHA = 0.05
STARTUP_NI = (0.10, 0.25)            # margin max(10% of B's mean, 0.25 s)

# baselines learned by PREREG4 itself, with their dev-select grids (section 5)
GRIDS4: dict[str, dict[str, list[Any]]] = {**BASELINE_GRIDS, "ttp_mpc": {"horizon": [5, 3, 8]},
                                           "pensieve_puffer": {}}
BASELINES4 = tuple(GRIDS4)
# Amendment P4-1: the primary roster of the dev-confirm and test looks (the strongest three, including the two
# hardest for the ML: TTP-MPC on QoE, BOLA on stalls). A dropped baseline returns to the primary comparator set
# if its confirmatory dev-select QoE is above or within NEAR_BEST_SHARE of the best primary baseline's.
PRIMARY = ("ttp_mpc", "pensieve_puffer", "bola")


def primary_comparator(pooled_qoe: dict[str, float]) -> dict[str, Any]:
    """B* and the near-best set among PRIMARY, plus any non-primary baseline that would soften the gate if dropped."""
    best = max(PRIMARY, key=lambda b: pooled_qoe[b])
    bar = pooled_qoe[best] - NEAR_BEST_SHARE * abs(pooled_qoe[best])
    near = [b for b in PRIMARY if pooled_qoe[b] >= bar]
    added_back = sorted(b for b in pooled_qoe if b not in PRIMARY and pooled_qoe[b] >= bar)
    return {"best": max([best, *added_back], key=lambda b: pooled_qoe[b]),
            "near_best": sorted(set(near) | set(added_back), key=lambda b: -pooled_qoe[b]),
            "added_back": added_back, "primary": list(PRIMARY)}

try:                                  # section 4: P.1203 must be available, never silently NaN
    import itu_p1203  # noqa: F401
except ImportError as e:              # pragma: no cover
    raise SystemExit("PREREG4 needs itu-p1203 installed (P.1203 is one of the 14 metrics)") from e


def metrics4(session: Any) -> dict[str, float]:
    """The 14 PREREG3 metrics plus the explicit simulator edges; any NaN stops the run."""
    m = metrics14(session)
    bad = [k for k, v in m.items() if not math.isfinite(v)]
    if bad:
        raise ValueError(f"non-finite metrics {bad} for {session.scenario}")
    m["wrapped_s"] = float(session.wrapped_s)
    m["capped_downloads"] = float(session.capped_downloads)
    m["abandons"] = float(session.abandons)
    return m


def sim_config(abandon: bool) -> Any:
    from abr.config import Config
    from abr.eval.simulator import SimConfig
    kw: dict[str, Any] = {"policy": Config().policy, "physics": "v4"}
    if abandon:
        kw["abandon"] = True
    return SimConfig(**kw)


# ------------------------------------------------------------------------------------------ roster
def ttp_policy(horizon: int, name: str = "ttp_mpc") -> Any:
    from abr.config import Config
    from abr.policy.ttp_mpc import TTPMPCPolicy, load_ttp
    return TTPMPCPolicy(Config().ladder, load_ttp(str(MODELS / "ttp4_s0.npz")), horizon=horizon, name=name)


def pensieve_puffer() -> Any:
    from abr.config import Config
    from abr.policy.pensieve import PensievePolicy
    from abr.training.pensieve_rl import load_pensieve
    sel = json.loads((MODELS / "pensieve_puffer.json").read_text())
    net, _ = load_pensieve(str(MODELS / sel["file"]))
    return PensievePolicy(net, Config().ladder, name="pensieve_puffer")


def one_baseline(b: str, point: dict[str, Any]) -> Any:
    if b == "ttp_mpc":
        return ttp_policy(int(point["horizon"]))
    if b == "pensieve_puffer":
        return pensieve_puffer()
    return baseline_roster({b: point} if point else None)[b]


def roster4(params: dict[str, dict[str, Any]], names: list[str] | None = None) -> dict[str, Any]:
    """PREREG4 baselines (all, or ``names``) at their tuned grid points (default: the grid's first entry)."""
    pols = {}
    for b, grid in GRIDS4.items():
        if names is not None and b not in names:
            continue
        pt = {k: params.get(b, {}).get(k, g[0]) for k, g in grid.items()}
        for k, v in pt.items():
            if v not in grid[k]:
                raise ValueError(f"{b}.{k}={v} is outside its pre-registered grid")
        pols[b] = one_baseline(b, pt)
    return pols


# ----------------------------------------------------------------------------------------- scoring
_S: dict[str, Any] = {}


def build_policies(spec: dict[str, Any]) -> dict[str, Any]:
    """Policies from a picklable spec: {"kind": "roster", "params"} | {"kind": "grid", "baseline", "points"}
    | {"kind": "ml", "candidate"} (the ML builder is registered by the Phase 2 controller module).
    """
    if spec["kind"] == "roster":
        return roster4(spec["params"], spec.get("names"))
    if spec["kind"] == "grid":
        b = spec["baseline"]
        return {f"{b}|{json.dumps(p, sort_keys=True)}": one_baseline(b, p) for p in spec["points"]}
    if spec["kind"] == "ml":
        from ml4 import ml_roster4
        return ml_roster4(spec["candidate"])
    raise ValueError(spec["kind"])


def _init(spec: dict[str, Any], wins: list[Any], abandon: bool) -> None:
    import torch
    torch.set_num_threads(1)
    _S["spec"], _S["wins"], _S["abandon"], _S["pols"] = spec, wins, abandon, None


def _one(i: int) -> dict[str, Any]:
    from abr.config import Config
    from abr.eval.simulator import simulate
    if _S["pols"] is None:
        _S["pols"] = build_policies(_S["spec"])
    cfg, sc = Config(), sim_config(_S["abandon"])
    w = _S["wins"][i]
    return {"name": w.name, "m": {k: metrics4(simulate(p, w, cfg.ladder, sc)) for k, p in _S["pols"].items()}}


def run(wins: list[Any], spec: dict[str, Any], part: Path, abandon: bool, chunk: int = 50) -> list[dict[str, Any]]:
    """Score every window with every policy of the spec; resumable through ``part`` (jsonl keyed by position)."""
    from concurrent.futures import ProcessPoolExecutor
    workers = int(os.environ.get("WORKERS", "4"))
    part.parent.mkdir(parents=True, exist_ok=True)
    done: dict[int, dict[str, Any]] = {}
    if part.exists():
        for line in part.read_text().splitlines():
            if line.strip():
                e = json.loads(line)
                if wins[e["i"]].name != e["row"]["name"]:
                    raise SystemExit(f"{part}: position {e['i']} names {e['row']['name']}, expected {wins[e['i']].name}")
                done[e["i"]] = e["row"]
    todo = [i for i in range(len(wins)) if i not in done]
    with part.open("a") as fh, ProcessPoolExecutor(workers, initializer=_init, initargs=(spec, wins, abandon)) as ex:
        for k in range(0, len(todo), chunk):
            idx = todo[k:k + chunk]
            for i, r in zip(idx, ex.map(_one, idx, chunksize=2), strict=True):
                fh.write(json.dumps({"i": i, "row": r}) + "\n")
                done[i] = r
            fh.flush()
            print(f"[p4] {part.parent.name}: {len(done)}/{len(wins)}", flush=True)
    return [done[i] for i in range(len(wins))]


def load_rows(paths: Iterable[Path]) -> list[dict[str, Any]]:
    """Merge row files (same windows, disjoint policy sets) into one row per window."""
    merged: dict[int, dict[str, Any]] = {}
    for p in paths:
        for line in Path(p).read_text().splitlines():
            if line.strip():
                e = json.loads(line)
                r = merged.setdefault(e["i"], {"name": e["row"]["name"], "m": {}})
                if r["name"] != e["row"]["name"]:
                    raise SystemExit(f"{p}: window mismatch at position {e['i']}")
                overlap = set(r["m"]) & set(e["row"]["m"])
                if overlap:
                    raise SystemExit(f"{p}: policies {sorted(overlap)} scored twice")
                r["m"].update(e["row"]["m"])
    return [merged[i] for i in sorted(merged)]


# ------------------------------------------------------------------------------- comparator + claim
def comparator(rows: list[dict[str, Any]], baselines: Iterable[str]) -> dict[str, Any]:
    """B* = highest pooled linear QoE; the near-best set N = B* plus every baseline within 2% of it."""
    q = {b: float(np.mean([r["m"][b]["qoe_lin"] for r in rows])) for b in baselines}
    best = max(q, key=lambda b: q[b])
    near = [b for b in q if q[b] >= q[best] - NEAR_BEST_SHARE * abs(q[best])]
    return {"best": best, "near_best": sorted(near, key=lambda b: -q[b]), "pooled_qoe_lin": q}


def ml_values(rows: list[dict[str, Any]], key: str, prefix: str = "ml_s") -> np.ndarray:
    """Per-window mean over the ML's seeds (section 5)."""
    seeds = sorted(k for k in rows[0]["m"] if k.startswith(prefix))
    if len(seeds) != 5:
        raise SystemExit(f"the ML must carry exactly 5 seeds, found {seeds}")
    return np.array([np.mean([r["m"][s][key] for s in seeds]) for r in rows])


def claim(rows: list[dict[str, Any]], near: list[str], alpha: float = ALPHA, seed: int = 0,
          ml: Callable[[str], np.ndarray] | None = None) -> dict[str, Any]:
    """Section 6 against every B in ``near``: QoE NI, 5 stall superiorities, startup NI; intersection-union."""
    from abr.eval.clustered import intersection_union, one_sided
    cl = [recording_of(r["name"]) for r in rows]
    get_ml = ml or (lambda k: ml_values(rows, k))
    out: dict[str, Any] = {"alpha": alpha, "against": {}}
    every = True
    for j, b in enumerate(near):
        def base(k: str, b: str = b) -> np.ndarray:
            return np.array([r["m"][b][k] for r in rows])
        tests = {}
        qb = base("qoe_lin")
        tests["qoe_lin_NI"] = one_sided(get_ml("qoe_lin") - qb, cl, -QOE_NI_SHARE * abs(float(qb.mean())), seed=seed + 10 * j)
        for k, key in enumerate(STALL_METRICS):
            tests[f"{key}_sup"] = one_sided(DIRECTION[key] * (get_ml(key) - base(key)), cl, 0.0, seed=seed + 10 * j + 1 + k)
        sb = base("startup_s")
        margin = max(STARTUP_NI[0] * float(sb.mean()), STARTUP_NI[1])
        tests["startup_NI"] = one_sided(-(get_ml("startup_s") - sb), cl, -margin, seed=seed + 10 * j + 9)
        ok = intersection_union(tests, alpha)
        every &= ok
        out["against"][b] = {"pass": ok, "tests": {k: {"mean_diff_good": round(t.mean_diff, 5), "boundary": round(t.boundary, 5),
                                                         "ci95": [round(t.ci_low, 5), round(t.ci_high, 5)], "p": round(t.p, 5),
                                                         "pass": t.passes(alpha)} for k, t in tests.items()}}
    out["PASS"] = bool(every)
    return out


def summary(rows: list[dict[str, Any]], pols: Iterable[str]) -> dict[str, dict[str, float]]:
    """Pooled means of every metric per controller (descriptive)."""
    keys = list(rows[0]["m"][next(iter(rows[0]["m"]))])
    return {p: {k: round(float(np.mean([r["m"][p][k] for r in rows])), 5) for k in keys} for p in pols}


# ------------------------------------------------------------------------------------------- CLI
def _dev_select() -> list[Any]:
    from puffer4 import DEV_SELECT, load
    return load("dev", DEV_SELECT)


def cmd_tune(names: list[str], abandon: bool) -> None:
    names = names or list(BASELINES4)
    wins = _dev_select()
    tag = "tune_ab" if abandon else "tune"
    params_path = OUT / tag / "baseline_params.json"
    for b in names:
        grid = GRIDS4[b]
        keys = list(grid)
        points = [dict(zip(keys, v, strict=True)) for v in product(*(grid[k] for k in keys))] if keys else [{}]
        rows = run(wins, {"kind": "grid", "baseline": b, "points": points}, OUT / tag / f"{b}.jsonl", abandon)
        means = {k: float(np.mean([r["m"][k]["qoe_lin"] for r in rows])) for k in rows[0]["m"]}
        best_key = max(sorted(means), key=lambda k: means[k])
        cur = json.loads(params_path.read_text()) if params_path.exists() else {"baseline_params": {}, "dev_select_qoe_lin": {}}
        cur["baseline_params"][b] = json.loads(best_key.split("|", 1)[1])
        cur["dev_select_qoe_lin"].update({k: round(v, 5) for k, v in means.items()})
        params_path.write_text(json.dumps(cur, indent=1, sort_keys=True))
        print(f"[p4 tune] {b}: {best_key} ({means[best_key]:.4f})", flush=True)


def cmd_baselines(tag: str, abandon: bool) -> None:
    params = json.loads((OUT / ("tune_ab" if abandon else "tune") / "baseline_params.json").read_text())["baseline_params"]
    missing = [b for b in BASELINES4 if GRIDS4[b] and b not in params]
    if missing:
        raise SystemExit(f"untuned baselines {missing}: run p4.py tune first")
    rows = run(_dev_select(), {"kind": "roster", "params": params}, OUT / tag / "baselines.jsonl", abandon)
    comp = comparator(rows, BASELINES4)
    res = {"params": params, "abandon": abandon, "comparator": comp, "summary": summary(rows, BASELINES4)}
    (OUT / tag / "baselines.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(comp, indent=1))


def cmd_claim(paths: list[str]) -> None:
    rows = load_rows([Path(p) for p in paths])
    comp = comparator(rows, [b for b in BASELINES4 if b in rows[0]["m"]])
    res = {"comparator": comp, "claim": claim(rows, comp["near_best"]),
           "note": "dev-select: exploratory and selection-biased; evidence only from dev-confirm / test (PREREG4 section 7)"}
    print(json.dumps(res, indent=1))


def main() -> None:
    a = [x for x in sys.argv[1:] if x != "--abandon"]
    abandon = "--abandon" in sys.argv
    if a[:1] == ["tune"]:
        cmd_tune(a[1:], abandon)
    elif a[:1] == ["baselines"] and len(a) == 2:
        cmd_baselines(a[1], abandon)
    elif a[:1] == ["claim"] and len(a) >= 2:
        cmd_claim(a[1:])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    main()
