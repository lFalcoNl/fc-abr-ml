#!/usr/bin/env python3
"""The abandonment trigger of R10: P(abandoning now to the lowest rung stalls less than continuing), under v5.

    cd abr_v2 && python ../pipeline/abandonnet10.py bank [--workers 4]       # p10_models/abandonbank10/*.npz
    cd abr_v2 && python ../pipeline/abandonnet10.py train [--seeds 0,1,2,3,4] # p10_models/abandon10_s{k}.pt
    cd abr_v2 && python ../pipeline/abandonnet10.py eval

R9's trigger (abandonnet9.py, tag c) learned "continuing this download stalls" in physics v4, where an abandonment's
refetch starts at once. Under v5 (abr.eval.physics5, fill 0.5: the aborted transfer's queued bytes drain first and
the refetch needs a new connection) that is the wrong question: with r10b's own planner (dev use, confirm8 and test8),
a clairvoyant choice of the second to abandon, cost included, removes nearly every stall where the ML stalls and
RobustMPC or BOLA does not, while r10b's rule (learned10 on R9's trigger) still stalls there.

Bank: abandonnet9's windows (train6 positions 0..7999 and 10000..29999, never TRAIN-select), on-policy: window p is
played by candidate r10b's seed p % 5 (p10_specs/cand_r10b.json: learned10 on trigger abandon9c, stall10) under v5.
At every whole second of every playing download above the lowest rung, up to its end or its abandonment, the bank
records ``abandon9.progress_features2`` and two counterfactual stalls replayed on the training trace under v5:
continuing to the end, and abandoning there to the lowest rung (the stale bits min(0.5 x the link queue, the bits
not yet received) drain first, after two round trips). Label: the second is below the first (``helps``).
Network and training are abandonnet9's (128-128 MLP, logistic output, 8 epochs, seeds 3000+k, held out p % 10 == 0).
"""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))
MODELS = PIPE / "p10_models"
BANK = MODELS / "abandonbank10"
SPEC = PIPE / "p10_specs" / "cand_r10b.json"
RANGES = (range(0, 8000), range(10000, 30000))
PART = 250
FILL = 0.5


def _bank(lo: int) -> str:
    import torch
    torch.set_num_threads(1)
    from abr.config import Config
    from abr.eval.abandon9 import _deliver, progress_features2, session_context, use
    from abr.eval.physics5 import penalized, queue_kbit
    from abr.eval.simulator import simulate

    import puffer6
    import r10
    from p4 import sim_config
    hi = next(r.stop for r in RANGES if lo in r)
    path = BANK / f"part_{lo:05d}.npz"
    lad, sc = Config().ladder, sim_config(True)
    specs = r10.ml_specs(json.loads(SPEC.read_text()), "learned10:0.2,0,0.5", "c")
    pols = {k: r10.build(specs[f"ml_s{k}"]) for k in range(5)}
    xs: list[Any] = []
    cont: list[float] = []
    low: list[float] = []
    grp: list[int] = []
    dl_id: list[int] = []
    for p, tr in zip(range(lo, min(lo + PART, hi)), puffer6.load("train6", list(range(lo, min(lo + PART, hi)))),
                     strict=True):
        pol = pols[p % 5]
        own = penalized(pol.fetch_rule, FILL)
        q = FILL * queue_kbit(tr)
        n_dl = [0]

        def rule(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float,
                 playing: bool, wrap: bool, pol: Any = pol, own: Any = own, q: float = q, p: int = p,
                 n_dl: list[int] = n_dl) -> Any:
            f = own(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
            n_dl[0] += 1
            if rung == 0 or not playing:
                return f
            end, _, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
            stall = max(0.0, end - t0 - buffer_s)
            ctx, lvl, rtt_ms = session_context(pol)
            last = f.wasted_s if f.abandoned else end - t0
            k, prev, rates = 1.0, 0.0, []
            while t0 + k < end and k <= last + 1e-9:
                _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
                rates.append(got - prev)
                xs.append(progress_features2(k, got, rates, sizes[rung], sizes[0], buffer_s, seg_s, rung, len(sizes),
                                             ctx, lvl, rtt_ms))
                stale = min(q, max(0.0, sizes[rung] - got))
                e2, _, _ = _deliver(trace, t0 + k, stale + sizes[0], 2.0 * rtt_s, wrap)
                cont.append(stall)
                low.append(max(0.0, e2 - t0 - buffer_s))
                grp.append(p)
                dl_id.append(n_dl[0])
                prev = got
                k += 1.0
            return f

        with use(rule):
            simulate(pol, tr, lad, sc)
    tmp = path.with_suffix(".tmp.npz")
    np.savez(tmp, x=np.stack(xs).astype(np.float32), stall_cont=np.asarray(cont, np.float32),
             stall_low=np.asarray(low, np.float32), group=np.asarray(grp, np.int32), dl=np.asarray(dl_id, np.int32))
    tmp.rename(path)
    return path.name


def load_bank() -> dict[str, np.ndarray]:
    zs = [np.load(p) for p in sorted(BANK.glob("part_*.npz"))]
    if not zs:
        raise SystemExit("no bank parts; run the bank command")
    return {k: np.concatenate([z[k] for z in zs]) for k in ("x", "stall_cont", "stall_low", "group", "dl")}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["bank", "train", "eval"])
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seeds", default="0,1,2,3,4")
    ap.add_argument("--epochs", type=int, default=8)
    ap.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    if a.cmd == "bank":
        BANK.mkdir(parents=True, exist_ok=True)
        todo = [lo for r in RANGES for lo in range(r.start, r.stop, PART) if not (BANK / f"part_{lo:05d}.npz").exists()]
        with ProcessPoolExecutor(a.workers) as ex:
            for name in ex.map(_bank, todo):
                print(f"[abandonnet10] {name}", flush=True)
        return
    import torch
    from abr.policy.stallnet import StallNet

    from stallnet8 import auc
    b = load_bank()
    y = b["stall_cont"] > b["stall_low"] + 1e-6
    val = b["group"] % 10 == 0
    if a.cmd == "train":
        x = b["x"][~val]
        mu, sd = x.mean(0), x.std(0) + 1e-3
        xt = torch.as_tensor((x - mu) / sd)
        yt = torch.as_tensor(y[~val].astype(np.float32))
        torch.set_num_threads(a.threads)
        MODELS.mkdir(parents=True, exist_ok=True)
        for k in (int(s) for s in a.seeds.split(",")):
            torch.manual_seed(3000 + k)
            net = torch.nn.Sequential(torch.nn.Linear(x.shape[1], 128), torch.nn.ReLU(), torch.nn.Linear(128, 128),
                                      torch.nn.ReLU(), torch.nn.Linear(128, 1))
            opt = torch.optim.Adam(net.parameters(), 1e-3)
            for _ in range(a.epochs):
                perm = torch.randperm(len(xt))
                for i in range(0, len(xt), 4096):
                    idx = perm[i:i + 4096]
                    loss = torch.nn.functional.binary_cross_entropy_with_logits(net(xt[idx])[:, 0], yt[idx])
                    opt.zero_grad()
                    loss.backward()
                    opt.step()
            torch.save({"state": net.state_dict(), "mu": mu, "sd": sd, "seed": 3000 + k},
                       MODELS / f"abandon10_s{k}.pt")
            print(f"[abandonnet10] seed {k} trained", flush=True)
        return
    xv, yv, gv, dv = b["x"][val], y[val], b["group"][val], b["dl"][val]
    key = gv.astype(np.int64) * 10000 + dv
    _, first = np.unique(key, return_index=True)
    order = np.argsort(key, kind="stable")
    ks = key[order]
    idx, ends = np.searchsorted(ks, key[first]), np.searchsorted(ks, key[first], side="right")
    helps_any = np.array([yv[order][s0:e0].any() for s0, e0 in zip(idx, ends, strict=True)])
    n_win = len(np.unique(gv))
    print(f"held-out: {len(xv)} checks, {len(first)} downloads in {n_win} windows; abandoning helps at some second "
          f"in {int(helps_any.sum())} downloads ({helps_any.sum() / n_win:.3f} a window); per check {yv.mean():.4f}")
    for k in (int(s) for s in a.seeds.split(",")):
        for name in (f"abandon10_s{k}", f"../p9_models/abandon9c_s{k}"):
            pr = StallNet(str(MODELS / f"{name}.pt")).prob(xv)
            ps = pr[order]
            line = []
            for th in (0.2, 0.3, 0.5, 0.7):
                fired = np.array([(ps[s0:e0] > th).any() for s0, e0 in zip(idx, ends, strict=True)])
                line.append(f"th {th}: helpful caught {fired[helps_any].mean():.3f}, "
                            f"needless {fired[~helps_any].sum() / n_win:.3f}/window")
            print(f"{name}: per-check AUC (helps) {auc(pr, yv):.4f}; " + "; ".join(line), flush=True)


if __name__ == "__main__":
    main()
