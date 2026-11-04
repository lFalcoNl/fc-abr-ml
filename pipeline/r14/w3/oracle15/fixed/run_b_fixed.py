"""Oracle B under the fixed rules (LEDGER 50ef336b), stage 1: search (unchanged: search_b.Searcher, H6 greedy / beam 4, lambda 40/80/160), then REPLAY the oracle's
rung choices through the genuine sim15 loop (scripted policy, Opts SCREEN_OPTS_V2 with log=True) to get per-copy arrival times and the playhead; the replay must
equal the sim_b session field by field (asserted for every session).  Rows are written in cand15's v2 'unscored' layout; stage 2 = cand15/rescore_main.py <dir>
(main metrics 53b0c107 + W1 on-screen time-weighted rule).   python3 -I run_b_fixed.py K/N
modes: free = the oracle also picks segment 0's rung (as the original oracle B); f2 = segment 0 is rung 2 (dash.js default start rung, the rule for every arm)."""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
O = HERE.parent
sys.path[:0] = [str(O), str(O.parent / "cand15")]
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import sim_b as B  # noqa: E402
import search_b as SB  # noqa: E402
from test_sim_b import Scripted, fields  # noqa: E402

RUNS = HERE / "runs"
LAMS = (40, 80, 160)
CONFIGS = {"H6b1": (6, 1), "H6b4": (6, 4)}
MODES = {"free": None, "f2": 2}


class Forced(SB.Searcher):
    def __init__(self, *a, first=None):
        super().__init__(*a)
        self.first = first

    def decide(self, S_, lam):
        if self.first is not None and S_.nmax < 0:
            return self.first
        return super().decide(S_, lam)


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
    S.set_list("sel")
    R.init()
    mk = S.loader()
    sub = json.loads((O / "lists" / "subB.json").read_text())
    ids = set(sub["slow"]) | set(sub["normal"])
    wins = [w for w in json.loads(S.LIST.read_text())["windows"] if w["i"] in ids and w["i"] % n == k]
    cells = [(c, m, lam) for c in CONFIGS for m in MODES for lam in LAMS]
    fn = lambda c, m, lam: RUNS / f"oBf_{c}_{m}_lam{lam}.s{k}of{n}.jsonl"      # noqa: E731
    todo = {x: done_of(fn(*x)) for x in cells}
    for w in wins:
        need = [x for x in cells if w["i"] not in todo[x]]
        if not need:
            continue
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        E = B.Env(tr)
        t0 = time.perf_counter()
        for c, m, lam in need:
            H, beam = CONFIGS[c]
            sr = Forced(E, H, beam, first=MODES[m])
            t1 = time.perf_counter()
            o = SB.run_session(E, sr, lam)
            if MODES[m] is not None:
                assert o["choice"][0] == MODES[m]
            s = R.sim15.run_session15(Scripted(o["choice"]), None, tr, o["choice"][0], False, R.SCREEN_OPTS_V2)
            a = fields(s)
            b = dict(rungs=tuple(o["final"]), rebuffer_s=tuple(o["rebuf"]), startup_s=o["startup"], buffer_before_s=tuple(o["buffers"]),
                     download_s=tuple(o["downloads"]), wrapped_s=o["wrapped"], capped_downloads=o["capped"], abandons=o["abandons"])
            bad = [x for x in a if a[x] != b[x]]
            assert not bad, ("sim_b != sim15 replay", w["i"], c, m, lam, bad)
            rb = [float(x) for x in s.rebuffer_s]
            mm = {"unscored": True, "stall_duration_s": sum(rb), "startup_time_s": float(s.startup_s), "stall_count": float(sum(1 for x in rb if x > 1e-6)),
                  "rebuffer_ratio": sum(rb) / (sum(rb) + 2.0 * R.sim14.K), "worst_stall_s": max(rb)}
            st = {x: v for x, v in s.sim15.items() if x in ("requests", "redo_requests", "redo_bytes", "total_bytes", "episodes", "applied", "blocked", "wasted_redo")}
            rg = list(s.rungs)
            st["upswitches"] = sum(1 for p, q in zip(rg, rg[1:]) if q > p)
            st["abandons"] = int(s.abandons)
            st["first_rung"] = int(s.sim15["seq"][0][1])
            st["choice"] = o["choice"]
            st["copies"] = [[[r, round(t, 6)] for r, t in cc] for cc in s.sim15["copies"]]
            st["playhead"] = [[round(t, 6), round(p, 6)] for t, p in s.sim15["playhead"]]
            with fn(c, m, lam).open("a") as fh:
                fh.write(json.dumps({"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": f"oBf_{c}_{m}_lam{lam}", "v": 2, "m": mm, "st": st,
                                     "secs": round(time.perf_counter() - t1, 3)}) + "\n")
        print(time.strftime("%H:%M:%S"), "window", w["i"], f"{time.perf_counter() - t0:.1f}s", flush=True)
    print("DONE", k, n, flush=True)


main()
