#!/usr/bin/env python3
"""Merge parallel single-seed baseline runs: keep the best seed by its own validation QoE.

Reads ART/<which>_s<seed>.pt and its meta for each seed, writes ART/<which>.pt and
<which>_meta.json exactly as scripts_retrain_baselines.py does for a sequential run, and prints
the "[<which>] SELECTED" line the finish chain waits for. It also states, per seed, whether the
validation curve had plateaued: no gain above 0.05 over the best of the first 85% of the run.

Usage: python scripts_merge_baseline_seeds.py ART which seed...
"""
import json
import shutil
import sys

art, which, seeds = sys.argv[1], sys.argv[2], [int(s) for s in sys.argv[3:]]
metas = {s: json.load(open(f"{art}/{which}_s{s}_meta.json")) for s in seeds}
plateau = {}
for s, m in metas.items():
    h = m.get("history") or []
    if h:
        cut = int(0.85 * len(h))
        early = max(v for _, _, v in h[:cut]); late = max(v for _, _, v in h[cut:])
        plateau[s] = {"best_first_85pct": early, "best_last_15pct": late, "plateaued": late <= early + 0.05}
best = max(seeds, key=lambda s: metas[s]["best_val_qoe"])
out = {"selected_seed": best, "seeds_tried": seeds, "per_seed_best_val": {s: metas[s]["best_val_qoe"] for s in seeds},
       "plateau": plateau, **metas[best]}
print(f"[{which}] plateau check {json.dumps(plateau)}")
# V11 amendment 1: a baseline still climbing is never compared. Without the SELECTED line the
# finish chain keeps waiting, and the run is extended first.
if plateau and not plateau[best]["plateaued"]:
    print(f"[{which}] NOT PLATEAUED: selected seed {best} still improving; extend before scoring", flush=True)
    sys.exit(2)
# released only now: an unreleased model never occupies <which>.pt
shutil.copy(f"{art}/{which}_s{best}.pt", f"{art}/{which}.pt")
json.dump(out, open(f"{art}/{which}_meta.json", "w"), indent=2, default=str)
print(f"[{which}] SELECTED seed={best} val={metas[best]['best_val_qoe']:.3f}", flush=True)
