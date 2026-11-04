"""Oracle B checks: (1) cloning is exact: at every real decision, a deep-copied state advanced with the actual choice (no memo) reproduces the real next
state and step info bit for bit; (2) the oracle's chosen rung sequence replayed through the genuine sim15 loop (scripted policy) reproduces the Session
fields of the oracle's own simulation bit for bit.  python3 -I test_oracle_b.py"""
import copy
import dataclasses
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "cand15")]
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import sim_b as B  # noqa: E402
import search_b as SB  # noqa: E402
from test_sim_b import Scripted, fields  # noqa: E402,F401


def main():
    S.set_list("sel"); R.init(); mk = S.loader()
    sub = json.loads((HERE / "lists" / "subB.json").read_text())
    wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
    ids = sub["slow"][:5] + sub["normal"][:3]
    nclone = nbad = nrep = nrepbad = 0
    for wi in ids:
        w = wins[wi]; tr = mk(w["set"], w["pos"]); E = B.Env(tr)
        for lam in (5, 40, 160):
            sr = SB.Searcher(E, 6, 1)
            Sx = E.init_state(); choices = []
            for k in range(E.K):
                r = sr.decide(Sx, lam); choices.append(r)
                real = sr.adv(Sx, r)
                clone = dataclasses.replace(Sx, final=tuple(Sx.final), last_dl=tuple(Sx.last_dl))
                clone = copy.deepcopy(clone)
                again = B.advance(E, clone, r)
                nclone += 1
                if again != real:
                    nbad += 1
                Sx = real[0]
            o = SB.run_session(E, SB.Searcher(E, 6, 1), lam)
            assert o["choice"] == choices
            pol = Scripted(choices)
            s = R.sim15.run_session15(pol, None, tr, choices[0], False, R.SCREEN_OPTS)
            a = fields(s)
            b = dict(rungs=tuple(o["final"]), rebuffer_s=tuple(o["rebuf"]), startup_s=o["startup"], buffer_before_s=tuple(o["buffers"]),
                     download_s=tuple(o["downloads"]), wrapped_s=o["wrapped"], capped_downloads=o["capped"], abandons=o["abandons"])
            nrep += 1
            if any(a[x] != b[x] for x in a):
                nrepbad += 1
                print("REPLAY MISMATCH", wi, lam, [x for x in a if a[x] != b[x]])
    print(f"clone: {nclone - nbad}/{nclone} step results identical; sim15 replay of the oracle's choices: {nrep - nrepbad}/{nrep} sessions identical")
    sys.exit(0 if not (nbad or nrepbad) else 1)


main()
