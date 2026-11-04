"""Writes round11/grid2.json and nets2.json: t4's planner settings with ALL retrained nets (forecaster rc8_g8c14_s<k>, TTP 5+k, stall V1 s<k>;
abandon net unchanged) x stall_weight {24,48,96,192} x stall_p0 {0.002,0.005,0.02}. NOT RUN. python3 -I build_grid2.py"""
import copy, hashlib, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(W3 / "sim14"))
import candidate14 as CAND  # noqa: E402
OUT = W3 / "retrain/out/V1"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
T4 = next(v for v in json.load(open(W3 / "round10/grid.json"))["variants"] if v["id"] == "t4")
nets = {"forecaster": {f"s{k}": {"path": f"retrain/out/V1/models/rc8_g8c14_s{k}.pt", "sha256": sha(OUT / f"models/rc8_g8c14_s{k}.pt"), "source": "origin/r14-w3-runner-5"} for k in range(5)},
        "ttp": {f"s{5+k}": {"path": f"retrain/out/V1/ttp/ttp8_parity14_s{5+k}.npz", "sha256": sha(OUT / f"ttp/ttp8_parity14_s{5+k}.npz"), "source": "origin/r14-w3-runner-4"} for k in range(5)},
        "stall": {f"s{k}": {"path": f"retrain/out/V1/stall/stall10_s{k}.pt", "sha256": sha(OUT / f"stall/stall10_s{k}.pt"), "source": "origin/r14-w3-runner-6"} for k in range(5)},
        "note": "fetched with git show from the runner branches into the gitignored retrain/out/V1; not committed"}
(HERE / "nets2.json").write_text(json.dumps(nets, indent=1))
out = []
for i, (sw, p0) in enumerate([(sw, p0) for sw in (24, 48, 96, 192) for p0 in (0.002, 0.005, 0.02)], 1):
    v = copy.deepcopy(T4); vid = f"u{i}"; v["id"] = vid
    for key, s in v["specs"].items():
        k = int(key.rsplit("s", 1)[1])
        s["net_path"] = str(OUT / f"models/rc8_g8c14_s{k}.pt"); s["ttp_net"] = str(OUT / f"ttp/ttp8_parity14_s{5+k}.npz"); s["stall_net"] = str(OUT / f"stall/stall10_s{k}.pt")
        s["stall_weight"] = float(sw); s["stall_weight_after"] = float(max(sw, 24.0))
    v["variant"] = {**v["variant"], "stall_p0": p0}
    v["overrides"] = {**v["overrides"], "stall_weight": float(sw), "stall_weight_after": float(max(sw, 24.0))}
    v["delta_from_t4"] = {"nets": "forecaster+ttp+stall retrained (nets2.json)", "stall_weight": sw, "stall_p0": p0}
    v["why"] = f"t4 settings + all retrained nets, stall_weight {sw}, stall_p0 {p0}"
    v.pop("sha256", None); v["sha256"] = CAND.variant_sha(v); out.append(v)
g = {"round": "11 part 2", "base": "t4 (round10/grid.json) planner settings; net paths are absolute paths to the gitignored retrain/out/V1 files (hashes in nets2.json)",
     "reference": "t4 with the original nets (round10 rows)", "harness": "round11/run11.py machinery (round9/10 harness); round-8 analysis",
     "note": "stall_weight_after = max(stall_weight, 24) (config requires stall_weight <= stall_weight_after); stall_mu 458.1 default", "variants": out}
p = HERE / "grid2.json"; p.write_text(json.dumps(g, indent=1, sort_keys=True) + "\n")
print(hashlib.sha256(p.read_bytes()).hexdigest(), [(v["id"], v["delta_from_t4"]["stall_weight"], v["delta_from_t4"]["stall_p0"]) for v in out])
