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
VARIANT = os.environ.get("FCABR_VARIANT", "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm")  # W3 variant name
VARIANTS_FILE = os.environ.get("FCABR_VARIANTS_FILE", "variants15_abm.json")  # W3 file that defines it (cand15/)
LIST = os.environ.get("FCABR_LIST", "sel")  # the W3 window list
CONFIG = os.environ.get("FCABR_CONFIG", "srch_abm")  # fcabr/configs/<name>.json
EXTRA_LEVERS = json.loads(os.environ.get("FCABR_EXTRA_LEVERS", "{}"))  # levers added to the W3 variant (e.g. srch_traj)
# R15 N3: W3's candidate15 replays the fastSwitch bookkeeping (F1.fs_replay) even for a decision that turned fastSwitch
# off. FCABR_W3_FS_FIX=1 runs the reference with the fix proposed to W3 (no replacement recorded when off); fcabr
# implements the fixed bookkeeping.
W3_FS_FIX = os.environ.get("FCABR_W3_FS_FIX") == "1"
PKG_ROOT = Path(__file__).resolve().parents[2]

_ctx: dict[str, Any] = {}


def setup() -> dict[str, Any]:
    """Import the experimental stack (once per process)."""
    if _ctx:
        return _ctx
    sys.path.insert(0, str(CAND15))
    sys.path.insert(0, str(PKG_ROOT))
    import run15
    import screen

    screen.set_list(LIST)
    run15.init()
    levers = {v["name"]: v["levers"] for v in json.loads((CAND15 / VARIANTS_FILE).read_text())["variants"]}[VARIANT]
    levers = {**levers, **EXTRA_LEVERS}
    screen.VARIANTS[VARIANT] = levers
    _ctx.update(
        run15=run15,
        screen=screen,
        levers=levers,
        load=screen.loader(),
        windows=json.loads(screen.LIST.read_text())["windows"],
    )
    return _ctx


def _session_fields(s: Any) -> dict[str, Any]:
    keep = (
        "rungs",
        "rebuffer_s",
        "startup_s",
        "buffer_before_s",
        "download_s",
        "wrapped_s",
        "capped_downloads",
        "abandons",
    )
    return {**{k: getattr(s, k) for k in keep}, "sim15": s.sim15}


def _row(ctx: dict[str, Any], w: Any, seed: int, session_fn: Any) -> dict[str, Any]:
    """The screen row (screen.play_one_v2) of the session that ``session_fn`` produces."""
    run15, screen = ctx["run15"], ctx["screen"]
    orig = run15.ml_session
    run15.ml_session = lambda w_, seed_, lv_, o_: session_fn(w_, seed_, o_)
    try:
        m, alt, st = screen.play_one_v2(w, VARIANT, seed)
    finally:
        run15.ml_session = orig
    return {"m": m, "alt": alt, "st": st}


_FS_FIX: dict[str, Any] = {}


def _fix_fs_replay(pol: Any) -> None:
    """W3's candidate with n_rep = 0 for a decision whose request has fastSwitch off (FCABR_W3_FS_FIX); the module's
    F1 is wrapped once per process and reads the session's policy."""
    import candidate15

    _FS_FIX["pol"] = pol
    if "f1" in _FS_FIX:
        return
    f1 = _FS_FIX["f1"] = candidate15.F1

    class _F1:
        def __getattr__(self, name: str) -> Any:
            return getattr(f1, name)

        @staticmethod
        def fs_replay(*a: Any) -> Any:
            n_rep, cov, ecov = f1.fs_replay(*a)
            return (n_rep if getattr(_FS_FIX["pol"], "last_fast_switch", True) else 0), cov, ecov

    candidate15.F1 = _F1()


def run_reference(w: Any, seed: int) -> dict[str, Any]:
    ctx = setup()
    run15 = ctx["run15"]
    out: dict[str, Any] = {}

    def session(w_: Any, seed_: int, o: Any) -> Any:
        c = run15.cand15(seed_, ctx["levers"])
        if W3_FS_FIX:
            _fix_fs_replay(c.policy)
        s = run15.sim15.run_session15(run15.sim14._watch(c.policy), c.fetch_rule, w_, c.first_rung(), False, o)
        out["decisions"] = [
            {"k": x["k"], "rung": x["rung"], "values": x["J"], "comb": x["comb"], "n_rep": x["n_rep"]}
            for x in c.policy.log
        ]
        out["session"] = _session_fields(s)
        return s

    out["row"] = _row(ctx, w, seed, session)
    return out


def run_fcabr(w: Any, seed: int) -> dict[str, Any]:
    ctx = setup()
    run15 = ctx["run15"]
    from fcabr.adapters import SimPolicy
    from fcabr.controller import Controller

    out: dict[str, Any] = {}

    def session(w_: Any, seed_: int, o: Any) -> Any:
        ctl = Controller.build(seed_, PKG_ROOT / "fcabr" / "configs" / f"{CONFIG}.json")
        pol = SimPolicy(ctl)
        s = run15.sim15.run_session15(pol, pol.fetch_rule, w_, ctl.first_rung(), False, o)
        out["decisions"] = [
            {"k": x.k, "rung": x.rung, "values": x.values, "comb": x.combined, "n_rep": x.n_replaced} for x in ctl.log
        ]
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
    first = next((i for i, (x, y) in enumerate(zip(a["decisions"], b["decisions"], strict=False)) if x != y), None)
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
