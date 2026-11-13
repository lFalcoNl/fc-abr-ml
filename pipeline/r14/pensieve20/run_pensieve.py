"""R20: Pensieve comparator arm in the trace simulator (sim15, the R19 binding evaluator none_j0), off by default.

Nothing existing is edited: this runner adds the arm "pensieve" to sim14.policy_for and screen.COMPARATORS in this process only,
then runs cand15/run_screen2.py (manifests, inline scoring) exactly as the other comparator jobs.  The arm is a svc arm like the
released Puffer arms: consulted once per new segment, fixed start rung 2 (the harness's, all arms), no abandonment
(released14.fetch_none, as the Puffer arms; the browser adapter switches dash.js's abandon rules off for svc arms the same way).
  cd $W3/cand15 && python3 -I ../../pensieve20/run_pensieve.py --variants ../../pensieve20/comparators_pensieve.json --list ... --out ... [--shard K/N] ...
"""
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent / "w3"
sys.path[:0] = [str(W3 / "cand15"), str(W3 / "sim15"), str(W3 / "sim14"), str(HERE)]
import run15 as R  # noqa: E402

R.init()
sys.modules.pop("screen", None)                       # run15.init() puts other trees with a screen.py on sys.path: load cand15's
sys.path.insert(0, str(W3 / "cand15"))
import screen as S  # noqa: E402

assert Path(S.__file__).resolve().parent == W3 / "cand15", S.__file__
import sim14  # noqa: E402

import pensieve20  # noqa: E402

import os  # noqa: E402

ARM = os.environ.get("PENSIEVE_ARM", "pensieve")      # "pensieve" (the R20 arm) | "pensieve_norepl" (sensitivity: run-1 weights, see PENSIEVE_PORT.md)
assert ARM in ("pensieve", "pensieve_norepl"), ARM
WEIGHTS = pensieve20.WEIGHTS if ARM == "pensieve" else HERE / "pensieve_r19_norepl_actor.npz"
_orig = sim14.policy_for


def policy_for(arm, seed=0):
    if arm != ARM:
        return _orig(arm, seed)
    if ARM not in sim14._D["pols"]:
        import released14 as rel
        from abr.config import Config
        lad = Config().ladder
        pol = pensieve20.PensievePolicy([list(r) for r in lad.real_sizes], sim14.K, weights=WEIGHTS)
        assert lad.n_rungs == pol.a_dim and lad.segment_duration_s == 2.0
        sim14._D["pols"][ARM] = (pol, rel.fetch_none)
    pol, rule = sim14._D["pols"][ARM]
    return sim14._watch(pol), rule, sim14.DASH_FIRST_RUNG


sim14.policy_for = policy_for
if ARM not in S.COMPARATORS:
    S.COMPARATORS.append(ARM)
sys.argv[0] = str(W3 / "cand15" / "run_screen2.py")
runpy.run_path(sys.argv[0], run_name="__main__")
