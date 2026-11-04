"""Writes round10/grid.json (combinations on q4). NOT RUN. python3 -I build_grid10.py"""
import copy, hashlib, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "sim14"))
import candidate14 as CAND  # noqa: E402
Q4 = next(v for v in json.load(open(HERE.parent / "round9/grid.json"))["variants"] if v["id"] == "q4")
SW = lambda x: ("spec", {"stall_weight": float(x), "stall_weight_after": float(x)})
LD = lambda x: ("spec", {"low_dl_ratio": float(x)})
P02 = ("var", {"stall_p0": 0.02}); MU2 = ("var", {"stall_mu": 916.2})
COMBOS = {"t1": [SW(48), LD(1.5)], "t2": [SW(48), LD(1.0)], "t3": [SW(48), LD(1.0), P02], "t4": [SW(96), LD(1.5)],
          "t5": [SW(48), MU2, LD(1.5)], "t6": [SW(96), LD(1.0)]}
out = []
for vid, ls in COMBOS.items():
    v = copy.deepcopy(Q4); v["id"] = vid; sp, vr = {}, {}
    for k, d in ls:
        (sp if k == "spec" else vr).update(d)
    for s in v["specs"].values(): s.update(sp)
    v["variant"] = {**v["variant"], **vr}; v["overrides"] = {**v["overrides"], **sp}
    v["delta_from_q4"] = {"spec": sp, "variant": vr}; v["why"] = f"q4 + {sp} {vr}"
    v.pop("sha256", None); v["sha256"] = CAND.variant_sha(v); out.append(v)
grid = {"round": 10, "base": "q4 (round9/grid.json)", "sample": "round1/devtrain_sample.json", "harness": "round9/run9.py via round10/run10.py (comparators round8/runs, q4 round9/runs)",
        "selection": "round-8 rule; reference q4: score -0.108, 3 LOSS (hard/throughput/switches, hard/bola/switches, hard/fugu/bitrate_kbps)",
        "lever_check": "round10/results/ROUND10.md, round10.json",
        "note": "low_dl_ratio values 1.5 and 1.0 are interpolations between q4's 2.0 and the tested 0.75 (untested). stall_weight_after is raised with stall_weight (config requires stall_weight <= stall_weight_after).",
        "candidate14_needs": "variant key stall_mu (price per unit of p_stall above stall_p0; default 458.1, r6common PRICE), implemented in round10/run10.py install_mu; chunk0 and stall_p0 as in round9/grid.json.",
        "variants": out}
p = HERE / "grid.json"; p.write_text(json.dumps(grid, indent=1, sort_keys=True) + "\n")
print(hashlib.sha256(p.read_bytes()).hexdigest())
