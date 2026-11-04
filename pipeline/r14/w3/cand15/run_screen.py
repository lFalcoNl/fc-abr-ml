"""Sharded, resumable screen runner (any machine).  Rows (one json line per window) go to cand15/runs/<variant>.jsonl (N=1) or
runs/<variant>.sKofN.jsonl (shard K of N: windows with i % N == K), append-only; a re-run skips finished (window, variant).
  python3 -I run_screen.py --variants variants15.json [--shard K/N] [--only name1,name2] [--limit M]
  python3 -I run_screen.py --variants name1,name2            (inline names: must be in variants15.json, or the 4 comparators)
  python3 -I run_screen.py --variants comparators [--shard K/N]
Sim: sim15 replacement ON, abandon block ON, dash.js 4.7.4 port, qc_delay_s 0.36 for ALL arms; ML seed = window position % 5.
"""
import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import screen as S  # noqa: E402
import run15 as R  # noqa: E402

RUNS = HERE / "runs"


def fname(key, k, n):
    return RUNS / (f"{key}.jsonl" if n == 1 else f"{key}.s{k}of{n}.jsonl")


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
    todo = {x: done_of(fname(x, k, n)) for x in names}
    cnt = 0
    for w in wins:
        need = [x for x in names if w["i"] not in todo[x]]
        if not need:
            continue
        if a.limit is not None and cnt >= a.limit:
            break
        cnt += 1
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"], (tr.name, w["name"])
        t0 = time.perf_counter()
        for x in need:
            t1 = time.perf_counter()
            if a.v2:
                m, alt, st = S.play_one_v2(tr, x, w["seed"], a.start0)
                row = {"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": x, "v": 2, "m": m, "alt": alt, "st": st,
                       "secs": round(time.perf_counter() - t1, 3)}
            else:
                m, st = S.play_one(tr, x, w["seed"])
                row = {"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": x, "m": m, "st": st, "secs": round(time.perf_counter() - t1, 3)}
            with fname(x, k, n).open("a") as fh:
                fh.write(json.dumps(row) + "\n")
        print(time.strftime("%H:%M:%S"), "window", w["i"], f"{time.perf_counter() - t0:.1f}s", flush=True)
    print("DONE", a.shard, flush=True)


main()
