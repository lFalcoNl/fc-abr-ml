#!/usr/bin/env python3
"""v13 RL agent and its fair control, warm-started from Pensieve v12 (V13_PHASE_DECLARATION.md).

AGENT   ("rl13"): the Pensieve network plus 19 extra scalar inputs: the trained forecaster's
        outlook (7 log-quantiles of the horizon's effective throughput, the same relative to the
        last goodput, 2 collapse hazards; trained on TRAIN traces only) and 3 link-speed signals
        (log last and log max measured goodput over the top rung, and a session-start flag).
        The extra input weights start at ZERO, so update 0 is exactly Pensieve v12.
CONTROL ("ctrl13"): plain Pensieve v12 continued with the SAME data, schedule and budget.

Both: A2C (as training/pensieve_rl.py), lr 1e-4, entropy 0.05 (v12's floor), gamma 0.99, on a mix of
synthetic TRAIN sessions (10 environment types x train seeds x 5 randomized variants, sampled with
probability P_SYN) and the real expanded_norway TRAIN windows. Selection: greedy QoE on the
DEVELOPMENT seeds 300..309 of the ten types (equal weight), every EVAL_EVERY updates.

Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src python scripts_train_rl_v13.py <rl13|ctrl13> <seed> <out_dir>
Env: UPDATES (20000), EVAL_EVERY (500), P_SYN (0.6), V13_FC (artifacts/v12_forecast)
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
import torch
from torch import nn

from abr.config import Config
from abr.data.real_traces import selected_train_val_suites
from abr.data.scenarios import build_suite, build_training_suite
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import (PlayerState, SimConfig, _index, build_state, n_segments_for,
                                player_step, simulate)
from abr.policy.lcb import ConformalLCB
from abr.policy.pensieve import PensieveNet, PensieveObs, PensievePolicy
from abr.training.pensieve_rl import load_pensieve

if os.environ.get("ABR_REAL_SPLIT") != "expanded_norway":
    sys.exit("set ABR_REAL_SPLIT=expanded_norway")
UPDATES = int(os.environ.get("UPDATES", "20000"))
EVAL_EVERY = int(os.environ.get("EVAL_EVERY", "500"))
P_SYN = float(os.environ.get("P_SYN", "0.6"))
N_EXTRA = 19
_FC: dict = {}


def extra_features(state, ladder) -> np.ndarray:
    """The v13 agent's 19 extra inputs (causal: measured goodput history only)."""
    if "fc" not in _FC:
        from abr.training import forecast as F
        d = Path(os.environ.get("V13_FC", "artifacts/v12_forecast"))
        _FC.update(F=F, fc=F.Forecaster.load(str(d / "forecaster.pt")),
                   hz=[F.Hazard.load(str(d / f"hazard_{f}.pt")) for f in (0.35, 0.5)])
    F = _FC["F"]
    x = F.features(state, ladder.bitrates_kbps)[None, :]
    q = np.log(_FC["fc"].quantiles_kbps(x)[0] / 1000.0)
    last = math.log(max(state.throughput_kbps, 1.0) / 1000.0)
    hz = [float(h.prob(x)[0]) for h in _FC["hz"]]
    hist = [h for h in (state.throughput_history_kbps or ()) if h > 0]
    top = ladder.bitrates_kbps[-1]
    speed = [math.log(max(hist[-1], 1.0) / top) if hist else 0.0,
             math.log(max(max(hist), 1.0) / top) if hist else 0.0,
             1.0 if len(hist) < 2 else 0.0]
    return np.concatenate([q / 3.0, (q - last) / 3.0, hz, np.asarray(speed) / 3.0]).astype(np.float32)


def make_policy(net, ladder, kind, name):
    fn = (lambda s: extra_features(s, ladder)) if kind == "rl13" else None
    return PensievePolicy(net, ladder, name=name, extra_fn=fn)


def warm_start(kind, ladder) -> PensieveNet:
    base, _ = load_pensieve("artifacts/v12_baselines/pensieve.pt")
    if kind == "ctrl13":
        return base.train()
    net = PensieveNet(ladder.n_rungs, n_extra=N_EXTRA)
    sd = base.state_dict()
    new = net.state_dict()
    for k, v in sd.items():
        if k == "fc_scalar.0.weight":
            w = torch.zeros_like(new[k])
            w[:, :3] = v                      # extra inputs start with zero weight: update 0 = v12
            new[k] = w
        else:
            new[k] = v
    net.load_state_dict(new)
    return net.train()


def episode(net, trace, ladder, kind, window, rng, mu=16.0):
    fn = (lambda s: extra_features(s, ladder)) if kind == "rl13" else None
    obs = PensieveObs(ladder, fn)
    ps = PlayerState(lcb=ConformalLCB(0.2))
    O, A, R = [], [], []
    prev = None
    for _ in range(n_segments_for(trace, ladder)):
        state = build_state(ps, trace.samples[_index(trace, ps.t_s)], window, None)
        t = obs.tensors(state)
        with torch.no_grad():
            p = torch.softmax(net(*t)[0], dim=1).squeeze(0).numpy().astype(np.float64)
        a = int(rng.choice(len(p), p=p / p.sum()))
        was = ps.playing
        st = player_step(ps, trace, ladder, a)
        obs.update_after_download(a, st.measured_tp_kbps)
        q = ladder.bitrates_kbps[a] / 1000.0
        wait = st.rebuffer_s + (st.download_time_s if not was else 0.0)
        R.append(q - mu * wait - (0.0 if prev is None else abs(q - prev)))
        prev = q
        O.append(t)
        A.append(a)
    return O, A, R


def dev_score(net, ladder, kind, dev, simc):
    net.eval()
    pol = make_policy(net, ladder, kind, kind)
    qs = [linear_qoe(simulate(pol, t, ladder, simc), 16.0).qoe for t in dev]
    net.train()
    return float(np.mean(qs))


def main() -> None:
    kind, seed, out = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3])
    assert kind in ("rl13", "ctrl13")
    out.mkdir(parents=True, exist_ok=True)
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    cfg = Config()
    ladder, simc, window = cfg.ladder, SimConfig(policy=cfg.policy), cfg.features.window
    syn = build_training_suite(cfg.seeds.train, variants=5, duration_s=240)
    real, _ = selected_train_val_suites(Path(".").resolve().parent)
    dev = build_suite(tuple(range(300, 310)), duration_s=240)
    net = warm_start(kind, ladder)
    opt = torch.optim.Adam(net.parameters(), lr=1e-4)
    log = open(out / f"{kind}_s{seed}.log", "a")

    def say(m):
        print(m, flush=True)
        log.write(m + "\n")
        log.flush()
    say(f"[{kind} s{seed}] syn={len(syn)} real={len(real)} dev={len(dev)} p_syn={P_SYN} updates={UPDATES}")
    best, hist, t0 = dev_score(net, ladder, kind, dev, simc), [], time.time()
    hist.append((0, best))
    torch.save(net.state_dict(), out / f"{kind}_s{seed}.pt")
    say(f"[{kind} s{seed}] update 0 dev_qoe={best:.3f}")
    for u in range(1, UPDATES + 1):
        BO, BA, BR = [], [], []
        for _ in range(4):
            tr = syn[int(rng.integers(len(syn)))] if rng.random() < P_SYN else real[int(rng.integers(len(real)))]
            O, A, R = episode(net, tr, ladder, kind, window, rng)
            ret, G = 0.0, [0.0] * len(R)
            for i in range(len(R) - 1, -1, -1):
                ret = R[i] + 0.99 * ret
                G[i] = ret
            BO += O
            BA += A
            BR += G
        tens = [torch.cat([o[i] for o in BO]) for i in range(4)]
        act = torch.tensor(BA)
        g = torch.tensor(BR, dtype=torch.float32)
        g = (g - g.mean()) / (g.std() + 1e-6)
        logits, value = net(*tens)
        lp = torch.log_softmax(logits, dim=1)
        adv = (g - value).detach()
        ent = -(lp.exp() * lp).sum(1).mean()
        loss = -(lp[torch.arange(len(act)), act] * adv).mean() + 0.5 * nn.functional.mse_loss(value, g) - 0.05 * ent
        opt.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(net.parameters(), 5.0)
        opt.step()
        if u % EVAL_EVERY == 0:
            s = dev_score(net, ladder, kind, dev, simc)
            hist.append((u, s))
            if s > best:
                best = s
                torch.save(net.state_dict(), out / f"{kind}_s{seed}.pt")
            say(f"[{kind} s{seed}] update {u} dev_qoe={s:.3f} best={best:.3f} entropy={float(ent):.3f} "
                f"({time.time() - t0:.0f}s)")
            (out / f"{kind}_s{seed}_history.json").write_text(json.dumps(hist))
    say(f"[{kind} s{seed}] done best={best:.3f}")


if __name__ == "__main__":
    main()
