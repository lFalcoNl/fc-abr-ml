#!/usr/bin/env python3
"""Train the arbiter (learned competitor switch, abr.training.arbiter) on TRAIN traces only and
score it on VALIDATION. No held-out or GPS-pool data is read.

Real data: ABR_REAL_SPLIT=expanded_norway (the "expanded" split contains the Irish 5G sessions,
which are the frozen GPS eval pool, so it must NOT be used). Synthetic: cfg.seeds.train / .val.

DAgger: round 0 rolls in with the oracle switch (the label itself), later rounds roll in with the
current arbiter; every visited state is labeled, data are aggregated, the arbiter is retrained.

Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_train_arbiter.py <out_dir>
Env: ROUNDS (3), HORIZON (5), TB (terminal buffer value, 0.1), WORKERS (6), LIMIT (0 = all traces)
"""
from __future__ import annotations

import json
import os
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import torch

from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.training import arbiter as A

if os.environ.get("ABR_REAL_SPLIT") != "expanded_norway":
    sys.exit("set ABR_REAL_SPLIT=expanded_norway (the 'expanded' split holds the GPS eval pool)")

HORIZON = int(os.environ.get("HORIZON", "5"))
TB = float(os.environ.get("TB", "0.1"))
_G: dict = {}


def _suites():
    cfg = Config()
    tr, va = selected_train_val_suites(Path(".").resolve().parent)
    lim = int(os.environ.get("LIMIT", "0"))
    train = build_suite(cfg.seeds.train, duration_s=240) + tr
    val = [("synthetic", t) for t in build_suite(cfg.seeds.val, duration_s=240)] + [("real", t) for t in va]
    return (train[:lim] if lim else train), val


def _init(net_bytes):
    torch.set_num_threads(1)
    cfg = Config()
    _G["cfg"] = cfg
    _G["train"], _G["val"] = _suites()
    _G["net"] = pickle.loads(net_bytes) if net_bytes else None


def _collect(i):
    cfg = _G["cfg"]
    trace = _G["train"][i]
    experts = A.build_experts(cfg)
    ro = A.Rollout(trace, cfg.ladder, SimConfig(policy=cfg.policy), experts)
    mu = cfg.eval.mu_primary
    xs, regs = [], []
    while not ro.done:
        st = ro.state()
        props = [e.decide(st) for e in ro.experts]
        vals = A.branch_values(ro, props, HORIZON, mu, TB)
        x = A.arbiter_input(st, props, cfg.ladder)
        xs.append(x)
        regs.append(vals.max() - vals)
        if _G["net"] is None:
            k = int(np.argmax(vals))
        else:
            with torch.no_grad():
                k = int(_G["net"](torch.from_numpy(x).unsqueeze(0)).argmax(dim=1).item())
        rung = props[k]
        ro.step(rung, mu)
        for e in ro.experts:
            A.told_played(e, rung)
    return np.stack(xs), np.stack(regs)


def _val(i):
    cfg = _G["cfg"]
    sub, trace = _G["val"][i]
    experts = A.build_experts(cfg)
    simc = SimConfig(policy=cfg.policy)
    out = {}
    pol = A.ArbiterPolicy(_G["net"], experts, cfg.ladder)
    s = simulate(pol, trace, cfg.ladder, simc)
    q = linear_qoe(s, cfg.eval.mu_primary)
    out["arbiter"] = (q.qoe, q.mean_bitrate_mbps, q.total_rebuffer_s)
    for k, name in enumerate(A.EXPERT_NAMES):
        q = linear_qoe(simulate(A.ArbiterPolicy(None, A.build_experts(cfg), cfg.ladder, fixed=k),
                                trace, cfg.ladder, simc), cfg.eval.mu_primary)
        out[name] = (q.qoe, q.mean_bitrate_mbps, q.total_rebuffer_s)
    return sub, out


def _pool(net, fn, n, workers):
    with ProcessPoolExecutor(workers, initializer=_init,
                             initargs=(pickle.dumps(net) if net is not None else b"",)) as ex:
        return list(ex.map(fn, range(n)))


def main() -> None:
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    rounds = int(os.environ.get("ROUNDS", "3"))
    workers = int(os.environ.get("WORKERS", "6"))
    train, val = _suites()
    log = open(out / "train.log", "a")

    def say(msg):
        print(msg, flush=True)
        log.write(msg + "\n")
        log.flush()
    say(f"[arbiter] experts={A.EXPERT_NAMES} horizon={HORIZON} tb={TB} train={len(train)} val={len(val)}")
    X, R, net, hist, start = None, None, None, [], 0
    if (out / "data.npz").exists() and (out / "history.json").exists():   # resume: more rounds
        d = np.load(out / "data.npz")
        X, R = d["x"], d["regret"]
        hist = json.loads((out / "history.json").read_text())
        start = hist[-1]["round"] + 1
        net = A.ArbiterNet(X.shape[1], len(A.EXPERT_NAMES))
        net.load_state_dict(torch.load(out / f"arbiter_r{start - 1}.pt"))
        net.eval()
        say(f"[arbiter] resume at round {start} with {len(X)} states")
    for rnd in range(start, start + rounds):
        t0 = time.time()
        res = _pool(net, _collect, len(train), workers)
        x = np.concatenate([r[0] for r in res])
        reg = np.concatenate([r[1] for r in res])
        X = x if X is None else np.concatenate([X, x])
        R = reg if R is None else np.concatenate([R, reg])
        rollin_regret = float(reg.min(axis=1).mean())
        net = A.train_arbiter(A.ArbiterData(X, R), len(A.EXPERT_NAMES), seed=rnd)
        vres = _pool(net, _val, len(val), workers)
        summ = {}
        for name in ("arbiter",) + A.EXPERT_NAMES:
            for sub in ("synthetic", "real"):
                summ[f"{name}_{sub}"] = float(np.mean([o[name][0] for s, o in vres if s == sub]))
            summ[f"{name}_all"] = float(np.mean([o[name][0] for s, o in vres]))
            summ[f"{name}_real_rebuf"] = float(np.mean([o[name][2] for s, o in vres if s == "real"]))
            summ[f"{name}_real_br"] = float(np.mean([o[name][1] for s, o in vres if s == "real"]))
        hist.append({"round": rnd, "states": int(len(X)), "summary": summ})
        torch.save(net.state_dict(), out / f"arbiter_r{rnd}.pt")
        best_exp = max(A.EXPERT_NAMES, key=lambda n: summ[f"{n}_all"])
        say(f"[arbiter] round {rnd}: states={len(X)} ({time.time() - t0:.0f}s) "
            f"VAL all={summ['arbiter_all']:.3f} real={summ['arbiter_real']:.3f} "
            f"synth={summ['arbiter_synthetic']:.3f} | best expert {best_exp} all={summ[best_exp + '_all']:.3f} "
            f"real={summ[best_exp + '_real']:.3f} | " + " ".join(
                f"{n}={summ[n + '_all']:.2f}/{summ[n + '_real']:.2f}" for n in A.EXPERT_NAMES))
        (out / "history.json").write_text(json.dumps(hist, indent=1))
        np.savez_compressed(out / "data.npz", x=X, regret=R)


if __name__ == "__main__":
    main()
