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
   "es": {"offset": 8000, "windows": 200, "generations": 60, "pairs": 8, "sigma": 0.02, "lr": 0.02},
   "seeds": 5}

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


def _collect_one(i: int) -> tuple[np.ndarray, np.ndarray]:
    """Teacher on window i; returns (features, teacher rungs) of every decision with a measurement."""
    import scripts_real10_v4 as V4
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    from abr.policy.mlp_policy import MLPShape, NeuralABRPolicy, feature_dim
    cfg = Config()
    teacher = (baseline_roster(_W["baseline_params"])[_W["teacher_baseline"]] if _W.get("teacher_baseline")
               else V4.policy("teacher", _W["teacher_spec"]))
    d = feature_dim(cfg.ladder.n_rungs)
    probe = NeuralABRPolicy("probe", np.zeros(MLPShape((d, cfg.ladder.n_rungs)).n_params),
                            MLPShape((d, cfg.ladder.n_rungs)), _predictor(), cfg.ladder)
    xs, ys = [], []

    class _Tap:
        name = "teacher"

        def reset(self) -> None:
            teacher.reset()
            probe.reset()

        def decide(self, state: Any) -> int:
            probe._rtts.append(state.rtt_ms)
            x = probe.features(state)
            probe._seg += 1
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
    from abr.policy.mlp_policy import MLPShape, NeuralABRPolicy
    i, theta = job
    cfg = Config()
    if theta is None:
        pol = baseline_roster(_W["baseline_params"])[BEST_BASELINE]
    else:
        pol = NeuralABRPolicy("ml", theta, MLPShape(tuple(_W["shape"])), _predictor(), cfg.ladder,
                              np.asarray(_W["mean"]), np.asarray(_W["scale"]))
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
    """The newest ES state of a seed directory: the live es_state.json, else the committed snapshot
    es_checkpoint.json (what a fresh clone has), else None."""
    for name in ("es_state.json", "es_checkpoint.json"):
        f = out / name
        if f.exists():
            return json.loads(f.read_text())
    return None


def stage_es(ctx: dict[str, Any], wins: list[Any], bc: dict[str, Any], conf: dict[str, Any], seed: int, out: Path,
             workers: int) -> dict[str, Any]:
    f = out / "es_state.json"
    es = ES(np.asarray(bc["theta"]), float(conf.get("sigma", 0.02)), float(conf.get("lr", 0.02)), seed)
    base_rows = None
    st = load_es_state(out)
    if st is not None:
        es.load(st["es"])
        base_rows = st["baseline_rows"]
    ctx = {**ctx, "mean": bc["mean"], "scale": bc["scale"]}
    n = len(wins)

    def run(pool: Any, thetas: list[np.ndarray | None]) -> list[list[dict]]:
        jobs = [(i, th) for th in thetas for i in range(n)]
        res = list(pool.map(_eval_one, jobs, chunksize=4))
        return [res[k * n:(k + 1) * n] for k in range(len(thetas))]

    with ProcessPoolExecutor(workers, initializer=_init, initargs=(ctx, wins)) as pool:
        if base_rows is None:
            base_rows = run(pool, [None])[0]
        gens, pairs = int(conf.get("generations", 60)), int(conf.get("pairs", 8))
        while len(es.history) < gens:
            eps = es.ask(pairs)
            thetas = [es.theta.copy()] + [es.theta + es.sigma * e for e in eps] + [es.theta - es.sigma * e for e in eps]
            rows = run(pool, thetas)
            score = [objective(r, base_rows)[0] for r in rows]
            centre, fp, fm = score[0], np.array(score[1:1 + pairs]), np.array(score[1 + pairs:])
            es.history.append({"generation": len(es.history), "centre": centre, "best_perturbed": float(max(score[1:])),
                               "theta": es.theta.tolist()})
            es.tell(eps, fp, fm)
            f.write_text(json.dumps({"es": es.state(), "baseline_rows": base_rows}))
            print(f"[policy] es generation {len(es.history)}/{gens}: centre {centre:+.3f} best perturbed "
                  f"{max(score[1:]):+.3f}", flush=True)
    best = max(es.history, key=lambda h: h["centre"])
    return {"theta": best["theta"], "score": best["centre"], "generation": best["generation"]}


# ----------------------------------------------------------------------------------------------- main

def main() -> None:
    conf = load_json(sys.argv[1])
    workers = int(os.environ.get("WORKERS", str(os.cpu_count() or 2)))
    from abr.config import Config
    from abr.policy.mlp_policy import MLPShape, feature_dim
    from puffer_train import load_sample
    lad = Config().ladder
    shape = (feature_dim(lad.n_rungs), int(conf.get("hidden", 32)), lad.n_rungs)
    fc = load_json(PIPE.parent / conf["forecaster_candidate"])
    tb = conf.get("teacher_baseline")                     # e.g. "mpc": imitate a tuned baseline instead
    teacher = None if tb else load_json(PIPE.parent / conf["teacher_candidate"])
    teacher_name = f"tuned {tb}" if tb else teacher["name"]
    params = load_json(PIPE / "dev_runs" / "p3" / "tune" / "baseline_params.json")["baseline_params"]
    cc, ec = conf["collect"], conf["es"]
    need = max(cc["offset"] + cc["windows"], ec["offset"] + ec["windows"])
    sample = load_sample(need)
    w_bc, w_es = sample[cc["offset"]:cc["offset"] + cc["windows"]], sample[ec["offset"]:ec["offset"] + ec["windows"]]
    seeds = []
    for k in range(int(conf.get("seeds", 5))):
        out = OUT / conf["tag"] / f"seed{k}"
        out.mkdir(parents=True, exist_ok=True)
        net = fc["seeds"][k]["spec"]["net"]
        ctx = {"net": net, "teacher_spec": None if tb else teacher["seeds"][k]["spec"], "teacher_baseline": tb,
               "baseline_params": params, "shape": list(shape)}
        x, y = stage_collect(ctx, w_bc, out, workers)
        bc = stage_bc(x, y, shape, conf.get("bc", {}), 1000 + k, out)
        res = stage_es(ctx, w_es, bc, ec, 2000 + k, out, workers)
        (out / "result.json").write_text(json.dumps({"score": res["score"], "generation": res["generation"],
                                                     "bc_val_accuracy": bc["val_accuracy"]}, indent=1))
        print(f"[policy] seed {k}: best ES centre score {res['score']:+.3f} (generation {res['generation'] + 1})",
              flush=True)
        seeds.append({"forecaster_set": fc["seeds"][k]["forecaster_set"], "checkpoints": fc["seeds"][k]["checkpoints"],
                      "spec": {"kind": "mlp", "net": net, "use_rtt": False, "shape": list(shape),
                               "theta": res["theta"], "mean": bc["mean"], "scale": bc["scale"]}})
    cand = {"name": conf["name"],
            "description": (f"Learned policy network (abr.policy.mlp_policy, MLP {shape}) with forecaster ensembles of "
                            f"{fc['name']}: imitation of {teacher_name} on Puffer TRAIN positions {cc['offset']} to "
                            f"{cc['offset'] + cc['windows'] - 1}, then evolution strategies on the PREREG3 goal objective "
                            f"vs tuned {BEST_BASELINE} on TRAIN positions {ec['offset']} to {ec['offset'] + ec['windows'] - 1}. "
                            f"One network per seed. Run config: pipeline/cycles/{conf['tag']}.json."),
            "seeds": seeds, "baseline_params": fc["baseline_params"], "commit": "FILL_AT_COMMIT"}
    path = PIPE / "candidates" / f"{conf['name']}.json"
    path.write_text(json.dumps(cand, indent=1))
    print(f"[policy] candidate {path}", flush=True)


if __name__ == "__main__":
    main()
