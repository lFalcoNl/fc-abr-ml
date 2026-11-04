"""Oracle B runner: lambda sweep for one search configuration on the subB windows (seed 15100: 150 slow + 150 normal of SEL).  Sharded, resumable, append-only.
  python3 -I run_b.py CONFIG K/N       CONFIG in {H6b1 (spec: H=6, greedy), H6b4 (beam 4), H10b4 (H=10, beam 4)}
rows: oracle15/runs/oB_<CONFIG>_lam<L>.sKofN.jsonl, same row format as cand15 rows."""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "cand15")]
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import sim_b as B  # noqa: E402
import search_b as SB  # noqa: E402

RUNS = HERE / "runs"
LAMS = (5, 10, 20, 40, 80, 160)
CONFIGS = {"H6b1": (6, 1), "H6b4": (6, 4), "H10b4": (10, 4)}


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
    cfg = sys.argv[1]
    H, beam = CONFIGS[cfg]
    k, n = map(int, sys.argv[2].split("/"))
    S.set_list("sel")
    RUNS.mkdir(exist_ok=True)
    R.init()
    mk = S.loader()
    sub = json.loads((HERE / "lists" / "subB.json").read_text())
    ids = set(sub["slow"]) | set(sub["normal"])
    wins = [w for w in json.loads(S.LIST.read_text())["windows"] if w["i"] in ids and w["i"] % n == k]
    todo = {lam: done_of(RUNS / f"oB_{cfg}_lam{lam}.s{k}of{n}.jsonl") for lam in LAMS}
    for w in wins:
        need = [lam for lam in LAMS if w["i"] not in todo[lam]]
        if not need:
            continue
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        E = B.Env(tr)
        sr = SB.Searcher(E, H, beam)
        t0 = time.perf_counter()
        for lam in need:
            t1 = time.perf_counter()
            o = SB.run_session(E, sr, lam)
            s = SB.to_session(E, o)
            m = R.sim14.score14.score14(s, R.sim14.K)
            rg = list(s.rungs)
            st = dict(s.sim15)
            st["upswitches"] = sum(1 for a, b in zip(rg, rg[1:]) if b > a)
            st["abandons"] = int(s.abandons)
            st["choice"] = o["choice"]
            with (RUNS / f"oB_{cfg}_lam{lam}.s{k}of{n}.jsonl").open("a") as fh:
                fh.write(json.dumps({"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": f"oB_{cfg}_lam{lam}", "m": m, "st": st,
                                     "secs": round(time.perf_counter() - t1, 3)}) + "\n")
        print(time.strftime("%H:%M:%S"), "window", w["i"], f"{time.perf_counter() - t0:.1f}s", flush=True)
    print("DONE", cfg, k, n, flush=True)


main()
