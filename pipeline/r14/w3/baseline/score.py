"""Score r11c (full_ml_s0..4, D3 rows) vs the released arms on P with claim13.sim_target."""
import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path[:0] = ["/home/user/fc-abr-fable/pipeline", "/home/user/fc-abr-fable/abr_v2/src"]
import numpy as np
import claim13
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); import play_released as pr
ARMS = pr.ARMS
pos = pr.positions()
def load(p):
    return {e["i"]: e for e in (json.loads(x) for x in Path(p).read_text().splitlines() if x.strip())}
labs = [f"full_ml_s{k}" for k in range(5)]
d3 = HERE.parent.parent / "t1" / "d3rows" / "rp9"
got = {l: load(d3 / f"{l}.jsonl") for l in labs} | {f"released_{a}": load(HERE / "rows" / f"released_{a}.jsonl") for a in ARMS}
for l, d in got.items():
    assert all(i in d for i in pos), (l, sum(i not in d for i in pos))
rows = []
for i in pos:
    names = {got[l][i]["name"] for l in got}
    assert len(names) == 1, (i, names)
    rows.append({"name": got[labs[0]][i]["name"], "m": {l: got[l][i]["m"] for l in got}})
comps = {a: f"released_{a}" for a in ARMS}
t = claim13.sim_target(rows, labs, comps, claim13.SEED_DECIDE)
metrics = ["qoe_lin","rebuffer_s","rebuffer_ratio","stall_count","longest_stall_s","stalled","p1203","startup_s","bitrate_mbps","ssim_db","ssim_qoe","abandons"]
means = {l: {m: float(np.mean([r["m"][l][m] for r in rows])) for m in metrics} for l in got}
means["r11c_5seed_mean"] = {m: float(np.mean([means[l][m] for l in labs])) for m in metrics}
out = {"n_windows": len(pos), "means": means, "sim_target": t}
(HERE / "score.json").write_text(json.dumps(out, indent=1))
L = [f"# W3 baseline: r11c vs released comparators, rp9 P (n={len(pos)}), physics v5, simulator only", "",
     "## Per-arm means", "", "| arm | " + " | ".join(metrics) + " |", "|---|" + "---|" * len(metrics)]
for k in ["r11c_5seed_mean"] + [f"released_{a}" for a in ARMS]:
    L.append(f"| {k} | " + " | ".join(f"{means[k][m]:.4f}" for m in metrics) + " |")
L += ["", f"## claim13 sim_target: {t['passed']} of {t['of']} tests pass (all units)", ""]
for u in t["units"]:
    L += [f"### unit {u}" + (" (5-seed mean)" if u == "mean" else ""), "", "| comparator | metric | diff | p | pass |", "|---|---|---|---|---|"]
    for c, cc in t["units"][u]["comparators"].items():
        for m, v in cc["tests"].items():
            L.append(f"| {c} | {m} | {v['diff']:+.4f} | {v['p']:.4g} | {v['pass']} |")
        for m, v in cc["secondary"].items():
            L.append(f"| {c} | {m} (secondary) | {v.get('diff', float('nan')):+.4f} | {v.get('p', float('nan')):.4g} | - |")
    L.append("")
(HERE / "score.md").write_text("\n".join(L))
print("\n".join(L[:60]))
