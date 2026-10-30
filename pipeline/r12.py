#!/usr/bin/env python3
"""Research step R12 runner: r10b with the graded-refetch abandonment rule (abr.eval.abandon12), under physics v5.

    cd abr_v2 && python ../pipeline/r12.py full <name> --split rp9 --thr-scale 1.0 --keep 4 --hist 1 --up-max 99

R11's runner (``r11.py``, locked for RP10) with the rule ``learned12`` (``fetch_learned12``: R11's rule, persistence 1,
whose refetch is the highest rung that fits at a cautious rate, ``--keep`` seconds of buffer to spare); ``--up-max 0``
is R11's rule. Rows in ``p12_runs/<name>/`` (resumable). R11's docstring follows.

R10's runner (``r10.py``, locked for RP9) with one more rule: ``learned11`` (args: threshold, margin_s, fill, guard_s,
min_k) is ``fetch_learned11`` on the seed's own trigger network, at the seed's threshold times ``--thr-scale``. The
candidate is r10b (``p10_specs/cand_r10b.json``: its planner, stall nets, prices and triggers) with only the rule
changed. Same splits (and RP9's week, ``rp9``, development data since R11-start), physics (v5, fill 0.5),
comparators' rows (``p10_runs/comps_f0.5``) and Part B target
(``ml8.target``) as R10; rows in ``p11_runs/<name>/`` (resumable).
"""
from __future__ import annotations

import argparse
import json
import math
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
import r10  # noqa: E402
import r11  # noqa: E402,F401  (registers RP9's week as the dev split rp9)
import specs8  # noqa: E402

RUNS = PIPE / "p12_runs"
CAND = PIPE / "p10_specs" / "cand_r10b.json"
_S: dict[str, Any] = {}


def build(spec: dict[str, Any]) -> Any:
    """r10.build, plus ``learned11`` (abr.eval.abandon11.fetch_learned11) on the seed's trigger and threshold."""
    rule = spec.get("abandon")
    if not rule or rule[0] != "learned12":
        return r11.build(spec)
    from abr.eval.abandon12 import fetch_learned12
    from abr.policy.stallnet import StallNet
    thr_scale, margin, fill, guard, min_k, steady_min_k, keep_s, hist, up_max = rule[1]
    pol = r10.build({**spec, "abandon": ("learned10", (float(spec["abandon_threshold"]), margin, fill))})
    pol.fetch_rule = fetch_learned12(pol, StallNet(str(PIPE.parent / spec["abandon_net"])),
                                     float(spec["abandon_threshold"]) * thr_scale, margin, fill, guard, min_k,
                                     steady_min_k, keep_s, hist, int(up_max))
    return pol


def ml_specs(guard: float, min_k: float, thr_scale: float, fill: float = 0.5, steady_min_k: float = 1.0,
             keep_s: float = 4.0, hist: float = 1.0, up_max: int = 99) -> dict[str, Any]:
    """r10b's five seeds (the rule as RP9 ran it) with the rule replaced by learned12."""
    specs = r10.ml_specs(json.loads(CAND.read_text()), "learned10:0.2,0,0.5", "c")
    return {k: {**v, "abandon": ("learned12", (thr_scale, 0.0, fill, guard, min_k, steady_min_k, keep_s, hist,
                                               up_max))}
            for k, v in specs.items()}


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


def play(split: str, specs: dict[str, Any], path: Path, fill: float) -> list[dict[str, Any]]:
    n = r9.N_WIN[split]
    done: dict[int, dict[str, Any]] = {}
    if path.exists():
        for e in (json.loads(x) for x in path.read_text().splitlines() if x.strip()):
            done[e["i"]] = e["row"]
    todo = [i for i in range(n) if i not in done]
    if todo:
        path.parent.mkdir(parents=True, exist_ok=True)
        with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_init,
                                 initargs=(split, list(range(n)), specs, fill)) as ex, path.open("a") as fh:
            for i, r in zip(todo, ex.map(_one, todo, chunksize=2), strict=True):
                fh.write(json.dumps({"i": i, "row": r}) + "\n")
                fh.flush()
                done[i] = r
    return [done[i] for i in range(n)]


def full(a: Any) -> None:
    cand = play(a.split, ml_specs(a.guard, a.min_k, a.thr_scale, a.fill, a.steady_min_k, a.keep, a.hist, a.up_max),
                RUNS / a.name / f"{a.split}.jsonl", a.fill)
    base = r10.comps_rows(a.split, a.fill)
    rows = [{"name": b["name"], "m": {**b["m"], **c["m"]}} for b, c in zip(base, cand, strict=True)]
    for k in range(ml8.N_SEEDS):
        m = {x: float(np.mean([r["m"][f"ml_s{k}"][x] for r in rows]))
             for x in ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "bitrate_mbps", "abandons")}
        print(f"[r12 {a.name} {a.split} s{k}] " + " ".join(f"{x} {v:.4f}" for x, v in m.items()), flush=True)
    t = ml8.target(rows)
    passed, of = r9.count(t)
    misses = [f"{c} {m}" for c, cc in t["units"]["mean"]["comparators"].items() for m, v in cc["tests"].items()
              if not v["pass"]]
    print(f"[r12 {a.name} {a.split}] target: {passed} of {of} tests; misses (mean unit): {', '.join(misses)}",
          flush=True)
    (RUNS / a.name / f"full_{a.split}.json").write_text(json.dumps({**t, "passed": passed, "of": of,
                                                                    "guard": a.guard, "min_k": a.min_k,
                                                                    "thr_scale": a.thr_scale,
                                                                    "steady_min_k": a.steady_min_k,
                                                                    "keep": a.keep, "hist": a.hist,
                                                                    "up_max": a.up_max}, indent=1))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["full"])
    ap.add_argument("name")
    ap.add_argument("--split", default="rp9", choices=(*ml8.OPEN_SPLITS, *r9.SPENT, "rp9"))
    ap.add_argument("--fill", type=float, default=0.5)
    ap.add_argument("--guard", type=float, default=math.inf)
    ap.add_argument("--min-k", type=float, default=1.0)
    ap.add_argument("--thr-scale", type=float, default=1.0)
    ap.add_argument("--steady-min-k", type=float, default=1.0)
    ap.add_argument("--keep", type=float, default=4.0)
    ap.add_argument("--hist", type=float, default=1.0)
    ap.add_argument("--up-max", type=int, default=99)
    full(ap.parse_args())


if __name__ == "__main__":
    main()
