"""W3 round 11 part 1: q4 / t4 with the retrained nets (retrain/out/V1: TTP set 5+k, stall V1 seed k per ML seed k; forecaster net_path and
abandon net unchanged). Arms ml_q4n, ml_t4n (new nets); ml_q4 (round9 rows) and ml_t4 (round10 rows) are reused. Dev-train even windows, ML unit i%5.
  python3 -I run11.py nets | check | play --shard K/N | gzip
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(W3 / "round10"))
import run10  # noqa: E402  (patches run9, installs stall_mu, redirects the frozen config)
import run9  # noqa: E402
import candidate14 as CAND  # noqa: E402

OUT = W3 / "retrain/out/V1"
REPO = Path(__file__).resolve().parents[4]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def new_paths(k):
    return str(OUT / f"ttp/ttp8_parity14_s{5 + k}.npz"), str(OUT / f"stall/stall10_s{k}.pt")


OLD = {}


def swap(v, vid):
    v = copy.deepcopy(v)
    v["id"] = vid
    v["why"] = f"{v['why']} + retrained nets (ttp14 set 5+k, stall V1 seed k)"
    for key, s in v["specs"].items():
        k = int(key.rsplit("s", 1)[1])
        ttp, stall = new_paths(k)
        OLD[ttp], OLD[stall] = s["ttp_net"], s["stall_net"]
        s["ttp_net"], s["stall_net"] = ttp, stall
    v.pop("sha256", None)
    v["sha256"] = CAND.variant_sha(v)
    return v


Q4 = run10.Q4
T4 = run9.GRID["t4"]
for base, vid in ((Q4, "q4n"), (T4, "t4n")):
    run9.GRID[vid] = swap(base, vid)
    run9.LEVERS[vid] = {"variant": run9.GRID[vid]["variant"]}
run9.HERE = HERE
run9.ARMS = [f"ml_{v}" for v in (os.environ.get("R11_ARMS") or "q4n,t4n").split(",")]
_orig = CAND.check_environment
CAND.check_environment = lambda cfg, spec: _orig(cfg, {**spec, "ttp_net": OLD.get(spec["ttp_net"], spec["ttp_net"]), "stall_net": OLD.get(spec["stall_net"], spec["stall_net"])})


def nets():
    d = {"ttp": {f"s{5+k}": {"path": f"retrain/out/V1/ttp/ttp8_parity14_s{5+k}.npz", "sha256": sha(new_paths(k)[0]), "source": "origin/r14-w3-runner-4"} for k in range(5)},
         "stall": {f"s{k}": {"path": f"retrain/out/V1/stall/stall10_s{k}.pt", "sha256": sha(new_paths(k)[1]), "source": "origin/r14-w3-runner-6"} for k in range(5)},
         "note": "fetched with git show from the runner branches into the gitignored retrain/out/V1; not committed",
         "variants": {v: run9.GRID[v]["sha256"] for v in ("q4n", "t4n")}}
    (HERE / "nets.json").write_text(json.dumps(d, indent=1))
    print(json.dumps(d)[:300])


def check():
    import numpy as np
    import sim14, run8
    sim14.init(); run8.install_ml(); run9.install()
    ref = {}
    import gzip
    for a, d in (("q4", "round9"), ("t4", "round10")):
        ref[a] = {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(W3 / d / "runs" / f"ml_{a}.jsonl.gz", "rt"))}
    for vid, base in (("q4n", "q4"), ("t4n", "t4")):
        run9._cur[0] = vid
        c = run9.ml_candidate if False else sim14.ml_candidate(0)
        inner = getattr(c.policy, "inner", c.policy)
        print(vid, "loads:", type(inner).__name__, "ttp:", type(getattr(inner, "_ttp", None)).__name__, flush=True)
        diff = 0
        for (s, i) in [("rp9", 0), ("rp13", 8), ("rp13", 24), ("rp13", 500), ("rp9", 40)]:
            w = sim14._D["C"].window(s, i)
            ss = sim14.session("ml", w, i % 5)
            m = sim14.score14.score14(ss, 50)
            r = ref[base][(s, i)]["m"]
            diff += m["yin_qoe"] != r["yin_qoe"]
            print(" ", s, i, round(m["yin_qoe"], 2), "vs", base, round(r["yin_qoe"], 2), round(m["rebuffer_ratio"], 5), round(r["rebuffer_ratio"], 5), flush=True)
        print(vid, "windows with changed yin_qoe:", diff, "/5")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "nets": nets()
    elif c == "check": check()
    elif c == "gzip": run9.gz()
    else:
        k, n = map(int, sys.argv[sys.argv.index("--shard") + 1].split("/"))
        run9.run(k, n)
