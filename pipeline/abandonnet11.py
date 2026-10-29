#!/usr/bin/env python3
"""The abandonment trigger of R11: abandonnet10's trigger trained on the real player's progress noise.

    cd abr_v2 && python ../pipeline/abandonnet11.py bank [--workers 4]       # p11_models/abandonbank11/*.npz
    cd abr_v2 && python ../pipeline/abandonnet11.py train [--seeds 0,1,2,3,4] # p11_models/abandon11_s{k}.pt

R11 found that the real player's progress in a download's first seconds is noisier than the trace (q10 of real over
trace kbit at second 1: 0.71), and that the ML's trigger (trained on the simulator's smooth progress) reads that
noise as a failing link: about nine in ten of its real abandonments were false alarms.

Bank: abandonnet10's (train6 positions 0..7999 and 10000..29999, never TRAIN-select; on-policy, window p played by
r10b's seed p % 5 under physics v5), with one change: the progress the trigger's inputs are built from. At each
download the bank draws one of the real player's measured sequences (p11_models/progress_noise.npz, from the
observe-only real run r10b_obs: real over trace kbit at seconds 1..12) and multiplies the trace's delivered kbit by it,
second by second (missing seconds: 1; kept non-decreasing and at most the segment). The labels are unchanged and come
from the trace: abandoning now to the lowest rung (the stale bits drained first, after two round trips) stalls less
than continuing. Network and training are abandonnet10's (128-128 MLP, logistic output, 8 epochs, seeds 3000+k,
held out p % 10 == 0).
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
MODELS = PIPE / "p11_models"
BANK = MODELS / "abandonbank11"
NOISE = MODELS / "progress_noise.npz"
SPEC = PIPE / "p10_specs" / "cand_r10b.json"
RANGES = (range(0, 8000), range(10000, 30000))
PART = 250
FILL = 0.5


def noisy(trace_got: float, ratio: float, prev: float, size: float) -> float:
    """The real player's view of ``trace_got`` kbit: scaled by the drawn ratio, non-decreasing, at most the size."""
    r = 1.0 if np.isnan(ratio) else float(ratio)
    return float(min(size, max(prev, trace_got * r)))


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
    ratios = np.load(NOISE)["ratio"]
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
        rng = np.random.default_rng(110000 + p)

        def rule(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float,
                 playing: bool, wrap: bool, pol: Any = pol, own: Any = own, q: float = q, p: int = p,
                 n_dl: list[int] = n_dl, rng: Any = rng) -> Any:
            f = own(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
            n_dl[0] += 1
            if rung == 0 or not playing:
                return f
            end, _, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
            stall = max(0.0, end - t0 - buffer_s)
            ctx, lvl, rtt_ms = session_context(pol)
            last = f.wasted_s if f.abandoned else end - t0
            seq = ratios[rng.integers(len(ratios))]
            k, prev, prev_seen, rates = 1.0, 0.0, 0.0, []
            while t0 + k < end and k <= last + 1e-9:
                _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)
                seen = noisy(got, seq[int(k) - 1] if int(k) <= len(seq) else np.nan, prev_seen, sizes[rung])
                rates.append(seen - prev_seen)
                xs.append(progress_features2(k, seen, rates, sizes[rung], sizes[0], buffer_s, seg_s, rung, len(sizes),
                                             ctx, lvl, rtt_ms))
                stale = min(q, max(0.0, sizes[rung] - got))
                e2, _, _ = _deliver(trace, t0 + k, stale + sizes[0], 2.0 * rtt_s, wrap)
                cont.append(stall)
                low.append(max(0.0, e2 - t0 - buffer_s))
                grp.append(p)
                dl_id.append(n_dl[0])
                prev, prev_seen = got, seen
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
    ap.add_argument("cmd", choices=["bank", "train"])
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seeds", default="0,1,2,3,4")
    ap.add_argument("--epochs", type=int, default=8)
    ap.add_argument("--threads", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="bank: only the first N parts (a timing probe)")
    a = ap.parse_args()
    if a.cmd == "bank":
        BANK.mkdir(parents=True, exist_ok=True)
        todo = [lo for r in RANGES for lo in range(r.start, r.stop, PART) if not (BANK / f"part_{lo:05d}.npz").exists()]
        if a.limit:
            todo = todo[:a.limit]
        with ProcessPoolExecutor(a.workers) as ex:
            for name in ex.map(_bank, todo):
                print(f"[abandonnet11] {name}", flush=True)
        return
    import torch
    b = load_bank()
    y = b["stall_cont"] > b["stall_low"] + 1e-6
    val = b["group"] % 10 == 0
    x = b["x"][~val]
    mu, sd = x.mean(0), x.std(0) + 1e-3
    xt = torch.as_tensor((x - mu) / sd)
    yt = torch.as_tensor(y[~val].astype(np.float32))
    torch.set_num_threads(a.threads)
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
        torch.save({"state": net.state_dict(), "mu": mu, "sd": sd, "seed": 3000 + k}, MODELS / f"abandon11_s{k}.pt")
        print(f"[abandonnet11] seed {k} trained ({len(xt)} checks, {int(yt.sum())} positive)", flush=True)


if __name__ == "__main__":
    main()
