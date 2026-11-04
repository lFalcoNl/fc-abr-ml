"""Check: sim_b's per-copy arrival times and playhead equal sim15's (Opts log=True) on 5+ windows.  sim_b is stepped iteration by iteration (sim_b._iterate) with the
oracle's own choices (rows of oBf_H6b1_free_lam40 / f2); every executed copy (rung, arrival t) must equal sim15's copy list for that index (to 1e-9; sim15 raw, not the
rounded row), and the media position sim_b implies at every arrival (seg*(nmax+1) - buf, sim15's own convention) must equal sim15's playhead at that wall time.
python3 -I check_arrivals.py [n_slow n_normal]"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
O = HERE.parent
sys.path[:0] = [str(O), str(O.parent / "cand15"), str(O.parent / "sim15")]
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import sim_b as B  # noqa: E402
from test_sim_b import Scripted  # noqa: E402
import onscreen as OS  # noqa: E402


def sim_b_log(E, choices):
    St = E.init_state()
    copies = [[] for _ in range(E.K)]
    pos_at = []
    for k in range(E.K):
        first = St.nmax < 0
        while True:
            St2, inf = B._iterate(E, St, choices[k], first)
            copies[inf["idx"]].append((inf["rung"], St2.t))
            pos_at.append((St2.t, E.seg * (St2.nmax + 1) - St2.buf))
            St = St2
            first = False
            if inf["is_new"]:
                break
    return copies, pos_at


def main():
    ns, nn = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (3, 3)
    S.set_list("sel"); R.init(); mk = S.loader()
    wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
    rows = {}
    for f in sorted((HERE / "runs").glob("oBf_H6b1_*_lam40.s*.jsonl")):
        for l in f.read_text().splitlines():
            r = json.loads(l)
            rows[(r["key"], r["i"])] = r
    sub = json.loads((O / "lists/subB.json").read_text())
    pick = sub["slow"][:ns] + sub["normal"][:nn]
    nchk = nbad = ncop = 0
    maxd = 0.0
    for key in ("oBf_H6b1_free_lam40", "oBf_H6b1_f2_lam40"):
        for wi in pick:
            if (key, wi) not in rows:
                continue
            ch = rows[(key, wi)]["st"]["choice"]
            w = wins[wi]; tr = mk(w["set"], w["pos"]); E = B.Env(tr)
            s = R.sim15.run_session15(Scripted(ch), None, tr, ch[0], False, R.SCREEN_OPTS_V2)
            cb, pos_at = sim_b_log(E, ch)
            c15 = s.sim15["copies"]
            ok = True
            for k in range(E.K):
                if len(cb[k]) != len(c15[k]) or any(a[0] != b[0] or abs(a[1] - b[1]) > 1e-9 for a, b in zip(cb[k], c15[k])):
                    ok = False
                ncop += len(cb[k])
            ph = s.sim15["playhead"]
            for t, p in pos_at:
                d = abs(OS.playhead_pos(ph, t) - p)
                maxd = max(maxd, d)
                if d > 1e-6:
                    ok = False
            nchk += 1; nbad += not ok
            print(key, wi, "copies", sum(len(c) for c in cb), "OK" if ok else "MISMATCH", flush=True)
    print(f"sim_b vs sim15: {nchk - nbad}/{nchk} windows identical in copies+arrivals (n copies {ncop}); max |playhead diff| at arrivals {maxd:.2e}")
    sys.exit(0 if nbad == 0 else 1)


main()
