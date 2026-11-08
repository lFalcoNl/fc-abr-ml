"""Simulator firing rate of the ramp trigger: R19m_c3 (evaluated at k=1) and R19n (at k=2), per stratum, on all 4000 R18 windows and on the 40 browser-smoke windows
(BROWSER_SMOKE.json groups). Each session is stopped right after the trigger decision (the flag depends only on the prefix), so no rows are produced.
  python3 -I firing_rates.py          -> FIRING_RATES.json/.md
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
W3 = ROOT / "pipeline" / "r14" / "w3"
os.environ.setdefault("R15_SELNPZ", str(W3 / "r18" / "draw" / "draw18_windows.npz"))
sys.path[:0] = [str(ROOT / "pipeline" / "r14" / "fcabr"), str(W3 / "cand15"), str(HERE)]
import run15 as R  # noqa: E402,F401
import fcabr.variants.named as N  # noqa: E402
from fcabr.pipeline.screen import Stack  # noqa: E402

SMOKE = json.loads(os.popen(f"git -C {ROOT} show origin/claude/r19-browser:pipeline/r19/BROWSER_SMOKE.json").read())["groups"]
smoke_ids = {g: v for g, v in SMOKE.items() if isinstance(v, list)}
kept = {}
orig = N.build_named


class _Stop(Exception):
    pass


def make_spy(kdec):
    def spy(seed, name):
        c = orig(seed, name)
        if name != kept.get("want"):
            return c
        inner = c.decide

        def decide(obs):
            r = inner(obs)
            if obs.k == kdec:
                raise _Stop
            return r
        c.decide = decide
        if name == kept.get("want"):
            kept["c"] = c
        return c
    return spy


st = Stack(ROOT, "draw18")
res = {}
for variant, kdec in (("r19m_c3", 1), ("r19n", 2)):
    N.build_named = make_spy(kdec)
    kept["want"] = variant
    rows = {}
    for w in st.windows:
        try:
            st.session(variant, w)
        except _Stop:
            pass
        c = kept["c"]
        rows[w["i"]] = {"stratum": w["stratum"], "fired": bool(c._cp_fast), "cap_read": c.cap_read}
    n = len(rows)
    out = {"all": {"n": n, "fired": sum(r["fired"] for r in rows.values()), "rate": sum(r["fired"] for r in rows.values()) / n}}
    for s in ("normal", "slow"):
        ids = [i for i, r in rows.items() if r["stratum"] == s]
        out[s] = {"n": len(ids), "fired": sum(rows[i]["fired"] for i in ids), "rate": sum(rows[i]["fired"] for i in ids) / len(ids)}
    sm = {}
    for g, ids in smoke_ids.items():
        if g == "all":
            continue
        sm[g] = {"n": len(ids), "fired": sum(rows[i]["fired"] for i in ids)}
    sm["all_40"] = {"n": sum(v["n"] for v in sm.values()), "fired": sum(v["fired"] for v in sm.values())}
    out["smoke_windows"] = sm
    res[variant] = out
    print(variant, json.dumps(out), flush=True)
(HERE / "FIRING_RATES.json").write_text(json.dumps(res, indent=1) + "\n")
L = ["# Simulator firing rate of the ramp trigger (R19m_c3 at k=1, R19n at k=2)", "", "| variant | all 4000 | normal | slow | smoke 40 (all) | smoke normal | smoke other-slow | smoke abandon-slow |", "|---|---|---|---|---|---|---|---|"]
for v, o in res.items():
    sm = o["smoke_windows"]
    f = lambda d: f"{d['fired']}/{d['n']}"  # noqa: E731
    L.append(f"| {v} | {o['all']['fired']}/{o['all']['n']} ({100*o['all']['rate']:.1f}%) | {o['normal']['fired']}/{o['normal']['n']} ({100*o['normal']['rate']:.1f}%) | {o['slow']['fired']}/{o['slow']['n']} ({100*o['slow']['rate']:.1f}%) | {f(sm['all_40'])} | {f(sm['normal'])} | {f(sm['other_slow'])} | {f(sm['abandon_slow'])} |")
(HERE / "FIRING_RATES.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
