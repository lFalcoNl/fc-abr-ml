#!/usr/bin/env python3
"""Train the TTP of TTP-MPC (simulator-faithful Fugu approximation) on Puffer TRAIN windows only.

AMENDMENT_FUGU.md: the first 2000 PREREG3 TRAIN windows in hash order (windows_train.npz is stored in that
order); positions 0..1699 train, 1700..1999 validate. Chunk records come from simulating three behaviour
policies (tuned plain MPC, BBA-0, uniformly random rung). For every decision k >= 1 and step i = 1..H_MAX the
example is (history features at k, nominal size of the chunk fetched at k+i-1) -> bin of that chunk's actual
transmission time. One MLP per step, cross-entropy, Adam, early stopping on validation cross-entropy. Seed 0.

    cd abr_v2 && python ../analysis_nistall/fugu_train.py            # writes analysis_nistall/fugu/ttp_s0.npz
"""
from __future__ import annotations

import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))
OUT = ROOT / "analysis_nistall" / "fugu"
N_WIN, N_TRAIN = 2000, 1700


class Recorder:
    """Wraps a behaviour policy and logs the TTP history features at each decision."""

    def __init__(self, inner, nominal, rng=None):
        self.inner, self.nominal, self.rng = inner, nominal, rng
        self.name = "rec"

    def reset(self):
        if hasattr(self.inner, "reset"):
            self.inner.reset()
        self.sizes, self.min_rtt, self.feats, self.prev_rtt = [], float("inf"), [], None

    def decide(self, state):
        from abr.policy.ttp_mpc import history_features
        rtt, self.prev_rtt = self.prev_rtt, state.rtt_ms        # last completed chunk's RTT, as TTPMPCPolicy
        if rtt is not None:
            self.min_rtt = min(self.min_rtt, rtt)
        hist = [x for x in state.throughput_history_kbps if x > 0]
        self.feats.append(history_features(hist, self.sizes, rtt, self.min_rtt)
                          if hist and self.sizes and rtt is not None else None)
        r = int(self.rng.integers(0, len(self.nominal))) if self.inner is None else int(self.inner.decide(state))
        self.sizes.append(self.nominal[r])
        return r


def _gen(args):
    idx, = args
    import torch
    torch.set_num_threads(1)
    import puffer
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    from abr.policy.realworld import BBA0Policy
    from abr.policy.ttp_mpc import H_MAX, bin_of, with_size
    from common import mpc_policy
    cfg = Config()
    lad = cfg.ladder
    nominal = [r * lad.segment_duration_s for r in lad.bitrates_kbps]
    from abr.data.traces import Trace, TraceSample
    z = np.load(puffer.CACHE / "windows_train_first2000.npz")
    wins = {k: Trace(name=str(z["names"][k]), seed=0, samples=tuple(
        TraceSample(bandwidth_kbps=float(c), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0,
                    cross_traffic=0.0) for c, r in zip(z["cap"][k], z["rtt"][k]))) for k in idx}
    X = {i: [] for i in range(1, H_MAX + 1)}
    Y = {i: [] for i in range(1, H_MAX + 1)}
    for k in idx:
        w = wins[k]
        for b, inner in enumerate((mpc_policy(lad, 5), BBA0Policy(lad), None)):
            rec = Recorder(inner, nominal, np.random.default_rng(1000 * k + b))
            s = simulate(rec, w, lad, SimConfig(policy=cfg.policy))
            n = len(s.rungs)
            for d in range(1, n):
                f = rec.feats[d]
                if f is None:
                    continue
                for i in range(1, H_MAX + 1):
                    j = d + i - 1
                    if j >= n:
                        break
                    X[i].append(with_size(f, nominal[s.rungs[j]]))
                    Y[i].append(bin_of(s.download_s[j]))
    return {i: (np.array(X[i], np.float32), np.array(Y[i], np.int64)) for i in X}


def gen(positions: list[int], workers: int):
    parts = [positions[i::workers * 4] for i in range(workers * 4)]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_gen, [(p,) for p in parts]))
    from abr.policy.ttp_mpc import H_MAX
    return {i: (np.concatenate([r[i][0] for r in res if len(r[i][0])]), np.concatenate([r[i][1] for r in res if len(r[i][1])]))
            for i in range(1, H_MAX + 1)}


def train_step(Xtr, ytr, Xva, yva, mu, sd, seed, log):
    import torch
    from abr.policy.ttp_mpc import N_BINS
    torch.manual_seed(seed)
    net = torch.nn.Sequential(torch.nn.Linear(Xtr.shape[1], 64), torch.nn.ReLU(), torch.nn.Linear(64, 64), torch.nn.ReLU(),
                              torch.nn.Linear(64, N_BINS))
    opt = torch.optim.Adam(net.parameters(), lr=1e-3)
    xt = torch.tensor((Xtr - mu) / sd); yt = torch.tensor(ytr)
    xv = torch.tensor((Xva - mu) / sd); yv = torch.tensor(yva)
    lossf = torch.nn.CrossEntropyLoss()
    best, best_state, bad = 1e9, None, 0
    g = torch.Generator().manual_seed(seed)
    for ep in range(40):
        perm = torch.randperm(len(xt), generator=g)
        for k in range(0, len(xt), 1024):
            b = perm[k:k + 1024]
            opt.zero_grad()
            loss = lossf(net(xt[b]), yt[b])
            loss.backward()
            opt.step()
        with torch.no_grad():
            v = float(lossf(net(xv), yv))
        log(f"epoch {ep + 1} val CE {v:.4f}")
        if v < best - 1e-4:
            best, bad = v, 0
            best_state = {k: t.clone() for k, t in net.state_dict().items()}
        else:
            bad += 1
            if bad >= 3:
                break
    net.load_state_dict(best_state)
    lin = [m for m in net if isinstance(m, torch.nn.Linear)]
    return [m.weight.detach().numpy().T.copy() for m in lin], [m.bias.detach().numpy().copy() for m in lin], best


def main():
    t0 = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    workers = int(os.environ.get("WORKERS", "4"))
    tr = gen(list(range(0, N_TRAIN)), workers)
    va = gen(list(range(N_TRAIN, N_WIN)), workers)
    from abr.policy.ttp_mpc import H_MAX
    print(f"[fugu] examples step 1: {len(tr[1][1])} train / {len(va[1][1])} val ({time.time() - t0:.0f}s)", flush=True)
    allx = np.concatenate([tr[i][0] for i in tr])
    mu, sd = allx.mean(0), allx.std(0) + 1e-6
    save, meta = {"mu": mu.astype(np.float32), "sd": sd.astype(np.float32), "n_steps": H_MAX, "n_layers": 3}, {}
    for i in range(1, H_MAX + 1):
        w, b, ce = train_step(tr[i][0], tr[i][1], va[i][0], va[i][1], mu, sd, i,
                              lambda s, i=i: print(f"[fugu step {i}] {s}", flush=True))
        for k in range(3):
            save[f"w{i - 1}_{k}"], save[f"b{i - 1}_{k}"] = w[k], b[k]
        hist = np.bincount(va[i][1], minlength=21) / len(va[i][1])
        meta[f"step{i}"] = {"val_ce": round(ce, 4), "train_n": int(len(tr[i][1])), "val_n": int(len(va[i][1])),
                            "val_bin_share": [round(float(x), 4) for x in hist]}
    np.savez(OUT / "ttp_s0.npz", **save)
    (OUT / "ttp_s0_meta.json").write_text(json.dumps({"windows": f"PREREG3 TRAIN hash positions 0..{N_TRAIN - 1} train, "
                                                       f"{N_TRAIN}..{N_WIN - 1} validate", "seconds": round(time.time() - t0),
                                                       **meta}, indent=1))
    print(f"[fugu] saved {OUT / 'ttp_s0.npz'} in {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
