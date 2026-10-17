#!/usr/bin/env python3
"""PREREG4 Phase 2: RC-ABR 5 (abr.policy.rcabr) trained, tuned and ablated on Puffer TRAIN only.

    cd abr_v2 && python ../pipeline/ml4.py forecast <tag>     # bank + 5 seed forecasters (+ one DAgger round)
    cd abr_v2 && python ../pipeline/ml4.py tune <tag>         # CEM over the settings on TRAIN slice T
    cd abr_v2 && python ../pipeline/ml4.py ablate <tag>       # each setting vs its neutral value on TRAIN slice A
    cd abr_v2 && python ../pipeline/ml4.py candidate <tag>    # write pipeline/candidates4/<tag>.json (hashed)
    cd abr_v2 && python ../pipeline/ml4.py score <tag>        # the candidate's 5 seeds on dev-select

TRAIN hash positions (PREREG4 section 1; all TRAIN):
  BANK 0..5999 (forecaster situations, validation = held-out windows),
  TUNE 6000..6799 (setting optimisation), ABLATE 6800..7999 (the ablation; disjoint from TUNE and BANK).
The objective compares the ML with the comparator set chosen on dev-select by the PREREG4 rule
(p4_runs/p0/baselines.json): for every comparator B and every claim component (QoE NI, 5 stall superiorities,
startup NI) the clustered t-like statistic (mean good-direction difference minus boundary, over its bootstrap
standard error), capped at T_CAP; the objective is the MINIMUM over components and comparators (the
intersection-union claim's weakest link). No dev or test window is read except by ``score`` (dev-select).
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np
from common import PIPE, recording_of
from metrics3 import DIRECTION

OUT = PIPE / "p4_runs"
MODELS = PIPE / "p4_models"
CANDS = PIPE / "candidates4"
BANK, TUNE, ABLATE = range(6000), range(6000, 6800), range(6800, 8000)
SEEDS = 5
T_CAP = math.inf        # Amendment P2-1 (LEDGER4): the cap of 3 saturated (t1, a1 flat); uncapped weakest t
KEEP_MARGIN = 0.5
# the neutral ("off") value of every setting for the ablation; horizon's neutral is the plain-MPC default 5
NEUTRAL: dict[str, Any] = {"alpha": None, "eta": 1e-9, "horizon": 5, "terminal_w": 0.0, "event_w": 0.0,
                           "clean_z": math.inf}
SPACE: dict[str, tuple[float, float, bool]] = {          # name -> (low, high, integer)
    "alpha": (0.005, 0.12, False), "eta": (0.05, 2.0, False), "horizon": (3, 6, True),
    "terminal_w": (0.0, 1.0, False), "event_w": (0.0, 20.0, False), "clean_z": (0.0, 14.0, False)}


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _cfg(tag: str) -> dict[str, Any]:
    return json.loads((PIPE / "p4_cycles" / f"{tag}.json").read_text())


# ------------------------------------------------------------------------------------- policies
def rcabr(net_path: str, settings: dict[str, Any], name: str) -> Any:
    from abr.config import Config
    from abr.policy.rcabr import RCABR, RCABRConfig
    from abr.policy.riskctl import NetPredictor
    from abr.training.capacity import load_capacity
    s = {k: (math.inf if (k == "clean_z" and v is None) else v) for k, v in settings.items()}
    return RCABR(NetPredictor(load_capacity(str(PIPE.parent / net_path))[0], use_rtt=False), Config().ladder,
                 RCABRConfig(**s), name=name)


def ml_roster4(candidate: dict[str, Any]) -> dict[str, Any]:
    """The candidate's 5 seed controllers (used by p4.build_policies for kind "ml")."""
    return {f"ml_s{i}": rcabr(s["net"], candidate["settings"], f"ml_s{i}") for i, s in enumerate(candidate["seeds"])}


def _behaviour(name: str, k: int, extra: dict[str, Any]) -> Any:
    from abr.config import Config
    lad = Config().ladder
    if name == "random":
        class Random:
            name = "random"

            def __init__(self) -> None:
                self.rng = np.random.default_rng(k)

            def reset(self) -> None:
                pass

            def decide(self, state: Any) -> int:
                return int(self.rng.integers(0, lad.n_rungs))
        return Random()
    if name == "rcabr":
        return rcabr(extra["net"], extra.get("settings", {}), "rcabr_behaviour")
    from p4 import one_baseline
    return one_baseline(name, extra.get("params", {}).get(name, {}))


# --------------------------------------------------------------------------------------- forecast
def _bank_part(job: tuple[list[int], list[str], dict[str, Any]]) -> dict[str, np.ndarray]:
    import torch
    torch.set_num_threads(1)
    import puffer4
    from abr.config import Config
    from abr.training.rcabr_train import bank_v4
    pos, names, extra = job
    lad = Config().ladder
    xs, fs, gs = [], [], []
    for p, tr in zip(pos, puffer4.load("train", pos), strict=True):
        b = bank_v4([tr], lad, [_behaviour(n, p, extra) for n in names], first_group=p)
        xs.append(b.x)
        fs.append(b.fut)
        gs.append(b.group)
    return {"x": np.concatenate(xs), "fut": np.concatenate(fs), "group": np.concatenate(gs)}


def build_bank(names: list[str], extra: dict[str, Any], path: Path, workers: int) -> dict[str, np.ndarray]:
    if path.exists():
        z = np.load(path)
        return {k: z[k] for k in ("x", "fut", "group")}
    pos = list(BANK)
    parts = [pos[i::workers * 8] for i in range(workers * 8)]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_bank_part, [(p, names, extra) for p in parts]))
    bank = {k: np.concatenate([r[k] for r in res]) for k in ("x", "fut", "group")}
    np.savez(path, **bank)
    return bank


def _train_seed(job: tuple[int, str, dict[str, Any], list[str]]) -> dict[str, Any]:
    import torch
    torch.set_num_threads(1)
    from abr.training.capacity import save_capacity, train_capacity
    k, tag, conf, banks = job
    zs = [np.load(b) for b in banks]
    x = np.concatenate([z["x"] for z in zs])
    fut = np.concatenate([z["fut"] for z in zs])
    grp = np.concatenate([z["group"] for z in zs])
    rng = np.random.default_rng(1000 + k)
    if conf.get("bank_max") and len(x) > conf["bank_max"]:
        keep = np.sort(rng.choice(len(x), size=conf["bank_max"], replace=False))
        x, fut, grp = x[keep], fut[keep], grp[keep]
    net, meta = train_capacity(x, fut, epochs=conf["epochs"], seed=1000 + k, hidden=conf["hidden"], groups=grp,
                               log=lambda s: print(f"[ml4 {tag} s{k}] {s}", flush=True))
    out = MODELS / f"rc5_{tag}_s{k}.pt"
    save_capacity(str(out), net, {**meta, "seed": 1000 + k, "banks": [Path(b).name for b in banks],
                                  "split": "validation = held-out TRAIN windows (grouped)"})
    return {"seed": k, "net": str(out.relative_to(PIPE.parent)), "sha256": _sha(out), "val_pinball": meta["val_pinball"]}


def cmd_forecast(tag: str) -> None:
    conf = _cfg(tag)
    workers = int(os.environ.get("WORKERS", "4"))
    MODELS.mkdir(parents=True, exist_ok=True)
    params = json.loads((OUT / "tune" / "baseline_params.json").read_text())["baseline_params"]
    extra = {"params": params}
    t0 = time.time()
    b1 = MODELS / f"bank_{tag}_r1.npz"
    build_bank(conf["behaviours"], extra, b1, workers)
    print(f"[ml4 {tag}] bank round 1 ready ({time.time() - t0:.0f}s)", flush=True)
    banks = [str(b1)]
    with ProcessPoolExecutor(min(workers, SEEDS)) as ex:
        r1 = list(ex.map(_train_seed, [(k, f"{tag}r1", conf, banks) for k in range(SEEDS)]))
    if conf.get("dagger", True):
        b2 = MODELS / f"bank_{tag}_r2.npz"
        build_bank(["rcabr"], {"net": r1[0]["net"], "settings": conf.get("dagger_settings", {})}, b2, workers)
        banks.append(str(b2))
        with ProcessPoolExecutor(min(workers, SEEDS)) as ex:
            r2 = list(ex.map(_train_seed, [(k, tag, conf, banks) for k in range(SEEDS)]))
    else:
        r2 = r1
    (MODELS / f"rc5_{tag}.json").write_text(json.dumps({"tag": tag, "conf": conf, "round1": r1, "seeds": r2,
                                                         "banks": {Path(b).name: _sha(Path(b)) for b in banks},
                                                         "seconds": round(time.time() - t0)}, indent=1))
    print(f"[ml4 {tag}] forecasters done ({time.time() - t0:.0f}s)", flush=True)


# ------------------------------------------------------------------------------------- objective
def comparators(confirmatory: bool = False) -> tuple[list[str], dict[str, Any]]:
    """The comparator set and baseline parameters: Phase 0 (no abandonment), or the confirmatory dev-select run
    (physics v4 + A1, Amendment P4-1 primary comparator with its add-back)."""
    if not confirmatory:
        res = json.loads((OUT / "p0" / "baselines.json").read_text())
        return res["comparator"]["near_best"], res["params"]
    from p4 import primary_comparator
    res = json.loads((OUT / "p0ab" / "baselines.json").read_text())
    return primary_comparator(res["comparator"]["pooled_qoe_lin"])["near_best"], res["params"]


def _score_job(job: tuple[int, dict[str, Any]]) -> dict[str, float]:
    import torch
    torch.set_num_threads(1)
    import puffer4
    from abr.config import Config
    from abr.eval.simulator import simulate
    from p4 import metrics4, sim_config
    pos, spec = job
    w = puffer4.load("train", [pos])[0]
    pol = rcabr(spec["net"], spec["settings"], "ml") if spec["kind"] == "ml" else _behaviour(spec["name"], pos, spec)
    return metrics4(simulate(pol, w, Config().ladder, sim_config(bool(spec.get("abandon", False)))))


def score_train(pos: list[int], spec: dict[str, Any], pool: Any) -> list[dict[str, float]]:
    """Metrics of one policy spec on the given TRAIN positions."""
    return list(pool.map(_score_job, [(p, spec) for p in pos], chunksize=4))


def objective(ml: list[dict[str, float]], base: dict[str, list[dict[str, float]]], names: list[str]
              ) -> tuple[float, dict[str, float]]:
    """Weakest capped clustered t over every claim component and comparator (larger is better)."""
    from abr.eval.clustered import replicate_means
    from p4 import QOE_NI_SHARE, STALL_METRICS, STARTUP_NI
    cl = [recording_of(n) for n in names]
    comps: dict[str, float] = {}
    for b, rows in base.items():
        def diff(k: str, rows: list[dict[str, float]] = rows) -> np.ndarray:
            return DIRECTION[k] * (np.array([m[k] for m in ml]) - np.array([r[k] for r in rows]))
        qb = abs(float(np.mean([r["qoe_lin"] for r in rows])))
        sb = float(np.mean([r["startup_s"] for r in rows]))
        items = [("qoe_lin", diff("qoe_lin"), -QOE_NI_SHARE * qb)] + [(k, diff(k), 0.0) for k in STALL_METRICS] + \
            [("startup_s", diff("startup_s"), -max(STARTUP_NI[0] * sb, STARTUP_NI[1]))]
        for k, d, bound in items:
            se = float(np.std(replicate_means(d, cl, n_boot=400, seed=7)))
            t = (float(d.mean()) - bound) / max(se, 1e-9)
            comps[f"{b}:{k}"] = min(t, T_CAP)
    return min(comps.values()), comps


# ------------------------------------------------------------------------------------------ tune
def _settings_from(v: np.ndarray, names: list[str]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for x, n in zip(v, names, strict=True):
        lo, hi, integer = SPACE[n]
        x = min(max(float(x), lo), hi)
        out[n] = int(round(x)) if integer else x
    return out


def _base_rows(names: list[str], params: dict[str, Any], pos: list[int], pool: Any, cache: Path
               ) -> dict[str, list[dict[str, float]]]:
    if cache.exists():
        return json.loads(cache.read_text())
    rows = {b: score_train(pos, {"kind": "base", "name": b, "params": params}, pool) for b in names}
    cache.write_text(json.dumps(rows))
    return rows


def cmd_tune(tag: str) -> None:
    conf = _cfg(tag)
    net = json.loads((MODELS / f"rc5_{conf['forecaster']}.json").read_text())["seeds"][0]["net"]
    names, params = comparators()
    pos = list(TUNE)
    import puffer4
    wnames = [str(x) for x in np.load(puffer4.CACHE / "windows4_train.npz")["names"][pos]]
    dims = list(SPACE)
    out = OUT / "tune_ml" / tag
    out.mkdir(parents=True, exist_ok=True)
    state_p = out / "state.json"
    st = json.loads(state_p.read_text()) if state_p.exists() else {
        "mean": [0.03, 0.5, 5, 0.1, 2.0, 7.0], "sd": [0.03, 0.4, 1.0, 0.3, 5.0, 4.0], "gen": 0, "history": []}
    rng = np.random.default_rng(conf.get("cem_seed", 0))
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4"))) as pool:
        base = _base_rows(names, params, pos, pool, out / "base_rows.json")
        while st["gen"] < conf.get("generations", 6):
            g = st["gen"]
            rng = np.random.default_rng([conf.get("cem_seed", 0), g])
            pop = [np.array(st["mean"])] + [rng.normal(st["mean"], st["sd"]) for _ in range(conf.get("population", 8) - 1)]
            scored = []
            for v in pop:
                s = _settings_from(v, dims)
                ml = score_train(pos, {"kind": "ml", "net": net, "settings": s}, pool)
                obj, comps = objective(ml, base, wnames)
                scored.append((obj, s, v.tolist()))
                st["history"].append({"gen": g, "settings": s, "objective": round(obj, 4),
                                      "weakest": min(comps, key=comps.get)})
                print(f"[ml4 tune {tag}] gen {g} obj {obj:+.3f} weakest {min(comps, key=comps.get)} {s}", flush=True)
            scored.sort(key=lambda x: -x[0])
            elite = np.array([x[2] for x in scored[:max(2, len(scored) // 4)]])
            st["mean"], st["sd"] = elite.mean(0).tolist(), np.maximum(elite.std(0), 1e-3 * np.abs(elite.mean(0)) + 1e-4).tolist()
            st["gen"] = g + 1
            st["best"] = max([st.get("best") or {"objective": -1e9}] + [{"objective": x[0], "settings": x[1]} for x in scored],
                             key=lambda d: d["objective"])
            state_p.write_text(json.dumps(st, indent=1))
    print(json.dumps(st["best"], indent=1))


# ---------------------------------------------------------------------------------------- ablate
def cmd_ablate(tag: str) -> None:
    """Each setting reverted to its neutral value (NEUTRAL), scored on ABLATE (held out from BANK and TUNE).

    Rule, fixed before any ablation result (PHASE2_ABLATION.md): a setting EARNS ITS PLACE if reverting it lowers
    the objective (the weakest capped clustered t over all claim components and comparators) by at least
    KEEP_MARGIN = 0.5, half a bootstrap standard error of that component. A setting that does not is set to its
    neutral value in the candidate. alpha is the risk-control target and has no neutral value; the risk control
    as a whole is ablated through eta (a vanishing step freezes the level at Z0).
    """
    conf = _cfg(tag)
    net = json.loads((MODELS / f"rc5_{conf['forecaster']}.json").read_text())["seeds"][0]["net"]
    best = json.loads((OUT / "tune_ml" / conf["tuned"] / "state.json").read_text())["best"]["settings"]
    names, params = comparators()
    pos = list(ABLATE)
    import puffer4
    wnames = [str(x) for x in np.load(puffer4.CACHE / "windows4_train.npz")["names"][pos]]
    out = OUT / "ablate" / tag
    out.mkdir(parents=True, exist_ok=True)
    res: dict[str, Any] = {"tuned": best, "variants": {}}
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4"))) as pool:
        base = _base_rows(names, params, pos, pool, out / "base_rows.json")
        full_rows = score_train(pos, {"kind": "ml", "net": net, "settings": best}, pool)
        full, full_c = objective(full_rows, base, wnames)
        res["full"] = {"objective": round(full, 4), "components": {k: round(v, 3) for k, v in full_c.items()}}
        for k in SPACE:
            if k == "alpha":
                continue
            s = {**best, k: NEUTRAL[k]}
            rows = score_train(pos, {"kind": "ml", "net": net, "settings": s}, pool)
            obj, comps = objective(rows, base, wnames)
            res["variants"][k] = {"settings": s, "objective": round(obj, 4), "earns_place": bool(full - obj >= KEEP_MARGIN),
                                  "components": {c: round(v, 3) for c, v in comps.items()},
                                  "mean_component_drop": round(float(np.mean([full_c[c] - comps[c] for c in comps])), 4)}
            print(f"[ml4 ablate {tag}] without {k}: {obj:+.3f} (full {full:+.3f})", flush=True)
    (out / "ablation.json").write_text(json.dumps(res, indent=1))


# ---------------------------------------------------------------------------------------- compare
def cmd_compare(tag: str) -> None:
    """Loop iterations: named setting variants on a TRAIN slice under the confirmatory physics and comparators.

    Config: {"forecaster", "slice": "tune"|"ablate", "variants": {name: settings}, "reference": name}. Output:
    every variant's objective (weakest uncapped t) and components, p4_runs/compare/<tag>/compare.json.
    """
    conf = _cfg(tag)
    net = json.loads((MODELS / f"rc5_{conf['forecaster']}.json").read_text())["seeds"][0]["net"]
    names, params = comparators(confirmatory=True)
    pos = list({"tune": TUNE, "ablate": ABLATE}[conf["slice"]])
    import puffer4
    wnames = [str(x) for x in np.load(puffer4.CACHE / "windows4_train.npz")["names"][pos]]
    out = OUT / "compare" / tag
    out.mkdir(parents=True, exist_ok=True)
    res: dict[str, Any] = {"comparators": names, "slice": conf["slice"], "variants": {}}
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4"))) as pool:
        cache = out / "base_rows.json"
        if cache.exists():
            base = json.loads(cache.read_text())
        else:
            base = {b: score_train(pos, {"kind": "base", "name": b, "params": params, "abandon": True}, pool)
                    for b in names}
            cache.write_text(json.dumps(base))
        for v, settings in conf["variants"].items():
            rows = score_train(pos, {"kind": "ml", "net": net, "settings": settings, "abandon": True}, pool)
            obj, comps = objective(rows, base, wnames)
            res["variants"][v] = {"settings": settings, "objective": round(obj, 4),
                                  "components": {c: round(x, 3) for c, x in comps.items()},
                                  "means": {k: round(float(np.mean([m[k] for m in rows])), 4)
                                            for k in ("qoe_lin", "rebuffer_s", "stalled", "startup_s")}}
            print(f"[ml4 compare {tag}] {v}: objective {obj:+.3f} weakest {min(comps, key=comps.get)}", flush=True)
    (out / "compare.json").write_text(json.dumps(res, indent=1))


# ---------------------------------------------------------------------------- candidate + score
def cmd_candidate(tag: str) -> None:
    conf = _cfg(tag)
    fc = json.loads((MODELS / f"rc5_{conf['forecaster']}.json").read_text())
    cand = {"name": tag, "settings": conf["settings"], "forecaster": conf["forecaster"],
            "seeds": [{"net": s["net"], "sha256": _sha(PIPE.parent / s["net"])} for s in fc["seeds"]],
            "description": conf.get("description", "")}
    CANDS.mkdir(parents=True, exist_ok=True)
    (CANDS / f"{tag}.json").write_text(json.dumps(cand, indent=1))
    print(json.dumps(cand, indent=1))


def verify_candidate4(cand: dict[str, Any]) -> None:
    for s in cand["seeds"]:
        if _sha(PIPE.parent / s["net"]) != s["sha256"]:
            raise SystemExit(f"checkpoint {s['net']} does not match its declared sha256")


def cmd_score(tag: str, abandon: bool = False) -> None:
    from p4 import _dev_select, run
    cand = json.loads((CANDS / f"{tag}.json").read_text())
    verify_candidate4(cand)
    out = OUT / (f"ml_{tag}_ab" if abandon else f"ml_{tag}") / "ml.jsonl"
    run(_dev_select(), {"kind": "ml", "candidate": cand}, out, abandon)
    print(f"[ml4] scored {tag} on dev-select (abandon={abandon}) -> {out}", flush=True)


def main() -> None:
    cmd, tag = sys.argv[1], sys.argv[2]
    if cmd == "score":
        cmd_score(tag, "--abandon" in sys.argv)
        return
    {"forecast": cmd_forecast, "tune": cmd_tune, "ablate": cmd_ablate, "candidate": cmd_candidate,
     "compare": cmd_compare}[cmd](tag)


if __name__ == "__main__":
    main()
