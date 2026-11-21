#!/usr/bin/env python3
"""RC-ABR capacity forecasters for PREREG8 (Part B): PREREG6's recipe (capacity6 quantile MLP on features6 situations,
5 seeds, one DAgger round) with every rollout under rule A1 (audit finding A4).

    cd abr_v2 && python ../pipeline/forecast8.py <tag>         # reads pipeline/p8_cycles/<tag>.json

The cycle file: {"behaviours": {label: roster8 spec or {"kind": "random"}}, "hidden", "epochs", "bank_max", "grid",
"bank_ranges", "dagger": {"ranges", "settings"} or null, "train_workers", "features": "f6" (default), "f6ctx"
(features6 with the session context) or "f8" (``abr.policy.rcabr8.features8``: context and RTT history; its DAgger
round runs RC-ABR 8). The DAgger round rolls out the round-1
seed-0 forecaster inside RC-ABR 6 with "settings". Writes pipeline/p8_models/rc8_<tag>_s{0..4}.pt and rc8_<tag>.json.
TRAIN-select (train6 positions 8000..9999) is never in a bank.
"""
from __future__ import annotations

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

MODELS = PIPE / "p8_models"
CYCLES = PIPE / "p8_cycles"
FUTURE_S = 64
N_SEEDS = 5


def rollout_a1(policy: Any, trace: Any, ladder: Any, on_decision: Any) -> None:
    """``simulate``'s physics-v4 loop under rule A1, calling ``on_decision(ps, state)`` before every consulted decision."""
    from abr.config import Config
    from abr.eval.simulator import PlayerState, _sample_at, build_state, n_segments_for, player_step
    from abr.policy.lcb import ConformalLCB
    ps = PlayerState(lcb=ConformalLCB(Config().policy.step_delta))
    policy.reset()
    for k in range(n_segments_for(trace, ladder)):
        rung = 0
        if k:
            state = build_state(ps, _sample_at(trace, ps.t_s), 10, None, "v4", ladder)
            on_decision(ps, state)
            rung = max(0, min(ladder.n_rungs - 1, int(policy.decide(state))))
        player_step(ps, trace, ladder, rung, abandon=True)


def _behaviour(label: str, spec: dict[str, Any], window: int) -> Any:
    if spec["kind"] == "random":
        from ml4 import _behaviour as b4
        return b4("random", window, {})
    import roster8
    return roster8.build(spec)


def _bank_part(job: tuple[list[int], dict[str, Any], str]) -> dict[str, np.ndarray]:
    import torch
    torch.set_num_threads(1)
    import puffer6
    from abr.config import REAL_TIME_PLAYBACK, Config
    from abr.policy.rcabr6 import History, features6
    from abr.policy.rcabr8 import features8
    pos, behaviours, fset = job
    feat = {"f6": features6, "f6ctx": lambda *h: features6(*h, context=True), "f8": features8}[fset]
    lad = Config().ladder
    xs, fs, gs = [], [], []
    for p, tr in zip(pos, puffer6.load("train6", pos), strict=True):
        bw = np.asarray([s.bandwidth_kbps for s in tr.samples], dtype=np.float32)
        n = len(bw)
        for label, spec in behaviours.items():
            hist = History()

            def record(ps: Any, state: Any, hist: History = hist, bw: np.ndarray = bw, n: int = n, p: int = p) -> None:
                f, lvl = feat(*hist.observe(state))
                idx = np.arange(int(ps.t_s), int(ps.t_s) + FUTURE_S)
                idx = idx % n if REAL_TIME_PLAYBACK else np.minimum(idx, n - 1)
                xs.append(f)
                fs.append(bw[idx] / lvl)
                gs.append(p)

            rollout_a1(_behaviour(label, spec, p), tr, lad, record)
    return {"x": np.stack(xs), "fut": np.stack(fs).astype(np.float32), "group": np.asarray(gs, dtype=np.int64)}


def build_bank(behaviours: dict[str, Any], ranges: list[list[int]], path: Path, fset: str = "f6") -> None:
    if path.exists():
        return
    pos = [p for lo, hi in ranges for p in range(lo, hi)]
    if set(pos) & set(range(8000, 10000)):
        raise SystemExit("a forecaster bank may not contain TRAIN-select positions")
    workers = int(os.environ.get("WORKERS", "4"))
    parts = [pos[i::workers * 8] for i in range(workers * 8)]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_bank_part, [(p, behaviours, fset) for p in parts]))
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
    net, meta = train(x, fut, grp, seed=1000 + k, hidden=conf["hidden"], epochs=conf["epochs"],
                      log=lambda s: print(f"[forecast8 {tag} s{k}] {s}", flush=True),
                      grid=np.asarray(conf["grid"], dtype=np.float64))
    out = MODELS / f"rc8_{tag}_s{k}.pt"
    save(str(out), net, {**meta, "seed": 1000 + k, "banks": [Path(b).name for b in banks]})
    return {"seed": k, "net": str(out.relative_to(REPO)), "sha256": hashlib.sha256(out.read_bytes()).hexdigest(),
            "val_pinball": meta["val_pinball"]}


def main() -> None:
    tag = sys.argv[1]
    conf = json.loads((CYCLES / f"{tag}.json").read_text())
    MODELS.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    b1 = MODELS / f"bank8_{tag}_r1.npz"
    fset = conf.get("features", "f6")
    build_bank(conf["behaviours"], conf["bank_ranges"], b1, fset)
    print(f"[forecast8 {tag}] bank round 1 ready ({time.time() - t0:.0f}s)", flush=True)
    banks = [str(b1)]
    # TRAIN_WORKERS overrides the cycle's value (each training process holds a full copy of the banks)
    workers = int(os.environ.get("TRAIN_WORKERS", conf.get("train_workers", 2)))
    r1 = [MODELS / f"rc8_{tag}r1_s{k}.pt" for k in range(N_SEEDS)]
    if all(f.exists() for f in r1):                  # resume: round 1 already trained
        seeds = [{"seed": k, "net": str(f.relative_to(REPO)), "sha256": hashlib.sha256(f.read_bytes()).hexdigest()}
                 for k, f in enumerate(r1)]
    else:
        with ProcessPoolExecutor(workers) as ex:
            seeds = list(ex.map(_train_seed, [(k, f"{tag}r1", conf, banks) for k in range(N_SEEDS)]))
    if conf.get("dagger"):
        d = conf["dagger"]
        ml = {"kind": "ml8" if fset == "f8" else "ml6", "net_path": seeds[0]["net"], **d["settings"]}
        b2 = MODELS / f"bank8_{tag}_r2.npz"
        build_bank({"dagger": ml}, d["ranges"], b2, fset)
        banks.append(str(b2))
        with ProcessPoolExecutor(workers) as ex:
            seeds = list(ex.map(_train_seed, [(k, tag, conf, banks) for k in range(N_SEEDS)]))
    (MODELS / f"rc8_{tag}.json").write_text(json.dumps(
        {"tag": tag, "conf": conf, "seeds": seeds, "seconds": round(time.time() - t0),
         "banks": {Path(b).name: hashlib.sha256(Path(b).read_bytes()).hexdigest() for b in banks}}, indent=1))
    print(f"[forecast8 {tag}] done ({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
