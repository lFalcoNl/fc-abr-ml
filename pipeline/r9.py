#!/usr/bin/env python3
"""Research step R9 runner: controllers with their own abandonment rule (abr.eval.abandon9), on development data.

    cd abr_v2 && python ../pipeline/r9.py screen <name> --spec spec.json [--split dev6] [--seed 0] [--abandon oracle]
    cd abr_v2 && python ../pipeline/r9.py full <name> --spec spec.json [--split dev6] [--abandon recent:1.0,1.0]

A spec is a roster8 spec (an ML spec with "seeds", as specs8.ml); ``--abandon rule[:arg,arg]`` gives the ML the
named rule of ``abandon9.RULES`` (the comparators keep rule A1, the player's). ``screen`` plays one seed and scores
it against the frozen comparators (the 48 Part B tests of that seed, ml8.target on the seed replicated); ``full``
plays all 5 seeds and scores the Part B target (288 tests). Rows go to p9_runs/<name>/<split>_0_1500.jsonl
(resumable); the comparators' rows are PREREG8's (p8_runs/final8), played under rule A1 with the same code.
Development splits only: ml8.OPEN_SPLITS (dev6, devcheck, trainsel) and the spent sealed weeks (confirm8, test8),
which are opened only after their single pre-registered look is committed in TEST_LOOKS.jsonl; their comparator rows
are the looks' own (p8_runs/sealed8).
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
N_WIN = {"dev6": 1500, "devcheck": 1500, "trainsel": 1500, "confirm8": 1500, "test8": 3000}
SPENT = {"confirm8": "PREREG8C", "test8": "PREREG8D"}          # sealed week -> the pre-registration that read it
_S: dict[str, Any] = {}


SEALED: dict[str, tuple[Any, int]] = {}                      # filled only by gate9.py, after its checks


def windows(split: str, positions: list[int]) -> list[Any]:
    """ml8.windows, plus the spent sealed weeks (refused unless their look's result is committed) and the sealed
    weeks a gate has opened (``SEALED``: split -> (first day, windows kept))."""
    if split in SEALED:
        import puffer6
        puffer6.FIRST_DAY[split], puffer6.KEEP6[split] = SEALED[split]
        prev = puffer6.SEALED_OK
        puffer6.SEALED_OK = True
        try:
            return puffer6.load(split, positions)
        finally:
            puffer6.SEALED_OK = prev
    if split not in SPENT:
        return ml8.windows(split, positions)
    import subprocess
    looks = subprocess.run(["git", "-C", str(PIPE.parent), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"],
                           capture_output=True, text=True, check=True).stdout
    if not any(e.get("prereg") == SPENT[split] and e.get("event") == "result" and e.get("kind") == split
               for e in (json.loads(x) for x in looks.splitlines() if x.strip())):
        raise SystemExit(f"{split} is not spent: its pre-registered look has no committed result")
    import puffer8
    puffer8.SEALED_OK = True
    return puffer8.load(split, positions)


def base_rows_path(split: str) -> Path:
    """The frozen comparators' rows of a split (PREREG8's runs, or the spent look's own rows)."""
    return ml8.RUNS / "sealed8" / f"{split}_rows.jsonl" if split in SPENT else \
        ml8.RUNS / "final8" / f"{split}_0_{N_WIN[split]}.jsonl"


def parse_rule(text: str) -> tuple[str, tuple[float, ...]]:
    name, _, args = text.partition(":")
    return name, tuple(float(a) for a in args.split(",") if a)


class Tracked:
    """A comparator with the session's download history recorded, as the learned trigger reads it (ablation)."""

    def __init__(self, inner: Any) -> None:
        from abr.policy.rcabr6 import History
        self._inner, self._History = inner, History
        self._hist = History()

    @property
    def name(self) -> str:
        return str(self._inner.name)

    def reset(self) -> None:
        self._inner.reset()
        self._hist = self._History()

    def decide(self, state: Any) -> int:
        self._hist.observe(state)
        return int(self._inner.decide(state))


def build(spec: dict[str, Any]) -> Any:
    """roster8.build (or RC-ABR 10 for kind "ml10"), with the spec's optional "abandon" (rule name, args) attached as
    the policy's fetch rule.

    The rule "learned" takes the threshold as its argument and the seed's trigger network from "abandon_net"; a seed's
    "abandon_threshold" replaces the rule's threshold.
    """
    import roster8

    from abr.eval.abandon9 import RULES, fetch_learned
    from abr.policy.stallnet import StallNet
    spec = dict(spec)
    rule, net = spec.pop("abandon", None), spec.pop("abandon_net", None)
    threshold = spec.pop("abandon_threshold", None)          # a seed's own trigger threshold (the rule's first argument)
    if rule and rule[0] == "learned" and threshold is not None:
        rule = (rule[0], (float(threshold), *rule[1][1:]))
    if spec.get("kind") == "ml10":               # RC-ABR 9 + the low-rung no-drain cap (abr.policy.rcabr10)
        from abr.policy.rcabr9 import RCABR9Config
        from abr.policy.rcabr10 import load_rcabr10
        low = {k: spec.pop(k) for k in ("low_kbps", "low_dl_ratio") if k in spec}
        cfg = {k: v for k, v in spec.items() if k not in ("kind", "net_path", "ttp_net", "stall_net")}
        pol = load_rcabr10(str(PIPE.parent / spec["net_path"]), str(PIPE.parent / spec["ttp_net"]),
                           str(PIPE.parent / spec["stall_net"]), RCABR9Config(**cfg), **low)
    else:
        pol = roster8.build(spec)
    if rule and rule[0] == "learned" and not hasattr(pol, "_hist"):
        pol = Tracked(pol)                       # a comparator given the ML's trigger (ablation): track its history
    if rule and rule[0] == "learned":
        pol.fetch_rule = fetch_learned(pol, StallNet(str(PIPE.parent / net)), *rule[1])
    else:
        pol.fetch_rule = RULES[rule[0]](*rule[1]) if rule else None
    return pol


def _init(split: str, positions: list[int], specs: dict[str, Any]) -> None:
    import torch
    torch.set_num_threads(1)
    _S.update(wins=windows(split, positions), pols={k: build(v) for k, v in specs.items()})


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


CAL_N = 1000                                     # TRAIN-select positions 0..999 (train6 8000..8999)


def calibrate(a: Any) -> None:
    """cal: the family at every stall price of the grid, and the comparators, on TRAIN-select (resumable);
    calfit: each seed's price where its TRAIN-select QoE crosses TTP-MPC's plus ``margin`` (linear in log price,
    clamped to the grid), written to p8_specs/<out> with the spec's other settings. No dev data is read."""
    pos = list(range(CAL_N))
    comps = specs8.comparators()
    base = play("trainsel", pos, comps, RUNS / "comps_trainsel" / f"trainsel_0_{CAL_N}.jsonl")
    target = float(np.mean([r["m"]["ttp_mpc"]["qoe_lin"] for r in base])) + a.margin
    prices = [float(x) for x in a.prices.split(",")]
    spec = json.loads(Path(a.spec).read_text())
    rule = parse_rule(a.abandon)
    qoe: dict[float, list[float]] = {}
    for pr in prices:
        ml = {}
        for k, v in specs8.ml(json.loads(json.dumps(spec))).items():
            ml[k] = {**v, "stall_price": pr, "abandon": rule,
                     "abandon_net": f"pipeline/p9_models/abandon9{a.net_tag}_s{k.rsplit('_s', 1)[1]}.pt"}
        rows = play("trainsel", pos, ml, RUNS / f"{a.name}{pr:g}" / f"trainsel_0_{CAL_N}.jsonl")
        qoe[pr] = [float(np.mean([r["m"][f"ml_s{k}"]["qoe_lin"] for r in rows])) for k in range(ml8.N_SEEDS)]
        print(f"[r9 cal {a.name}] price {pr:g}: TRAIN-select QoE by seed " + " ".join(f"{q:.4f}" for q in qoe[pr]),
              flush=True)
    if a.cmd == "cal":
        return
    xs = [float(np.log(pr)) for pr in prices]
    chosen = []
    for k in range(ml8.N_SEEDS):
        ys = [qoe[pr][k] for pr in prices]
        pr_k = prices[0] if target >= ys[0] else prices[-1]          # QoE falls as the price rises
        for j in range(len(prices) - 1):
            if min(ys[j], ys[j + 1]) <= target <= max(ys[j], ys[j + 1]) and ys[j] != ys[j + 1]:
                t = (target - ys[j]) / (ys[j + 1] - ys[j])
                pr_k = float(np.exp(xs[j] + t * (xs[j + 1] - xs[j])))
                break
        chosen.append(round(pr_k, 1))
    print(f"[r9 calfit {a.name}] TTP-MPC TRAIN-select QoE {target - a.margin:.4f}, target {target:.4f}; "
          f"prices by seed {chosen}", flush=True)
    for k, sd in enumerate(spec["seeds"]):
        sd["stall_price"] = chosen[k]
    (PIPE / "p8_specs" / a.out).write_text(json.dumps(spec, indent=1))
    (RUNS / f"calfit_{a.name}.json").write_text(json.dumps({"target": target, "margin": a.margin, "prices": chosen,
                                                            "table": {str(k): v for k, v in qoe.items()}}, indent=1))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["screen", "full", "ablation", "cal", "calfit"])
    ap.add_argument("--prices", default="100,250,500,750,1000")
    ap.add_argument("--margin", type=float, default=0.05, help="calfit: TRAIN-select QoE target above TTP-MPC's")
    ap.add_argument("--out", default="")
    ap.add_argument("name")
    ap.add_argument("--spec", default="")
    ap.add_argument("--split", default="dev6", choices=(*ml8.OPEN_SPLITS, *SPENT))
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--abandon", default="")
    ap.add_argument("--net-tag", default="", help="the learned trigger's version: p9_models/abandon9<tag>_s<k>.pt")
    a = ap.parse_args()
    if a.cmd in ("cal", "calfit"):
        calibrate(a)
        return
    if a.cmd == "ablation":                          # the comparators with the ML's trigger (network of seed 0)
        rule = parse_rule(a.abandon)
        comps = {f"{k}_trig": {**v, "abandon": rule, "abandon_net": f"pipeline/p9_models/abandon9{a.net_tag}_s0.pt"}
                 for k, v in specs8.comparators().items()}
        rows = play(a.split, list(range(N_WIN[a.split])), comps, RUNS / a.name / f"{a.split}_0_{N_WIN[a.split]}.jsonl")
        for k in comps:
            m = {x: float(np.mean([r["m"][k][x] for r in rows]))
                 for x in ("qoe_lin", "rebuffer_s", "stall_count", "longest_stall_s", "stalled", "bitrate_mbps")}
            print(f"[r9 {a.name} {a.split} {k}] " + " ".join(f"{x} {v:.4f}" for x, v in m.items()), flush=True)
        return
    spec = json.loads(Path(a.spec).read_text())
    ml = specs8.ml(spec)
    if a.abandon:
        rule = parse_rule(a.abandon)
        ml = {k: {**v, "abandon": rule} for k, v in ml.items()}
        if rule[0] == "learned":                            # seed k's own trigger network
            ml = {k: {**v, "abandon_net": f"pipeline/p9_models/abandon9{a.net_tag}_s{k.rsplit('_s', 1)[1]}.pt"}
                  for k, v in ml.items()}
    if a.cmd == "screen":
        ml = {f"ml_s{a.seed}": ml[f"ml_s{a.seed}"]}
    comps = specs8.comparators()
    pos = list(range(N_WIN[a.split]))
    cand = play(a.split, pos, ml, RUNS / a.name / f"{a.split}_0_{len(pos)}.jsonl")
    base = ml8.play(a.split, pos, {}, base_rows_path(a.split))       # cached rows only: nothing is replayed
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
