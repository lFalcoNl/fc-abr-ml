#!/usr/bin/env python3
"""PREREG8 development harness (Part B of CLOUD_AUDIT_WIN_PROMPT.md). Open data only: dev6 (dev-select-6,
2022-02-15..21), devcheck (2022-07-01..07) and TRAIN-select; it refuses every other split.

    cd abr_v2 && python ../pipeline/ml8.py play <run> --split dev6 --specs specs.json [--positions 0:1500]
    cd abr_v2 && python ../pipeline/ml8.py target <run> --specs specs.json        # the Part B target, printed

``specs.json`` maps a policy label to a roster8 spec. A label ``name_s{k}`` is seed k of ``name``; the ML is
``ml_s0..ml_s4``. The target (Part B, section 2 of the prompt), for the 5-seed mean and for each seed k:
- superior to every comparator on linear QoE and the five stall metrics;
- non-inferior on startup (margin max(10%, 0.25 s)) and bitrate (2% of the comparator's mean);
a comparator with seeds is paired seed for seed (ML seed k against comparator seed k) and by its 5-seed mean.
Same statistic as every claim here: one-sided recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))

RUNS = PIPE / "p8_runs"
OPEN_SPLITS = ("dev6", "devcheck", "trainsel")
SUPERIOR = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled")
HIGHER = {"qoe_lin": True, "bitrate_mbps": True}
NI = {"startup_s": (0.10, 0.25), "bitrate_mbps": (0.02, 0.0)}      # (share of |comparator mean|, floor)
N_SEEDS = 5
_S: dict[str, Any] = {}


def windows(split: str, positions: list[int]) -> list[Any]:
    if split == "dev6":
        import puffer6
        return puffer6.load("dev6", positions)
    if split == "devcheck":
        import puffer8
        return puffer8.load("devcheck", positions)
    if split == "trainsel":
        import puffer6
        return puffer6.load("train6", [8000 + p for p in positions])
    if split in ("confirm8", "test8"):                  # sealed: puffer8 refuses unless gate8 has opened it
        import puffer8
        return puffer8.load(split, positions)
    raise SystemExit(f"ml8 reads only open splits {OPEN_SPLITS}, not {split!r}")


def _init(split: str, positions: list[int], specs: dict[str, Any]) -> None:
    import torch
    torch.set_num_threads(1)
    import roster8
    _S.update(wins=windows(split, positions), pols={k: roster8.build(v) for k, v in specs.items()})


def _one(i: int) -> dict[str, Any]:
    from abr.config import Config
    from abr.eval.simulator import simulate
    from p4 import metrics4, sim_config
    w, lad, sc = _S["wins"][i], Config().ladder, sim_config(True)
    return {"name": w.name, "m": {k: metrics4(simulate(p, w, lad, sc)) for k, p in _S["pols"].items()}}


def play(split: str, positions: list[int], specs: dict[str, Any], path: Path) -> list[dict[str, Any]]:
    """Rows {"name", "m": {label: metrics}} per window; resumable (a row is written when its window is done).

    A policy already scored in the file for a window is not replayed; new labels are scored on every window."""
    done: dict[int, dict[str, Any]] = {}
    if path.exists():
        for e in (json.loads(x) for x in path.read_text().splitlines() if x.strip()):
            done.setdefault(e["i"], {"name": e["row"]["name"], "m": {}})["m"].update(e["row"]["m"])
    missing = {k: v for k, v in specs.items() if any(k not in done.get(i, {"m": {}})["m"] for i in range(len(positions)))}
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


def _seeded(labels: list[str]) -> dict[str, list[str]]:
    """{base name: [its labels]}: "x_s0".."x_s4" group under "x"; an unseeded label is its own group."""
    groups: dict[str, list[str]] = {}
    for lab in labels:
        m = re.fullmatch(r"(.+)_s(\d+)", lab)
        groups.setdefault(m.group(1) if m else lab, []).append(lab)
    return {k: sorted(v, key=lambda s: int(s.rsplit("_s", 1)[1]) if "_s" in s else 0) for k, v in groups.items()}


def target(rows: list[dict[str, Any]], seed: int = 1) -> dict[str, Any]:
    """The Part B target for every unit (5-seed mean, each seed) against every comparator; PASS if all pass."""
    from common import clustered_bootstrap, recording_of
    cl = [recording_of(r["name"]) for r in rows]
    groups = _seeded(list(rows[0]["m"]))
    ml = groups.pop("ml")
    if len(ml) != N_SEEDS:
        raise SystemExit(f"the ML needs {N_SEEDS} seeds, got {ml}")

    def col(lab: str, m: str) -> np.ndarray:
        return np.array([r["m"][lab][m] for r in rows])

    def unit(labs: list[str], m: str) -> np.ndarray:
        return np.mean([col(lab, m) for lab in labs], axis=0)

    out: dict[str, Any] = {"n_windows": len(rows), "units": {}}
    units = {"mean": (ml, None)} | {f"s{k}": ([ml[k]], k) for k in range(N_SEEDS)}
    for uname, (mls, k) in units.items():
        res: dict[str, Any] = {}
        for comp, labs in groups.items():
            base = labs if k is None or len(labs) == 1 else [labs[k]]
            tests = {}
            for m in SUPERIOR + tuple(NI):
                a, b = unit(mls, m), unit(base, m)
                diff = (a - b) if HIGHER.get(m) else (b - a)
                margin = max(NI[m][0] * abs(b.mean()), NI[m][1]) if m in NI else 0.0
                t = clustered_bootstrap(diff, cl, margin, 0.05, seed)
                p = t.p_ni if m in NI else t.p_sup
                tests[m] = {"diff": float(diff.mean()), "p": float(p),
                            "pass": bool(p < 0.05 and diff.mean() > -margin)}
            res[comp] = {"tests": tests, "pass": all(t["pass"] for t in tests.values())}
        out["units"][uname] = {"comparators": res, "pass": all(c["pass"] for c in res.values())}
    out["PASS"] = all(u["pass"] for u in out["units"].values())
    return out


def print_target(t: dict[str, Any]) -> None:
    print(f"Part B target PASS: {t['PASS']}  ({t['n_windows']} windows)")
    for uname, u in t["units"].items():
        for comp, c in u["comparators"].items():
            cells = " | ".join(f"{m[:8]} {v['diff']:+.4f} p{v['p']:.3f}{'' if v['pass'] else ' X'}" for m, v in c["tests"].items())
            print(f"  {uname:4s} vs {comp:12s} {'pass' if c['pass'] else 'FAIL'}: {cells}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["play", "target"])
    ap.add_argument("run")
    ap.add_argument("--split", default="dev6", choices=OPEN_SPLITS)
    ap.add_argument("--specs", required=True)
    ap.add_argument("--positions", default="0:1500")
    a = ap.parse_args()
    lo, hi = (int(x) for x in a.positions.split(":"))
    specs = json.loads(Path(a.specs).read_text())
    path = RUNS / a.run / f"{a.split}_{lo}_{hi}.jsonl"
    rows = play(a.split, list(range(lo, hi)), specs, path)
    rows = [{"name": r["name"], "m": {k: r["m"][k] for k in specs}} for r in rows]
    if a.cmd == "target":
        t = target(rows)
        (path.parent / f"target_{a.split}_{lo}_{hi}.json").write_text(json.dumps(t, indent=1))
        print_target(t)


if __name__ == "__main__":
    main()
