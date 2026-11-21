#!/usr/bin/env python3
"""PREREG6 development of RC-ABR 6 (pipeline/PREREG6_PLAN.md). Reads TRAIN, and later dev-select-6, never more.

    cd abr_v2 && python ../pipeline/ml6.py forecast <tag>            # bank on TRAIN 0..5999, 5 seeds, one DAgger round
    cd abr_v2 && python ../pipeline/ml6.py tune                      # comparator horizons on dev-select-6, frozen
    cd abr_v2 && python ../pipeline/ml6.py candidate <tag> --name <name> [settings, --comparators ...]
    cd abr_v2 && python ../pipeline/ml6.py evaluate <tag> [--split train|dev6] [--positions 8000:8600] [--risk-tau 0.1] [--horizon 5]
                                                          [--seeds 5]
    (tag "c2r" plays PREREG5's frozen RC-ABR 5 on the same windows, for attribution)

``forecast`` reads pipeline/p6_cycles/<tag>.json {behaviours, hidden, epochs, bank_max, dagger} and writes
pipeline/p6_models/rc6_<tag>_s{0..4}.pt plus rc6_<tag>.json (seeds, sha256, held-out pinball).
``evaluate`` plays the tag's seeds and the three comparators (PREREG5's frozen settings until PREREG6 re-tunes
them on dev-select-6) on TRAIN-select windows (hash positions 8000..9999). It writes
p6_runs/<tag>/<run>/{rows.jsonl, result.json} and prints the strict-dominance claim (QoE superior, five stall
metrics superior, startup non-inferior, against every comparator).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))

MODELS = PIPE / "p6_models"
RUNS = PIPE / "p6_runs"
CYCLES = PIPE / "p6_cycles"
BANK6 = range(0, 6000)
SELECT6 = range(8000, 10000)
N_SEEDS = 5
COMPARATORS = ("ttp_mpc", "mpc", "pensieve_puffer")
FUTURE_S = 64
_S: dict[str, Any] = {}


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _workers() -> int:
    return int(os.environ.get("WORKERS", "4"))


# ------------------------------------------------------------------------------------------- policies
def ml_policy(net_path: str, horizon: int = 5, risk_tau: float = 0.10, planner: str = "paths",
              persistence: float = 0.0, stall_weight: float = 16.0, ttp_mix: float = 0.0, ttp_net: str = "",
              name: str = "rcabr6") -> Any:
    from abr.config import Config
    from abr.policy.rcabr6 import N_CONTEXT, N_FEAT6, RCABR6, RCABR6Config
    from abr.training.capacity6 import as_forecaster, load
    net, _ = load(str(REPO / net_path))
    context = net.d_in == N_FEAT6 + N_CONTEXT          # the checkpoint's input width fixes its feature set
    cfg = RCABR6Config(horizon=horizon, risk_tau=risk_tau, planner=planner, persistence=persistence, context=context,
                       stall_weight=stall_weight, ttp_mix=ttp_mix)
    ttp = None
    if ttp_mix > 0:
        from abr.policy.ttp_mpc import load_ttp
        ttp = load_ttp(str(REPO / ttp_net))
    return RCABR6(as_forecaster(net), Config().ladder, cfg, name=name, grid=net.grid, ttp_nets=ttp)


FROZEN6 = RUNS / "comparators6.json"


def comparator_params(split: str) -> dict[str, Any]:
    """Comparator settings: re-tuned on dev-select-6 (``tune``) for dev6 and later splits, PREREG5's for TRAIN."""
    from ml5 import FROZEN
    if split != "train":
        if not FROZEN6.exists():
            raise SystemExit("comparators are not tuned on dev-select-6 yet: run ml6.py tune first")
        return json.loads(FROZEN6.read_text())["params"]
    return json.loads(FROZEN.read_text())["params"]


def comparator(name: str, params: dict[str, Any], point: dict[str, Any] | None = None) -> Any:
    """A comparator (TTP-MPC and MPC with the startup rule; Pensieve-Puffer unchanged) at ``params`` or ``point``.

    "ttp_mpc6" is TTP-MPC with its predictor retrained on the same TRAIN windows as the RC-ABR 6 forecaster
    (ttp6_train.py): same planner and startup rule.
    """
    from ml5 import comparator_policy
    if name == "ttp_mpc6":
        from abr.config import Config
        from abr.policy.ttp_mpc import TTPMPCPolicy, load_ttp
        from startup_fairness import StartupLowest
        h = int((point or params.get("ttp_mpc6", params["ttp_mpc"]))["horizon"])
        return StartupLowest(TTPMPCPolicy(Config().ladder, load_ttp(str(MODELS / "ttp6_s0.npz")), horizon=h,
                                          name="ttp_mpc6"))
    return comparator_policy(name, {name: point} if point is not None else params)


def reference(seed: int) -> Any:
    """Seed ``seed`` of PREREG5's frozen RC-ABR 5 (candidates5/c2r.json), for attribution on the same windows."""
    from ml5 import ml_policy as ml5_policy
    from ml5 import seed_spec
    return ml5_policy(seed_spec(json.loads((PIPE / "candidates5" / "c2r.json").read_text()), seed))


def behaviour(name: str, k: int, extra: dict[str, Any]) -> Any:
    if name == "rcabr6":
        return ml_policy(extra["net"], planner=extra.get("planner", "paths"), name="rcabr6_behaviour",
                         **extra.get("dagger_settings", {}))
    from ml4 import _behaviour
    return _behaviour(name, k, extra)


# ------------------------------------------------------------------------------------------ forecaster
def _bank_part(job: tuple[list[int], list[str], dict[str, Any]]) -> dict[str, np.ndarray]:
    import torch
    torch.set_num_threads(1)
    import puffer4
    from abr.config import REAL_TIME_PLAYBACK, Config
    from abr.policy.rcabr6 import History, features6
    from abr.training.rcabr_train import rollout_v4
    pos, names, extra = job
    context = bool(extra.get("context", False))
    if extra.get("split", "train") == "train6":
        import puffer6
        windows = puffer6.load("train6", pos)
    else:
        windows = puffer4.load("train", pos)
    lad = Config().ladder
    xs, fs, gs = [], [], []
    for p, tr in zip(pos, windows, strict=True):
        bw = np.asarray([s.bandwidth_kbps for s in tr.samples], dtype=np.float32)
        n = len(bw)
        for name in names:
            hist = History()

            def record(ps: Any, state: Any, hist: History = hist, bw: np.ndarray = bw, n: int = n, p: int = p) -> None:
                f, lvl = features6(*hist.observe(state), context=context)
                idx = np.arange(int(ps.t_s), int(ps.t_s) + FUTURE_S)
                idx = idx % n if REAL_TIME_PLAYBACK else np.minimum(idx, n - 1)
                xs.append(f)
                fs.append(bw[idx] / lvl)
                gs.append(p)

            rollout_v4(behaviour(name, p, extra), tr, lad, on_decision=record)
    return {"x": np.stack(xs), "fut": np.stack(fs).astype(np.float32), "group": np.asarray(gs, dtype=np.int64)}


def bank_positions(ranges: list[list[int]] | None) -> list[int]:
    """TRAIN positions of a bank (default BANK6); TRAIN-select (SELECT6) is never allowed in."""
    pos = list(BANK6) if ranges is None else [p for lo, hi in ranges for p in range(lo, hi)]
    if set(pos) & set(SELECT6):
        raise SystemExit("a forecaster bank may not contain TRAIN-select positions")
    return pos


def build_bank(names: list[str], extra: dict[str, Any], path: Path, ranges: list[list[int]] | None = None) -> None:
    if path.exists():
        return
    pos = bank_positions(ranges)
    parts = [pos[i::_workers() * 8] for i in range(_workers() * 8)]
    with ProcessPoolExecutor(_workers()) as ex:
        res = list(ex.map(_bank_part, [(p, names, extra) for p in parts]))
    np.savez(path, **{k: np.concatenate([r[k] for r in res]) for k in ("x", "fut", "group")})


def _train_seed(job: tuple[int, str, dict[str, Any], list[str]]) -> dict[str, Any]:
    import torch
    torch.set_num_threads(1)
    from abr.training.capacity6 import save, train
    k, tag, conf, banks = job
    zs = [np.load(b) for b in banks]
    x, fut, grp = (np.concatenate([z[key] for z in zs]) for key in ("x", "fut", "group"))
    rng = np.random.default_rng(1000 + k)
    if len(x) > conf["bank_max"]:
        keep = np.sort(rng.choice(len(x), size=conf["bank_max"], replace=False))
        x, fut, grp = x[keep], fut[keep], grp[keep]
    from abr.policy.rcabr6 import CUM_GRID_S
    grid = np.asarray(conf.get("grid", CUM_GRID_S), dtype=np.float64)
    net, meta = train(x, fut, grp, seed=1000 + k, hidden=conf["hidden"], epochs=conf["epochs"],
                      log=lambda s: print(f"[ml6 {tag} s{k}] {s}", flush=True), grid=grid)
    out = MODELS / f"rc6_{tag}_s{k}.pt"
    save(str(out), net, {**meta, "seed": 1000 + k, "banks": [Path(b).name for b in banks]})
    return {"seed": k, "net": str(out.relative_to(REPO)), "sha256": _sha(out), "val_pinball": meta["val_pinball"]}


def cmd_forecast(tag: str) -> None:
    conf = json.loads((CYCLES / f"{tag}.json").read_text())
    MODELS.mkdir(parents=True, exist_ok=True)
    params = json.loads((PIPE / "p4_runs" / "tune" / "baseline_params.json").read_text())["baseline_params"]
    t0 = time.time()
    b1 = MODELS / f"bank6_{tag}_r1.npz"
    ctx = bool(conf.get("context", False))
    split = conf.get("bank_split", "train")
    build_bank(conf["behaviours"], {"params": params, "context": ctx, "split": split}, b1, conf.get("bank_ranges"))
    print(f"[ml6 {tag}] bank round 1 ready ({time.time() - t0:.0f}s)", flush=True)
    banks = [str(b1)]
    train_workers = int(conf.get("train_workers", min(_workers(), N_SEEDS)))     # each loads the whole bank
    with ProcessPoolExecutor(train_workers) as ex:
        seeds = list(ex.map(_train_seed, [(k, f"{tag}r1", conf, banks) for k in range(N_SEEDS)]))
    if conf.get("dagger", True):
        b2 = MODELS / f"bank6_{tag}_r2.npz"
        build_bank(["rcabr6"], {"net": seeds[0]["net"], "context": ctx, "planner": conf.get("dagger_planner", "paths"),
                                "dagger_settings": conf.get("dagger_settings", {}), "split": split}, b2,
                   conf.get("dagger_ranges", conf.get("bank_ranges")))
        banks.append(str(b2))
        with ProcessPoolExecutor(train_workers) as ex:
            seeds = list(ex.map(_train_seed, [(k, tag, conf, banks) for k in range(N_SEEDS)]))
    (MODELS / f"rc6_{tag}.json").write_text(json.dumps(
        {"tag": tag, "conf": conf, "seeds": seeds, "banks": {Path(b).name: _sha(Path(b)) for b in banks},
         "seconds": round(time.time() - t0)}, indent=1))
    print(f"[ml6 {tag}] forecasters done ({time.time() - t0:.0f}s)", flush=True)


# ------------------------------------------------------------------------------------------ evaluation
def _init(split: str, positions: list[int], pols: dict[str, Any]) -> None:
    import torch
    torch.set_num_threads(1)
    if split == "train":
        import puffer4
        wins = puffer4.load("train", positions)
    else:
        import puffer6
        wins = puffer6.load(split, positions)
    _S.update(wins=wins, pols=pols, params=comparator_params(split) if any(
        isinstance(v, str) or (isinstance(v, dict) and "point" in v) for v in pols.values()) else {})


def _one(i: int) -> dict[str, Any]:
    from abr.config import Config
    from abr.eval.simulator import simulate
    from p4 import metrics4, sim_config
    w, cfg, sc = _S["wins"][i], Config(), sim_config(True)
    m = {}
    for name, spec in _S["pols"].items():
        if spec == "comparator":
            pol = comparator(name, _S["params"])
        elif isinstance(spec, dict) and "point" in spec:
            pol = comparator(spec["base"], _S["params"], spec["point"])
        elif isinstance(spec, int):
            pol = reference(spec)
        else:
            pol = ml_policy(**spec)
        m[name] = metrics4(simulate(pol, w, cfg.ladder, sc))
    return {"name": w.name, "m": m}


def play(split: str, positions: list[int], pols: dict[str, Any], path: Path) -> list[dict[str, Any]]:
    """Rows {"name", "m": {policy: metrics}} for every window, resumable from ``path``."""
    done: dict[int, Any] = {}
    if path.exists():
        done = {e["i"]: e["row"] for e in (json.loads(x) for x in path.read_text().splitlines() if x.strip())}
    todo = [i for i in range(len(positions)) if i not in done]
    if todo:
        path.parent.mkdir(parents=True, exist_ok=True)
        with ProcessPoolExecutor(_workers(), initializer=_init, initargs=(split, positions, pols)) as ex, \
                path.open("a") as fh:
            for i, r in zip(todo, ex.map(_one, todo, chunksize=4), strict=True):
                fh.write(json.dumps({"i": i, "row": r}) + "\n")
                done[i] = r
    return [done[i] for i in range(len(positions))]


def ttp_net_of(a: argparse.Namespace, seed: int) -> str:
    """The transmission-time network of ML seed ``seed``: "own" = the ML's own set (ml6_ttp.py), else a path."""
    return f"pipeline/p6_models/ml_ttp_s{seed + 1}.npz" if a.ttp_net == "own" else a.ttp_net


def cmd_evaluate(a: argparse.Namespace) -> None:
    from claim5 import claim5
    lo, hi = (int(x) for x in a.positions.split(":"))
    positions = list(range(lo, hi))
    allowed = {"train": SELECT6, "dev6": range(0, 1500)}[a.split]
    if not set(positions) <= set(allowed):
        raise SystemExit(f"evaluate on {a.split} reads only positions {allowed.start}..{allowed.stop - 1}")
    ph = hashlib.sha256(json.dumps(comparator_params(a.split), sort_keys=True).encode()).hexdigest()[:8]
    cache = RUNS / "comparators" / f"{a.split}_{lo}_{hi}.jsonl"           # PREREG5 settings (TRAIN-select)
    if a.split != "train":
        cache = RUNS / "comparators" / f"{a.split}_{lo}_{hi}_{ph}.jsonl"   # keyed by the re-tuned settings
    comps = a.comparators.split(",")
    if comps != list(COMPARATORS):
        cache = cache.with_name(cache.stem + "_" + "-".join(comps) + ".jsonl")
    base = play(a.split, positions, {c: "comparator" for c in comps}, cache)
    if a.tag == "c2r":                                   # PREREG5's frozen controller, for reference
        seeds = [{"seed": k} for k in range(a.seeds)]
        run = f"{a.split}_{lo}_{hi}"
        specs: dict[str, Any] = {f"ml_s{k}": k for k in range(a.seeds)}
    else:
        seeds = json.loads((MODELS / f"rc6_{a.tag}.json").read_text())["seeds"][:a.seeds]
        run = (f"{a.split}_{lo}_{hi}_h{a.horizon}_r{a.risk_tau}" + ("" if a.planner == "paths" else f"_{a.planner}")
               + (f"_p{a.persistence}" if a.persistence else "") + (f"_mu{a.stall_weight}" if a.stall_weight != 16 else "")
               + (f"_mix{a.ttp_mix}" if a.ttp_mix else ""))
        specs = {f"ml_s{s['seed']}": {"net_path": s["net"], "horizon": a.horizon, "risk_tau": a.risk_tau,
                                      "planner": a.planner, "persistence": a.persistence,
                                      "stall_weight": a.stall_weight, "ttp_mix": a.ttp_mix,
                                      "ttp_net": ttp_net_of(a, s["seed"])} for s in seeds}
        if a.ttp_mix and a.ttp_net == "own":
            run += "_own"
    ml = play(a.split, positions, specs, RUNS / a.tag / run / "rows.jsonl")
    rows = [{"name": b["name"], "m": {**b["m"], **m["m"]}} for b, m in zip(base, ml, strict=True)]
    res = claim5(rows, comps, {c: "superior" for c in comps}, seed=7600, n_seeds=len(seeds))
    (RUNS / a.tag / run / "result.json").write_text(json.dumps(res, indent=1))
    keys = ("qoe_lin", "rebuffer_s", "stalled", "longest_stall_s", "startup_s", "bitrate_mbps", "switches")
    unit = {k: np.mean([[r["m"][f"ml_s{s['seed']}"][k] for s in seeds] for r in rows]) for k in keys}
    print(f"{a.tag} {run}: n={len(rows)}  PASS={res['PASS']}  mean-only PASS={res['PASS_mean_only']}")
    print("  ML 5-seed mean   " + "  ".join(f"{k} {unit[k]:.4f}" for k in keys))
    for c in comps:
        print(f"  {c:16s} " + "  ".join(f"{k} {np.mean([r['m'][c][k] for r in rows]):.4f}" for k in keys))
    for c in comps:
        t = res["units"]["mean"][c]["tests"]
        print(f"  vs {c:16s} " + "  ".join(f"{k}:{v['mean_diff_good']:+.4f}{'' if v['pass'] else '(FAIL p=' + format(v['p'], '.3f') + ')'}"
                                           for k, v in t.items()))


def cmd_tune() -> None:
    """Tune the planning horizon of TTP-MPC, TTP-MPC (ttp6 predictor) and MPC, each with the startup rule, on
    dev-select-6 over the PREREG4/5 grid {5, 3, 8} by pooled linear QoE; freeze the result in comparators6.json."""
    from ml5 import FROZEN
    base = json.loads(FROZEN.read_text())["params"]
    positions = list(range(1500))
    pols = {f"{b}|h{h}": {"base": b, "point": {"horizon": h}} for b in ("ttp_mpc", "ttp_mpc6", "mpc") for h in (5, 3, 8)}
    FROZEN6.parent.mkdir(parents=True, exist_ok=True)
    if not FROZEN6.exists():                      # _init needs a params file; the grid points override it
        FROZEN6.write_text(json.dumps({"params": {**base, "ttp_mpc6": base["ttp_mpc"]}, "note": "placeholder"}))
    rows = play("dev6", positions, pols, RUNS / "tune6" / "rows.jsonl")
    pooled = {k: float(np.mean([r["m"][k]["qoe_lin"] for r in rows])) for k in pols}
    best = {b: max((k for k in pols if k.startswith(b + "|")), key=lambda k: pooled[k]) for b in ("ttp_mpc", "ttp_mpc6", "mpc")}
    params = {**base, **{b: pols[k]["point"] for b, k in best.items()}}
    FROZEN6.write_text(json.dumps({"params": params, "pooled_qoe_lin": pooled,
                                   "note": "TTP-MPC, TTP-MPC (ttp6) and MPC horizons tuned once on dev-select-6 "
                                           "(positions 0..1499) with the startup rule, by pooled linear QoE"}, indent=1))
    print(json.dumps({"chosen": {b: pols[k]["point"] for b, k in best.items()}, "pooled": pooled}, indent=1))


CANDS = PIPE / "candidates6"


def cmd_candidate(a: argparse.Namespace) -> None:
    """candidates6/<name>.json: the forecaster tag's 5 checkpoints (sha256), the controller settings, the comparators."""
    fc = json.loads((MODELS / f"rc6_{a.tag}.json").read_text())
    cand = {"name": a.name, "forecaster": a.tag,
            "settings": {"horizon": a.horizon, "risk_tau": a.risk_tau, "planner": a.planner,
                         "persistence": a.persistence, "stall_weight": a.stall_weight, "ttp_mix": a.ttp_mix},
            "comparators": a.comparators.split(","),
            "seeds": [{"net": s["net"], "sha256": _sha(REPO / s["net"]),
                       **({"ttp_net": ttp_net_of(a, s["seed"]), "ttp_sha256": _sha(REPO / ttp_net_of(a, s["seed"]))}
                          if a.ttp_mix else {})} for s in fc["seeds"]]}
    CANDS.mkdir(exist_ok=True)
    (CANDS / f"{a.name}.json").write_text(json.dumps(cand, indent=1))
    print(json.dumps(cand, indent=1))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["forecast", "evaluate", "tune", "candidate"])
    ap.add_argument("tag", nargs="?", default="")
    ap.add_argument("--split", choices=["train", "dev6"], default="train")
    ap.add_argument("--positions", default="8000:8600")
    ap.add_argument("--horizon", type=int, default=5)
    ap.add_argument("--risk-tau", type=float, default=0.10)
    ap.add_argument("--seeds", type=int, default=N_SEEDS)
    ap.add_argument("--planner", choices=["paths", "dp"], default="paths")
    ap.add_argument("--persistence", type=float, default=0.0)
    ap.add_argument("--stall-weight", type=float, default=16.0)
    ap.add_argument("--ttp-mix", type=float, default=0.0)
    ap.add_argument("--ttp-net", default="own", help='"own": ML seed k uses ml_ttp_s{k+1}.npz (ml6_ttp.py); or a path')
    ap.add_argument("--name", default="", help="candidate: the name of candidates6/<name>.json")
    ap.add_argument("--comparators", default=",".join(COMPARATORS),
                    help="comma-separated; ttp_mpc6 = TTP-MPC with the data-parity predictor (ttp6_train.py)")
    a = ap.parse_args()
    {"forecast": lambda: cmd_forecast(a.tag), "evaluate": lambda: cmd_evaluate(a), "tune": cmd_tune,
     "candidate": lambda: cmd_candidate(a)}[a.cmd]()


if __name__ == "__main__":
    main()
