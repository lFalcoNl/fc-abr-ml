#!/usr/bin/env python3
"""Exact-input identity replay of browser ML sessions logged by the R20 kit (play20 rows: per /decide call the inputs exactly as sent: k, buffer_s,
playing and the `last` download rung, bytes, fetch_s, final_s, ttfb_s; plus the rung the service answered). Every session of the chosen arms is
replayed through a FRESH session of the same policy and seed in the kit's decision service path (decider14.make_session + realplayer13
decider.answer, exactly the calls the dash.js rule forwards) and every answered rung must be reproduced. Inputs are already-used R19 windows.
Optional --pace S sleeps S seconds before each decision (the browser's idle gap between decisions) to time decisions as the browser sees them.
    cd abr_v2 && PYTHONPATH=src:../pipeline:../pipeline/r14 python3 ../pipeline/r20/pilot/exact_replay.py --round p2 --arms ml,r20,r15 --out OUT.json
Output: {"meta", "arms": {arm: {"sessions", "decisions", "mismatches", "examples", "ms_p50", "ms_p99", "ms_max"}}}."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

KIT = Path(__file__).resolve().parents[3]
for p in (KIT / "abr_v2" / "src", KIT / "pipeline", KIT / "pipeline" / "r14", KIT / "realdash14", KIT / "realplayer13", KIT / "third_party" / "itu_p1203"):
    sys.path.insert(0, str(p))


def rows(rnd: str, n: int = 19, local: str = ""):
    br = "r20p3" if rnd == "p3" else "r20p2"
    for s in range(n):
        if local:
            f = Path(local) / f"{br}-{s}.jsonl"
            txt = f.read_text() if f.exists() else ""
        else:
            ref = f"refs/remotes/origin/claude/{br}-{s}"               # a named ref (FETCH_HEAD is shared by parallel processes)
            if subprocess.run(["git", "fetch", "-q", "origin", f"+refs/heads/claude/{br}-{s}:{ref}"], cwd=KIT).returncode:
                continue
            p = subprocess.run(["git", "show", f"{ref}:realdash14/runs/{br}/{br}-{s}.jsonl"], cwd=KIT, capture_output=True, text=True)
            txt = p.stdout if p.returncode == 0 else ""
        for line in txt.splitlines():
            if line.strip():
                yield json.loads(line)


def policy_of(arm: str, seed: int) -> str:
    return f"ml_s{seed}" if arm == "ml" else f"ml_{arm}_s{seed}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--round", choices=("p2", "p3"), default="p2")
    ap.add_argument("--arms", default="ml,r20,r15")
    ap.add_argument("--dir", default="", help="local row files instead of the branches")
    ap.add_argument("--pace", type=float, default=0.0)
    ap.add_argument("--limit", type=int, default=0, help="sessions per arm (0 = all)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.environ.setdefault("RD14_ML", "fcabr")
    os.environ.setdefault("RD14_FCABR_CONFIG", "r19n")
    os.environ.setdefault("RD14_ML_CONFIGS", json.dumps({"r20": "r20b_5", "r15": "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"}))
    os.environ.setdefault("RD14_MEDIA_SPEC", str(KIT / "realdash14" / "media14" / "media_spec.json"))
    import numpy as np
    import torch
    torch.set_num_threads(1)
    import decider14
    accel = None
    if os.environ.get("RD14_FCABR_ACCEL") == "1":
        sys.path.insert(0, str(KIT / "pipeline" / "r14" / "fcabr"))
        import fcabr_accel
        accel = fcabr_accel.install()
    arms = a.arms.split(",")
    res = {x: {"sessions": 0, "decisions": 0, "mismatches": 0, "examples": [], "ms": []} for x in arms}
    for r in rows(a.round, local=a.dir):
        for arm in arms:
            x = (r.get("arms") or {}).get(arm)
            if not x or "error" in x or not x.get("dec") or (a.limit and res[arm]["sessions"] >= a.limit):
                continue
            cols = x["dec_cols"]
            seed = int(x.get("seed") if x.get("seed") is not None else r["i"] % 5)
            ms = decider14.make_session(policy_of(arm, seed), f"replay-{r['i']}-{r['rep']}")
            res[arm]["sessions"] += 1
            for v in x["dec"]:
                d = dict(zip(cols, v))
                body = {"path": "/decide", "k": d["k"], "buffer_s": d["buffer_s"], "playing": d["playing"]}
                if d.get("last_rung") is not None:
                    body["last"] = {"rung": d["last_rung"], "bytes": d["last_bytes"], "fetch_s": d["last_fetch_s"], "final_s": d["last_final_s"],
                                    "ttfb_s": d["last_ttfb_s"], "abandoned": False}
                if a.pace:
                    time.sleep(a.pace)
                t0 = time.perf_counter()
                rung = int(decider14.answer(ms, body)["rung"])
                res[arm]["ms"].append((time.perf_counter() - t0) * 1000)
                res[arm]["decisions"] += 1
                if rung != int(d["rung"]):
                    res[arm]["mismatches"] += 1
                    if len(res[arm]["examples"]) < 10:
                        res[arm]["examples"].append([r["i"], r["rep"], d["k"], int(d["rung"]), rung])
    for arm, v in res.items():
        m = v.pop("ms")
        v.update({f"ms_p{q}": round(float(np.percentile(m, q)), 2) for q in (50, 90, 99)} if m else {})
        v["ms_max"] = round(max(m), 2) if m else None
    out = {"meta": {"round": a.round, "pace_s": a.pace, "fcabr_accel": accel, "kit_head": subprocess.run(["git", "rev-parse", "HEAD"], cwd=KIT, capture_output=True, text=True).stdout.strip(),
                    "ml_configs": {"ml": os.environ["RD14_FCABR_CONFIG"], **json.loads(os.environ["RD14_ML_CONFIGS"])}}, "arms": res}
    Path(a.out).write_text(json.dumps(out, indent=1))
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "examples"} for k, v in res.items()}))


if __name__ == "__main__":
    main()
