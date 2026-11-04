"""W3 round 10 lever check on q4 (round9 harness; comparators from round8/runs, q4 from round9/runs). Development only.
  python3 -I run10.py play --shard K/N | gzip.   Levers (each = q4 + ONE change):
  sw48/sw96: spec stall_weight 48/96 (and stall_weight_after raised to the same value: the config requires stall_weight <= stall_weight_after)
  p02: variant stall_p0 0.02;  mu2: variant stall_mu 916.2 (= 2 x 458.1) with stall_p0 0.05;  ld075: spec low_dl_ratio 0.75.
"""
from __future__ import annotations

import copy
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(W3 / "round9"))
import run9  # noqa: E402
import candidate14 as CAND  # noqa: E402

SPEC = {"sw48": {"stall_weight": 48.0, "stall_weight_after": 48.0}, "sw96": {"stall_weight": 96.0, "stall_weight_after": 96.0}, "ld075": {"low_dl_ratio": 0.75}}
VAR = {"p02": {"stall_p0": 0.02}, "mu2": {"stall_mu": 916.2}}
LEV = {**{k: ("spec", v) for k, v in SPEC.items()}, **{k: ("var", v) for k, v in VAR.items()}}
Q4 = next(v for v in json.loads((W3 / "round9/grid.json").read_text())["variants"] if v["id"] == "q4")


def make(vid):
    v = copy.deepcopy(Q4)
    kind, d = LEV[vid]
    v["id"] = vid
    v["why"] = f"q4 + {vid}: {d}"
    v["delta_from_q4"] = {kind: d}
    if kind == "spec":
        for s in v["specs"].values():
            s.update(d)
        v["overrides"] = {**v["overrides"], **d}
    else:
        v["variant"] = {**v["variant"], **d}
    v.pop("sha256", None)
    v["sha256"] = CAND.variant_sha(v)
    return v


def install_mu():
    import r6common as R6
    import numpy as np
    orig = R6.build_ml

    def build_ml(spec, variant):
        mu = variant.get("stall_mu")
        var = {k: x for k, x in variant.items() if k not in ("stall_mu", "stall_p0")} if mu is not None else variant
        pol = orig(spec, var)
        if mu is None:
            return pol
        p0 = float(variant["stall_p0"])
        inner = getattr(pol, "inner", pol)
        base = type(inner)

        class StallThrMu(base):
            def scores(self, state):
                if not hasattr(self._clf, "last"):
                    inner_clf = self._clf

                    class Tap:
                        last = None

                        def prob(s, *a, **k):
                            s.last = inner_clf.prob(*a, **k)
                            return s.last

                        def __getattr__(s, n):
                            return getattr(inner_clf, n)
                    self._clf = Tap()
                self._clf.last = None
                out = super().scores(state)
                p = self._clf.last
                if out is None or p is None:
                    return out
                return out - float(mu) * np.maximum(0.0, np.asarray(p, dtype=np.float64) - p0)
        inner.__class__ = StallThrMu
        return pol
    R6.build_ml = build_ml


run9.HERE = HERE
run9.GRID.clear()
for vid in LEV:
    run9.GRID[vid] = make(vid)
    run9.LEVERS[vid] = {"variant": run9.GRID[vid]["variant"]}
for _v in json.loads((HERE / "grid.json").read_text())["variants"]:
    run9.GRID[_v["id"]] = _v
    run9.LEVERS[_v["id"]] = {"variant": _v["variant"]}
run9.ARMS = [f"ml_{v}" for v in (os.environ.get("R10_LEVERS") or ",".join(LEV)).split(",")]
# candidate14 now pins chunk0 in the frozen config: use q4's (chunk0 rung 2) instead of n2's for the Candidate wrapper / environment check
_lf = CAND.load_frozen
CAND.load_frozen = lambda path=None: _lf(W3 / "sim14/frozen/r14_shared_q4.json" if path and "n2_shared" in str(path) else path)
install_mu()

if __name__ == "__main__":
    if sys.argv[1] == "gzip":
        run9.gz()
    elif sys.argv[1] == "grid":
        print(json.dumps([make(v) for v in LEV])[:100])
    else:
        k, n = map(int, sys.argv[sys.argv.index("--shard") + 1].split("/"))
        run9.run(k, n)
