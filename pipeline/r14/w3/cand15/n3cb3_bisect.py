"""R15 N3c-B3 calibration (LEDGER 'R15 Stage 1 split-half', commit 0eda26be): total-kbit price p* by bisection on the calibration half lists/d300_calA.json.
Target = pooled (50/50) per-session total bytes of BOLA (run_screen2 --bola-fix) on calA.  p in log space on [1e-5, 3.39e-4]: both ends, then 5 geometric midpoints,
each a full calA run (4 shards) of N3c-B v1 + srch_tbk p; p* = the smallest evaluated price with pooled ML total bytes <= BOLA's.  Only total bytes are read.
R15-0 r150 forecaster + OOF rq map, imod, K76.  Resumable (run_screen2 manifests).  -> results/N3CB3_CALIB_N8.json
  python3 -I n3cb3_bisect.py"""
import glob
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
M = HERE.parent / "progF" / "lc" / "models" / "r150"
LIST, OUT = "lists/d300_calA.json", "d300_calA_n8_r150k76"    # amendment: base N8 kappa 9.7 (old base N3c-B v1 rows: d300_calA_r150k76)
B1 = json.loads((HERE / "variants15_n8k97.json").read_text())["variants"][0]          # amendment 01:3xZ: base = N8 kappa 9.7
COMMON = ["--list", LIST, "--out", OUT, "--plan-k", "76", "--fc-dir", str(M), "--rq-map", str(M / "rq_map.json")]


def run(variants_file, extra=()):
    procs = [subprocess.Popen([sys.executable, "-I", str(HERE / "run_screen2.py"), "--variants", str(variants_file), "--shard", f"{k}/4", *COMMON, *extra],
                              cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE) for k in range(4)]
    for p in procs:
        err = p.communicate()[1]
        assert p.returncode == 0, err.decode()[-2000:]


def pooled_bytes(name):
    rows = {json.loads(x)["i"]: json.loads(x) for f in glob.glob(str(HERE / "runs" / "m" / OUT / f"{name}.s*of4.jsonl")) for x in open(f)}
    assert len(rows) == 150, (name, len(rows))
    ids = sorted(rows)
    slow = np.array([rows[i]["stratum"] == "slow" for i in ids])
    x = np.array([rows[i]["m"]["total_bytes"] for i in ids], float)
    return float(0.5 * x[slow].mean() + 0.5 * x[~slow].mean())


def ml_bytes(p):
    lv = dict(B1["levers"])
    lv["srch_tbk"] = float(f"{p:.3g}")
    name = B1["name"] + f"_tbk{lv['srch_tbk']:g}"
    vf = HERE / "runs" / "m" / f"_n3cb3n8_tbk{lv['srch_tbk']:g}.json"
    vf.write_text(json.dumps({"variants": [{"name": name, "levers": lv}]}))
    run(vf)
    return lv["srch_tbk"], pooled_bytes(name)


def main():
    (HERE / "runs" / "m" / OUT).mkdir(parents=True, exist_ok=True)
    run(HERE / "comparators_bola.json", ["--bola-fix"])
    target = pooled_bytes("dashjs_bola")
    log = {"target_bola_pooled_bytes": target, "evals": []}
    lo, hi = 1e-5, 3.39e-4
    for p in (lo, hi):
        q, b = ml_bytes(p)
        log["evals"].append({"price": q, "pooled_total_bytes": b, "meets": bool(b <= target)})
        print(json.dumps(log["evals"][-1]), flush=True)
    meets = {e["price"]: e["meets"] for e in log["evals"]}
    if not meets[float(f"{hi:.3g}")]:
        log["p_star"] = None
        log["note"] = "even 3.39e-4 does not meet the target: N3c-B3 closed"
    elif meets[float(f"{lo:.3g}")]:
        log["p_star"] = float(f"{lo:.3g}")
    else:
        for _ in range(5):
            mid = math.sqrt(lo * hi)
            q, b = ml_bytes(mid)
            ok = b <= target
            log["evals"].append({"price": q, "pooled_total_bytes": b, "meets": bool(ok)})
            print(json.dumps(log["evals"][-1]), flush=True)
            if ok:
                hi = mid
            else:
                lo = mid
        log["p_star"] = min(e["price"] for e in log["evals"] if e["meets"])
    (HERE / "results" / "N3CB3_CALIB_N8.json").write_text(json.dumps(log, indent=1))
    print(json.dumps({"p_star": log["p_star"], "target": target}))


if __name__ == "__main__":
    main()
