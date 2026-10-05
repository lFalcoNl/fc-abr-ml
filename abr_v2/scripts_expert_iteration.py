#!/usr/bin/env python3
"""Expert iteration for the lookahead ML controller (HARD_SCENARIO_RULE.md).

The planner (learned channel model + rollouts of a base policy) is a better policy than its base. Its
decisions on hard-type TRAINING traces are distilled back into the base network (cross-entropy on the
planner's choices, from the base's own weights), and the planner then runs over the distilled network.
Only TRAINING traces are used; development seeds score the result, confirmation seeds are not touched.

Usage: PYTHONPATH=src python scripts_expert_iteration.py <base.pt> <bank.npz> '<planner cfg json>' <out.pt> [variants]
Env: WORKERS (2), EPOCHS (8), LR (1e-4), FIRST_VARIANT (use only training variants >= this;
     must be >= the bank's variant count)
"""
from __future__ import annotations

import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace

import numpy as np
import torch
from torch import nn

from abr.config import Config
from abr.data.scenarios import build_training_suite
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import CONFIRM_SEEDS, DEV_SEEDS, HARD_TYPES
from abr.policy.base import State
from abr.policy.lookahead import LookaheadConfig, LookaheadPolicy, WorldBank
from abr.policy.pensieve import PensieveObs, RttInputs
from abr.training.pensieve_rl import load_pensieve, save_pensieve

_G: dict = {}


class Recorder:
    """Drives a session with the planner while recording the base network's observation of each state."""

    def __init__(self, planner: LookaheadPolicy, ladder, n_extra: int) -> None:
        self.p = planner
        self.obs = PensieveObs(ladder, RttInputs() if n_extra == 2 else None)
        self.rows: list[tuple] = []
        self.pending: int | None = None

    @property
    def name(self) -> str:
        return "recorder"

    def reset(self) -> None:
        self.p.reset()
        self.obs.reset()
        self.pending = None

    def decide(self, state: State) -> int:
        if self.pending is not None and state.throughput_history_kbps:
            self.obs.update_after_download(self.pending, state.throughput_history_kbps[-1])
        x = [t.numpy()[0] for t in self.obs.tensors(state)]
        a = self.p.decide(state)
        self.rows.append((*x, a))
        self.pending = a
        return a


def _init(base, bank, lc):
    torch.set_num_threads(1)
    _G["net"] = load_pensieve(base)[0]
    _G["bank"] = WorldBank.load(bank)
    _G["lc"] = lc


def _run(tr):
    cfg = Config()
    rec = Recorder(LookaheadPolicy(_G["bank"], cfg.ladder, _G["lc"], base_net=_G["net"]), cfg.ladder,
                   _G["net"].n_extra)
    simulate(rec, tr, cfg.ladder, SimConfig(policy=cfg.policy))
    return rec.rows


def main() -> None:
    base, bank, ov, out = sys.argv[1], sys.argv[2], json.loads(sys.argv[3]), sys.argv[4]
    variants = int(sys.argv[5]) if len(sys.argv) > 5 else 40
    lc = replace(LookaheadConfig(), **ov)
    cfg = Config()
    forbidden = cfg.seeds.all_forbidden_for_training | frozenset(DEV_SEEDS) | frozenset(CONFIRM_SEEDS)
    train = [t for t in build_training_suite(cfg.seeds.train, variants=variants, duration_s=240,
                                             forbidden_seeds=forbidden) if t.name.split("~")[0] in HARD_TYPES]
    # The bank must not contain the futures of the traces the planner is labelled on (it would see its
    # own future among the neighbours): with a bank built from variants < V0, distil on variants >= V0.
    v0 = int(os.environ.get("FIRST_VARIANT", "0"))
    train = [t for t in train if (int(t.name.split("~v")[1]) if "~v" in t.name else 0) >= v0]
    t0 = time.time()
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "2")), initializer=_init,
                             initargs=(base, bank, lc)) as ex:
        rows = [r for rs in ex.map(_run, train, chunksize=4) for r in rs]
    print(f"[expert-it] {len(train)} traces -> {len(rows)} planner decisions ({time.time() - t0:.0f}s)", flush=True)
    tp, dl, sz, sc = (torch.as_tensor(np.stack([r[i] for r in rows]), dtype=torch.float32) for i in range(4))
    act = torch.as_tensor([r[4] for r in rows], dtype=torch.long)
    net, meta = load_pensieve(base)
    net.train()
    opt = torch.optim.Adam(net.parameters(), lr=float(os.environ.get("LR", "1e-4")))
    rng = np.random.default_rng(0)
    n = len(act)
    for ep in range(int(os.environ.get("EPOCHS", "8"))):
        perm = torch.as_tensor(rng.permutation(n))
        tot, acc = 0.0, 0.0
        for i in range(0, n, 512):
            bi = perm[i:i + 512]
            logits, _ = net(tp[bi], dl[bi], sz[bi], sc[bi])
            loss = nn.functional.cross_entropy(logits, act[bi])
            opt.zero_grad()
            loss.backward()
            opt.step()
            tot += float(loss) * len(bi)
            acc += float((logits.argmax(1) == act[bi]).float().sum())
        print(f"[expert-it] epoch {ep + 1} loss {tot / n:.4f} agreement {acc / n:.3f}", flush=True)
    meta = dict(meta, expert_iteration={"base": base, "bank": bank, "planner": ov, "decisions": n,
                                        "variants": variants})
    save_pensieve(out, net.eval().state_dict(), cfg.ladder.n_rungs, meta)
    print(f"[expert-it] -> {out} ({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
