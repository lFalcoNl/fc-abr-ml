"""Sharded, resumable screen runner (any machine).  Rows (one json line per window) go to cand15/runs/<variant>.jsonl (N=1) or
runs/<variant>.sKofN.jsonl (shard K of N: windows with i % N == K), append-only; a re-run skips finished (window, variant).
  python3 -I run_screen.py --variants variants15.json [--shard K/N] [--only name1,name2] [--limit M]
  python3 -I run_screen.py --variants name1,name2            (inline names: must be in variants15.json, or the 4 comparators)
  python3 -I run_screen.py --variants comparators [--shard K/N]
Sim: sim15 replacement ON, abandon block ON, dash.js 4.7.4 port, qc_delay_s 0.36 for ALL arms; ML seed = window position % 5.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import screen as S  # noqa: E402
import run15 as R  # noqa: E402

RUNS = HERE / "runs"


def fname(key, k, n, sd=None):
    """sd: ML seed of a multi-seed run (--seeds): rows of seed sd in their own file."""
    tag = "" if sd is None else f".sd{sd}"
    return RUNS / (f"{key}{tag}.jsonl" if n == 1 else f"{key}{tag}.s{k}of{n}.jsonl")


def done_of(f):
    d = set()
    if f.exists():
        for l in f.read_text().splitlines():
            try:
                d.add(json.loads(l)["i"])
            except ValueError:
                pass
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variants", required=True)
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--only", default=None)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--v2", action="store_true", help="panel items 1+2: released arms start at rung 2, rows hold all three scoring modes + copy/arrival/playhead logs; rows go to runs/<list>_v2/")
    ap.add_argument("--start0", action="store_true", help="with --v2: released arms keep the OLD start rung 0 (rows to runs/<list>_v2_start0/; decomposition of the start-rung effect under identical metrics)")
    ap.add_argument("--bola-fix", action="store_true", help="audit-1 V1: sim15 Opts(bola_fix=True) (dash.js BOLA replacement placeholder + qc dead time); rows to runs/<list>_v2bf/")
    ap.add_argument("--imod", action="store_true", help="ML instance = window i mod 5 (analysis14's registered imod rule); rows to runs/<list>_v2imod")
    ap.add_argument("--seeds", default=None, help="audit-1: ML seeds per window, e.g. 0,1,2,3,4 (rows to runs/<list>_v2ms/<key>.sd<s>...; comparators are seed-free and refused)")
    ap.add_argument("--list", default="screen", help="screen (default, rows in runs/), sel, conf or a path; rows of non-default lists go to runs/<list>/")
    a = ap.parse_args()
    global RUNS
    S.set_list(a.list)
    if S.LIST_NAME != "screen":
        RUNS = HERE / "runs" / S.LIST_NAME
    if a.v2:
        RUNS = RUNS.parent / f"{S.LIST_NAME}_v2" if S.LIST_NAME != "screen" else HERE / "runs" / "screen_v2"
    if a.start0:
        RUNS = RUNS.parent / (RUNS.name + "_start0")
    if a.imod:                                             # registered analysis14 estimator: ML instance = window i mod 5 (one session per window)
        if not a.v2 or a.start0:
            raise SystemExit("--imod needs --v2")
        RUNS = RUNS.parent / (RUNS.name + "imod")
    if os.environ.get("R15_RUNS_TAG"):                     # learning curve: rows of a retrained forecaster (R15_FC_DIR) in their own dir
        RUNS = RUNS.parent / (RUNS.name + "_" + os.environ["R15_RUNS_TAG"])
    if os.environ.get("R15_PLAN_K"):                       # DECISIONS 10:35Z: planning arms bound to the video length (76): own rows dir runs/<list>_v2k76[ms]
        RUNS = RUNS.parent / (RUNS.name + f"k{int(os.environ['R15_PLAN_K'])}")
    seeds = [int(x) for x in a.seeds.split(",")] if a.seeds else None
    if a.bola_fix:
        if not a.v2 or seeds is not None or a.start0:
            raise SystemExit("--bola-fix: v2 comparator rows only")
        import dataclasses
        R.SCREEN_OPTS_V2 = dataclasses.replace(R.SCREEN_OPTS_V2, bola_fix=True)
        RUNS = RUNS.parent / (RUNS.name + "bf")
    if seeds is not None:
        if not a.v2 or a.start0:
            raise SystemExit("--seeds needs --v2 (and not --start0)")
        RUNS = RUNS.parent / (RUNS.name + "ms")
    k, n = map(int, a.shard.split("/"))
    allv = {v["name"]: v["levers"] for v in json.loads((HERE / "variants15.json").read_text())["variants"]}
    if a.variants.endswith(".json") and Path(a.variants).exists():                      # a variants file outside variants15.json (e.g. variants15_l5.json)
        allv.update({v["name"]: v["levers"] for v in json.loads(Path(a.variants).read_text())["variants"]})
    if a.v2 and not Path(a.variants).exists() and a.variants != "comparators":          # inline names in v2: look in every variants15*.json
        for f_ in sorted(HERE.glob("variants15*.json")):
            allv.update({v["name"]: v["levers"] for v in json.loads(f_.read_text())["variants"]})
    p = Path(a.variants)
    if a.variants == "comparators":
        names = list(S.COMPARATORS)
    elif p.exists():
        names = [v["name"] for v in json.loads(p.read_text())["variants"]]
    else:
        names = a.variants.split(",")
    if a.only:
        names = [x for x in names if x in a.only.split(",")]
    for x in names:
        if x not in allv and x not in S.COMPARATORS:
            raise SystemExit(f"unknown variant {x}")
    S.VARIANTS.update(allv)                                    # play_one resolves levers through S.VARIANTS
    RUNS.mkdir(parents=True, exist_ok=True)
    wins = [w for w in json.loads(S.LIST.read_text())["windows"] if w["i"] % n == k]
    R.init()
    mk = S.loader()
    if seeds is not None and any(x in S.COMPARATORS for x in names):
        raise SystemExit("--seeds: comparators do not depend on the ML seed (their rows come from runs/<list>_v2)")
    jobs = [(x, sd) for x in names for sd in (seeds or [None])]
    todo = {j: done_of(fname(j[0], k, n, j[1])) for j in jobs}
    cnt = 0
    for w in wins:
        need = [j for j in jobs if w["i"] not in todo[j]]
        if not need:
            continue
        if a.limit is not None and cnt >= a.limit:
            break
        cnt += 1
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"], (tr.name, w["name"])
        t0 = time.perf_counter()
        for x, sd in need:
            t1 = time.perf_counter()
            if a.v2:
                m, alt, st = S.play_one_v2(tr, x, (w["i"] % 5 if a.imod else w["seed"]) if sd is None else sd, a.start0)
                row = {"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": x, "v": 2, "m": m, "alt": alt, "st": st,
                       "secs": round(time.perf_counter() - t1, 3)}
                if sd is not None:
                    row["seed"] = sd
            else:
                m, st = S.play_one(tr, x, w["seed"])
                row = {"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": x, "m": m, "st": st, "secs": round(time.perf_counter() - t1, 3)}
            with fname(x, k, n, sd).open("a") as fh:
                fh.write(json.dumps(row) + "\n")
        print(time.strftime("%H:%M:%S"), "window", w["i"], f"{time.perf_counter() - t0:.1f}s", flush=True)
    print("DONE", a.shard, flush=True)


main()
