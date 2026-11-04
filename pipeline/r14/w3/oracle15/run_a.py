"""Oracle A runner: 10 cells (stall_weight x utility) on the 1200 SEL windows; sharded, resumable, append-only jsonl in oracle15/runs/.
  python3 -I run_a.py K/N [--limit M]
Row format = cand15 rows ({i, name, stratum, key, m (score14), st, secs}); ML seed = the list's seed (= position % 5)."""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "cand15")]
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import oracle_a as OA  # noqa: E402

RUNS = HERE / "runs"
SW = (24, 48, 96, 192, 384)
CELLS = [(f"oA_sw{sw}_vu{vu}", sw, vu) for vu in (0, 1) for sw in SW]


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
    k, n = map(int, sys.argv[1].split("/"))
    lim = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    S.set_list("sel")
    RUNS.mkdir(exist_ok=True)
    R.init()
    mk = S.loader()
    wins = [w for w in json.loads(S.LIST.read_text())["windows"] if w["i"] % n == k]
    todo = {key: done_of(RUNS / f"{key}.s{k}of{n}.jsonl") for key, _, _ in CELLS}
    built = {}
    cnt = 0
    for w in wins:
        need = [c for c in CELLS if w["i"] not in todo[c[0]]]
        if not need:
            continue
        if lim is not None and cnt >= lim:
            break
        cnt += 1
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        t0 = time.perf_counter()
        for key, sw, vu in need:
            t1 = time.perf_counter()
            b = (w["seed"], sw, vu)
            if b not in built:
                built[b] = OA.build_oracle_a(w["seed"], sw, vu)
            s = OA.oracle_session(built[b], tr)
            m = R.sim14.score14.score14(s, R.sim14.K)
            st = {a: v for a, v in s.sim15.items() if a in ("requests", "redo_requests", "redo_bytes", "total_bytes", "episodes", "applied", "blocked", "wasted_redo")}
            rg = list(s.rungs)
            st["upswitches"] = sum(1 for a, b2 in zip(rg, rg[1:]) if b2 > a)
            st["abandons"] = int(s.abandons)
            with (RUNS / f"{key}.s{k}of{n}.jsonl").open("a") as fh:
                fh.write(json.dumps({"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": key, "m": m, "st": st,
                                     "secs": round(time.perf_counter() - t1, 3)}) + "\n")
        print(time.strftime("%H:%M:%S"), "window", w["i"], f"{time.perf_counter() - t0:.1f}s", flush=True)
    print("DONE", k, n, flush=True)


main()
