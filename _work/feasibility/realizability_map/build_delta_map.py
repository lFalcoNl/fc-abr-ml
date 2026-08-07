#!/usr/bin/env python3
"""Join the certified sim optima (dp_full_grid.json) with the browser replay
results (browser_replay_results/) into the completed Delta realizability map.

Delta = V_sim (executable certified schedule, re-simulated exactly) minus
V_browser (the same schedule replayed tick-by-tick in the unmodified player,
scored by the committed linear-QoE scorer at mu = 16). Pairs whose replay never
passed the harness's 45 s startup-fill gate are reported as startup_gate_failed,
never dropped.

Run: python3 _work/feasibility/realizability_map/build_delta_map.py
"""
import glob
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
HERE = os.path.dirname(os.path.abspath(__file__))

spec = importlib.util.spec_from_file_location(
    "scorer", os.path.join(ROOT, "scripts/score_linear_qoe.py"))
scorer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scorer)

grid = json.load(open(os.path.join(HERE, "dp_full_grid.json")))
sim = {}
for name, v in grid["scenarios"].items():
    for e in v["per_seed"]:
        sim[f"{name}_seed{e['seed']}"] = e

browser = {}
for f in sorted(glob.glob(os.path.join(HERE, "browser_replay_results/*.json"))):
    m = re.match(r"R\d+_dp_replay_(.+_seed\d+)\.json$", os.path.basename(f))
    if not m:
        continue
    d = json.load(open(f))
    s = d.get("summary", {})
    stall = s.get("stall_seconds", 0) or 0
    browser[m.group(1)] = {
        "v_browser_mu16": scorer.linear_qoe(d["results"], stall, scorer.MU_PRIMARY),
        "stall_s": stall,
        "bitrate_mbps": (s.get("mean_bitrate", 0) or 0) / 1000.0,
        "ticks": len(d["results"]),
    }

out, deltas = {}, []
for key, e in sorted(sim.items()):
    row = {"scenario": e["scenario"], "seed": e["seed"],
           "v_sim_exec": e["exec_qoe"], "dp_bracket": e["bracket"],
           "sim_stall_s": e["stall_s"]}
    if key in browser:
        b = browser[key]
        row.update(b)
        row["delta"] = round(e["exec_qoe"] - b["v_browser_mu16"], 3)
        deltas.append((key, row["delta"], b["stall_s"]))
    else:
        row["status"] = ("startup_gate_failed: replay never passed the "
                         "harness 45 s startup-fill gate under real transport")
    out[key] = row

meta = {
    "mu": 16.0,
    "measured_pairs": len(deltas),
    "startup_gate_failed_pairs": sorted(set(sim) - set(browser)),
    "scorer": "scripts/score_linear_qoe.py::linear_qoe (committed)",
    "definition": "delta = v_sim_exec - v_browser_mu16 on the identical certified schedule",
}
json.dump({"_meta": meta, "pairs": out},
          open(os.path.join(HERE, "delta_map_full40.json"), "w"), indent=1)

deltas.sort(key=lambda x: x[1])
n = len(deltas)
tight = [d for _, d, _ in deltas if d <= 0.5]
partial = [d for _, d, _ in deltas if 0.5 < d <= 2.0]
collapse = [d for _, d, _ in deltas if d > 2.0]
print(f"measured {n}/40; startup-gate failures: {meta['startup_gate_failed_pairs']}")
print(f"delta <= 0.5 (transport-realizable): {len(tight)}")
print(f"0.5 < delta <= 2.0 (partly realizable): {len(partial)}")
print(f"delta > 2.0 (collapse): {len(collapse)}")
print("min/median/max delta:",
      deltas[0][1], deltas[n // 2][1], deltas[-1][1])
print("five best:", [(k, d) for k, d, _ in deltas[:5]])
print("five worst:", [(k, d) for k, d, _ in deltas[-5:]])
