#!/usr/bin/env python3
"""Research step R10 runner: R9's controllers scored under physics v5 (abr.eval.physics5), on development data.

    cd abr_v2 && python ../pipeline/r10.py comps --split dev6 --fill 0.5
    cd abr_v2 && python ../pipeline/r10.py full <name> --spec spec.json --split dev6 --fill 0.5 --abandon learned:0.2,5,0 --net-tag c
    cd abr_v2 && python ../pipeline/r10.py calfit <name> --spec base.json --fill 0.5 --abandon ... --margin 0.075 --out x.json

Physics v5 is physics v4 plus the real link's cost of an abandonment (the aborted transfer's queued bytes drain
ahead of the refetch, which needs a new connection); every policy's fetch rule, the comparators' A1 included, is
wrapped by ``physics5.penalized`` with the queue fill ``--fill``. Otherwise as r9.py: same builds, same splits
(open and spent weeks only), same Part B target (ml8.target), rows in p10_runs/ (resumable).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))

import ml8  # noqa: E402
import r9  # noqa: E402
import specs8  # noqa: E402

RUNS = PIPE / "p10_runs"
CAL_N = r9.CAL_N
_S: dict[str, Any] = {}


def build(spec: dict[str, Any]) -> Any:
    """r9.build, plus the rule "learned10" (abr.eval.abandon10, args: threshold, margin_s, fill): PREREG9's learned
    rule with the real link's abandonment cost in its tests, on the seed's own trigger network and threshold."""
    rule = spec.get("abandon")
    if not rule or rule[0] != "learned10":
        return r9.build(spec)
    from abr.eval.abandon10 import fetch_learned10
    from abr.policy.stallnet import StallNet
    spec = dict(spec)
    thr = float(spec.pop("abandon_threshold", rule[1][0]))
    pol = r9.build({**spec, "abandon": ("learned", (thr, 5, 0))})
    pol.fetch_rule = fetch_learned10(pol, StallNet(str(PIPE.parent / spec["abandon_net"])), thr, *rule[1][1:])
    return pol


def _init(split: str, positions: list[int], specs: dict[str, Any], fill: float) -> None:
    import torch
    torch.set_num_threads(1)
    _S.update(wins=r9.windows(split, positions), pols={k: build(v) for k, v in specs.items()}, fill=fill)


def _one(i: int) -> dict[str, Any]:
    from p4 import metrics4, sim_config

    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    w, lad, sc = _S["wins"][i], Config().ladder, sim_config(True)
    out = {}
    for k, p in _S["pols"].items():
        with use(penalized(p.fetch_rule or abandon.fetch_a1, _S["fill"])):
            out[k] = metrics4(simulate(p, w, lad, sc))
    return {"name": w.name, "m": out}


def play(split: str, positions: list[int], specs: dict[str, Any], path: Path, fill: float) -> list[dict[str, Any]]:
    """r9.play under physics v5; resumable in the same row format."""
    done: dict[int, dict[str, Any]] = {}
    if path.exists():
        for e in (json.loads(x) for x in path.read_text().splitlines() if x.strip()):
            done.setdefault(e["i"], {"name": e["row"]["name"], "m": {}})["m"].update(e["row"]["m"])
    n = len(positions)
    missing = {k: v for k, v in specs.items() if any(k not in done.get(i, {"m": {}})["m"] for i in range(n))}
    todo = [i for i in range(n) if any(k not in done.get(i, {"m": {}})["m"] for k in missing)]
    if todo:
        path.parent.mkdir(parents=True, exist_ok=True)
        with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_init,
                                 initargs=(split, positions, missing, fill)) as ex, path.open("a") as fh:
            for i, r in zip(todo, ex.map(_one, todo, chunksize=2), strict=True):
                fh.write(json.dumps({"i": i, "row": r}) + "\n")
                fh.flush()
                done.setdefault(i, {"name": r["name"], "m": {}})["m"].update(r["m"])
    return [done[i] for i in range(n)]


def comps_rows(split: str, fill: float) -> list[dict[str, Any]]:
    n = CAL_N if split == "trainsel" else r9.N_WIN[split]
    return play(split, list(range(n)), specs8.comparators(), RUNS / f"comps_f{fill:g}" / f"{split}_0_{n}.jsonl", fill)


def ml_specs(spec: dict[str, Any], abandon_text: str, net_tag: str, price: float | None = None) -> dict[str, Any]:
    ml = specs8.ml(json.loads(json.dumps(spec)))
    rule = r9.parse_rule(abandon_text) if abandon_text else None
    out = {}
    for k, v in ml.items():
        v = dict(v)
        if price is not None:
            v["stall_price"] = price
        if rule:
            v["abandon"] = rule
            if rule[0] in ("learned", "learned10"):
                seed = k.rsplit("_s", 1)[1]
                v["abandon_net"] = (f"pipeline/p10_models/abandon10_s{seed}.pt" if net_tag == "10" else
                                    f"pipeline/p9_models/abandon9{net_tag}_s{seed}.pt")
        out[k] = v
    return out


def full(a: Any) -> None:
    n = r9.N_WIN[a.split]
    pos = list(range(n))
    cand = play(a.split, pos, ml_specs(json.loads(Path(a.spec).read_text()), a.abandon, a.net_tag),
                RUNS / a.name / f"{a.split}_0_{n}.jsonl", a.fill)
    base = comps_rows(a.split, a.fill)
    rows = [{"name": b["name"], "m": {**b["m"], **c["m"]}} for b, c in zip(base, cand, strict=True)]
    for k in range(ml8.N_SEEDS):
        m = {x: float(np.mean([r["m"][f"ml_s{k}"][x] for r in rows]))
             for x in ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "bitrate_mbps", "abandons")}
        print(f"[r10 {a.name} {a.split} s{k}] " + " ".join(f"{x} {v:.4f}" for x, v in m.items()), flush=True)
    for c in specs8.comparators():
        m = {x: float(np.mean([r["m"][c][x] for r in rows])) for x in ("qoe_lin", "rebuffer_s", "stalled", "abandons")}
        print(f"[r10 v5 comparator {a.split} {c}] " + " ".join(f"{x} {v:.4f}" for x, v in m.items()), flush=True)
    t = ml8.target(rows)
    passed, of = r9.count(t)
    misses = [f"{c} {m}" for c, cc in t["units"]["mean"]["comparators"].items() for m, v in cc["tests"].items()
              if not v["pass"]]
    print(f"[r10 {a.name} {a.split} fill {a.fill:g}] target: {passed} of {of} tests; misses (mean unit): "
          f"{', '.join(misses)}", flush=True)
    (RUNS / a.name / f"full_{a.split}.json").write_text(json.dumps({**t, "passed": passed, "of": of}, indent=1))


def calibrate(a: Any) -> None:
    """r9.calibrate under v5: each seed's stall price where its TRAIN-select QoE crosses TTP-MPC's (v5) + margin."""
    pos = list(range(CAL_N))
    base = comps_rows("trainsel", a.fill)
    target = float(np.mean([r["m"]["ttp_mpc"]["qoe_lin"] for r in base])) + a.margin
    prices = [float(x) for x in a.prices.split(",")]
    spec = json.loads(Path(a.spec).read_text())
    qoe: dict[float, list[float]] = {}
    for pr in prices:
        rows = play("trainsel", pos, ml_specs(spec, a.abandon, a.net_tag, pr),
                    RUNS / f"{a.name}{pr:g}" / f"trainsel_0_{CAL_N}.jsonl", a.fill)
        qoe[pr] = [float(np.mean([r["m"][f"ml_s{k}"]["qoe_lin"] for r in rows])) for k in range(ml8.N_SEEDS)]
        print(f"[r10 cal {a.name}] price {pr:g}: TRAIN-select QoE by seed " + " ".join(f"{q:.4f}" for q in qoe[pr]),
              flush=True)
    xs = [float(np.log(pr)) for pr in prices]
    chosen = []
    for k in range(ml8.N_SEEDS):
        ys = [qoe[pr][k] for pr in prices]
        pr_k = prices[0] if target >= ys[0] else prices[-1]
        for j in range(len(prices) - 1):
            if min(ys[j], ys[j + 1]) <= target <= max(ys[j], ys[j + 1]) and ys[j] != ys[j + 1]:
                t = (target - ys[j]) / (ys[j + 1] - ys[j])
                pr_k = float(np.exp(xs[j] + t * (xs[j + 1] - xs[j])))
                break
        chosen.append(round(pr_k, 1))
    print(f"[r10 calfit {a.name}] TTP-MPC (v5) TRAIN-select QoE {target - a.margin:.4f}, target {target:.4f}; "
          f"prices by seed {chosen}", flush=True)
    for k, sd in enumerate(spec["seeds"]):
        sd["stall_price"] = chosen[k]
    (PIPE / "p10_specs").mkdir(exist_ok=True)
    (PIPE / "p10_specs" / a.out).write_text(json.dumps(spec, indent=1))
    (RUNS / f"calfit_{a.name}.json").write_text(json.dumps({"target": target, "margin": a.margin, "fill": a.fill,
                                                            "prices": chosen,
                                                            "table": {str(k): v for k, v in qoe.items()}}, indent=1))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["comps", "full", "calfit"])
    ap.add_argument("name", nargs="?", default="")
    ap.add_argument("--spec", default="")
    ap.add_argument("--split", default="dev6", choices=(*ml8.OPEN_SPLITS, *r9.SPENT))
    ap.add_argument("--fill", type=float, required=True)
    ap.add_argument("--abandon", default="")
    ap.add_argument("--net-tag", default="", help="the trigger: p9_models/abandon9<tag>_s<k>.pt, or 10: p10_models/abandon10_s<k>.pt")
    ap.add_argument("--prices", default="1,25,50,100,250,500,1000")
    ap.add_argument("--margin", type=float, default=0.075)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    if a.cmd == "comps":
        rows = comps_rows(a.split, a.fill)
        for c in specs8.comparators():
            m = {x: float(np.mean([r["m"][c][x] for r in rows])) for x in ("qoe_lin", "rebuffer_s", "stalled")}
            print(f"[r10 v5 {a.split} fill {a.fill:g} {c}] " + " ".join(f"{x} {v:.4f}" for x, v in m.items()))
    elif a.cmd == "full":
        full(a)
    else:
        calibrate(a)


if __name__ == "__main__":
    main()
