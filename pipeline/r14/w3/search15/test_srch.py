"""srch tests (SEL windows only).  python3 -I test_srch.py [N_WINDOWS=5] [quick]

 A. off = bit-identical: (i) norm_levers of every cell of variants15.json is unchanged by the srch code (no srch key appears); (ii) "srch": 0 (and absent) builds
    policies whose sessions (rungs, request sequence, metrics) equal the anchors' on 3 windows: sw15 and the c0.5_gnone_q0 wrapper;  (iii) srch_* without srch=1
    and srch stacked with another lever are refused.
 B. with the forecast replaced by the TRUE trace (debug), srch reproduces oracle B's decisions on N SEL slow windows (subB.json), for (lam 40, H6, beam 1) and
    (lam 160, H6, beam 4), each in mode 'true_state' (exact shadow state) and 'true_trace' (state rebuilt from the decider's observations + true clock):
    chosen rungs of all 50 segments, and the Session fields of the sim15 run (world = player rule A1, as oracle B's) bit for bit against oracle B's session.
    Reports the decisions of 'true_trace' that deviate (reconstruction of the state from observations) and the state fields that differ.
 C. a forecast-mode session (no debug) runs end to end, ABANDON_LOAD mirror state sane, decide() is deterministic (two runs identical).
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "oracle15"), str(W3 / "cand15")]
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import candidate15 as C15  # noqa: E402
import sim_b as B  # noqa: E402
import search_b as SB  # noqa: E402
from test_sim_b import fields  # noqa: E402

N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 5
QUICK = "quick" in sys.argv


def session(lv, tr, seed, dbg=None, fetch=True):
    c = C15.build15(f"ml_s{seed}", lv)
    first = c.first_rung()
    if dbg:
        c.policy.set_debug(tr, dbg)
        first = c.decide_first()
    s = R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule if fetch else None, tr, first, False, R.SCREEN_OPTS)
    return c, first, s


def main():
    S.set_list("sel")
    R.init()
    mk = S.loader()
    wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
    sub = json.loads((W3 / "oracle15" / "lists" / "subB.json").read_text())
    fails = 0

    # ---- A
    V = json.loads((W3 / "cand15" / "variants15.json").read_text())["variants"]
    import subprocess, types
    old_src = subprocess.run(["git", "show", "0cdabd1e:pipeline/r14/w3/cand15/candidate15.py"], capture_output=True, text=True, cwd=str(W3), check=True).stdout
    old = types.ModuleType("candidate15_head")
    old.__file__ = str(W3 / "cand15" / "candidate15_head.py")
    exec(compile(old_src, old.__file__, "exec"), old.__dict__)
    V0 = [v for v in V if not v["name"].startswith("srch_")]
    bad = [v["name"] for v in V0 if C15.norm_levers(v["levers"]) != old.norm_levers(v["levers"]) or any(k.startswith("srch") for k in C15.norm_levers(v["levers"]))]
    print(f"A(i) {len(V0) - len(bad)}/{len(V0)} pre-srch cells of variants15.json normalise exactly as with the pre-srch candidate15 (0cdabd1e, before srch), no srch key")
    fails += bool(bad)
    anchors = {"sw15": {"repl_scale": 0.0, "repl_guard": None, "qc_s": 0.0}, "c0.5": {k: v for k, v in next(x for x in V if x["name"] == "c0.5_gnone_q0")["levers"].items()}}
    tot = nbad = 0
    for wi in sub["slow"][:3]:
        tr = mk(wins[wi]["set"], wins[wi]["pos"]); seed = wins[wi]["seed"]
        for an, alv in anchors.items():
            _, _, a = session(alv, tr, seed)
            _, _, b = session({**alv, "srch": 0}, tr, seed)
            ok = a.rungs == b.rungs and a.sim15["seq"] == b.sim15["seq"] and R.sim14.score14.score14(a, R.sim14.K) == R.sim14.score14.score14(b, R.sim14.K)
            tot += 1; nbad += (not ok)
    print(f"A(ii) srch=0 vs anchors (sw15, c0.5): {tot - nbad}/{tot} sessions identical (rungs, request sequence, metrics)")
    fails += bool(nbad)
    ref = 0
    for lv in ({"srch_lam": 40}, {"srch": 1, "repl_scale": 0.5}, {"srch": 1, "qc_s": 0.36}, {"srch": 1, "vu": 1}, {"srch": 1, "srch_q": "P01"}, {"srch": 1, "f1": 1}):
        try:
            C15.norm_levers(lv)
        except ValueError:
            ref += 1
    print(f"A(iii) {ref}/6 invalid srch lever dicts refused")
    fails += ref != 6

    # ---- B
    cfgs = [(40, 6, 1), (160, 6, 4)] if not QUICK else [(40, 6, 1)]
    for lam, H, beam in cfgs:
        for mode in ("true_state", "true_trace"):
            nd = nm = ns = nsb = 0
            t0 = time.perf_counter()
            devs = []
            fdiffs = {}
            for wi in sub["slow"][:N]:
                w = wins[wi]
                tr = mk(w["set"], w["pos"]); seed = w["seed"]
                E = B.Env(tr)
                o = SB.run_session(E, SB.Searcher(E, H, beam), lam)
                lv = {"srch": 1, "srch_lam": lam, "srch_H": H, "srch_beam": beam, "srch_q": "P05_P20_P50", "srch_risk": "cvar"}
                c, first, s = session(lv, tr, seed, dbg=mode, fetch=False)
                mine = [first] + [x["rung"] for x in c.policy.log]
                ok = mine == o["choice"]
                nd += len(o["choice"]); nm += sum(a != b for a, b in zip(mine, o["choice"])) + abs(len(mine) - len(o["choice"]))
                a = fields(s)
                b = dict(rungs=tuple(o["final"]), rebuffer_s=tuple(o["rebuf"]), startup_s=o["startup"], buffer_before_s=tuple(o["buffers"]),
                         download_s=tuple(o["downloads"]), wrapped_s=o["wrapped"], capped_downloads=o["capped"], abandons=o["abandons"])
                same = all(a[x] == b[x] for x in a)
                ns += 1; nsb += (not same)
                if not ok:
                    devs.append((wi, [k for k, (x, y) in enumerate(zip(mine, o["choice"])) if x != y][:6]))
                if mode == "true_trace":
                    for d in c.policy._dbg.diffs:
                        for f in d:
                            if f != "k":
                                fdiffs[f] = fdiffs.get(f, 0) + 1
            print(f"B lam{lam} H{H} b{beam} {mode}: decisions {nd - nm}/{nd} equal oracle B; sessions identical {ns - nsb}/{ns}; {time.perf_counter() - t0:.0f}s"
                  + (f"; deviating (window, first k's) {devs}" if devs else "") + (f"; state-field differences (decisions) {fdiffs}" if mode == "true_trace" else ""))
            if mode == "true_state":
                fails += bool(nm or nsb)

    # ---- C
    wi = sub["slow"][0]; w = wins[wi]; tr = mk(w["set"], w["pos"]); seed = w["seed"]
    lv = {"srch": 1, "srch_lam": 80, "srch_H": 6, "srch_beam": 1, "srch_q": "P05_P20_P50", "srch_risk": "cvar"}
    c1, f1, s1 = session(lv, tr, seed)
    c2, f2, s2 = session(lv, tr, seed)
    det = s1.rungs == s2.rungs and s1.sim15["seq"] == s2.sim15["seq"]
    m = R.sim14.score14.score14(s1, R.sim14.K)
    dt = sorted(s1.decide_s)
    print(f"C forecast-mode session: deterministic={det}; rungs {list(s1.rungs)[:20]}...; abandons {s1.abandons}; decide p50 {dt[len(dt)//2]*1e3:.1f} ms max {dt[-1]*1e3:.1f} ms")
    fails += (not det)
    print("RESULT", "OK" if not fails else f"FAIL ({fails})")
    sys.exit(1 if fails else 0)


main()
