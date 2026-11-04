"""Writes round9/grid.json: combinations of the round-9 levers on n2. NOT RUN (no rows). python3 -I build_grid9.py"""
import copy, hashlib, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round8")); sys.path.insert(0, str(HERE.parent / "sim14"))
import run8, candidate14 as CAND  # noqa: E402

LEV = {"c2": ("variant", {"chunk0": "rung2"}), "r30": ("spec", {"stall_weight": 24.0}), "sw2": ("spec", {"switch_weight": 2.0}),
       "sw4": ("spec", {"switch_weight": 4.0}), "p05": ("variant", {"stall_p0": 0.05})}
COMBOS = {"q1": ["c2", "r30"], "q2": ["c2", "r30", "sw2"], "q3": ["c2", "r30", "sw4"], "q4": ["c2", "r30", "p05"],
          "q5": ["c2", "r30", "sw2", "p05"], "q6": ["c2", "r30", "sw4", "p05"]}
n2 = run8.variant("n2")
out = []
for vid, ls in COMBOS.items():
    v = copy.deepcopy(n2); v["id"] = vid
    sp, vr = {}, {}
    for l in ls:
        (sp if LEV[l][0] == "spec" else vr).update(LEV[l][1])
    for s in v["specs"].values():
        s.update(sp)
    v["variant"] = {**v["variant"], **vr}
    v["overrides"] = {**v["overrides"], **sp}
    v["delta_from_n2"] = {"levers": ls, "spec": sp, "variant": vr}
    v["why"] = "n2 + " + " + ".join(ls)
    v.pop("sha256", None); v.pop("delta_from_k3", None)
    v["sha256"] = CAND.variant_sha(v)
    out.append(v)
grid = {
    "round": 9, "base": "n2 (round4/grid_v2.json, sha256 47d3547c...)", "sample": "round1/devtrain_sample.json (150 all + 150 hard, even positions)",
    "harness": "round8/run8.py + analyze8.py (sim14: K=50, start after 1 segment, no first-download model, dashjs14 arms, pinned W2 metrics; ML unit seed i%5; comparator rows reused from round8/runs)",
    "selection": "round-2 score (min z over {all,hard} x 4 scored comparators x 3 primaries); feasible = no primary/secondary cell (excl. startup) with CI wholly on the comparator side; compare against n2 (score -0.425, 23 LOSS cells)",
    "lever_check": "round9/results/ROUND9.md, round9.json (single levers on n2, 300 windows)",
    "candidate14_needs": {
        "chunk0": "new frozen variant key. 'rung2': the candidate returns rung 2 for the first segment (k=0, before any download); absent/'rung0': today's rung 0. "
                  "candidate14.build must pass the variant WITHOUT chunk0 to the policy builder and expose Candidate.chunk0_rung (or decide at k=0). The sim14 harness must take the ML arm's first rung from it (sim14.policy_for returns 0 for 'ml' today; round9/run9.py patches it) and the browser decider must apply it at k=0. "
                  "The planner variant ('planner': the planner's own choice at k=0 from buffer 0, playing False, the RTT of the manifest request and a frozen prior goodput as a one-sample history, policy reset afterwards) picked rung 0 in 300/300 windows for prior 1500 and 4000 kbps, so it is identical to rung 0 and is NOT in the grid.",
        "stall_p0": "variant key 'stall_p0': value -= 458.1 * max(0, p_stall - p0) per rung (round6/r6common.py R1). candidate14.build calls r4common.build_ml, which ignores it: it must build through round6 r6common.build_ml (-> round5 -> round4), and the frozen config must pin round5/r5common.py and round6/r6common.py.",
        "switch_weight/stall_weight": "spec keys, already honoured by the spec builder (no code change).",
    },
    "variants": out,
}
p = HERE / "grid.json"
p.write_text(json.dumps(grid, indent=1, sort_keys=True) + "\n")
print(hashlib.sha256(p.read_bytes()).hexdigest(), [(v["id"], v["sha256"][:10]) for v in out])
