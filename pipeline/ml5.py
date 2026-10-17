#!/usr/bin/env python3
"""Loop iteration 3 (development on Puffer TRAIN only): strict dominance over comparators that get the same startup rule.

    cd abr_v2 && python ../pipeline/ml5.py sweep <tag> [--offset 8000] [--windows 800] [--seed 0] [--z0 4,5,6,7,8]

Why. Against TTP-MPC and MPC given the ML's startup rule, c2 stalls much less (4.5% of dev-select sessions against 8.3%
and 16.7%) but streams about 0.2 Mb/s less than TTP-MPC and is 0.05 QoE below it, for every one of its 5 seeds
(REVIEW_PREREG4.md). Its stall-safety quantile (z0 = 5, the 10% forecast quantile) is a constant that was never tuned.
This sweeps it (abr.policy.rcabr5.RCABR5) on a TRAIN slice that PREREG4 never used (default positions 8000 to 8799;
PREREG4 used 0 to 7999), under the confirmatory physics (physics v4 + abandonment A1).

Objective (strict dominance, not non-inferiority). For every comparator B in {TTP-MPC + startup rule, MPC + startup rule,
Pensieve-Puffer}, the cluster-robust t of ML minus B in the good direction for: QoE linear (superiority), the five stall
metrics (superiority), startup (non-inferiority, margin max(10% of B, 0.25 s)); the weakest t over all of them. A
setting dominates when that minimum exceeds 1.645. Output p4_runs/ml5/<tag>/{rows_*.jsonl, sweep.json}. No dev or test
window is read.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
from typing import Any

import numpy as np

from claim5 import claim5
from common import PIPE, REPO, recording_of
from p4 import GRIDS4, OUT, _dev_select, metrics4, one_baseline, sim_config
from startup_fairness import StartupLowest

COMPARATORS = ("ttp_mpc", "mpc", "pensieve_puffer")      # the first two get the startup rule
STALL = ("rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled")
_S: dict[str, Any] = {}


def comparator_policy(b: str, params: dict[str, Any]) -> Any:
    pol = one_baseline(b, params.get(b, {}))
    return StartupLowest(pol) if b in ("ttp_mpc", "mpc") else pol


def ml_policy(spec: dict[str, Any]) -> Any:
    from abr.config import Config
    from abr.policy.rcabr import RCABRConfig
    from abr.policy.rcabr5 import RCABR5
    from abr.policy.riskctl import NetPredictor
    from abr.training.capacity import load_capacity
    from common import REPO
    s = {k: (math.inf if (k == "clean_z" and v is None) else v) for k, v in spec["settings"].items()}
    return RCABR5(NetPredictor(load_capacity(str(REPO / spec["net"]))[0], use_rtt=False), Config().ladder, RCABRConfig(**s),
                  z0=spec["z0"], name=f"rcabr5_z{spec['z0']}")


def _init(wins: list[Any], work: dict[str, Any]) -> None:
    import torch
    torch.set_num_threads(1)
    _S.update(wins=wins, work=work)


def build_policy(name: str, kind: Any, params: dict[str, Any]) -> Any:
    """kind: "baseline" (the comparator at the frozen params), {"baseline": b, "point": {...}} (a grid point), or an ML spec."""
    if kind == "baseline":
        return comparator_policy(name, params)
    if "baseline" in kind:
        return comparator_policy(kind["baseline"], {kind["baseline"]: kind["point"]})
    return ml_policy(kind)


def _one(i: int) -> dict[str, Any]:
    from abr.config import Config
    from abr.eval.simulator import simulate
    cfg, sc, w = Config(), sim_config(True), _S["wins"][i]
    out = {name: metrics4(simulate(build_policy(name, kind, _S["work"]["params"]), w, cfg.ladder, sc))
           for name, kind in _S["work"]["policies"].items()}
    return {"name": w.name, "m": out}


def run(wins: list[Any], work: dict[str, Any], part) -> list[dict[str, Any]]:       # noqa: ANN001
    done: dict[int, Any] = {}
    if part.exists():
        done = {json.loads(x)["i"]: json.loads(x)["row"] for x in part.read_text().splitlines() if x.strip()}
    todo = [i for i in range(len(wins)) if i not in done]
    if todo:
        part.parent.mkdir(parents=True, exist_ok=True)
        with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_init, initargs=(wins, work)) as ex, part.open("a") as fh:
            for i, r in zip(todo, ex.map(_one, todo, chunksize=4), strict=True):
                fh.write(json.dumps({"i": i, "row": r}) + "\n")
                done[i] = r
    return [done[i] for i in range(len(wins))]


def cluster_t(d: np.ndarray, cl: list[str], boundary: float = 0.0) -> float:
    """(mean(d) - boundary) / cluster-robust standard error of the mean."""
    n = len(d)
    ids = {c: k for k, c in enumerate(sorted(set(cl)))}
    idx = np.array([ids[c] for c in cl])
    s = np.bincount(idx, weights=d - d.mean())
    se = math.sqrt(float(np.sum(s ** 2))) / n
    return (float(d.mean()) - boundary) / se if se > 1e-12 else (math.inf if d.mean() > boundary else -math.inf)


def components(ml: list[dict], base: list[dict], cl: list[str]) -> dict[str, float]:
    g = lambda rows, m: np.array([r[m] for r in rows])      # noqa: E731
    out = {"qoe_sup": cluster_t(g(ml, "qoe_lin") - g(base, "qoe_lin"), cl)}
    for m in STALL:
        out[m + "_sup"] = cluster_t(g(base, m) - g(ml, m), cl)
    out["startup_NI"] = cluster_t(g(base, "startup_s") - g(ml, "startup_s"), cl, -max(0.1 * g(base, "startup_s").mean(), 0.25))
    return out


FORECAST_BANK = range(0, 8000)          # TRAIN positions for the forecaster situations; 8000 and above stay free for selection


def forecast(tag: str) -> None:
    """ml4.cmd_forecast with the bank widened to TRAIN positions 0..7999 (config: p4_cycles/<tag>.json). Train only."""
    import ml4
    ml4.BANK = FORECAST_BANK             # build_bank reads the module global at call time; workers inherit it by fork
    ml4.cmd_forecast(tag)


CANDS = PIPE / "candidates5"
FROZEN = OUT / "p5" / "comparators.json"
N_SEEDS = 5


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def seed_spec(cand: dict[str, Any], i: int) -> dict[str, Any]:
    return {"settings": cand["settings"], "net": cand["seeds"][i]["net"], "z0": cand["z0"]}


def verify_candidate5(cand: dict[str, Any]) -> None:
    if len(cand["seeds"]) != N_SEEDS:
        raise SystemExit(f"candidate has {len(cand['seeds'])} seeds, expected {N_SEEDS}")
    for s in cand["seeds"]:
        if _sha(REPO / s["net"]) != s["sha256"]:
            raise SystemExit(f"checkpoint {s['net']} does not match its declared sha256")


def cmd_candidate(tag: str) -> None:
    """p5_cycles/<tag>.json {forecaster, settings, z0, qoe_mode, description} -> candidates5/<tag>.json (hashed nets)."""
    conf = json.loads((PIPE / "p5_cycles" / f"{tag}.json").read_text())
    fc = json.loads((PIPE / "p4_models" / f"rc5_{conf['forecaster']}.json").read_text())
    cand = {"name": tag, "settings": conf["settings"], "z0": conf["z0"], "qoe_mode": conf["qoe_mode"],
            "forecaster": conf["forecaster"], "description": conf.get("description", ""),
            "seeds": [{"net": s["net"], "sha256": _sha(REPO / s["net"])} for s in fc["seeds"]]}
    CANDS.mkdir(exist_ok=True)
    (CANDS / f"{tag}.json").write_text(json.dumps(cand, indent=1))
    print(json.dumps(cand, indent=1))


def cmd_tune_comparators() -> None:
    """Tune TTP-MPC and MPC (with the startup rule) over their grids on dev-select by pooled QoE; freeze the result."""
    params = json.loads((OUT / "tune_ab" / "baseline_params.json").read_text())["baseline_params"]
    wins, pooled, best = _dev_select(), {}, {}
    for b in ("ttp_mpc", "mpc"):
        pts = [dict(zip(GRIDS4[b], v, strict=True)) for v in product(*GRIDS4[b].values())]
        pols = {f"{b}|{json.dumps(p, sort_keys=True)}": {"baseline": b, "point": p} for p in pts}
        rows = run(wins, {"params": params, "policies": pols}, OUT / "p5" / f"tune_{b}.jsonl")
        pooled[b] = {k: float(np.mean([r["m"][k]["qoe_lin"] for r in rows])) for k in pols}
        best[b] = pts[int(np.argmax(list(pooled[b].values())))]
    frozen = {"params": {**params, **best}, "pooled_qoe_lin": pooled, "note": "tuned once on dev-select with the startup rule applied"}
    FROZEN.parent.mkdir(exist_ok=True)
    FROZEN.write_text(json.dumps(frozen, indent=1))
    print(json.dumps({"chosen": best, "pooled": pooled}, indent=1))


def cmd_score(tag: str) -> None:
    """The candidate's 5 seeds against the frozen comparators on dev-select: the PREREG5 claim, mean and each seed."""
    cand = json.loads((CANDS / f"{tag}.json").read_text())
    verify_candidate5(cand)
    frozen = json.loads(FROZEN.read_text())
    pols: dict[str, Any] = {b: "baseline" for b in COMPARATORS}
    pols.update({f"ml_s{i}": seed_spec(cand, i) for i in range(N_SEEDS)})
    out = OUT / "p5" / f"dev_select_{tag}"
    rows = run(_dev_select(), {"params": frozen["params"], "policies": pols}, out / "rows.jsonl")
    res = {s: claim5(rows, list(COMPARATORS), cand["qoe_mode"], seed=s) for s in (7000, 7001)}
    (out / "result.json").write_text(json.dumps(res[7000], indent=1))
    print(json.dumps({"qoe_mode": cand["qoe_mode"], "PASS": res[7000]["PASS"], "PASS_mean_only": res[7000]["PASS_mean_only"],
                      "confirm_seed_PASS": res[7001]["PASS"]}))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["sweep", "forecast", "candidate", "tune_comparators", "score"])
    ap.add_argument("tag", nargs="?", default="")
    ap.add_argument("--offset", type=int, default=8000)
    ap.add_argument("--windows", type=int, default=800)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--forecaster", default="", help="p4_models/rc5_<tag>.json nets instead of c2's (e.g. f2)")
    ap.add_argument("--z0", default="4,5,6,7,8,9")
    ap.add_argument("--variants", default="", help="JSON file: a list of dicts {z0?, <RCABRConfig setting>: value}; replaces --z0")
    a = ap.parse_args()
    if a.cmd in ("forecast", "candidate", "score"):
        {"forecast": forecast, "candidate": cmd_candidate, "score": cmd_score}[a.cmd](a.tag)
        return
    if a.cmd == "tune_comparators":
        cmd_tune_comparators()
        return
    import puffer4
    from common import REPO
    cand = json.loads((REPO / "pipeline/candidates4/c2.json").read_text())
    params = json.loads((OUT / "tune_ab" / "baseline_params.json").read_text())["baseline_params"]
    wins = puffer4.load("train", range(a.offset, a.offset + a.windows))
    d = OUT / "ml5" / (a.tag + (f"_{a.forecaster}" if a.forecaster else ""))
    nets = ([x["net"] for x in json.loads((PIPE / "p4_models" / f"rc5_{a.forecaster}.json").read_text())["seeds"]]
            if a.forecaster else [x["net"] for x in cand["seeds"]])
    variants = (json.loads(open(a.variants).read()) if a.variants else [{"z0": float(x)} for x in a.z0.split(",")])
    label = lambda v: json.dumps(v, sort_keys=True)        # noqa: E731
    base_rows = run(wins, {"params": params, "policies": {b: "baseline" for b in COMPARATORS}}, d / "rows_baselines.jsonl")
    ml_rows = {}
    for v in variants:
        spec = {"settings": {**cand["settings"], **{k: x for k, x in v.items() if k != "z0"}},
                "net": nets[a.seed], "z0": v.get("z0", 5.0)}
        ml_rows[label(v)] = run(wins, {"params": params, "policies": {"ml": spec}},
                                d / f"rows_{hashlib.md5(label(v).encode()).hexdigest()[:10]}.jsonl")
    cl = [recording_of(r["name"]) for r in base_rows]
    res: dict[str, Any] = {"offset": a.offset, "windows": a.windows, "seed": a.seed, "variants": {}}
    print(f"TRAIN positions {a.offset}..{a.offset + a.windows - 1}, ML seed {a.seed}; t per component (>1.645 = significant), weakest in the last column")
    for v in variants:
        z = label(v)
        per = {b: components([r["m"]["ml"] for r in ml_rows[z]], [r["m"][b] for r in base_rows], cl) for b in COMPARATORS}
        weakest = min((v, b, k) for b, c in per.items() for k, v in c.items())
        mean = lambda m: float(np.mean([r["m"]["ml"][m] for r in ml_rows[z]]))      # noqa: E731
        res["variants"][str(z)] = {"components": per, "weakest": {"t": weakest[0], "comparator": weakest[1], "component": weakest[2]},
                                   "qoe": mean("qoe_lin"), "bitrate": mean("bitrate_mbps"), "stalled": mean("stalled")}
        print(f"{z:44s}: QoE {mean('qoe_lin'):.3f} bitrate {mean('bitrate_mbps'):.2f} stalled {mean('stalled'):.3f} | "
              f"vs ttp_mpc+rule qoe_t {per['ttp_mpc']['qoe_sup']:+.1f} stalled_t {per['ttp_mpc']['stalled_sup']:+.1f} rebuf_t {per['ttp_mpc']['rebuffer_s_sup']:+.1f} | "
              f"weakest {weakest[0]:+.2f} ({weakest[1]}, {weakest[2]})", flush=True)
    for b in COMPARATORS:
        print(f"{b}: QoE {np.mean([r['m'][b]['qoe_lin'] for r in base_rows]):.3f} bitrate {np.mean([r['m'][b]['bitrate_mbps'] for r in base_rows]):.2f} stalled {np.mean([r['m'][b]['stalled'] for r in base_rows]):.3f}")
    (d / "sweep.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
