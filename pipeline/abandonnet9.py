#!/usr/bin/env python3
"""The learned abandonment trigger of research step R9: P(continuing this download stalls) at each of its seconds.

    cd abr_v2 && python ../pipeline/abandonnet9.py bank [--n 8000] [--workers 4]  # p9_models/abandonbank9/*.npz
    cd abr_v2 && python ../pipeline/abandonnet9.py train [--seeds 0,1,2,3,4]      # p9_models/abandon9_s{k}.pt
    cd abr_v2 && python ../pipeline/abandonnet9.py eval                           # held-out, per check and per download
    ... --tag b: abandon9.progress_features2 on every TRAIN window outside TRAIN-select (positions 0..7999 and
    10000..29999), bank p9_models/abandonbank9b, models abandon9b_s{k}.pt
    ... --tag c: as b, on-policy: window p is played by candidate r9c's seed p % 5 with its own abandonment rule
    (p8_specs/cand_r9c.json, trigger abandon9b, fallback 5), bank p9_models/abandonbank9c, models abandon9c_s{k}.pt

Labels: "continuing stalls" (default), or with ``--label helps`` "abandoning to the lowest rung stalls less than
continuing" (the bank's two counterfactuals; models abandon9<tag>h_s<k>.pt).

Bank: train6 positions 0..n-1 (n <= 8000: never TRAIN-select). Window p is played by the high-QoE planner fb_p0
(RC-ABR 9, B18's settings) with its seed p % 5, under the player's rule A1. At every whole second of every playing
download above the lowest rung, up to the end or to A1's abandonment, the bank records ``abandon9.progress_features``
and two counterfactual outcomes replayed on the training trace: the stall of continuing the download to its end, and
the stall of abandoning there to the lowest rung. Labels are exact because this is training data.

The classifier is stallnet8's 128-128 MLP with a logistic output (``abr.policy.stallnet.StallNet`` loads it), trained
per seed on positions p % 10 != 0 and evaluated on p % 10 == 0.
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
MODELS = PIPE / "p9_models"
PART = 250
PLANNER = PIPE / "p8_specs" / "fb_p0.json"
ON_POLICY = {"c": (PIPE / "p8_specs" / "cand_r9c.json", ("learned", (0.2, 5, 0)), "b")}   # tag: (spec, rule, net tag)


def _bank(job: tuple[int, int, str]) -> str:
    import torch
    torch.set_num_threads(1)
    import puffer6
    import r9
    import specs8
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon import fetch_a1
    from abr.eval.abandon9 import _deliver, progress_features, progress_features2, session_context, use
    from abr.eval.simulator import simulate
    lo, hi, tag = job
    path = MODELS / f"abandonbank9{tag}" / f"part_{lo:05d}.npz"
    lad, sc = Config().ladder, sim_config(True)
    if tag in ON_POLICY:                         # the candidate itself, with its own abandonment rule
        spec, rule0, net_tag = ON_POLICY[tag]
        specs = {k: {**v, "abandon": rule0, "abandon_net": f"pipeline/p9_models/abandon9{net_tag}_s{k[-1]}.pt"}
                 for k, v in specs8.ml(json.loads(spec.read_text())).items()}
    else:
        specs = specs8.ml(json.loads(PLANNER.read_text()))
    pols = {k: r9.build(specs[f"ml_s{k}"]) for k in range(5)}
    xs: list[Any] = []
    cont: list[float] = []
    low: list[float] = []
    grp: list[int] = []
    dl_id: list[int] = []
    for p, tr in zip(range(lo, hi), puffer6.load("train6", list(range(lo, hi))), strict=True):
        pol = pols[p % 5]
        n_dl = [0]

        def rule(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float,
                 playing: bool, wrap: bool, pol: Any = pol, p: int = p, n_dl: list[int] = n_dl) -> Any:
            f = (pol.fetch_rule or fetch_a1)(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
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
                if tag:
                    xs.append(progress_features2(k, got, rates, sizes[rung], sizes[0], buffer_s, seg_s, rung,
                                                 len(sizes), ctx, lvl, rtt_ms))
                else:
                    xs.append(progress_features(k, got, prev, sizes[rung], buffer_s, seg_s, rung, len(sizes), ctx,
                                                lvl, rtt_ms))
                e2, _, _ = _deliver(trace, t0 + k, sizes[0], rtt_s, wrap)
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


def load_bank(tag: str = "") -> dict[str, np.ndarray]:
    zs = [np.load(p) for p in sorted((MODELS / f"abandonbank9{tag}").glob("part_*.npz"))]
    if not zs:
        raise SystemExit("no bank parts; run the bank command")
    return {k: np.concatenate([z[k] for z in zs]) for k in ("x", "stall_cont", "stall_low", "group", "dl")}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["bank", "train", "eval"])
    ap.add_argument("--n", type=int, default=8000)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seeds", default="0,1,2,3,4")
    ap.add_argument("--epochs", type=int, default=8)
    ap.add_argument("--threads", type=int, default=3)
    ap.add_argument("--tag", default="", help="'b': progress_features2 on every TRAIN window outside TRAIN-select")
    ap.add_argument("--label", default="stall", choices=["stall", "helps"],
                    help="'helps': abandoning to the lowest rung stalls less than continuing (models abandon9<tag>h_s<k>)")
    ap.add_argument("--models", default=None, help="eval: score these models (abandon9<models>_s<k>) on this tag's bank")
    a = ap.parse_args()
    bank = MODELS / f"abandonbank9{a.tag}"
    if a.cmd == "bank":
        if a.n > 8000 and not a.tag:
            raise SystemExit("positions 8000..9999 are TRAIN-select")
        bank.mkdir(parents=True, exist_ok=True)
        ranges = [range(0, 8000), range(10000, 30000)] if a.tag else [range(0, a.n)]
        todo = [(lo, min(lo + PART, r.stop), a.tag) for r in ranges for lo in range(r.start, r.stop, PART)
                if not (bank / f"part_{lo:05d}.npz").exists()]
        with ProcessPoolExecutor(a.workers) as ex:
            for name in ex.map(_bank, todo):
                print(f"[abandonnet9] {name}", flush=True)
        return
    import torch
    from stallnet8 import auc

    from abr.policy.stallnet import StallNet
    b = load_bank(a.tag)
    y = b["stall_cont"] > (b["stall_low"] + 1e-6 if a.label == "helps" else 1e-6)
    name = a.tag + ("h" if a.label == "helps" else "")
    val = b["group"] % 10 == 0
    if a.cmd == "train":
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
            MODELS.mkdir(parents=True, exist_ok=True)
            torch.save({"state": net.state_dict(), "mu": mu, "sd": sd, "seed": 3000 + k},
                       MODELS / f"abandon9{name}_s{k}.pt")
            print(f"[abandonnet9] seed {k} trained", flush=True)
        return
    xv, yv, gv, dv = b["x"][val], y[val], b["group"][val], b["dl"][val]
    n_win = len(np.unique(gv))
    key = gv.astype(np.int64) * 10000 + dv
    _, first = np.unique(key, return_index=True)
    stalls = int(yv[first].sum())
    print(f"held-out: {len(xv)} checks, {len(first)} downloads above the lowest rung in {n_win} windows; "
          f"{stalls} of them stall if continued ({stalls / n_win:.3f} a window)")
    for k in (int(s) for s in a.seeds.split(",")):
        p = StallNet(str(MODELS / f"abandon9{name if a.models is None else a.models}_s{k}.pt")).prob(xv)
        print(f"seed {k}: per-check AUC {auc(p, yv):.4f}")
        for th in (0.1, 0.2, 0.3, 0.5, 0.7):
            flagged = np.zeros(len(first), bool)
            order = np.argsort(key, kind="stable")
            ks, ps = key[order], p[order]
            idx = np.searchsorted(ks, key[first])
            ends = np.searchsorted(ks, key[first], side="right")
            for j, (s0, e0) in enumerate(zip(idx, ends, strict=True)):
                flagged[j] = (ps[s0:e0] > th).any()
            ys = yv[first]
            print(f"  threshold {th}: stalling downloads caught {flagged[ys].mean():.3f}; "
                  f"false alarms {flagged[~ys].sum() / n_win:.3f} a window")


if __name__ == "__main__":
    main()
