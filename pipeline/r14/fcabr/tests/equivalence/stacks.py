"""Run one SEL window through the experimental stack (W3 candidate15/srch15) and through fcabr, in the same sim15 world.

Environment (all read-only inputs):
    FCABR_W3      checkout of branch claude/r14-w3 (default /home/user/w3); the experimental stack lives under
                  pipeline/r14/w3 (cand15, search15, oracle15, sim15, sim14, recal15, ...).
    LADDER14_BASE checkout of claude/r14-fable (abr_v2/src and the trained checkpoints the stack hash-checks).
    R15_SELNPZ    sel_windows.npz of branch r14-w3-data2 (the 1200 SEL windows only).
The comparison covers every decision (rung and the planner's values per scenario and rung), every Session field the
simulator returns (except wall-clock decision timings) and the full screen row (metrics under every scoring mode,
copies, playhead).
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any

W3 = Path(os.environ.get("FCABR_W3", "/home/user/w3")) / "pipeline" / "r14" / "w3"
CAND15 = W3 / "cand15"
VARIANT = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm"
PKG_ROOT = Path(__file__).resolve().parents[2]

_ctx: dict[str, Any] = {}


def setup() -> dict[str, Any]:
    """Import the experimental stack (once per process)."""
    if _ctx:
        return _ctx
    sys.path.insert(0, str(CAND15))
    sys.path.insert(0, str(PKG_ROOT))
    import run15 as R
    import screen as S

    S.set_list("sel")
    R.init()
    levers = {v["name"]: v["levers"] for v in json.loads((CAND15 / "variants15_abm.json").read_text())["variants"]}[VARIANT]
    S.VARIANTS[VARIANT] = levers
    _ctx.update(R=R, S=S, levers=levers, load=S.loader(), windows=json.loads(S.LIST.read_text())["windows"])
    return _ctx


def _session_fields(s: Any) -> dict[str, Any]:
    keep = ("rungs", "rebuffer_s", "startup_s", "buffer_before_s", "download_s", "wrapped_s", "capped_downloads", "abandons")
    return {**{k: getattr(s, k) for k in keep}, "sim15": s.sim15}


def _row(ctx: dict[str, Any], w: Any, seed: int, session_fn: Any) -> dict[str, Any]:
    """The screen row (screen.play_one_v2) of the session that ``session_fn`` produces."""
    R, S = ctx["R"], ctx["S"]
    orig = R.ml_session
    R.ml_session = lambda w_, seed_, lv_, o_: session_fn(w_, seed_, o_)
    try:
        m, alt, st = S.play_one_v2(w, VARIANT, seed)
    finally:
        R.ml_session = orig
    return {"m": m, "alt": alt, "st": st}


def run_reference(w: Any, seed: int) -> dict[str, Any]:
    ctx = setup()
    R = ctx["R"]
    out: dict[str, Any] = {}

    def session(w_: Any, seed_: int, o: Any) -> Any:
        c = R.cand15(seed_, ctx["levers"])
        s = R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule, w_, c.first_rung(), False, o)
        out["decisions"] = [{"k": x["k"], "rung": x["rung"], "values": x["J"]} for x in c.policy.log]
        out["session"] = _session_fields(s)
        return s

    out["row"] = _row(ctx, w, seed, session)
    return out


def run_fcabr(w: Any, seed: int) -> dict[str, Any]:
    ctx = setup()
    R = ctx["R"]
    from fcabr.adapters import SimPolicy
    from fcabr.controller import Controller

    out: dict[str, Any] = {}

    def session(w_: Any, seed_: int, o: Any) -> Any:
        ctl = Controller.build(seed_)
        pol = SimPolicy(ctl)
        s = R.sim15.run_session15(pol, pol.fetch_rule, w_, ctl.first_rung(), False, o)
        out["decisions"] = [{"k": x.k, "rung": x.rung, "values": x.values} for x in ctl.log]
        out["session"] = _session_fields(s)
        return s

    out["row"] = _row(ctx, w, seed, session)
    return out


def digest(obj: Any) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=repr).encode()).hexdigest()


def compare(window: dict[str, Any], seed: int) -> dict[str, Any]:
    """Both stacks on one (window, seed): which parts agree, and where the decisions first differ."""
    ctx = setup()
    w = ctx["load"](window["set"], window["pos"])
    a, b = run_reference(w, seed), run_fcabr(w, seed)
    first = next((i for i, (x, y) in enumerate(zip(a["decisions"], b["decisions"])) if x != y), None)
    if first is None and len(a["decisions"]) != len(b["decisions"]):
        first = min(len(a["decisions"]), len(b["decisions"]))
    res = {
        "i": window["i"],
        "seed": seed,
        "stratum": window["stratum"],
        "n_decisions": len(a["decisions"]),
        "decisions": a["decisions"] == b["decisions"],
        "session": digest(a["session"]) == digest(b["session"]),
        "row": a["row"] == b["row"],
        "row_sha256": digest(a["row"]),
        "first_diff": first,
        "abandons": int(a["session"]["abandons"]),
    }
    res["identical"] = res["decisions"] and res["session"] and res["row"]
    return res
