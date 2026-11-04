"""W3 round 11 part 2: grid2.json (t4 settings + forecaster/TTP/stall retrained nets) on the 300 windows; reference ml_t4 (round10 rows).
  python3 -I run11b.py check | play --shard K/N | gzip       (R11_ARMS overrides the arm list; default all 12 u-variants)"""
from __future__ import annotations
import json, os, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run11  # noqa: E402  (imports run10/run9 patches)
import run9  # noqa: E402
import candidate14 as CAND  # noqa: E402

GRID2 = json.loads((HERE / "grid2.json").read_text())["variants"]
for v in GRID2:
    run9.GRID[v["id"]] = v
    run9.LEVERS[v["id"]] = {"variant": v["variant"]}
run9.HERE = HERE
run9.ARMS = [f"ml_{x}" for x in (os.environ.get("R11_ARMS") or ",".join(v["id"] for v in GRID2)).split(",")]
_orig = CAND.check_environment


def _old(path, key):
    m = re.search(r"rc8_g8c14_s(\d)", path)
    if m: return f"pipeline/p8_models/rc8_g8c_s{m.group(1)}.pt"
    m = re.search(r"ttp8_parity14_s(\d)", path)
    if m: return f"pipeline/p8_models/ttp8_parity_s{m.group(1)}.npz"
    m = re.search(r"stall10_s(\d)\.pt", path)
    if m and "retrain" in path: return f"pipeline/p10_models/stall10_s{m.group(1)}.pt"
    return path


CAND.check_environment = lambda cfg, spec: _orig(cfg, {**spec, **{k: _old(spec[k], k) for k in ("net_path", "ttp_net", "stall_net")}})


def check():
    import gzip
    import sim14, run8
    sim14.init(); run8.install_ml(); run9.install()
    ref = {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(run9.HERE.parent / "round10/runs/ml_t4.jsonl.gz", "rt"))}
    for vid in ("u8",):
        run9._cur[0] = vid
        for sd in (0, 3):
            c = sim14.ml_candidate(sd); inner = getattr(c.policy, "inner", c.policy)
            print(vid, "seed", sd, type(inner).__name__, "forecaster:", type(getattr(inner, "_fc", getattr(inner, "forecaster", None))).__name__, flush=True)
        n = 0
        for (s, i) in [("rp9", 0), ("rp13", 8), ("rp13", 24), ("rp13", 500), ("rp9", 40), ("rp13", 1066)]:
            w = sim14._D["C"].window(s, i)
            m = sim14.score14.score14(sim14.session("ml", w, i % 5), 50)
            r = ref[(s, i)]["m"]; n += m["yin_qoe"] != r["yin_qoe"]
            print(" ", s, i, round(m["yin_qoe"], 2), "t4:", round(r["yin_qoe"], 2), round(m["vmaf_mean"], 2), round(r["vmaf_mean"], 2), flush=True)
        print("changed", n, "/6")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "check": check()
    elif c == "gzip": run9.gz()
    else:
        k, n = map(int, sys.argv[sys.argv.index("--shard") + 1].split("/"))
        run9.run(k, n)
