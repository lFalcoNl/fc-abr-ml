"""cand15 simulation helpers: sim15 (replacement ON, dash.js 4.7.4 port, qc_delay_s 0.36 by default) with the wrapped ML.  Development only."""
from __future__ import annotations

import dataclasses
import os
import json
import sys
from pathlib import Path
from typing import Any

os.environ.setdefault("SIM14_DASHJS", "dashjs14")
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
for p in (HERE, W3 / "sim15", W3 / "sim14"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
import candidate15 as C15  # noqa: E402
import sim14  # noqa: E402
import sim15  # noqa: E402

SCREEN_OPTS = sim15.Opts(replace=True, abandon_block=True, qc_delay_s=0.36, port="dashjs14")
# The screen from the panel-item-1/2 fix on (rows in runs/<list>_v2): released Puffer arms start at rung 2 like every other arm; sessions log copies/arrivals/playhead
# (sim15.Opts.log) so that the on-screen scorer (sim15/score15.py) can score them.  SCREEN_OPTS itself is unchanged (other tools import it).
SCREEN_OPTS_V2 = dataclasses.replace(SCREEN_OPTS, puffer_first_rung=2, log=True)
_BUILT: dict[Any, Any] = {}


def init() -> None:
    sim14.configure(C15.BASE_VARIANT, C15.BASE_SHARED)
    sim14.init()


def key_of(lv: dict[str, Any]) -> str:
    n = C15.norm_levers(lv)
    k = f"c{n['repl_scale']:g}_g{'none' if n['repl_guard'] is None else int(n['repl_guard'])}_q{n['qc_s']:g}"
    if n["bola_floor"] is not None:
        k += f"_bf{int(n['bola_floor'])}"
    if n["step_up"] is not None:
        k += f"_su{int(n['step_up'])}d{n['dwell_s']:g}{n['step_scope'][0]}"
    if n["chance_eps"] is not None:
        k += f"_ce{n['chance_eps']:g}"
    if n["f1"] and not n["f1_price"]:
        k += "_f1passive"
    elif n["f1"]:
        k += f"_f1c{n['credit']}F{'x' if n['floor_s'] is None else format(n['floor_s'], 'g')}t{n['tau'] or 'x'}"
    if n["switch_weight"] is not None:
        k += f"_sw{n['switch_weight']:g}"
    k += suffix_f3(n)
    if n.get("srch"):
        k += f"_srch_l{n['srch_lam']:g}_H{n['srch_H']}_b{n['srch_beam']}_{n['srch_q']}_{n['srch_risk']}"
        if "srch_tv" in n:
            k += f"_tv{n['srch_tv']:g}"
        if "srch_tvr" in n:
            k += f"_tvr{n['srch_tvr']:g}"
        if "srch_tv_cap" in n:
            k += f"_tvc{n['srch_tv_cap']:g}"
        if "srch_tv_ref" in n:
            k += f"_tvf{n['srch_tv_ref']:g}"
        if n.get("srch_abm"):
            k += "_abm"
        if "srch_fade" in n:
            k += f"_fd{n['srch_fade']:g}"
        if "srch_jump" in n:
            k += f"_j{n['srch_jump']}"
        if "srch_shared" in n:
            k += "_sh"
        if "srch_tvs" in n:
            k += f"_tvs{n['srch_tvs']:g}"
        if "srch_cpr" in n:
            k += "_cpr"
        if "srch_rw" in n:
            k += "_rw" + (f"a{n['srch_rw_a']:g}" if "srch_rw_a" in n else "") + (f"b{n['srch_rw_b']:g}" if "srch_rw_b" in n else "")
        if "srch_fs" in n:
            k += "_fs"
        if "srch_traj" in n:
            k += f"_traj{n['srch_traj']}"
        if "srch_hys" in n:
            k += f"_hys{n['srch_hys']:g}"
        if "srch_rdk" in n:
            k += f"_rdk{n['srch_rdk']:g}"
        if "srch_tbk" in n:
            k += f"_tbk{n['srch_tbk']:g}"
        if "srch_bm" in n:
            k += f"_bm{n['srch_bm']:g}"
        if "srch_tvl" in n:
            k += "_tvl" + Path(n["srch_tvl"]).stem
        if "srch_swk" in n:
            k += f"_swk{n['srch_swk']:g}"
            if "srch_swr" in n:
                k += "_swr"
            if "srch_swk0" in n:
                k += f"_swk0{n['srch_swk0']}"
        if "fc_f1" in n:
            k += "_f1" + n["fc_f1"].replace("/", "-")
    if "ab_rule" in n:
        k += f"_abr{n['ab_rule']}" + (f"m{n['ab_plan_margin']:g}{n['ab_plan_proxy'][0]}" if n["ab_rule"] == "plan" else "")
    if n.get("s16_tree"):
        k += f"_s16t{n['s16_tree']}d{n['s16_dt']:g}"
    if "s16_alpha" in n:
        k += f"_s16a{n['s16_alpha']:g}"
    if n.get("s16_ah"):
        k += f"_s16ah{n['s16_ah_lo']}-{n['s16_ah_hi']}s{n['s16_ah_sp']:g}"
    if n.get("s16_vf"):
        k += f"_s16vf{Path(n['s16_vf']).stem}w{n['s16_vf_w']:g}"
    if n.get("imit"):
        k += f"_imit{n['imit']}_{Path(n['imit_model']).stem}" + (f"_w{n['imit_w']:g}" if "imit_w" in n else "")
    return k


def suffix_f3(n: dict[str, Any]) -> str:
    """Name suffix of the F3 levers (and f1_scale), e.g. _fs0.5_vu0.5_nr04_mu2_md3_dd4_fu14_ct; empty if all off."""
    k = ""
    if "f1_scale" in n:
        k += f"_fs{n['f1_scale']:g}"
    if "vu" in n:
        k += f"_vu{n['vu']:g}"
    if "vs" in n:
        k += f"_vs{n['vs']:g}"
    if "la" in n:
        k += f"_la{n['la']:g}"
    if "ca" in n:
        k += f"_ca{n['ca']:g}"
    if "rq" in n:
        k += "_rqs" if "rq_slowonly" in n else "_rq"
        if n.get("rq_mode") == "all":
            k += "all"
        elif n.get("rq_mode") == "bins":
            k += f"bins{n['rq_bins_x']:g}"
        if "rq_map" in n:
            k += f"_rqm{Path(n['rq_map']).stem}" + (f"e{n['rq_early']}" if "rq_early" in n else "")
    if "nr0" in n:
        k += f"_nr0{int(n['nr0'])}"
    for key in ("mu", "md", "dd"):
        if key in n:
            k += f"_{key}{n[key]}"
    if "fu" in n:
        k += f"_fu{int(n['fu'])}"
    if "ct" in n:
        k += "_ct"
    if "up_f" in n:
        k += f"_up{n['up_f']:g}w{n['up_w']:g}"
    for key_, suf_ in (("ab_hm", "_abhm"), ("ab_nottp", "_abnottp"), ("ab_nostall", "_abnostall"), ("ab_a1", "_aba1")):   # ablate15 stand-ins
        if key_ in n:
            k += suf_ + ("sp" if n[key_] == "spread" else "")
    if "ab_ts" in n or "ab_g" in n:
        k += "_ab" + (f"ts{n['ab_ts']:g}" if "ab_ts" in n else "") + (f"g{n['ab_g']:g}" if "ab_g" in n else "")
    return k


def cand15(seed: int, lv: dict[str, Any]) -> Any:
    k = (seed, key_of(lv))
    if k not in _BUILT:
        _BUILT[k] = C15.build15(f"ml_s{seed}", lv)
    return _BUILT[k]


_PREV: dict[Any, Any] = {}


PREV_RELEASES = ("r9i", "r10b", "r11c")


def prev_release(name: str, seed: int) -> Any:
    """A past ML release, built exactly as its own registration built it (fc-abr-fable, origin/claude/r14-fable), for the release harness:
    r9i  = PREREG9's frozen candidate (gate9.candidate_specs -> r9.build: RC-ABR 10 + its learned abandonment rule);
    r10b = RP9's candidate (r10.ml_specs(p10_specs/cand_r10b.json, "learned10:0.2,0,0.5", "c") -> r11.build);
    r11c = RP10 / S11 / R13's candidate (cand13.specs('r11c') -> specs13.build: r10b + learned11).
    Each seed ml_s{seed}; first rung 0 (none of them has chunk0).  The world (sim15, physics v5 penalized rule, V4 scoring) is the harness's."""
    key = (name, seed)
    if key not in _PREV:
        sys.path.insert(0, str(Path("/home/user/fc-abr-fable") / "pipeline"))
        if name == "r11c":
            import cand13
            import specs13
            _PREV[key] = specs13.build(cand13.specs("r11c")[f"ml_s{seed}"])
        elif name == "r10b":
            import r10
            import r11
            spec = r10.ml_specs(json.loads((Path("/home/user/fc-abr-fable") / "pipeline" / "p10_specs" / "cand_r10b.json").read_text()),
                                "learned10:0.2,0,0.5", "c")[f"ml_s{seed}"]
            _PREV[key] = r11.build(spec)
        elif name == "r9i":
            import gate9
            import r9
            _PREV[key] = r9.build(gate9.candidate_specs()[f"ml_s{seed}"])
        else:
            raise ValueError(name)
    return _PREV[key]


def prev_r11c(seed: int) -> Any:
    return prev_release("r11c", seed)


def ml_session(w: Any, seed: int, lv: dict[str, Any], o: sim15.Opts = SCREEN_OPTS) -> Any:
    """One sim15 session of the wrapped ML (svc family: consulted once per new segment).  lv {"prev": "r11c"}: the RP13 candidate instead."""
    if lv.get("prev") in PREV_RELEASES:
        pol = prev_release(lv["prev"], seed)
        pol.reset()                                     # first_rung: release-harness start adapter (coordinator 17:17Z: 2 = the registered fair start; absent = 0, as before)
        return sim15.run_session15(sim14._watch(pol), pol.fetch_rule, w, int(lv.get("first_rung", 0)), False, o)
    c = cand15(seed, lv)
    return sim15.run_session15(sim14._watch(c.policy), c.fetch_rule, w, c.first_rung(), False, o)


def ml_session14(w: Any, seed: int, lv: dict[str, Any]) -> Any:
    c = cand15(seed, lv)
    return sim14.session_of(c, w)
