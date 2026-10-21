#!/usr/bin/env python3
"""PREREG8 Part B iterations: score an ML candidate against the final comparator roster on open data.

    cd abr_v2 && python ../pipeline/iter8.py <name> --spec cand.json [--split dev6] [--seeds 0,1,2,3,4]

``cand.json``: a roster8 ML spec with "seeds": [{"net_path", "ttp_net"}, ...] (specs8.ml). The candidate's rows go
to p8_runs/iter8/<name>/<split>_0_1500.jsonl, the comparators' to p8_runs/final8/<split>_0_1500.jsonl (both
resumable, the comparators played once and shared by every candidate). With all 5 seeds it prints the Part B target
(ml8.target) and the number of its tests passed (the progress measure, out of 288). With fewer seeds (a screen) it
prints, for each seed k given, the 48 tests of ML seed k against comparator seed k.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

import ml8  # noqa: E402
import specs8  # noqa: E402

N_WIN = 1500


def count(t: dict) -> tuple[int, int]:
    tests = [v["pass"] for u in t["units"].values() for c in u["comparators"].values() for v in c["tests"].values()]
    return sum(tests), len(tests)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--split", default="dev6", choices=ml8.OPEN_SPLITS)
    ap.add_argument("--seeds", default="0,1,2,3,4")
    a = ap.parse_args()
    seeds = [int(s) for s in a.seeds.split(",")]
    ml_specs = specs8.ml(json.loads(Path(a.spec).read_text()))
    ml_specs = {k: v for k, v in ml_specs.items() if int(k.rsplit("_s", 1)[1]) in seeds}
    comps = specs8.comparators()
    pos = list(range(N_WIN))
    cand = ml8.play(a.split, pos, ml_specs, ml8.RUNS / "iter8" / a.name / f"{a.split}_0_{N_WIN}.jsonl")
    base = ml8.play(a.split, pos, comps, ml8.RUNS / "final8" / f"{a.split}_0_{N_WIN}.jsonl")
    out_dir = ml8.RUNS / "iter8" / a.name
    if len(seeds) == ml8.N_SEEDS:
        rows = [{"name": b["name"], "m": {**{k: b["m"][k] for k in comps}, **{k: c["m"][k] for k in ml_specs}}}
                for b, c in zip(base, cand, strict=True)]
        t = ml8.target(rows)
        t["passed"], t["of"] = count(t)
        (out_dir / f"target_{a.split}.json").write_text(json.dumps(t, indent=1))
        ml8.print_target(t)
        print(f"[iter8 {a.name} {a.split}] target tests passed: {t['passed']} of {t['of']}")
        return
    for k in seeds:
        labs = {lab: lab for lab in comps if not lab.endswith(tuple(f"_s{j}" for j in range(5))) or lab.endswith(f"_s{k}")}
        rows = [{"name": b["name"], "m": {**{f"ml_s{j}": c["m"][f"ml_s{k}"] for j in range(5)},
                                          **{lab.rsplit("_s", 1)[0] if lab.endswith(f"_s{k}") else lab: b["m"][lab]
                                             for lab in labs}}}
                for b, c in zip(base, cand, strict=True)]
        t = ml8.target(rows)
        u = t["units"]["mean"]
        n_pass = sum(v["pass"] for c in u["comparators"].values() for v in c["tests"].values())
        print(f"[iter8 {a.name} {a.split}] screen seed {k}: {n_pass} of 48 tests passed")
        for comp, c in u["comparators"].items():
            cells = " | ".join(f"{m[:8]} {v['diff']:+.4f} p{v['p']:.3f}{'' if v['pass'] else ' X'}" for m, v in c["tests"].items())
            print(f"  vs {comp:16s} {'pass' if c['pass'] else 'FAIL'}: {cells}")
        (out_dir / f"screen_{a.split}_s{k}.json").write_text(json.dumps({**t, "passed": n_pass, "of": 48}, indent=1))


if __name__ == "__main__":
    main()
