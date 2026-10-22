#!/usr/bin/env python3
"""Research step R9 runner: controllers with their own abandonment rule (abr.eval.abandon9), on development data.

    cd abr_v2 && python ../pipeline/r9.py screen <name> --spec spec.json [--split dev6] [--seed 0] [--abandon oracle]
    cd abr_v2 && python ../pipeline/r9.py full <name> --spec spec.json [--split dev6] [--abandon recent:1.0,1.0]

A spec is a roster8 spec (an ML spec with "seeds", as specs8.ml); ``--abandon rule[:arg,arg]`` gives the ML the
named rule of ``abandon9.RULES`` (the comparators keep rule A1, the player's). ``screen`` plays one seed and scores
it against the frozen comparators (the 48 Part B tests of that seed, ml8.target on the seed replicated); ``full``
plays all 5 seeds and scores the Part B target (288 tests). Rows go to p9_runs/<name>/<split>_0_1500.jsonl
(resumable); the comparators' rows are PREREG8's (p8_runs/final8), played under rule A1 with the same code.
Development splits only (ml8.OPEN_SPLITS; dev6, devcheck, trainsel).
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
import specs8  # noqa: E402

RUNS = PIPE / "p9_runs"
N_WIN = 1500
_S: dict[str, Any] = {}


def parse_rule(text: str) -> tuple[str, tuple[float, ...]]:
    name, _, args = text.partition(":")
    return name, tuple(float(a) for a in args.split(",") if a)


def build(spec: dict[str, Any]) -> Any:
    """roster8.build, with the spec's optional "abandon" (rule name, args) attached as the policy's fetch rule.

    The rule "learned" takes the threshold as its argument and the seed's trigger network from "abandon_net".
    """
    import roster8

    from abr.eval.abandon9 import RULES, fetch_learned
    from abr.policy.stallnet import StallNet
    spec = dict(spec)
    rule, net = spec.pop("abandon", None), spec.pop("abandon_net", None)
    pol = roster8.build(spec)
    if rule and rule[0] == "learned":
        pol.fetch_rule = fetch_learned(pol, StallNet(str(PIPE.parent / net)), *rule[1])
    else:
        pol.fetch_rule = RULES[rule[0]](*rule[1]) if rule else None
    return pol


def _init(split: str, positions: list[int], specs: dict[str, Any]) -> None:
    import torch
    torch.set_num_threads(1)
    _S.update(wins=ml8.windows(split, positions), pols={k: build(v) for k, v in specs.items()})


def _one(i: int) -> dict[str, Any]:
    from p4 import metrics4, sim_config

    from abr.config import Config
    from abr.eval.abandon9 import use
    from abr.eval.simulator import simulate
    w, lad, sc = _S["wins"][i], Config().ladder, sim_config(True)
    out = {}
    for k, p in _S["pols"].items():
        with use(p.fetch_rule):
            out[k] = metrics4(simulate(p, w, lad, sc))
    return {"name": w.name, "m": out}


def play(split: str, positions: list[int], specs: dict[str, Any], path: Path) -> list[dict[str, Any]]:
    """ml8.play with each policy's own fetch rule; resumable in the same row format."""
    done: dict[int, dict[str, Any]] = {}
    if path.exists():
        for e in (json.loads(x) for x in path.read_text().splitlines() if x.strip()):
            done.setdefault(e["i"], {"name": e["row"]["name"], "m": {}})["m"].update(e["row"]["m"])
    n = len(positions)
    missing = {k: v for k, v in specs.items() if any(k not in done.get(i, {"m": {}})["m"] for i in range(n))}
    todo = [i for i in range(len(positions)) if any(k not in done.get(i, {"m": {}})["m"] for k in missing)]
    if todo:
        path.parent.mkdir(parents=True, exist_ok=True)
        with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_init,
                                 initargs=(split, positions, missing)) as ex, path.open("a") as fh:
            for i, r in zip(todo, ex.map(_one, todo, chunksize=2), strict=True):
                fh.write(json.dumps({"i": i, "row": r}) + "\n")
                fh.flush()
                done.setdefault(i, {"name": r["name"], "m": {}})["m"].update(r["m"])
    return [done[i] for i in range(len(positions))]


def count(t: dict[str, Any]) -> tuple[int, int]:
    tests = [v["pass"] for u in t["units"].values() for c in u["comparators"].values() for v in c["tests"].values()]
    return sum(tests), len(tests)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["screen", "full"])
    ap.add_argument("name")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--split", default="dev6", choices=ml8.OPEN_SPLITS)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--abandon", default="")
    a = ap.parse_args()
    spec = json.loads(Path(a.spec).read_text())
    ml = specs8.ml(spec)
    if a.abandon:
        rule = parse_rule(a.abandon)
        ml = {k: {**v, "abandon": rule} for k, v in ml.items()}
        if rule[0] == "learned":                            # seed k's own trigger network
            ml = {k: {**v, "abandon_net": f"pipeline/p9_models/abandon9_s{k.rsplit('_s', 1)[1]}.pt"}
                  for k, v in ml.items()}
    if a.cmd == "screen":
        ml = {f"ml_s{a.seed}": ml[f"ml_s{a.seed}"]}
    comps = specs8.comparators()
    pos = list(range(N_WIN))
    cand = play(a.split, pos, ml, RUNS / a.name / f"{a.split}_0_{N_WIN}.jsonl")
    base = ml8.play(a.split, pos, comps, ml8.RUNS / "final8" / f"{a.split}_0_{N_WIN}.jsonl")
    seeds = [a.seed] if a.cmd == "screen" else list(range(ml8.N_SEEDS))
    labs = {k: (f"ml_s{a.seed}" if a.cmd == "screen" else f"ml_s{k}") for k in range(ml8.N_SEEDS)}
    rows = [{"name": b["name"], "m": {**{k: b["m"][k] for k in comps}, **{f"ml_s{k}": c["m"][labs[k]] for k in labs}}}
            for b, c in zip(base, cand, strict=True)]
    for k in seeds:
        m = {x: float(np.mean([r["m"][f"ml_s{k}"][x] for r in rows]))
             for x in ("qoe_lin", "rebuffer_s", "stall_count", "longest_stall_s", "stalled", "bitrate_mbps",
                       "abandons")}
        print(f"[r9 {a.name} {a.split} s{k}] " + " ".join(f"{x} {v:.4f}" for x, v in m.items()), flush=True)
    t = ml8.target(rows)
    unit = t["units"]["mean"] if a.cmd == "screen" else t
    passed, of = count({"units": {"mean": t["units"]["mean"]}}) if a.cmd == "screen" else count(t)
    misses = [f"{c} {m}" for c, cc in t["units"]["mean"]["comparators"].items() for m, v in cc["tests"].items()
              if not v["pass"]]
    what = f"seed {a.seed}" if a.cmd == "screen" else "target"
    print(f"[r9 {a.name} {a.split}] {what}: {passed} of {of} tests; "
          f"misses ({'mean unit' if a.cmd == 'full' else 'seed'}): {', '.join(misses)}", flush=True)
    (RUNS / a.name / f"{a.cmd}_{a.split}.json").write_text(json.dumps({**unit, "passed": passed, "of": of}, indent=1))


if __name__ == "__main__":
    main()
