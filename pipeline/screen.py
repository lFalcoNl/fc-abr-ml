#!/usr/bin/env python3
"""Cheap dev screen before a full candidate (CLOUD_LOOP_PROMPT section 4.2): one forecaster seed, a fixed
1-in-5 subset of the dev windows (sorted names, every 5th), against the tuned best baseline.

    cd abr_v2 && python ../pipeline/screen.py <base_candidate.json> <variants.json> <tag>

variants.json: {"name": {cfg overrides}, ...}; "c1" (no overrides) is always included as the reference.
Prints per variant: mean QoE, QoE minus the baseline (all / stall-free), switches, P.1203, stalled share.
Dev data only; a screen never decides a test look (only the full 5-seed dev gate can).
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from common import PIPE, assign_scenarios, baseline_roster, load_json, metrics_of
from dev_eval import dev_windows

_S: dict = {}


def _init(specs: dict, params: dict, wins: list) -> None:
    import torch
    import scripts_real10_v4 as V4
    torch.set_num_threads(1)
    pols = {"bola": baseline_roster(params)["bola"]}
    pols.update({k: V4.policy(k, s) for k, s in specs.items()})
    _S["pols"], _S["wins"] = pols, wins


def _one(i: int) -> dict:
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    cfg = Config()
    w = _S["wins"][i]
    return {"name": w.name, "m": {k: metrics_of(simulate(p, w, cfg.ladder, SimConfig(policy=cfg.policy)))
                                  for k, p in _S["pols"].items()}}


def main() -> None:
    cand = load_json(sys.argv[1])
    var = {"c1": {}, **load_json(sys.argv[2])}
    base = cand["seeds"][0]["spec"]
    specs = {k: {**base, "cfg": {**base["cfg"], **v}} for k, v in var.items()}
    allw = dev_windows()
    scen = assign_scenarios(allw)
    only = [x for x in os.environ.get("SCREEN_SCEN", "").split(",") if x]
    # SCREEN_SCEN=L9,L10: every window of those scenarios (duplicated names kept once) instead of every 5th
    wins = sorted({w.name: w for w in allw if scen[w.name]["scenario"] in only}.values(), key=lambda w: w.name) \
        if only else sorted(allw, key=lambda w: w.name)[::5]
    out = PIPE / "dev_runs" / "screens" / sys.argv[3]
    out.mkdir(parents=True, exist_ok=True)
    # resumable: each finished window is appended to partial.jsonl, and a restart skips those windows
    part = out / "partial.jsonl"
    done = {}
    if part.exists():
        for line in part.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                done[r["name"]] = r
    todo = [i for i, w in enumerate(wins) if w.name not in done]
    print(f"screen {sys.argv[3]}: {len(done)} of {len(wins)} windows already done, {len(todo)} to run", flush=True)
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", str(os.cpu_count() or 2))), initializer=_init,
                             initargs=(specs, cand["baseline_params"], wins)) as ex, part.open("a") as fh:
        for r in ex.map(_one, todo, chunksize=1):
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            done[r["name"]] = r
            print(f"done {len(done)}/{len(wins)}", flush=True)
    rows = [done[w.name] for w in wins]
    (out / "rows.json").write_text(json.dumps({"variants": var, "rows": rows}))
    lines = [f"screen {sys.argv[3]}: {len(rows)} dev windows ({'scenarios ' + ','.join(only) if only else 'every 5th'}), forecaster seed 0, vs tuned BOLA\n",
             "| variant | QoE | dQoE | dQoE stall-free | dQoE hard (L6-L10) | switches | dSwitches | P.1203 | dP.1203 | stalled |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for k in var:
        d = np.array([r["m"][k]["qoe"] - r["m"]["bola"]["qoe"] for r in rows])
        sf = [r for r in rows if r["m"][k]["any_stall"] == 0 and r["m"]["bola"]["any_stall"] == 0]
        hard = [r for r in rows if scen[r["name"]]["level"] == "hard"]
        f = lambda key, rs=rows, n=k: float(np.mean([r["m"][n][key] for r in rs]))  # noqa: E731
        lines.append(f"| {k} | {f('qoe'):.3f} | {d.mean():+.3f} | "
                     f"{np.mean([r['m'][k]['qoe'] - r['m']['bola']['qoe'] for r in sf]):+.3f} | "
                     f"{np.mean([r['m'][k]['qoe'] - r['m']['bola']['qoe'] for r in hard]):+.3f} | "
                     f"{f('switches'):.2f} | {f('switches') - f('switches', n='bola'):+.2f} | {f('p1203'):.3f} | "
                     f"{f('p1203') - f('p1203', n='bola'):+.4f} | {f('any_stall'):.3f} |")
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
