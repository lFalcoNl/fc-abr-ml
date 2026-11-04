"""W3 round 13b: new levers on t4 (round10 grid) through the round9/10 harness; ML unit i%5; 300 windows.
 a2/a4: spec switch_weight 2/4 on t4.  b01/b03/b10: variant key risk_gate g in {0.01,0.03,0.1}: planner subclass; when the stall classifier's p_stall of the
 planned rung > g, the rung is capped at min(planned, highest rung whose download at the q10 capacity forecast (step_rates[q10,0], rtt) ends with buffer > 2 s; rung 0 always allowed).
 Combinations (c*) are listed in COMBOS after the single levers are scored (R12_ARMS).
  python3 -I run12.py check | play --shard K/N | gzip"""
from __future__ import annotations
import copy, json, os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(W3 / "round10"))
import run10  # noqa: E402
import run9  # noqa: E402
import candidate14 as CAND  # noqa: E402
import numpy as np  # noqa: E402

T4 = run9.GRID["t4"]
SAFE_BUF_S = 2.0
LEV = {"a2": ("spec", {"switch_weight": 2.0}), "a4": ("spec", {"switch_weight": 4.0}),
       "b01": ("var", {"risk_gate": 0.01}), "b03": ("var", {"risk_gate": 0.03}), "b10": ("var", {"risk_gate": 0.1}),
       "ld175": ("spec", {"low_dl_ratio": 1.75}), "ld20": ("spec", {"low_dl_ratio": 2.0}), "sw125": ("spec", {"switch_weight": 1.25}), "sw15": ("spec", {"switch_weight": 1.5}),
       "lam15": ("var", {"lam": 0.37764 * 1.5})}
BASE = ["a2"]   # every round-13 arm is a2 + levers
COMBOS = json.loads(os.environ["R13_COMBOS"]) if os.environ.get("R13_COMBOS") else {}      # {"c1": ["a2", "b03"], ...}


def make(vid, parts):
    v = copy.deepcopy(T4); v["id"] = vid
    if vid not in ("a2", "sw125", "sw15"): parts = ["a2"] + [p for p in parts if p != "a2"]
    for p in parts:
        kind, d = LEV[p]
        if kind == "spec":
            for s in v["specs"].values(): s.update(d)
            v["overrides"] = {**v["overrides"], **d}
        else:
            v["variant"] = {**v["variant"], **d}
    v["delta_from_t4"] = {"levers": parts}; v["why"] = f"t4 + {'+'.join(parts)}"
    v.pop("sha256", None); v["sha256"] = CAND.variant_sha(v)
    return v


def install_gate():
    import r6common as R6
    prev = R6.build_ml

    def build_ml(spec, variant):
        g = variant.get("risk_gate")
        pol = prev(spec, {k: x for k, x in variant.items() if k != "risk_gate"})
        if g is None:
            return pol
        inner = getattr(pol, "inner", pol)
        base = type(inner)

        class Gate(base):
            def _plan(self, step_rates, state, sizes, rtts):
                from abr.policy.rcabr9 import TAUS6
                q10 = float(step_rates[list(TAUS6).index(0.1) if 0.1 in list(TAUS6) else 3, 0])
                self._q10_dl = state.rtt_ms / 1000.0 + np.asarray(sizes[0], dtype=np.float64) / max(q10, 1e-9)
                self._buf = float(state.buffer_s)
                return super()._plan(step_rates, state, sizes, rtts)

            def scores(self, state):
                self._q10_dl = None
                out = super().scores(state)
                p = getattr(self._clf, "last", None)
                if out is None or p is None or self._q10_dl is None or not state.playing:
                    return out
                out = np.array(out, dtype=np.float64)
                planned = int(np.argmax(out))
                if float(np.asarray(p)[planned]) > g:
                    ok = (self._buf - self._q10_dl) > SAFE_BUF_S
                    ok[0] = True
                    safe = int(np.max(np.nonzero(ok)[0]))
                    if planned > safe:
                        out[safe + 1:] = -np.inf
                        self.gated = getattr(self, "gated", 0) + 1
                return out
        inner.__class__ = Gate
        return pol
    R6.build_ml = build_ml


for vid, (k, d) in LEV.items():
    if vid in ("a4","b01","b03","b10"): continue
    run9.GRID[vid] = make(vid, [vid]); run9.LEVERS[vid] = {"variant": run9.GRID[vid]["variant"]}
for vid, parts in COMBOS.items():
    run9.GRID[vid] = make(vid, parts); run9.LEVERS[vid] = {"variant": run9.GRID[vid]["variant"]}
run9.HERE = HERE
run9.ARMS = [f"ml_{x}" for x in (os.environ.get("R13_ARMS") or "sw125,sw15").split(",")]
install_gate()


def check():
    import gzip, sim14, run8
    sim14.init(); run8.install_ml(); run9.install()
    ref = {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(W3 / "round10/runs/ml_t4.jsonl.gz", "rt"))}
    for vid in ("a2","ld175","ld20","lam15"):
        run9._cur[0] = vid; n = 0; g = 0
        for (s, i) in [("rp13", 8), ("rp13", 24), ("rp13", 500), ("rp9", 40), ("rp13", 1066), ("rp13", 2704)]:
            w = sim14._D["C"].window(s, i)
            m = sim14.score14.score14(sim14.session("ml", w, i % 5), 50); r = ref[(s, i)]["m"]
            n += m["yin_qoe"] != r["yin_qoe"]
        c = sim14.ml_candidate(0); inner = getattr(c.policy, "inner", c.policy)
        print(vid, "changed", n, "/6", "gated decisions (seed0 policy)", getattr(inner, "gated", None), flush=True)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "check": check()
    elif c == "gzip": run9.gz()
    else:
        k, n = map(int, sys.argv[sys.argv.index("--shard") + 1].split("/"))
        run9.run(k, n)
