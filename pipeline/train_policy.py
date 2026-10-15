#!/usr/bin/env python3
"""Train the learned policy network (abr.policy.mlp_policy) on Puffer TRAIN windows only (PREREG3).

    cd abr_v2 && python ../pipeline/train_policy.py <run.json>

run.json:
  {"tag": "nn1", "name": "P9_nn1",
   "forecaster_candidate": "pipeline/candidates/P6_pf3.json",   # its seed-k ensemble is the policy's forecaster
   "teacher_candidate": "pipeline/candidates/P6_pf3_tuned_t2.json",  # behaviour cloned in stage bc, or instead
   "teacher_baseline": "mpc",                                     # a tuned baseline as the imitation teacher
   "hidden": 32,
   "collect": {"offset": 8400, "windows": 1000},                   # TRAIN hash positions for imitation data
   "bc": {"epochs": 30, "lr": 0.003},
   "es": {"offset": 8000, "windows": 200, "generations": 60, "pairs": 8, "sigma": 0.02, "lr": 0.02,
          "aggregate": "mean", "tau": 0.5,                         # tune_controller.aggregate of the capped t
          "batch": 0, "val_offset": 0, "val_windows": 0, "val_every": 5},  # minibatch ES with a held-out
                                                                    #   validation set (see stage_es)
   "init_from": "pipeline/dev_runs/p3/policy/nn4/seed{k}",        # optional: start ES at that run's best theta
   "features": "parity",                                          # mlp_policy feature set ("full" when absent)
   "first_decision": "mpc",                                       # optional: delegate the pre-measurement decision
   "seeds": 5}                                                    #   to the tuned MPC baseline's planner

Stages (each checkpointed under pipeline/dev_runs/p3/policy/<tag>/seed<k>/, so a rerun resumes; the live ES
state es_state.json stays local, and a periodic snapshot es_checkpoint.json is what gets committed):
1. collect: the teacher controller runs on the imitation windows; at every decision the policy's own
   features and the teacher's rung are recorded.
2. bc: feature normalisation is fitted, then the network is trained to imitate the teacher (cross-entropy).
3. es: evolution strategies (antithetic Gaussian perturbations, rank-normalised fitness, Adam) maximise
   tune_controller.objective, the PREREG3 goal set against the tuned best baseline, on the ES windows.
Each seed k uses forecaster ensemble k and its own random streams. Output: pipeline/candidates/<name>.json
(spec kind "mlp", one trained network per seed). No dev or test window is read.
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

from common import PIPE, baseline_roster, load_json
from metrics3 import metrics14
from tune_controller import BEST_BASELINE, objective

OUT = PIPE / "dev_runs" / "p3" / "policy"
_W: dict[str, Any] = {}


# ----------------------------------------------------------------------------------------------- workers

def _init(ctx: dict[str, Any], wins: list[Any]) -> None:
    import torch
    torch.set_num_threads(1)
    _W.update(ctx)
    _W["wins"] = wins


def _predictor() -> Any:
    if "pred" not in _W:
        import scripts_real10_v2 as V2
        _W["pred"] = V2._predictor({"net": _W["net"], "use_rtt": False})
    return _W["pred"]


def _policy(theta: np.ndarray, shape: list[int], mean: Any, scale: Any) -> Any:
    """The deployed policy for these weights: built by mlp_policy.from_spec from the same spec fields the
    candidate file will carry, so training, scoring and deployment construct it identically."""
    from abr.config import Config
    from abr.policy.mlp_policy import from_spec
    spec = {"shape": shape, "theta": theta, "mean": mean, "scale": scale, "features": _W.get("features", "full"),
            "first_decision": _W.get("first_decision")}
    return from_spec("ml", spec, _predictor(), Config().ladder)


def _collect_one(i: int) -> tuple[np.ndarray, np.ndarray]:
    """Teacher on window i; returns (features, teacher rungs) of every decision the network would make."""
    import scripts_real10_v4 as V4
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    from abr.policy.mlp_policy import MLPShape, feature_dim
    cfg = Config()
    teacher = (baseline_roster(_W["baseline_params"])[_W["teacher_baseline"]] if _W.get("teacher_baseline")
               else V4.policy("teacher", _W["teacher_spec"]))
    d = feature_dim(cfg.ladder.n_rungs, _W.get("features", "full"))
    shape = [d, cfg.ladder.n_rungs]
    probe = _policy(np.zeros(MLPShape(tuple(shape)).n_params), shape, None, None)
    xs, ys = [], []

    class _Tap:
        name = "teacher"

        def reset(self) -> None:
            teacher.reset()
            probe.reset()

        def decide(self, state: Any) -> int:
            x = probe.observe(state)               # the deployed policy's own per-decision stepping
            r = teacher.decide(state)
            if x is not None:
                xs.append(x)
                ys.append(r)
            return r

    simulate(_Tap(), _W["wins"][i], cfg.ladder, SimConfig(policy=cfg.policy))
    return np.asarray(xs), np.asarray(ys)


def _eval_one(job: tuple[int, np.ndarray | None]) -> dict[str, float]:
    """Metrics of window i under policy weights theta (None: the best baseline)."""
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    i, theta = job
    cfg = Config()
    if theta is None:
        pol = baseline_roster(_W["baseline_params"])[BEST_BASELINE]
    else:
        pol = _policy(theta, _W["shape"], _W["mean"], _W["scale"])
    return metrics14(simulate(pol, _W["wins"][i], cfg.ladder, SimConfig(policy=cfg.policy)))


# ----------------------------------------------------------------------------------------------- stages

def stage_collect(ctx: dict[str, Any], wins: list[Any], out: Path, workers: int) -> tuple[np.ndarray, np.ndarray]:
    f = out / "bc_data.npz"
    if f.exists():
        z = np.load(f)
        return z["x"], z["y"]
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(ctx, wins)) as ex:
        parts = list(ex.map(_collect_one, range(len(wins)), chunksize=4))
    x = np.concatenate([p[0] for p in parts if len(p[0])])
    y = np.concatenate([p[1] for p in parts if len(p[1])])
    np.savez_compressed(f, x=x, y=y)
    print(f"[policy] collect: {len(x)} decisions from {len(wins)} windows", flush=True)
    return x, y


def stage_bc(x: np.ndarray, y: np.ndarray, shape: tuple[int, ...], conf: dict[str, Any], seed: int,
             out: Path) -> dict[str, Any]:
    f = out / "bc.json"
    if f.exists():
        return json.loads(f.read_text())
    import torch
    from abr.policy.mlp_policy import MLPShape
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    mean, scale = x.mean(0), x.std(0) + 1e-3
    xn = (x - mean) / scale
    idx = rng.permutation(len(xn))
    cut = int(0.9 * len(idx))
    tr, va = idx[:cut], idx[cut:]
    layers: list[Any] = []
    for a, b in zip(shape[:-1], shape[1:]):
        layers += [torch.nn.Linear(a, b), torch.nn.Tanh()]
    net = torch.nn.Sequential(*layers[:-1])
    opt = torch.optim.Adam(net.parameters(), lr=float(conf.get("lr", 3e-3)))
    xt, yt = torch.as_tensor(xn, dtype=torch.float32), torch.as_tensor(y, dtype=torch.long)
    for ep in range(int(conf.get("epochs", 30))):
        perm = torch.as_tensor(rng.permutation(tr))
        for k in range(0, len(perm), 512):
            b = perm[k:k + 512]
            loss = torch.nn.functional.cross_entropy(net(xt[b]), yt[b])
            opt.zero_grad()
            loss.backward()  # type: ignore[no-untyped-call]
            opt.step()
    with torch.no_grad():
        acc = float((net(xt[va]).argmax(1) == yt[va]).float().mean())
    theta = np.concatenate([p.detach().numpy().T.ravel() if p.ndim == 2 else p.detach().numpy()
                            for m in net if isinstance(m, torch.nn.Linear) for p in (m.weight, m.bias)])
    assert theta.shape == (MLPShape(shape).n_params,)
    res = {"theta": theta.tolist(), "mean": mean.tolist(), "scale": scale.tolist(), "val_accuracy": acc}
    f.write_text(json.dumps(res))
    print(f"[policy] bc: imitation accuracy {acc:.3f} on held-out decisions", flush=True)
    return res


class ES:
    """Antithetic evolution strategies with rank-normalised fitness and an Adam step (state is JSON-able)."""

    def __init__(self, theta: np.ndarray, sigma: float, lr: float, seed: int) -> None:
        self.theta, self.sigma, self.lr = np.asarray(theta, dtype=np.float64), sigma, lr
        self.m, self.v, self.t = np.zeros_like(self.theta), np.zeros_like(self.theta), 0
        self.rng = np.random.default_rng(seed)
        self.history: list[dict[str, Any]] = []

    def ask(self, pairs: int) -> np.ndarray:
        return self.rng.standard_normal((pairs, self.theta.size))

    def tell(self, eps: np.ndarray, f_plus: np.ndarray, f_minus: np.ndarray) -> None:
        f = np.concatenate([f_plus, f_minus])
        ranks = np.empty(len(f))
        ranks[np.argsort(f)] = np.arange(len(f))
        u = ranks / (len(f) - 1) - 0.5                          # centred ranks in [-0.5, 0.5]
        n = len(eps)
        grad = (eps * (u[:n] - u[n:])[:, None]).sum(0) / (2 * n * self.sigma)
        self.t += 1
        self.m = 0.9 * self.m + 0.1 * grad
        self.v = 0.999 * self.v + 0.001 * grad ** 2
        mh, vh = self.m / (1 - 0.9 ** self.t), self.v / (1 - 0.999 ** self.t)
        self.theta = self.theta + self.lr * mh / (np.sqrt(vh) + 1e-8)

    def state(self) -> dict[str, Any]:
        return {"theta": self.theta.tolist(), "m": self.m.tolist(), "v": self.v.tolist(), "t": self.t,
                "rng": self.rng.bit_generator.state, "history": self.history}

    def load(self, st: dict[str, Any]) -> None:
        self.theta, self.m, self.v = np.array(st["theta"]), np.array(st["m"]), np.array(st["v"])
        self.t, self.history = st["t"], st["history"]
        self.rng.bit_generator.state = st["rng"]


def load_es_state(out: Path) -> dict[str, Any] | None:
    """The newest readable ES state of a seed directory: the live es_state.json, else the committed snapshot
    es_checkpoint.json (what a fresh clone has), else None. An unreadable file is skipped with a warning."""
    for name in ("es_state.json", "es_checkpoint.json"):
        f = out / name
        if f.exists():
            try:
                return json.loads(f.read_text())
            except ValueError:
                print(f"[policy] warning: {f} is unreadable, trying the next state file", flush=True)
    return None


def write_atomic(path: Path, text: str) -> None:
    """Write via a temporary file and an atomic rename, so a reader never sees a partial file."""
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def init_from(src: Path, shape: tuple[int, ...]) -> dict[str, Any]:
    """A start for ES from another run's seed directory: its feature normalisation (bc.json) and the best
    ES centre of its history (or its imitation weights when it has no ES state)."""
    from abr.policy.mlp_policy import MLPShape
    bc = json.loads((src / "bc.json").read_text())
    st = load_es_state(src)
    if st is not None and st["es"]["history"]:
        best = max(st["es"]["history"], key=lambda h: h["centre"])
        bc = {**bc, "theta": best["theta"], "init": {"from": str(src.relative_to(PIPE.parent)),
                                                     "generation": best["generation"], "centre": best["centre"]}}
    if len(bc["theta"]) != MLPShape(shape).n_params:
        raise SystemExit(f"{src}: network size differs from shape {shape}")
    return bc


def stage_es(ctx: dict[str, Any], wins: list[Any], bc: dict[str, Any], conf: dict[str, Any], seed: int, out: Path,
             workers: int, val: list[Any] | None = None) -> dict[str, Any]:
    """Evolution strategies on the goal objective vs the best baseline.

    Fixed mode (conf "batch" absent or 0): every generation scores on all of `wins`, and the result is the
    generation with the best centre score. Minibatch mode (conf "batch" > 0): `wins` is a pool, each generation
    draws a fresh batch from it (one seeded draw per generation, the same windows for every perturbation), and
    every "val_every" generations the centre is scored on the held-out `val` windows; the result is the
    generation with the best validation score, so the choice is not fitted to the windows ES trained on.
    """
    f = out / "es_state.json"
    es = ES(np.asarray(bc["theta"]), float(conf.get("sigma", 0.02)), float(conf.get("lr", 0.02)), seed)
    base_rows = None
    st = load_es_state(out)
    if st is not None:
        es.load(st["es"])
        base_rows = st["baseline_rows"]
    ctx = {**ctx, "mean": bc["mean"], "scale": bc["scale"]}
    val = val or []
    allw = list(wins) + list(val)
    n_pool = len(wins)
    vidx = list(range(n_pool, len(allw)))
    batch = int(conf.get("batch", 0))
    val_every = int(conf.get("val_every", 5))

    def run(pool: Any, thetas: list[np.ndarray | None], idx: list[int]) -> list[list[dict]]:
        jobs = [(i, th) for th in thetas for i in idx]
        res = list(pool.map(_eval_one, jobs, chunksize=4))
        return [res[k * len(idx):(k + 1) * len(idx)] for k in range(len(thetas))]

    with ProcessPoolExecutor(workers, initializer=_init, initargs=(ctx, allw)) as pool:
        if base_rows is None:
            base_rows = run(pool, [None], list(range(len(allw))))[0]
        gens, pairs = int(conf.get("generations", 60)), int(conf.get("pairs", 8))
        agg, tau = conf.get("aggregate", "mean"), float(conf.get("tau", 0.5))
        while len(es.history) < gens:
            g = len(es.history)
            idx = (sorted(np.random.default_rng([seed, g]).choice(n_pool, size=batch, replace=False).tolist())
                   if 0 < batch < n_pool else list(range(n_pool)))
            eps = es.ask(pairs)
            thetas = [es.theta.copy()] + [es.theta + es.sigma * e for e in eps] + [es.theta - es.sigma * e for e in eps]
            rows = run(pool, thetas, idx)
            base = [base_rows[i] for i in idx]
            score = [objective(r, base, agg, tau)[0] for r in rows]
            centre, fp, fm = score[0], np.array(score[1:1 + pairs]), np.array(score[1 + pairs:])
            h = {"generation": g, "centre": centre, "best_perturbed": float(max(score[1:])), "theta": es.theta.tolist()}
            if vidx and (g % val_every == val_every - 1 or g == gens - 1):
                h["val"] = objective(run(pool, [es.theta.copy()], vidx)[0], [base_rows[i] for i in vidx], agg, tau)[0]
            es.history.append(h)
            es.tell(eps, fp, fm)
            write_atomic(f, json.dumps({"es": es.state(), "baseline_rows": base_rows}))
            print(f"[policy] es generation {g + 1}/{gens}: centre {centre:+.3f} best perturbed "
                  f"{max(score[1:]):+.3f}" + (f" validation {h['val']:+.3f}" if "val" in h else ""), flush=True)
    key = "val" if any("val" in h for h in es.history) else "centre"
    best = max((h for h in es.history if key in h), key=lambda h: h[key])
    return {"theta": best["theta"], "score": best[key], "generation": best["generation"], "selected_by": key}


# ----------------------------------------------------------------------------------------------- main

def main() -> None:
    conf = load_json(sys.argv[1])
    workers = int(os.environ.get("WORKERS", str(os.cpu_count() or 2)))
    from abr.config import Config
    from abr.policy.mlp_policy import MLPShape, feature_dim
    from puffer_train import load_sample
    from common import MU
    lad = Config().ladder
    fset = conf.get("features", "full")
    shape = (feature_dim(lad.n_rungs, fset), int(conf.get("hidden", 32)), lad.n_rungs)
    fc = load_json(PIPE.parent / conf["forecaster_candidate"])
    tb = conf.get("teacher_baseline")                     # e.g. "mpc": imitate a tuned baseline instead
    teacher = None if tb else load_json(PIPE.parent / conf["teacher_candidate"])
    teacher_name = f"tuned {tb}" if tb else teacher["name"]
    params = load_json(PIPE / "dev_runs" / "p3" / "tune" / "baseline_params.json")["baseline_params"]
    if conf.get("first_decision") not in (None, "mpc"):
        raise SystemExit(f"unknown first_decision {conf['first_decision']!r}")
    first = ({"rule": "mpc", "horizon": int(params["mpc"]["horizon"]), "mu": MU}
             if conf.get("first_decision") == "mpc" else None)
    cc, ec = conf["collect"], conf["es"]
    vo, vn = int(ec.get("val_offset", 0)), int(ec.get("val_windows", 0))
    need = max(cc["offset"] + cc["windows"], ec["offset"] + ec["windows"], vo + vn)
    sample = load_sample(need)
    w_bc, w_es = sample[cc["offset"]:cc["offset"] + cc["windows"]], sample[ec["offset"]:ec["offset"] + ec["windows"]]
    seeds = []
    for k in range(int(conf.get("seeds", 5))):
        out = OUT / conf["tag"] / f"seed{k}"
        out.mkdir(parents=True, exist_ok=True)
        net = fc["seeds"][k]["spec"]["net"]
        ctx = {"net": net, "teacher_spec": None if tb else teacher["seeds"][k]["spec"], "teacher_baseline": tb,
               "baseline_params": params, "shape": list(shape), "features": fset, "first_decision": first}
        if conf.get("init_from"):                         # continue from another run's best network
            bc = init_from(PIPE.parent / conf["init_from"].format(k=k), shape)
        else:
            x, y = stage_collect(ctx, w_bc, out, workers)
            bc = stage_bc(x, y, shape, conf.get("bc", {}), 1000 + k, out)
        res = stage_es(ctx, w_es, bc, ec, 2000 + k, out, workers, sample[vo:vo + vn] if vn else None)
        (out / "result.json").write_text(json.dumps({"score": res["score"], "generation": res["generation"],
                                                     "bc_val_accuracy": bc["val_accuracy"], "init": bc.get("init"),
                                                     "selected_by": res["selected_by"]},
                                                    indent=1))
        print(f"[policy] seed {k}: best ES {res['selected_by']} score {res['score']:+.3f} (generation {res['generation'] + 1})",
              flush=True)
        seeds.append({"forecaster_set": fc["seeds"][k]["forecaster_set"], "checkpoints": fc["seeds"][k]["checkpoints"],
                      "spec": {"kind": "mlp", "net": net, "use_rtt": False, "shape": list(shape),
                               "theta": res["theta"], "mean": bc["mean"], "scale": bc["scale"],
                               "features": fset, "first_decision": first}})
    cand = {"name": conf["name"],
            "description": (f"Learned policy network (abr.policy.mlp_policy, MLP {shape}) with forecaster ensembles of "
                            f"{fc['name']}: imitation of {teacher_name} on Puffer TRAIN positions {cc['offset']} to "
                            f"{cc['offset'] + cc['windows'] - 1}, then evolution strategies on the PREREG3 goal objective "
                            f"vs tuned {BEST_BASELINE} on TRAIN positions {ec['offset']} to {ec['offset'] + ec['windows'] - 1} "
                            f"(aggregate {ec.get('aggregate', 'mean')}"
                            f"{', ES started from ' + conf['init_from'] if conf.get('init_from') else ''}), "
                            f"feature set {fset}"
                            f"{', first decision by the MPC planner' if first else ''}. "
                            f"One network per seed. Run config: pipeline/cycles/{conf['tag']}.json."),
            "seeds": seeds, "baseline_params": fc["baseline_params"], "commit": "FILL_AT_COMMIT"}
    path = PIPE / "candidates" / f"{conf['name']}.json"
    path.write_text(json.dumps(cand, indent=1))
    print(f"[policy] candidate {path}", flush=True)


if __name__ == "__main__":
    main()
