"""candidate15: a replacement-aware wrapper around a built candidate14 Candidate (the ML arm).  Development only.

Why: dash.js 4.7.4 fastSwitch re-downloads already buffered segments after an up-switch (sim15/SOURCE.md R2/R3), and the W1 `svc:` arms are
consulted once per NEW segment and keep the rung through the replacement (R4).  The planner (ml10 = RCABR10 -> RCABR9) prices the next segment
as ``rtt + size/rate``; the replacement is extra transfer time with no buffer gain, and the 0.36 s dead time of a quality change is lost time.
This wrapper tells the planner so, by a STATE TRANSFORM ONLY: the policy's ``State.sizes_ahead_kbit`` row 0 (the next segment's size at every rung;
the single place RCABR9/10 read it for the download-time model, the chance rollout, the stall classifier, the TTP size input and the plan)
is increased per rung q by

    aug(q) = repl_scale * R(q) * [q triggers a replacement]  +  qc_s * thr_kbps * [q != rung of segment k-1]        (kbit)

R(q) = sum over the indices floor((p+3)/2) .. k-1 of the real size at rung q;  p = playhead = 2*k - buffer_s  (segment_s = 2; the buffer
is first capped at the buffer target (12 s, 30 s when the last rung is the top rung) because the simulator decides before its wait for the
buffer to drop under the target; the browser decider consults only below the target, so there the cap is a no-op).
q triggers a replacement iff  q > rung of segment k-1 (an up-switch)  and  cov = floor((p+3)/2) <= k-1  and  rung buffered at cov < q  and
buffer_s >= 3 s   (dash.js StreamProcessor._prepareForFastQualitySwitch, SOURCE.md R2).  The wrapper keeps its own record of the rung of the
latest request of every index 0..k-1: ``state.last_rung`` for index k-1 (the rung actually played, after an abandonment), the replaced indices
take the new rung after each decision that triggered a replacement.

``repl_guard`` X (None | 8 | 12): if buffer_s < X, rungs that would trigger a replacement are not allowed: the chosen rung is capped to the
highest non-triggering rung (= max(rung of k-1, rung buffered at cov) when the replacement conditions hold, no cap otherwise).

Further levers (all default off; off = bit-identical to sw15):
  bola_floor X (8 | 12): if buffer_s < X the chosen rung is capped at the dash.js 4.7.4 BOLA rung for the current buffer
      (BolaRule.js getQualityFromBufferLevel with the sim14/dashjs14.py constants, stableBufferTime 12, declared bandwidths, no placeholder).
  step_up (1) [+ dwell_s, step_scope]: at most +step_up rungs over the last rung per decision; after an up-switch decision no further up-switch
      for dwell_s seconds of media ((k - k_upswitch) * 2 s < dwell_s).  step_scope "slow": only while the session so far is slow-classified
      (W4b rule on the measured goodput of the downloads seen: min mean over 4 consecutive downloads (8 s of media; the mean of all if fewer)
      < 1500 kb/s or median < 6000 kb/s); "always": every decision.
  chance_eps e (0.02 | 0.05 | 0.1): replace the planner's argmax by: the highest-utility rung (the planner's scores) whose stall-net probability
      (the planner's own p_stall per rung, tapped from its stall classifier, i.e. the stall_p0 mechanism of r6common) is < e, else rung 0.
Order: augmentation -> planner (chance_eps or argmax) -> repl_guard cap -> bola_floor cap -> step/dwell cap.

repl_scale = 0, repl_guard = None, qc_s = 0 (and the levers above off) passes the original State object to the policy: decisions are bit-identical to the wrapped
candidate (tests/test_equiv15.py).  The abandonment rule (``fetch_rule``) is the wrapped candidate's own, bound to the inner policy, which sees
the augmented state: its session context (forecast tables) is therefore the one of the augmented decision.

    import candidate15
    cand = candidate15.build15("ml_s2", {"repl_scale": 1.0, "repl_guard": 8, "qc_s": 0.36})     # sw15 base, or build15(spec, levers, base_variant, base_shared)
    cand.reset(); rung = cand.decide(state, k)       # k = index of the segment decided (1, 2, ...); optional, counted from reset() if omitted
    cand.fetch_rule, cand.first_rung(), cand.policy  # as candidate14.Candidate (policy = the wrapper, has reset/decide/name)
"""
from __future__ import annotations

import dataclasses
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(W3 / "sim14"))
import candidate14 as CAND14  # noqa: E402
import ladder14 as L  # noqa: E402
sys.path.insert(0, str(HERE))
sys.path.append(str(W3 / "sim15"))          # settings15 only (appended: import order of everything else unchanged)
import settings15 as SET  # noqa: E402  (run settings: adapter CLI or legacy env)
import rcabr15 as F1  # noqa: E402
import rcabr15_f3 as F3  # noqa: E402
import rcabr15_up as UP  # noqa: E402

SEG_S = 2.0
SAFE_S = 1.5 * SEG_S          # dash.js safeBufferLevel = 1.5 x fragment duration = 3 s
GUARDS = (None, 8, 12)
SCALES = (0.0, 0.5, 1.0)
QCS = (0.0, 0.36)
BASE_VARIANT = W3 / "sim14" / "frozen" / "sw15_variant.json"
BASE_SHARED = W3 / "sim14" / "frozen" / "r14_shared_sw15.json"
RQ_MAP = W3 / "recal15" / "rq_map.json"    # L2 forecaster recalibration map (recal15/fit.py); pinned by sha256 in the frozen shared config (lever rq)
RQ_PY = W3 / "recal15" / "rq.py"
F1_CONFIG = HERE / "f1_config.json"        # calibrated tau_cal (calib_f1.py); pinned by sha256 in the frozen shared config
LEVER_KEYS = ("repl_scale", "repl_guard", "qc_s", "bola_floor", "step_up", "dwell_s", "step_scope", "chance_eps",
              "f1", "credit", "floor_s", "tau", "switch_weight", "f1_price", "f1_scale",
              "vu", "nr0", "mu", "md", "dd", "fu", "ct", "vs", "la", "ca", "rq", "rq_slowonly", "rq_mode", "rq_bins_x", "rq_map", "rq_early",
              "up_f", "up_w", "ab_ts", "ab_g",   # L3 up / L4 ab
              "ab_rule", "ab_plan_margin", "ab_plan_proxy",       # audit-1 E1 (abandon15.py)
              "srch", "srch_lam", "srch_H", "srch_beam", "srch_q", "srch_risk", "srch_tv", "srch_tvr", "srch_tv_cap", "srch_tv_ref", "srch_abm", "srch_fade", "srch_jump", "fc_f1", "srch_shared", "srch_tvs", "srch_cpr", "srch_rw", "srch_rw_a", "srch_rw_b", "srch_hys", "srch_traj", "srch_fs", "srch_swk", "srch_swr", "srch_swk0", "srch_tvl", "srch_rdk", "srch_tbk", "srch_bm",
              "s16_tree", "s16_dt", "s16_alpha", "s16_ah", "s16_ah_lo", "s16_ah_hi", "s16_ah_sp", "s16_vf", "s16_vf_w",     # strat16 (strat16/srch16.py)
              "imit", "imit_model", "imit_w",      # L5 imit (imit15/)
              "ab_hm", "ab_nottp", "ab_nostall", "ab_a1", "ab_all")      # ablation stand-ins (ablate15.py)
SRCH_KEYS = ("srch", "srch_lam", "srch_H", "srch_beam", "srch_q", "srch_risk", "srch_tv", "srch_tvr", "srch_tv_cap", "srch_tv_ref")
S16_KEYS = ("s16_tree", "s16_dt", "s16_alpha", "s16_ah", "s16_ah_lo", "s16_ah_hi", "s16_ah_sp", "s16_vf", "s16_vf_w")
S16_DIR = W3 / "strat16"
SRCH_DIR = W3 / "search15"
IMIT_DIR = W3 / "imit15"
IMIT_KEYS = ("imit", "imit_model", "imit_w")
IMIT_MODES = ("policy", "prior")
F3_KEYS = ("vu", "nr0", "mu", "md", "dd", "fu", "ct")
VU_VALUES, NR0_VALUES, FU_VALUES = (0.0, 0.5, 1.0), (None, 4.0, 8.0), (None, 14.0, 20.0)
F1_TAUS = (None, "P10eff", "P05eff")
QC_UP_S = 0.36     # L3 up: measured dead time of a quality change (sim15/SOURCE.md qc_delay_s), used for the burst of a non-F1 cell
AB_FRAC = 0.9      # F1 ABANDON_LOAD mirror: the abandonment is taken at T0 + AB_FRAC * (T - T0), T0 = decider clock at the previous decision, T at the detecting one (best of {0.65, 0.8, 0.9, 1.0} on 88 fit windows)


def rq_bins_file(x: float) -> Path:
    """audit-1 V3: the level-bin recalibration map (recal15/fit_bins.py) at threshold scale x.  Env R15_RQ_MAP (learning curve, owner task 13:00Z):
    a map re-fitted for a retrained forecaster replaces it (x must be 1)."""
    if SET.get("R15_RQ_MAP"):
        if x != 1.0:
            raise ValueError("R15_RQ_MAP replaces the x=1 bins map only")
        return Path(SET.get("R15_RQ_MAP"))
    return W3 / "recal15" / f"rq_map_bins_x{x:g}.json"


def load_rq_module() -> Any:
    import importlib.util
    sp = importlib.util.spec_from_file_location("rq15", RQ_PY)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)                                              # type: ignore[union-attr]
    return m


def load_f1_config() -> dict[str, Any]:
    return json.loads(F1_CONFIG.read_text())
BOLA_FLOORS = (None, 8, 12)
STEP_SCOPES = ("slow", "always")


def norm_levers(lv: dict[str, Any] | None) -> dict[str, Any]:
    lv = dict(lv or {})
    bad = set(lv) - set(LEVER_KEYS)
    if bad:
        raise ValueError(f"unknown lever(s) {sorted(bad)}")
    out = {"repl_scale": float(lv.get("repl_scale", 0.0)), "repl_guard": lv.get("repl_guard"), "qc_s": float(lv.get("qc_s", 0.0))}
    for k in ("repl_guard", "bola_floor", "step_up", "chance_eps"):
        v = lv.get(k)
        out[k] = None if v in (None, "none", "None", 0, 0.0) else float(v)
    out["f1"] = int(bool(lv.get("f1", 0)))
    out["credit"] = int(bool(lv.get("credit", 0)))
    out["f1_price"] = int(bool(lv.get("f1_price", 1)))          # 0: F1 bookkeeping (E[], ABANDON mirror, fs_replay log) without pricing the burst: decisions = sw15
    fs = lv.get("floor_s")
    out["floor_s"] = None if fs in (None, "none", "None") else float(fs)
    tau = lv.get("tau")
    out["tau"] = None if tau in (None, "none", "None") else str(tau)
    if out["tau"] not in F1_TAUS:
        raise ValueError(f"tau {out['tau']!r}")
    sw = lv.get("switch_weight")
    out["switch_weight"] = None if sw in (None, "none", "None") else float(sw)
    if out["f1"]:
        if out["repl_scale"] or out["repl_guard"] is not None or out["chance_eps"] is not None:
            raise ValueError("f1 replaces the cost-scale / guard / chance_eps levers (no stacking)")
        if (out["floor_s"] is None) != (out["tau"] is None):
            raise ValueError("floor_s and tau go together")
    elif out["credit"] or out["floor_s"] is not None or out["tau"] is not None:
        raise ValueError("credit / floor_s / tau need f1=1")
    # F3 levers (and f1_scale): present in the normalised dict only when not at their off value, so every pre-F3 lever dict normalises exactly as before
    fsc = float(lv.get("f1_scale", 1.0))
    if fsc <= 0:
        raise ValueError("f1_scale must be > 0")
    if fsc != 1.0:
        if not out["f1"]:
            raise ValueError("f1_scale needs f1=1")
        out["f1_scale"] = fsc
    vu = float(lv.get("vu", 0.0) or 0.0)
    if not 0.0 <= vu <= 1.0:
        raise ValueError(f"vu {vu}")
    if vu:
        out["vu"] = vu
    # R14 W3 v4 levers: vs (stall multiplier s != 1; implies pure VMAF utility vu=1; vs=1 == vu=1, no separate lever), la (VMAF-gain lookahead beta), ca (F1 credit asymmetry)
    vs = lv.get("vs")
    if vs not in (None, 0, 0.0, False, "none", "None"):
        vs = float(vs)
        if vs <= 0:
            raise ValueError(f"vs {vs}")
        if vu not in (0.0, 1.0):
            raise ValueError("vs is the pure-VMAF utility: needs vu in {0, 1}")
        out["vu"] = 1.0
        if vs != 1.0:
            out["vs"] = vs
    la = lv.get("la")
    if la not in (None, 0, 0.0, False, "none", "None"):
        if float(la) <= 0:
            raise ValueError(f"la {la}")
        out["la"] = float(la)
    ca = float(lv.get("ca", 1.0))
    if ca <= 0:
        raise ValueError("ca must be > 0")
    if ca != 1.0:
        if not out["f1"] or not out["credit"]:
            raise ValueError("ca needs f1=1 and credit=1")
        out["ca"] = ca
    # L2 lever rq (forecaster quantile recalibration, recal15/rq.py): present only when on.  rq_slowonly = apply the slow-flag map only while the session is
    # slow-classified (identity otherwise); rq alone = the map of the online flag (slow / normal).  rq_slowonly implies rq.
    off_ = (None, 0, False, "none", "None")
    if lv.get("rq") not in off_ or lv.get("rq_slowonly") not in off_:
        out["rq"] = 1
        if lv.get("rq_slowonly") not in off_:
            out["rq_slowonly"] = 1
    # audit-1 V3: rq_mode 'all' (one map, no flag) / 'bins' (map of the tercile of the forecaster's own level; thresholds fitted on the calibration
    # decisions, recal15/fit_bins.py; rq_bins_x = threshold scale of the sensitivity cells 0.7 / 1.3).  Absent = 'cond' (the W4b-copied flag: historical).
    if lv.get("rq_mode") not in off_ + ("cond",):
        if "rq" not in out or "rq_slowonly" in out or lv["rq_mode"] not in ("all", "bins"):
            raise ValueError(f"rq_mode {lv.get('rq_mode')!r} needs rq (not rq_slowonly) and is one of all / bins")
        out["rq_mode"] = lv["rq_mode"]
        if lv["rq_mode"] == "bins":
            if not lv.get("srch"):
                raise ValueError("rq_mode bins is wired for srch only (the level is set before the forecaster call there)")
            out["rq_bins_x"] = float(lv.get("rq_bins_x") or 1.0)
    elif lv.get("rq_bins_x") not in off_:
        raise ValueError("rq_bins_x needs rq_mode bins")
    if lv.get("rq_map") not in off_:                                   # X2 fixes 2/3: on-policy bins map file (relative to w3/), optional early maps for k <= rq_early
        if out.get("rq_mode") != "bins" or out.get("rq_bins_x") != 1.0:
            raise ValueError("rq_map needs rq_mode bins at rq_bins_x 1")
        out["rq_map"] = str(lv["rq_map"])
        if lv.get("rq_early") not in off_:
            out["rq_early"] = int(lv["rq_early"])
    elif lv.get("rq_early") not in off_:
        raise ValueError("rq_early needs rq_map")

    # R14 W3 L3/L4 levers: present only when on.  up_f = F_up (s of post-burst buffer on the P10eff path), up_w = weight of the upgraded segments' VMAF credit.
    # ab_ts > 0 (!= 1) divides the learned abandon threshold (ts > 1 = earlier), ab_g = buffer guard (s): fire only if buffer_left < g + remaining expected download.
    upf = lv.get("up_f")
    if upf not in (None, 0, 0.0, False, "none", "None"):
        if float(upf) <= 0:
            raise ValueError(f"up_f {upf}")
        out["up_f"] = float(upf)
        out["up_w"] = float(lv.get("up_w", 1.0))
        if out["up_w"] <= 0:
            raise ValueError("up_w must be > 0")
        if out["chance_eps"] is not None or lv.get("srch") not in (None, 0, False, "none", "None"):
            raise ValueError("up does not compose with chance_eps / srch")
    elif lv.get("up_w") not in (None, 1.0, 1):
        raise ValueError("up_w needs up_f")
    abts = float(lv.get("ab_ts", 1.0) or 1.0)
    if abts <= 0:
        raise ValueError("ab_ts must be > 0")
    if abts != 1.0:
        out["ab_ts"] = abts
    abg = lv.get("ab_g")
    if abg not in (None, "none", "None", False):
        if float(abg) <= 0:
            raise ValueError("ab_g must be > 0")
        out["ab_g"] = float(abg)
    for k, kind in (("nr0", float), ("mu", int), ("md", int), ("dd", int), ("fu", float)):
        v = lv.get(k)
        if v not in (None, "none", "None", 0, 0.0, False):
            if kind(v) <= 0:
                raise ValueError(f"{k} {v}")
            out[k] = kind(v)
    if lv.get("ct") not in (None, 0, False, "none", "None"):
        out["ct"] = 1
    if "nr0" in out and out["chance_eps"] is not None:
        raise ValueError("nr0 does not compose with chance_eps")
    # L1 (search15): the non-clairvoyant search policy; present in the normalised dict only when on, so every other lever dict normalises exactly as before
    if lv.get("srch") not in (None, 0, False, "none", "None"):
        out["srch"] = 1
        out["srch_lam"] = float(lv.get("srch_lam", 40.0))
        out["srch_H"] = int(lv.get("srch_H", 6))
        out["srch_beam"] = int(lv.get("srch_beam", 1))
        out["srch_q"] = str(lv.get("srch_q", "P05_P20_P50"))
        out["srch_risk"] = str(lv.get("srch_risk", "cvar"))
        if out["srch_lam"] <= 0 or out["srch_H"] < 1 or out["srch_beam"] < 1 or out["srch_risk"] not in ("cvar", "wmean", "pmass") \
                or out["srch_q"] not in ("P05_P20_P50", "P10_P30_P50", "P10_P50_P90", "P10_P30_P50_P70_P90", "P05_P30_P50_P70_P95", "P05_P20_P50_P80_P95"):
            raise ValueError(f"srch levers {out}")
        # terminal value of the rollout buffer (srch15.RungValues): present in the normalised dict only when on (>0)
        for kk, dflt in (("srch_tv", 0.0), ("srch_tvr", 0.0), ("srch_tv_cap", 20.0), ("srch_tv_ref", 8.0)):
            vv = lv.get(kk)
            if vv not in (None, 0, 0.0, False, "none", "None"):
                if float(vv) <= 0:
                    raise ValueError(f"{kk} {vv}")
                out[kk] = float(vv)
        if ("srch_tv_cap" in out) and "srch_tv" not in out and "srch_tvr" not in out or ("srch_tv_ref" in out and "srch_tvr" not in out):
            raise ValueError("srch_tv_cap needs srch_tv / srch_tvr_ref needs srch_tvr")
        if (out["repl_scale"] or out["repl_guard"] is not None or out["qc_s"] or out["f1"] or out["credit"] or out["floor_s"] is not None
                or out["switch_weight"] is not None or out["chance_eps"] is not None or out["bola_floor"] is not None or out["step_up"] is not None
                or any(x in out for x in ("f1_scale", "vu", "vs", "la", "ca", "nr0", "mu", "md", "dd", "fu", "ct"))):
            raise ValueError("srch replaces the planner: it does not stack with the other levers")
    elif any(lv.get(x) not in (None, 0, False, "none", "None") for x in SRCH_KEYS[1:]):
        raise ValueError("srch_* levers need srch=1")
    # audit-1 E2: srch_fade = weight of the train6 fade scenario (search15/fade_e2.json); srch_jump = continuation jumps up to +-k rungs.  Present only when on.
    # audit-1 E3/E5: srch_shared (one continuation for all scenarios), srch_tvs = s_ref (spread-aware terminal value), srch_cpr (change-point level reset)
    for kk in ("srch_shared", "srch_cpr", "srch_rw"):                   # audit-2 step 1: srch_rw (first-step replacement-chain feasibility, variant b)
        if lv.get(kk) not in (None, 0, False, "none", "None"):
            if not out.get("srch"):
                raise ValueError(f"{kk} needs srch")
            out[kk] = 1
    for kk in ("srch_rw_a", "srch_rw_b"):                               # rw-soft parameters (present only when set; need srch_rw)
        if lv.get(kk) not in (None, "none", "None"):
            if "srch_rw" not in out:
                raise ValueError(f"{kk} needs srch_rw")
            out[kk] = float(lv[kk])
    if lv.get("srch_fs") not in (None, 0, False, "none", "None"):     # R15 N3 (LEDGER 18:45Z): (rung, fastSwitch on/off) action
        if not out.get("srch"):
            raise ValueError("srch_fs needs srch")
        out["srch_fs"] = 1
    if lv.get("srch_traj") not in (None, 0, False, "none", "None"):     # R15 N1' (LEDGER 19:40Z): number of empirical PIT-trajectory paths
        if not out.get("srch"):
            raise ValueError("srch_traj needs srch")
        out["srch_traj"] = int(lv["srch_traj"])
    if lv.get("srch_bm") not in (None, 0, 0.0, False, "none", "None"):   # R16 C1 (LEDGER 'R16 SEL re-rank'): planner buffer margin (s)
        if not out.get("srch") or float(lv["srch_bm"]) <= 0:
            raise ValueError("srch_bm needs srch and a margin > 0")
        out["srch_bm"] = float(lv["srch_bm"])
    if lv.get("srch_tbk") not in (None, 0, 0.0, False, "none", "None"):  # R15 N3c-B2: total-kbit price (VMAF points per kbit)
        if not out.get("srch") or float(lv["srch_tbk"]) <= 0:
            raise ValueError("srch_tbk needs srch and a price > 0")
        out["srch_tbk"] = float(lv["srch_tbk"])
    if lv.get("srch_rdk") not in (None, 0, 0.0, False, "none", "None"):  # R15 N3c-B: re-download price (VMAF points per kbit)
        if not out.get("srch") or float(lv["srch_rdk"]) <= 0:
            raise ValueError("srch_rdk needs srch and a price > 0")
        out["srch_rdk"] = float(lv["srch_rdk"])
    if lv.get("srch_tvl") not in (None, 0, False, "none", "None"):     # R15 N2': learned terminal value (path of a progF/n2 V net, relative to W3)
        if not out.get("srch"):
            raise ValueError("srch_tvl needs srch")
        out["srch_tvl"] = str(lv["srch_tvl"])
    if lv.get("srch_swk") not in (None, 0, 0.0, False, "none", "None"):  # R15 N3c (coordinator 19:57Z): per-switch cost kappa (VMAF points per dB)
        if not out.get("srch") or float(lv["srch_swk"]) <= 0:
            raise ValueError("srch_swk needs srch and kappa > 0")
        out["srch_swk"] = float(lv["srch_swk"])
    for key_ in ("srch_swr", "srch_swk0"):                               # R15 N7a / N7b (X2): need srch_swk
        if lv.get(key_) not in (None, 0, 0.0, False, "none", "None"):
            if "srch_swk" not in out:
                raise ValueError(f"{key_} needs srch_swk")
            out[key_] = int(lv[key_])
    if lv.get("srch_hys") not in (None, 0, 0.0, False, "none", "None"):  # X2 fix 4 hysteresis mu (J units); present only when on
        if not out.get("srch") or float(lv["srch_hys"]) <= 0:
            raise ValueError("srch_hys needs srch and mu > 0")
        out["srch_hys"] = float(lv["srch_hys"])
    if lv.get("srch_tvs") not in (None, 0, 0.0, False, "none", "None"):
        if not out.get("srch") or "srch_tv" not in out or float(lv["srch_tvs"]) <= 0:
            raise ValueError("srch_tvs needs srch and srch_tv")
        out["srch_tvs"] = float(lv["srch_tvs"])
    if lv.get("srch_fade") not in (None, 0, 0.0, False, "none", "None"):
        if not out.get("srch") or not (0.0 < float(lv["srch_fade"]) < 1.0):
            raise ValueError("srch_fade needs srch and 0 < w < 1")
        out["srch_fade"] = float(lv["srch_fade"])
    if lv.get("srch_jump") not in (None, 0, 1, False, "none", "None"):
        if not out.get("srch") or int(lv["srch_jump"]) < 2:
            raise ValueError("srch_jump needs srch and k >= 2")
        out["srch_jump"] = int(lv["srch_jump"])
    # audit-1 E4 / Program F1: fc_f1 = path (relative to pipeline/r14/w3) of a learned forecaster (fcf1_15.F1Serve) replacing the net inside srch; refuses rq
    if lv.get("fc_f1") not in (None, 0, False, "none", "None"):
        if not out.get("srch") or "rq" in out:
            raise ValueError("fc_f1 needs srch and refuses rq (the F1 model carries its own conformal recalibration)")
        out["fc_f1"] = str(lv["fc_f1"])
    # srch_abm (model-world consistency): srch's rollout model uses the ML's own abandonment rule (Candidate15.__init__); present only when on
    if lv.get("srch_abm") not in (None, 0, False, "none", "None"):
        if not out.get("srch"):
            raise ValueError("srch_abm needs srch=1")
        if lv.get("ab_a1") not in (None, 0, False, "none", "None") or lv.get("ab_all") not in (None, 0, False, "none", "None"):
            raise ValueError("srch_abm with ab_a1: the world's rule is A1, which the model already uses")
        out["srch_abm"] = 1
    # strat16 levers (strat16/srch16.py): present in the normalised dict only when on; they need srch=1
    _off = (None, 0, 0.0, False, "none", "None")
    if any(lv.get(x) not in _off for x in S16_KEYS):
        if not out.get("srch"):
            raise ValueError("s16_* levers need srch=1")
        if lv.get("s16_tree") not in _off:
            out["s16_tree"] = str(lv["s16_tree"])
            if any(not x.isdigit() or not 1 <= int(x) <= 3 for x in out["s16_tree"].split("-")):
                raise ValueError(f"s16_tree {out['s16_tree']!r}")
            out["s16_dt"] = float(lv.get("s16_dt", 4.0))
            if out["s16_dt"] < 1:
                raise ValueError("s16_dt >= 1")
        elif lv.get("s16_dt") not in _off:
            raise ValueError("s16_dt needs s16_tree")
        if lv.get("s16_alpha") not in _off:
            out["s16_alpha"] = float(lv["s16_alpha"])
            if not 0 < out["s16_alpha"] <= 1:
                raise ValueError("s16_alpha in (0, 1]")
        if lv.get("s16_ah") not in _off:
            out["s16_ah"] = 1
            out["s16_ah_lo"], out["s16_ah_hi"] = int(lv.get("s16_ah_lo", 4)), int(lv.get("s16_ah_hi", 10))
            out["s16_ah_sp"] = float(lv.get("s16_ah_sp", 0.0))
            if not 1 <= out["s16_ah_lo"] <= out["s16_ah_hi"]:
                raise ValueError("s16_ah_lo <= s16_ah_hi")
        elif any(lv.get(x) not in _off for x in ("s16_ah_lo", "s16_ah_hi", "s16_ah_sp")):
            raise ValueError("s16_ah_* need s16_ah")
        if lv.get("s16_vf") not in _off:
            out["s16_vf"] = str(lv["s16_vf"])
            out["s16_vf_w"] = float(lv.get("s16_vf_w", 1.0))
            if out["s16_vf_w"] <= 0:
                raise ValueError("s16_vf_w > 0")
        elif lv.get("s16_vf_w") not in _off:
            raise ValueError("s16_vf_w needs s16_vf")
        if not any(x in out for x in S16_KEYS):
            raise ValueError("no s16 lever on")
    # L5 imit (imit15/): imitation of oracle B.  'policy': the net picks the rung (the learned abandonment rule is the wrapped candidate's, unchanged);
    # 'prior': w * log-softmax(net) is added to the planner's scores (stacks with the F1/F3 levers).  Present in the normalised dict only when on.
    if lv.get("imit") not in (None, 0, False, "none", "None"):
        out["imit"] = str(lv["imit"])
        if out["imit"] not in IMIT_MODES:
            raise ValueError(f"imit {out['imit']!r}, expected one of {IMIT_MODES}")
        if not lv.get("imit_model"):
            raise ValueError("imit needs imit_model (path relative to pipeline/r14/w3)")
        out["imit_model"] = str(lv["imit_model"])
        if out["imit"] == "prior":
            out["imit_w"] = float(lv.get("imit_w", 1.0))
            if out["imit_w"] <= 0:
                raise ValueError("imit_w must be > 0")
            if out["chance_eps"] is not None or out.get("srch") or "up_f" in out:
                raise ValueError("imit prior does not compose with chance_eps / srch / up")
        else:
            if lv.get("imit_w") not in (None, 1.0, 1):
                raise ValueError("imit_w is for mode prior")
            if (out["repl_scale"] or out["repl_guard"] is not None or out["qc_s"] or out["f1"] or out["credit"] or out["floor_s"] is not None
                    or out["switch_weight"] is not None or out["chance_eps"] is not None or out["bola_floor"] is not None or out["step_up"] is not None
                    or out.get("srch") or "up_f" in out or any(x in out for x in ("f1_scale", "vu", "vs", "la", "ca", "nr0", "mu", "md", "dd", "fu", "ct", "rq"))):
                raise ValueError("imit policy replaces the planner: it does not stack with the other planner levers (ab_* act on the abandonment rule and may be combined)")
    elif any(lv.get(x) not in (None, 0, False, "none", "None", 1.0) for x in IMIT_KEYS[1:]):
        raise ValueError("imit_* levers need imit")
    # Ablation levers (ablate15.py): classical stand-ins for the learned components; present in the normalised dict only when on.  ab_all expands to the four (srch: hm + a1).
    off_ = (None, 0, False, "none", "None")
    ab_all = lv.get("ab_all") not in off_
    hm = lv.get("ab_hm")
    if hm in off_ and ab_all:
        hm = 1
    if hm not in off_:
        hm = "spread" if hm == "spread" else 1
        out["ab_hm"] = hm
    if lv.get("ab_nottp") not in off_ or (ab_all and not lv.get("srch")):
        out["ab_nottp"] = 1
    if lv.get("ab_nostall") not in off_ or (ab_all and not lv.get("srch")):
        out["ab_nostall"] = 1
    if lv.get("ab_a1") not in off_ or ab_all:
        out["ab_a1"] = 1
    if "ab_hm" in out and "rq" in out:
        raise ValueError("ab_hm replaces the quantile net: rq (its recalibration) is refused with it")
    if out.get("srch") and ("ab_nottp" in out or "ab_nostall" in out):
        raise ValueError("srch does not use the TTP net / the stall classifier: ab_nottp / ab_nostall are refused (ab_all = ab_hm + ab_a1 there)")
    if out.get("imit") == "policy" and any(x in out for x in ("ab_hm", "ab_nottp", "ab_nostall")):
        raise ValueError("imit policy does not run the planner: only ab_a1 applies")
    if "ab_a1" in out and ("ab_ts" in out or "ab_g" in out):
        raise ValueError("ab_a1 replaces the learned abandonment rule: ab_ts / ab_g (its tuning) are refused with it")
    # audit-1 E1 (abandon15.py): the ML world's abandonment rule.  never = no abandonment; floor2 = learned trigger, refetch at max(1, rung - 2); plan = planner-owned
    # (srch's model decides continue vs abandon+refetch at every progress check).  Present only when on.
    if lv.get("ab_rule") not in off_:
        if lv["ab_rule"] not in ("never", "floor2", "plan", "imm"):
            raise ValueError(f"ab_rule {lv['ab_rule']!r}")
        if "ab_a1" in out or "ab_ts" in out or "ab_g" in out:
            raise ValueError("ab_rule replaces the abandonment rule: ab_a1 / ab_ts / ab_g are refused with it")
        if lv["ab_rule"] == "plan" and not out.get("srch"):
            raise ValueError("ab_rule plan needs srch")
        out["ab_rule"] = lv["ab_rule"]
        if lv["ab_rule"] == "plan":
            out["ab_plan_margin"] = float(lv.get("ab_plan_margin") or 0.0)
            out["ab_plan_proxy"] = str(lv.get("ab_plan_proxy") or "learned")       # srch's rollout model of future abandonments (with srch_abm)
            if out["ab_plan_proxy"] not in ("learned", "never"):
                raise ValueError(f"ab_plan_proxy {out['ab_plan_proxy']!r}")
    elif lv.get("ab_plan_margin") not in off_ or lv.get("ab_plan_proxy") not in off_:
        raise ValueError("ab_plan_margin / ab_plan_proxy need ab_rule plan")
    out["dwell_s"] = float(lv.get("dwell_s", 0.0))
    out["step_scope"] = lv.get("step_scope", "slow")
    if out["step_scope"] not in STEP_SCOPES:
        raise ValueError(f"step_scope {out['step_scope']!r}")
    if out["repl_scale"] < 0 or out["qc_s"] < 0 or out["dwell_s"] < 0 or any(out[k] is not None and out[k] < 0 for k in ("repl_guard", "bola_floor", "step_up", "chance_eps")):
        raise ValueError(f"negative lever in {out}")
    return out


class ReplAwarePolicy:
    """abr Policy wrapper: reset/decide/name, plus ``log`` (per-decision diagnostics) and the own-decision record."""

    def __init__(self, inner: Any, levers: dict[str, Any], first_rung: int, n_rungs: int | None = None,
                 sizes: Any = None) -> None:
        self.inner = inner
        self.lv = norm_levers(levers)
        self._first = int(first_rung)
        self.n_rungs = n_rungs or L.N_RUNGS
        self.sizes = L.SIZES_KBIT if sizes is None else sizes            # sizes[rung][index % len] kbit: the planner's own size table
        self.log: list[dict[str, Any]] = []
        self.tau_cal: float | None = None
        self._rq: Any = None                                              # L2 lever rq: the RQForecaster wrapped around inner._fc (None = off)
        self._dbg: Any = None                                              # srch debug world (tests only)
        self._srch: Any = None
        self._s16 = False
        self._imit_core: Any = None                                        # L5 imit: feature machinery (imit15/feat.py)
        self._imit_net: Any = None
        self._imit_ctx: Any = None
        self._imit_vec: Any = None
        if self.lv.get("imit"):
            sys.path.insert(0, str(IMIT_DIR))
            import feat as IMF
            self._IMF = IMF
            self._imit_net = IMF.Net(W3 / self.lv["imit_model"])
            self._imit_core = IMF.Core(self._first)
        if self.lv.get("srch"):
            sys.path.insert(0, str(SRCH_DIR))
            import srch15 as SRCH
            self._SRCH = SRCH
            self._srch = SRCH.Srch(self.lv["srch_lam"], self.lv["srch_H"], self.lv["srch_beam"], self.lv["srch_q"], self.lv["srch_risk"],
                                    n_segments=int(SET.get("R15_PLAN_K", "50")),        # DECISIONS 10:35Z: the planner's video length (76 = all arms bound to the video)
                                    tv=self.lv.get("srch_tv", 0.0), tvr=self.lv.get("srch_tvr", 0.0),
                                    tv_cap=self.lv.get("srch_tv_cap", 20.0), tv_ref=self.lv.get("srch_tv_ref", 8.0))
            if any(x in self.lv for x in S16_KEYS):                           # strat16: subclass of Srch; all s16 levers off never gets here
                sys.path.insert(0, str(S16_DIR))
                import srch16 as S16
                lv = self.lv
                self._s16 = True
                self._srch = S16.Srch16(lv["srch_lam"], lv["srch_H"], lv["srch_beam"], lv["srch_q"], lv["srch_risk"], tv=lv.get("srch_tv", 0.0),
                                        tvr=lv.get("srch_tvr", 0.0), tv_cap=lv.get("srch_tv_cap", 20.0), tv_ref=lv.get("srch_tv_ref", 8.0),
                                        tree=lv.get("s16_tree"), tree_dt=lv.get("s16_dt", 4.0), alpha=lv.get("s16_alpha"), ah=bool(lv.get("s16_ah")),
                                        ah_lo=lv.get("s16_ah_lo", 4), ah_hi=lv.get("s16_ah_hi", 10), ah_sp=lv.get("s16_ah_sp", 0.0),
                                        vf=(W3 / lv["s16_vf"]) if lv.get("s16_vf") else None, vf_w=lv.get("s16_vf_w", 1.0))
            if "fc_f1" in self.lv:                                             # audit-1 E4 / F1
                import fcf1_15 as FCF1
                self._f1s = FCF1.F1Serve(self.lv["fc_f1"])
            if "srch_fade" in self.lv:                                         # audit-1 E2
                self._srch.fade_w = self.lv["srch_fade"]
            if "srch_jump" in self.lv:
                self._srch.jump = self.lv["srch_jump"]
            if "srch_shared" in self.lv:                                       # audit-1 E3
                self._srch.shared = True
            if "srch_tvs" in self.lv:                                          # audit-1 E5
                self._srch.tv_spread = self.lv["srch_tvs"]
            if "srch_fs" in self.lv:                                           # N3
                self._srch.fs_action = True
            if "srch_traj" in self.lv:                                         # N1': pool = progF/n1p_pool.npz (cal_100 clean-pool training trajectories)
                self._srch.traj_pool = np.load(W3 / "progF" / "n1p_pool.npz")["u"]
                self._srch.traj_n = self.lv["srch_traj"]
            if "srch_tbk" in self.lv:                                          # N3c-B2
                self._srch.tbk = self.lv["srch_tbk"]
            if "srch_rdk" in self.lv:                                          # N3c-B
                self._srch.rdk = self.lv["srch_rdk"]
            if "srch_tvl" in self.lv:                                          # N2': V replaces tv at the rollout end
                sys.path.insert(0, str(W3 / "progF" / "n2"))
                import n2_tv as N2
                self._srch._n2 = N2
                self._srch.tvl = N2.VNet(str(W3 / self.lv["srch_tvl"]))
            if "srch_swk" in self.lv:                                          # N3c
                self._srch.swk = self.lv["srch_swk"]
                self._srch.swr = bool(self.lv.get("srch_swr"))              # N7a
                self._srch.swk0 = int(self.lv.get("srch_swk0", 0))         # N7b
            if "srch_hys" in self.lv:                                          # X2 fix 4 (reported cell only, coordinator 15:22Z)
                self._srch.hys = self.lv["srch_hys"]
            if "srch_rw" in self.lv:                                           # audit-2 step 1
                self._srch.rw = True
                self._srch.rw_alpha = self.lv.get("srch_rw_a", 0.0)
                self._srch.rw_bmax = self.lv.get("srch_rw_b", float("inf"))
        if self.lv["switch_weight"] is not None:
            inner.cfg = dataclasses.replace(inner.cfg, switch_weight=self.lv["switch_weight"])
        if "vu" in self.lv or "ct" in self.lv or "la" in self.lv or "up_f" in self.lv or F3.TEST_FORCE:
            F3.install(inner)                                             # installs F1Mixin too (inert while inner._f1 is None)
        if "up_f" in self.lv or UP.TEST_FORCE:
            UP.install(inner)                                             # L3 up: UpMixin over F3Mixin (inert while inner._up is None)
        self._tau_up = float(load_f1_config()["tau_cal"]["P10eff"]) if ("up_f" in self.lv or UP.TEST_FORCE) else None
        if self.lv["f1"]:
            F1.install(inner)
            if self.lv["tau"] is not None:
                self.tau_cal = float(load_f1_config()["tau_cal"][self.lv["tau"]])
        if "rq" in self.lv:
            rqm = load_rq_module()
            md = self.lv.get("rq_mode")
            if md == "bins" and "rq_map" in self.lv:                       # X2 fixes 2/3: an on-policy refitted bins map (+ early-decision maps with rq_early)
                import importlib.util as _ilu
                _sp = _ilu.spec_from_file_location("rq_x2", W3 / "recal15" / "rq_x2.py")
                _m = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_m)
                self._rq = _m.make(rqm, inner._fc, rqm.load_map(W3 / self.lv["rq_map"]), self.lv.get("rq_early"))
            elif md == "bins":
                bm = rqm.load_map(rq_bins_file(self.lv["rq_bins_x"]))
                self._rq = rqm.RQForecaster(inner._fc, bm["h"], "bins", bm["bins"])
            else:
                self._rq = rqm.RQForecaster(inner._fc, rqm.load_map(RQ_MAP)["h"], md or ("slowonly" if "rq_slowonly" in self.lv else "cond"))
            inner._fc = self._rq
        if "ab_hm" in self.lv or "ab_nottp" in self.lv or "ab_nostall" in self.lv:
            import ablate15 as AB
            if "ab_hm" in self.lv:
                AB.install_hm(inner, self.lv["ab_hm"])
            if "ab_nottp" in self.lv:
                AB.install_nottp(inner)
            if "ab_nostall" in self.lv:
                AB.install_stall_check(inner)                                 # last: the tap wraps the final forecaster (rq / hm / net)
        self.reset()

    @property
    def name(self) -> str:
        return self.inner.name + "+repl15"

    def __getattr__(self, a: str) -> Any:                                  # session_context(policy) etc. read the inner policy's attributes
        if a in ("inner", "lv"):
            raise AttributeError(a)
        return getattr(self.inner, a)

    def reset(self) -> None:
        self.inner.reset()
        if "srch_fs" in getattr(self, "lv", {}):                             # N3: every session starts with fastSwitch on (dash.js default)
            self.last_fast_switch = True
        if getattr(self, "_f1s", None) is not None:
            self._f1s.reset()
        self.rungs: list[int] = [self._first]        # rung of the latest executed request of every buffered index 0..k-1
        self._thr: list[float] = []                  # measured goodput of every download seen (for the slow classification)
        self._k_up = -10 ** 6                        # index of the last up-switch decision
        self._k_down = -10 ** 6                      # F3 dd: index of the last down-switch (decision with rung < last, or an abandonment seen at the next decision)
        self._prev_rung: int | None = None           # F3: rung chosen at the previous decision
        self._pending: tuple[int, int, int, list[int]] | None = None   # (k, chosen rung, rung of k-1 before it, replaced rungs before it)
        self._ab_until = -1e18                       # F1 ABANDON_LOAD mirror: decider-clock value until which dash.js refuses an increase
        self._T = self._T0 = 0.0                     # F1 decider clock (see _f1_mirror)
        self._prev: dict[str, Any] | None = None     # F1: the previous decision (chosen rung, last rung before it, was it refused, playhead at the check)
        if getattr(self, "lv", None) and self.lv["f1"]:
            self.inner._f1 = None
        if getattr(self, "_dbg", None) is not None:
            self._dbg.reset()
            if self._dbg.first is not None:
                self._dbg.advance(self._dbg.first)
        if hasattr(self.inner, "_f3"):
            self.inner._f3 = None
        if getattr(self, "_imit_core", None) is not None:
            self._imit_core.reset()
        self.k = 1
        self.log = []

    # ---- the replacement model -------------------------------------------------------------------------------
    def size_at(self, q: int, idx: int) -> float:
        row = self.sizes[q]
        return float(row[idx % len(row)])

    def playhead(self, k: int, buffer_s: float, last_rung: int) -> float:
        """p = 2*k - buffer, the buffer first capped at the dash.js buffer target of the last rung (the simulator waits down to it before
        requesting; a browser consultation happens below the target already)."""
        return SEG_S * k - min(buffer_s, L.target_s(last_rung, self.n_rungs))

    def trigger_info(self, k: int, buffer_s: float, last_rung: int) -> tuple[int, float, int | None]:
        """(cov, p, rung buffered at cov or None if no replacement can start): the replacement start index and the rung found there."""
        p = self.playhead(k, buffer_s, last_rung)
        cov = int((p + SAFE_S) // SEG_S)
        if buffer_s >= SAFE_S and 0 <= cov <= k - 1:
            return cov, p, self.rungs[cov]
        return cov, p, None

    def bola_rung(self, buffer_s: float) -> int:
        if "_bola" not in self.__dict__:
            import dashjs14 as D
            from abr.config import Config
            self.__dict__["_bola"] = D.DashJs14(Config().ladder, "bola", abandon=False)
        return int(self._bola.bola_from_buffer(float(buffer_s)))

    def slow_classified(self) -> bool:
        t = self._thr
        if not t:
            return False
        import numpy as np
        a = np.asarray(t, float)
        m8 = np.convolve(a, np.ones(4) / 4, "valid").min() if len(a) >= 4 else a.mean()
        return bool(m8 < 1500 or np.median(a) < 6000)

    @staticmethod
    def _slow_of(thr: list[float]) -> bool:
        """The slow_classified rule (W4b on the downloads seen) on a given list of measured goodputs."""
        if not thr:
            return False
        a = np.asarray(thr, float)
        m8 = np.convolve(a, np.ones(4) / 4, "valid").min() if len(a) >= 4 else a.mean()
        return bool(m8 < 1500 or np.median(a) < 6000)

    # ---- L3 up (rcabr15_up.py) -------------------------------------------------------------------------------------------------
    def _up_ctx(self, state: Any, k: int, last: int, buf: float, in_ab: bool) -> dict[str, Any] | None:
        """Per-decision context of the `up` lever (the burst of every up-switch rung that triggers a fastSwitch replacement), or None (lever off, not playing,
        no rung triggers a replacement).  Uses F1.fs_replay and the real sizes exactly as the F1 pricing does; dead time qc = qc_s of an F1 cell, else the measured 0.36 s."""
        lv, n = self.lv, self.n_rungs
        if "up_f" not in lv or not state.playing:
            return None
        tgt = L.target_s(last, n)
        fs = [F1.fs_replay(self.rungs, k, buf, last, q, tgt, in_ab, True) for q in range(n)]
        if not any(f[0] for f in fs):
            return None
        cov = fs[0][1]
        qc = lv["qc_s"] if lv["f1"] else QC_UP_S
        return {"last": last, "cov": cov, "p": F1.playhead(k, buf, tgt), "F": lv["up_f"], "w": lv["up_w"], "tau_idx": self._up_tau_idx(),
                "rep_kbit": [[self.size_at(q, i) for i in range(cov, k)] if fs[q][0] else [] for q in range(n)],
                "E_rep": [int(self.rungs[i]) for i in range(cov, k)], "sk": [self.size_at(q, k) for q in range(n)],
                "qc_q": [0.0 if q == last else qc for q in range(n)]}

    def _up_tau_idx(self) -> float:
        from abr.policy.rcabr6 import TAUS6
        return float(np.interp(self._tau_up, TAUS6, np.arange(len(TAUS6))))

    def _up_log(self, entry: dict[str, Any], rung: int) -> None:
        c = getattr(self.inner, "_up_calc", None) if "up_f" in self.lv else None
        if c is not None:
            entry["up_safe"] = [int(x) for x in c["safe"]]
            entry["up_bonus"] = float(c["bonus"][rung])
            entry["up_t_burst"] = [None if x != x else float(x) for x in c["t_burst"]]
            entry["up_b_start"] = float(c["b_start"])
            self.inner._up_calc = None

    # ---- F3 -------------------------------------------------------------------------------------------------------------------
    def _f3_ctx(self, k: int, last: int) -> dict[str, Any] | None:
        """Planner-side F3 context (vu: per-horizon utility rows, ct: buffer cap), or None when both are off (and no test force)."""
        lv, inner = self.lv, self.inner
        if not ("vu" in lv or "ct" in lv or "la" in lv or "up_f" in lv or F3.TEST_FORCE) or not hasattr(inner, "_f3"):
            return None
        w = lv.get("vu")
        qh = None
        if w is not None or "la" in lv or "up_f" in lv or F3.TEST_FORCE:
            ww = float(w or 0.0)
            qh = [F3.util(ww, inner._q, k + h) for h in range(inner.cfg.horizon)]
        cap = L.target_s(last, self.n_rungs) if "ct" in lv else (inner._lad.buffer_cap_s if F3.TEST_FORCE else None)
        c3 = {"w": None if qh is None else float(w or 0.0), "qh": qh, "cap": cap}
        if "vs" in lv:
            c3["stall_mult"] = lv["vs"]
        if "la" in lv:
            c3["bonus"] = F3.la_bonus(lv["la"], k, inner._q)
        return c3

    def _pick(self, sc: Any, blocked: Any, buf: float) -> int:
        """argmax of the planner's scores (blocked rungs at -inf); nr0: rung 0 excluded while buf >= X (rung 1 if everything else is filtered)."""
        if self._imit_ctx is not None:                                      # L5 imit prior: w * log-softmax(net) added to the planner's scores
            st_, k_, ab_ = self._imit_ctx
            x_ = self._imit_core.decision(self.inner, st_, k_, False, ab_)
            self._imit_vec = self.lv["imit_w"] * self._imit_net.logprob(x_)
        if sc is None:
            return 0
        s = np.asarray(sc, float)
        if blocked is not None:
            s = np.where(blocked, -np.inf, s)
        if self._imit_vec is not None:
            s = s + self._imit_vec
        x = self.lv.get("nr0")
        if x is not None and buf >= x:
            s2 = s.copy()
            s2[0] = -np.inf
            if not np.isfinite(s2).any():
                return 1
            s = s2
        return int(np.argmax(s))

    def _f3_post(self, rung: int, state: Any, k: int, last: int, buf: float) -> int:
        """Decision-side F3 levers after the existing caps: mu / md step caps, dd dwell after a down-switch, nr0 rung-0 floor, then fu free upgrade (overrides the caps)."""
        lv, n = self.lv, self.n_rungs
        if "mu" in lv:
            rung = min(rung, last + lv["mu"])
        if "md" in lv:
            rung = max(rung, last - lv["md"])
        if "dd" in lv and rung > last and (k - self._k_down) <= lv["dd"]:
            rung = last
        if "nr0" in lv and state.playing and rung == 0 and buf >= lv["nr0"]:
            rung = 1
        if "fu" in lv and state.playing and rung < n - 1 and buf >= lv["fu"]:
            sr = getattr(self.inner, "_step_rates", None)
            if sr is not None:
                from abr.policy.rcabr9 import MEDIAN
                if float(sr[MEDIAN, 0]) > 1.5 * float(L.BITRATES_KBPS[-1]):
                    rung = n - 1
        return rung

    def _f3_track(self, rung: int, last: int, k: int) -> None:
        if self._prev_rung is not None and last < self._prev_rung:       # abandonment of k-1: counts as a down-switch at k-1
            self._k_down = k - 1
        if rung < last:
            self._k_down = k
        self._prev_rung = rung

    def decide(self, state: Any, k: int | None = None, abandoned: bool | None = None) -> int:
        """``abandoned`` (F1 only, optional): whether the previous segment's download was abandoned (the decider knows); else inferred from last_rung."""
        k = self.k if k is None else int(k)
        if k != self.k:                                                    # the caller owns k (e.g. the browser decider after a skipped consult)
            if k < 1 or k > len(self.rungs) + 1:
                raise ValueError(f"k={k} but {len(self.rungs)} indices recorded")
            self.k = k
        del self.rungs[k:]                                                 # indices >= k are not buffered
        while len(self.rungs) < k:
            self.rungs.append(state.last_rung)
        # A predicted replacement may not have happened: dash.js refuses an up-switch for 10 s after an abandonment (AbandonRequestsRule state
        # ABANDON_LOAD, sim15 `abandon_block`), and then the segment is requested at the OLD rung.  The decider only sees that the played rung of
        # k-1 is not the one it chose; if it is not above the rung before the decision, the up-switch was refused: undo the replaced indices.
        pend, self._pending = self._pending, None
        if self.lv["f1"] or self.lv.get("srch"):
            pend = None                                                    # F1 mirrors ABANDON_LOAD up front; an abandonment is not a refused switch
        if pend is not None and pend[0] == k - 1 and int(state.last_rung) <= pend[2] and int(state.last_rung) != pend[1]:
            for i, r in enumerate(pend[3]):
                self.rungs[k - 1 - len(pend[3]) + i] = r
        self.rungs[k - 1] = int(state.last_rung)                           # the played rung of segment k-1 (after any abandonment)
        if self._rq is not None and self._rq.mode in ("cond", "slowonly"):  # L2 lever rq: the online slow flag (goodputs of the downloads seen, incl. the last one)
            self._rq.flag = "slow" if self._slow_of(self._thr + [float(state.throughput_kbps)]) else "normal"
        lv, n = self.lv, self.n_rungs
        if lv.get("srch"):
            return self._decide_srch(state, k, abandoned)
        if lv.get("imit") == "policy":
            return self._decide_imit(state, k, abandoned)
        if lv.get("imit") == "prior":
            self._imit_ctx, self._imit_vec = (state, k, abandoned), None
            try:
                return self._decide_f1(state, k, abandoned) if lv["f1"] else self._decide_plain(state, k)
            finally:
                self._imit_ctx = self._imit_vec = None
        if lv["f1"]:
            return self._decide_f1(state, k, abandoned)
        return self._decide_plain(state, k)

    def _decide_plain(self, state: Any, k: int) -> int:
        lv, n = self.lv, self.n_rungs
        last = int(state.last_rung)
        cov, p, rb = self.trigger_info(k, state.buffer_s, last)
        trig = [rb is not None and q > last and q > rb for q in range(n)]
        aug = [0.0] * n
        repl_kbit = [0.0] * n
        if rb is not None and lv["repl_scale"] > 0:
            for q in range(n):
                if trig[q]:
                    repl_kbit[q] = sum(self.size_at(q, i) for i in range(cov, k))
                    aug[q] += lv["repl_scale"] * repl_kbit[q]
        if lv["qc_s"] > 0:
            thr = float(state.throughput_kbps)
            for q in range(n):
                if q != last:
                    aug[q] += lv["qc_s"] * thr
        st = state
        if any(aug):
            row0 = tuple(float(s) + a for s, a in zip(state.sizes_ahead_kbit[0], aug))
            st = dataclasses.replace(state, sizes_ahead_kbit=(row0,) + tuple(state.sizes_ahead_kbit[1:]))
        if lv["chance_eps"] is not None:
            sc = self.inner.scores(st)
            if sc is None:
                rung = 0
            else:
                p = getattr(self.inner._clf, "last", None)
                ok = np.isfinite(sc) & ((np.asarray(p, float) < lv["chance_eps"]) if p is not None else True)
                rung = int(np.argmax(np.where(ok, sc, -np.inf))) if ok.any() else 0
        else:
            c3 = self._f3_ctx(k, last)
            if c3 is not None:
                self.inner._f3 = c3
            if "up_f" in lv:
                self.inner._up = self._up_ctx(state, k, last, float(state.buffer_s), False)
            try:
                if "nr0" in lv or self._imit_ctx is not None:
                    rung = self._pick(self.inner.scores(st), None, float(state.buffer_s))
                else:
                    rung = int(self.inner.decide(st))
            finally:
                if c3 is not None:
                    self.inner._f3 = None
                if "up_f" in lv:
                    self.inner._up = None
        rung = max(0, min(n - 1, rung))
        capped_from = None
        if lv["repl_guard"] is not None and state.buffer_s < lv["repl_guard"] and rb is not None:
            cap = max(last, rb)                                            # highest rung that does not trigger a replacement
            if rung > cap:
                capped_from, rung = rung, cap
        self._thr.append(float(state.throughput_kbps))
        if lv["bola_floor"] is not None and state.buffer_s < lv["bola_floor"]:
            rung = min(rung, self.bola_rung(state.buffer_s))
        if lv["step_up"] is not None and (lv["step_scope"] == "always" or self.slow_classified()):
            rung = min(rung, last + int(lv["step_up"]))
            if (k - self._k_up) * SEG_S < lv["dwell_s"]:
                rung = min(rung, last)
        if any(x in lv for x in F3_KEYS):
            rung = self._f3_post(rung, state, k, last, float(state.buffer_s))
            self._f3_track(rung, last, k)
        if rung > last:
            self._k_up = k
        will = rb is not None and rung > last and rung > rb
        if will:
            self._pending = (k, rung, last, list(self.rungs[cov:k]))
            for i in range(cov, k):
                self.rungs[i] = rung
        ent = {"k": k, "p": p, "cov": cov, "buffer_s": state.buffer_s, "last": last, "rb": rb, "rung": rung,
               "replace": bool(will), "repl_kbit": repl_kbit[rung] if will else 0.0, "capped_from": capped_from,
               "aug_kbit": aug[rung]}
        self._up_log(ent, rung)
        if self._imit_ctx is not None:
            self._imit_core.commit(rung)
            ent["imit_prior"] = None if self._imit_vec is None else [float(x) for x in self._imit_vec]
        self.log.append(ent)
        self.k = k + 1
        return rung

    # ---- srch (L1): non-clairvoyant search over the forecaster's quantile scenario paths (search15/srch15.py) ---------------------------------------
    def set_debug(self, trace: Any, mode: str) -> None:
        """TESTS ONLY: replace the forecast by the true trace.  mode 'true_state' (exact shadow of the model state) or 'true_trace' (state rebuilt from the
        decider's observations, true clock).  Call before decide_first()/the session."""
        D = self._SRCH.DebugWorld(trace, mode, self._srch.K)
        D.first = None
        self._dbg = D
        self.reset()

    def set_f0(self, world: Any) -> None:
        """Program F0 only (dev): a progF/f0_blend.BlendWorld; the first rung stays the candidate's own (world.first)."""
        self._dbg = world
        self.reset()

    def search_first(self) -> int:
        """Debug only: the search's choice for k = 0 on the true trace (oracle B searches segment 0 too)."""
        D = self._dbg
        D.reset()
        r = self._srch.choose([D.trace], D.E.init_state())
        D.first = r
        self._first = r
        return r

    def _decide_srch(self, state: Any, k: int, abandoned: bool | None) -> int:
        from abr.policy.rcabr6 import TAUS6, features6
        SR, inner, n = self._SRCH, self.inner, self.n_rungs
        last, buf = int(state.last_rung), float(state.buffer_s)
        tgt = L.target_s(last, n)
        p = F1.playhead(k, buf, tgt)
        in_ab = self._f1_mirror(state, p, abandoned)
        playing = bool(state.playing)
        ab_rem = (self._ab_until - self._T) if in_ab else 0.0
        K = self._srch.K
        sizes, dls, rtts = inner._hist.observe(state)                       # exactly once per decision, as RCABR9.scores
        D = self._dbg
        if D is None or getattr(D, "blend", False):
            feats, lvl = features6(sizes, dls, rtts, context=True)
            if self._rq is not None and self._rq.mode == "bins":
                self._rq.lvl = float(lvl)                                   # rq_mode bins: the bin of the forecaster's own level
                if "rq_early" in self.lv:
                    self._rq.k = int(k)                                     # X2 fix 2: early-decision maps for k <= rq_early
            if getattr(self, "_f1s", None) is not None:                      # fc_f1: the learned F1 forecaster's table (same layout and level)
                table = self._f1s.table(state, feats)
            else:
                table = np.sort(inner._fc(feats), axis=0)                   # (taus, horizons) log relative capacity: the planner's own forecast
            if "srch_cpr" in self.lv:                                       # audit-1 E5: change-point level reset (the last two goodputs both < lvl/2 or > 2 lvl)
                from abr.policy.rcabr6 import transfer_goodputs
                gp = transfer_goodputs(sizes, dls, rtts)
                if len(gp) >= 2 and (all(g < 0.5 * lvl for g in gp[-2:]) or all(g > 2.0 * lvl for g in gp[-2:])):
                    lvl = float(np.mean(gp[-2:]))
            traces = self._srch.scenario_traces(np.exp(table) * lvl, inner._grid, TAUS6, float(state.rtt_ms), lvl)
            bm = float(self.lv.get("srch_bm", 0.0))                          # R16 C1: the rollout starts from the playing buffer minus the margin
            S = SR.rebuild_state(K, k, max(0.0, buf - bm) if (bm > 0 and playing) else buf, playing, last, self.rungs, ab_rem)
            if self._s16:
                self._srch.begin(inner, state, k, table, lvl, abandoned, self._first)
            if D is not None:                                               # Program F0 (progF/f0_blend.py, dev only): paths mixed with the true trace
                t_now = D.now(k, buf)                                       # the world's true wall clock at this decision
                traces, t_s = D.blend_traces(traces, t_now, float(state.rtt_ms))
                S = SR.rebuild_state(K, k, buf, playing, last, self.rungs, ab_rem, t=t_s)
        else:
            assert D.S.nmax == k - 1, (D.S.nmax, k)
            traces = [D.trace]
            S = D.S
            if D.mode == "true_trace":
                Sr = SR.rebuild_state(K, k, buf, playing, last, self.rungs, ab_rem, t=D.S.t)
                T = D.S
                lo = max(0, int((2.0 * k - buf) // 2.0)) if playing else 0          # unplayed indices: lo..k-1
                d = {"k": k}
                if abs(Sr.buf - T.buf) > 1e-9 or Sr.playing != T.playing or Sr.last != T.last or Sr.nmax != T.nmax or Sr.ptr != T.ptr:
                    d["core"] = [Sr.buf, T.buf, Sr.last, T.last]
                if Sr.last_dl[lo:k] != T.last_dl[lo:k]:
                    d["last_dl"] = [list(Sr.last_dl[lo:k]), list(T.last_dl[lo:k])]
                if Sr.final[lo:k] != T.final[lo:k]:
                    d["final"] = [list(Sr.final[lo:k]), list(T.final[lo:k])]
                if (Sr.abandon_until > Sr.t) != (T.abandon_until > T.t):
                    d["ab"] = [Sr.abandon_until - Sr.t, T.abandon_until - T.t]
                D.diffs.append(d)
                S = Sr
        if "srch_rw" in self.lv:                                            # audit-2 step 1: feasibility rate = min(last 5 new-segment goodputs, P05 mean over 8 s)
            from abr.policy.rcabr6 import transfer_goodputs
            gp = transfer_goodputs(sizes, dls, rtts)
            p05 = float(np.mean([s_.bandwidth_kbps for s_ in traces[0].samples[:8]]))
            self._srch.rw_rate = min([p05] + [float(g) for g in gp[-5:]])
        rung = max(0, min(n - 1, self._srch.choose(traces, S)))
        if "srch_fs" in self.lv:                                           # N3: read by sim15._fast_switch (and the browser hook) for this request
            self.last_fast_switch = bool(self._srch.last.get("fs", True))
        if self._s16:
            self._srch.commit(rung)
        n_rep, cov, ecov = F1.fs_replay(self.rungs, k, buf, last, rung, tgt, in_ab, playing)
        if not getattr(self, "last_fast_switch", True):                   # N3 fs off: no replacement chain (sim15 does none; W6 23:12Z bookkeeping fix)
            n_rep = 0
        if n_rep:
            for i in range(cov, k):
                self.rungs[i] = rung
        if self.lv.get("ab_rule") == "plan":                                # audit-1 E1: the decision context the planner-owned abandonment rule reuses
            self._abp_ctx = {"traces": traces[:len(self._srch.taus)], "k": k, "rungs": list(self.rungs) + [rung], "ab_rem": ab_rem}
        self._prev = {"d": rung, "l0": last, "refused": bool(in_ab and rung > last), "p": p}
        self._thr.append(float(state.throughput_kbps))                      # the slow classification of lever rq (srch + rq); unused otherwise
        if D is not None:
            D.advance(rung)
        sl = self._srch.last
        self.log.append({"k": k, "buffer_s": buf, "last": last, "rung": rung, "replace": bool(n_rep), "n_rep": n_rep, "in_abandon": in_ab,
                         "J": sl["J"], "comb": sl["comb"]})
        self.k = k + 1
        return rung

    # ---- F1: the exact h=0 burst inside the planner (rcabr15.py) ------------------------------------------------------------
    def _f1_mirror(self, state: Any, p: float, abandoned: bool | None) -> bool:
        """ABANDON_LOAD mirror on the decider's own clock T: between two decisions T advances by max(dp, dl), dp = the playhead advance p = 2k - min(buffer, target)
        (media time: covers idle waits and the unobserved replacement downloads while playing) and dl = the download time of segment k-1 the decider observed
        (covers stalls, during which the playhead stands still).  An abandonment is seen at the next decision (``abandoned`` flag if the decider gives it, else:
        the delivered rung of k-1 is below the rung chosen, and it is not the refusal the mirror itself predicted); dash.js leaves the state 10 s after the
        abandonment (SOURCE.md R6), taken at the detecting decision (AB_FRAC = 1 was the best of {0, 0.5, 1} on the fit windows).
        Returns whether an increase is refused at this decision."""
        pv = self._prev
        if pv is not None:
            dl = float(state.download_history_s[-1]) if len(state.download_history_s) else 0.0
            dp = max(0.0, p - pv["p"])
            self._T0 = self._T
            self._T += max(dp, dl)
            delivered = int(state.last_rung)
            if abandoned is None:
                abandoned = delivered < pv["d"] and not (pv["refused"] and delivered == pv["l0"])
            if abandoned:
                self._ab_until = self._T0 + AB_FRAC * (self._T - self._T0) + F1.ABANDON_LOAD_S
        return self._T < self._ab_until - 1e-9

    def _decide_f1(self, state: Any, k: int, abandoned: bool | None) -> int:
        import numpy as np
        from abr.policy.rcabr6 import TAUS6
        lv, n, inner = self.lv, self.n_rungs, self.inner
        last, buf = int(state.last_rung), float(state.buffer_s)
        tgt = L.target_s(last, n)
        p = F1.playhead(k, buf, tgt)
        in_ab = self._f1_mirror(state, p, abandoned)
        playing = bool(state.playing)
        E = self.rungs
        fs = [F1.fs_replay(E, k, buf, last, q, tgt, in_ab, playing) for q in range(n)]
        cov = fs[0][1]
        rep_kbit = [[self.size_at(q, i) for i in range(cov, k)] if fs[q][0] else [] for q in range(n)]
        E_rep = [int(E[i]) for i in range(cov, k)] if 0 <= cov <= k - 1 else []
        qc = lv["qc_s"]
        refused = [in_ab and q > last for q in range(n)]
        ctx = None
        if playing and lv["f1_price"]:
            qcs = [0.0 if (q == last or refused[q]) else qc for q in range(n)]
            ctx = {"last": last, "cov": cov, "p": p, "rep_kbit": rep_kbit, "E_rep": E_rep, "credit": bool(lv["credit"]), "qc_s": qc,
                   "qc_q": qcs, "floor_s": lv["floor_s"], "no_block": refused,
                   "tau_idx": None if self.tau_cal is None else float(np.interp(self.tau_cal, TAUS6, np.arange(len(TAUS6))))}
            ctx["trivial"] = not any(rep_kbit) and not any(qcs)
            ctx["f1_scale"] = lv.get("f1_scale", 1.0)
            if "ca" in lv:
                ctx["ca"] = lv["ca"]
            if F1.TEST_MODE == "full_noburst":                         # test only: the full copy paths of _plan/_chance_ok with zero extras must equal sw15
                ctx.update(rep_kbit=[[] for _ in range(n)], qc_q=[0.0] * n, trivial=False)
        inner._f1 = ctx
        c3 = self._f3_ctx(k, last)
        if c3 is not None:
            inner._f3 = c3
        if "up_f" in lv:
            inner._up = self._up_ctx(state, k, last, buf, in_ab)
        blocked = None
        try:
            if "nr0" in lv or self._imit_ctx is not None:
                sc, blocked = inner.scores_f1(state)
                rung = self._pick(sc, blocked, buf)
            elif ctx is not None and lv["floor_s"] is not None:
                sc, blocked = inner.scores_f1(state)
                rung = 0 if sc is None else int(np.argmax(np.where(blocked, -np.inf, sc)))
            else:
                rung = int(inner.decide(state))
        finally:
            inner._f1 = None
            if c3 is not None:
                inner._f3 = None
            if "up_f" in lv:
                inner._up = None
        rung = max(0, min(n - 1, rung))
        self._thr.append(float(state.throughput_kbps))
        if lv["bola_floor"] is not None and state.buffer_s < lv["bola_floor"]:
            rung = min(rung, self.bola_rung(state.buffer_s))
        if lv["step_up"] is not None and (lv["step_scope"] == "always" or self.slow_classified()):
            rung = min(rung, last + int(lv["step_up"]))
            if (k - self._k_up) * SEG_S < lv["dwell_s"]:
                rung = min(rung, last)
        if any(x in lv for x in F3_KEYS):
            rung = self._f3_post(rung, state, k, last, buf)
            self._f3_track(rung, last, k)
        if rung > last:
            self._k_up = k
        n_rep = fs[rung][0]
        if n_rep:
            for i in range(cov, k):
                self.rungs[i] = rung
        self._prev = {"d": rung, "l0": last, "refused": bool(refused[rung]), "p": p}
        ent = {"k": k, "p": p, "cov": cov, "buffer_s": buf, "last": last, "rb": fs[rung][2], "rung": rung, "replace": bool(n_rep), "n_rep": n_rep,
               "in_abandon": in_ab, "blocked_by_floor": None if blocked is None else [int(x) for x in blocked], "repl_kbit": float(sum(rep_kbit[rung])),
               "capped_from": None, "aug_kbit": 0.0}
        self._up_log(ent, rung)
        if self._imit_ctx is not None:
            self._imit_core.commit(rung)
            ent["imit_prior"] = None if self._imit_vec is None else [float(x) for x in self._imit_vec]
        self.log.append(ent)
        self.k = k + 1
        return rung

    # ---- imit (L5): the net picks the rung (imit15/feat.py) --------------------------------------------------------------------------------------
    def _decide_imit(self, state: Any, k: int, abandoned: bool | None) -> int:
        core, net = self._imit_core, self._imit_net
        x = core.decision(self.inner, state, k, True, abandoned)          # observes the download in the policy's History once, as the planner does
        lo = net.logits(x)
        rung = max(0, min(self.n_rungs - 1, int(np.argmax(lo))))
        core.commit(rung)
        self._thr.append(float(state.throughput_kbps))
        self.log.append({"k": k, "buffer_s": float(state.buffer_s), "last": int(state.last_rung), "rung": rung, "logits": [float(v) for v in lo]})
        self.k = k + 1
        return rung


class Candidate15:
    """Same surface as candidate14.Candidate (policy, fetch_rule, reset, decide, first_rung, decide_first), replacement aware."""

    def __init__(self, base: Any, levers: dict[str, Any]) -> None:
        self.base, self.levers = base, norm_levers(levers)
        if SET.get("R15_FC_DIR"):                          # learning curve (owner task 13:00Z): the instance's forecaster retrained on a data subset
            from abr.training.capacity6 import as_forecaster, load
            k = int(str(base.key).rsplit("_s", 1)[1])
            net, _ = load(str(Path(SET.get("R15_FC_DIR")) / f"rc8_lc_s{k}.pt"))
            if list(net.grid) != list(base.policy._grid):
                raise ValueError("R15_FC_DIR: forecaster grid differs from the policy's")
            base.policy._fc = as_forecaster(net)
        self.policy = ReplAwarePolicy(base.policy, self.levers, base.first_rung(), base.n_rungs)
        self.spec, self.key, self.n_rungs = base.spec, base.key, base.n_rungs
        if self.levers.get("srch_abm"):                           # the world's rule object (same inner policy, same trigger net) inside srch's rollouts
            if self.levers.get("ab_rule") == "plan":                # plan: the world's rule is the planner itself; the model uses a proxy (no nesting)
                import abandon15 as A15
                rule = self.base.fetch_rule if self.levers["ab_plan_proxy"] == "learned" else A15.fetch_none
            else:
                rule = self.fetch_rule
            if rule is None:
                raise ValueError("srch_abm: this candidate's world rule is A1")
            self.policy._srch.fetch_rule = rule

    def ab_args(self) -> tuple[float, float, float, float, float, float, int] | None:
        """L4 `ab`: (threshold, margin, fill, guard, min_k, steady_min_k, persist) of the learned11 rule with the lever applied, or None (lever off / spec has no learned11 rule).
        threshold = abandon_threshold * thr_scale_spec / ab_ts (ab_ts > 1 fires earlier);  guard = ab_g if given, else the spec's (inf for sw15)."""
        lv, spec = self.levers, self.base.spec
        if ("ab_ts" not in lv and "ab_g" not in lv) or "abandon" not in spec:
            return None
        rule, args = spec["abandon"]
        if rule != "learned11" or "refetch_frac" in spec:
            raise NotImplementedError(f"ab covers the plain learned11 rule, not {rule!r}/refetch")
        ts, margin, fill, guard, min_k, smk, persist = args
        return (float(spec["abandon_threshold"]) * ts / lv.get("ab_ts", 1.0), margin, fill, lv.get("ab_g", guard), min_k, smk, int(persist))

    @property
    def fetch_rule(self) -> Any:
        if "ab_rule" in self.levers:                               # audit-1 E1
            if "_e1_rule" not in self.__dict__:
                import abandon15 as A15
                r = self.levers["ab_rule"]
                if r == "never":
                    self.__dict__["_e1_rule"] = A15.fetch_none
                elif r == "imm":                                   # audit-2 step 2: physics-only rescue abandonment
                    self.__dict__["_e1_rule"] = A15.fetch_imm
                elif r == "floor2":
                    from abr.policy.stallnet import StallNet
                    spec = self.base.spec
                    rule, args = spec["abandon"]
                    if rule != "learned11" or "refetch_frac" in spec:
                        raise NotImplementedError(rule)
                    ts, margin, fill, guard, min_k, smk, persist = args
                    self.__dict__["_e1_rule"] = A15.learned_refetch(self.base.policy, StallNet(str(L.BASE / spec["abandon_net"])), float(spec["abandon_threshold"]) * ts,
                                                                    margin, fill, guard, min_k, smk, int(persist), lambda q: max(1, q - 2))
                else:
                    pa = A15.PlannerAbandon(self.policy, self.levers["ab_plan_margin"])
                    self.__dict__["_e1_planner"] = pa
                    self.__dict__["_e1_rule"] = pa.rule
            return self._e1_rule
        if "ab_a1" in self.levers:
            return None                                           # ablation: the player rule A1 (sim15: `rule or abandon.fetch_a1`)
        a = self.ab_args()
        if a is None:
            return self.base.fetch_rule
        if "_ab_rule" not in self.__dict__:                       # the simulator's rule on the same inner policy and the same trigger network, other threshold / guard
            from abr.eval.abandon11 import fetch_learned11
            from abr.policy.stallnet import StallNet
            self.__dict__["_ab_rule"] = fetch_learned11(self.base.policy, StallNet(str(L.BASE / self.base.spec["abandon_net"])), *a)
        return self._ab_rule

    def stepwise_abandon(self) -> Any:
        """The browser decider's stepwise rule (abandon11.Learned11) with the `ab` lever applied (= candidate14.stepwise_abandon when the lever is off)."""
        if "ab_rule" in self.levers:                                # audit-1 E1 (W6 finding): the browser rule must match the simulator's world rule
            import abandon15 as A15
            if self.levers["ab_rule"] == "never":
                return A15.NeverStepwise()
            if self.levers["ab_rule"] == "imm":
                return A15.ImmStepwise()
            raise NotImplementedError(f"stepwise form of ab_rule {self.levers['ab_rule']!r} (not a candidate)")
        if "ab_a1" in self.levers:
            return None                                           # ablation: dash.js' own AbandonRequestsRule (player rule A1)
        a = self.ab_args()
        if a is None:
            return CAND14.stepwise_abandon(self.base)
        from abr.eval.abandon11 import Learned11
        from abr.policy.stallnet import StallNet
        return Learned11(self.base.policy, StallNet(str(L.BASE / self.base.spec["abandon_net"])), *a)

    def first_rung(self) -> int:
        return self.base.first_rung()

    def decide_first(self) -> int:
        if self.policy._dbg is not None:                                   # srch debug (tests only): oracle B also searches segment 0
            return self.policy.search_first()
        return self.base.decide_first()

    def reset(self) -> None:
        self.policy.reset()

    def decide(self, state: Any, k: int | None = None, abandoned: bool | None = None) -> int:
        return self.policy.decide(state, k, abandoned)


def build15(spec: str | int | dict[str, Any], levers: dict[str, Any] | None = None, base_variant: str | Path | dict[str, Any] | None = None,
            base_shared: str | Path | None = None) -> Candidate15:
    """Build candidate14 (default sw15) and wrap it."""
    base = CAND14.build(spec, base_variant or BASE_VARIANT, base_shared or (BASE_SHARED if base_variant is None else None))
    return Candidate15(base, levers or {})


# ---- freeze format (like sim14/frozen): <name>_variant.json + r15_shared_<name>.json ---------------------------------
def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _srch_pins() -> dict[str, str]:
    """sha256 of the srch code and of the oracle-B model it reuses (pinned in a frozen srch config)."""
    return {f"{rel}": _sha((W3 / rel).read_bytes()) for rel in ("search15/srch15.py", "oracle15/sim_b.py", "oracle15/search_b.py")}


def freeze15(levers: dict[str, Any], name: str, out_dir: str | Path | None = None, base_variant: Path = BASE_VARIANT,
             base_shared: Path = BASE_SHARED) -> tuple[Path, Path]:
    """Write cand15/frozen/<name>_variant.json (id, levers, base variant path + sha256) and r15_shared_<name>.json (its own sha256 over the
    canonical JSON without the field; pins candidate15.py, candidate14.py, the base variant and the base shared config)."""
    lv = norm_levers(levers)
    out = Path(out_dir) if out_dir else HERE / "frozen"
    out.mkdir(parents=True, exist_ok=True)
    rel = lambda p: str(Path(p).resolve().relative_to(W3))  # noqa: E731
    var = {"id": name, "kind": "candidate15", "levers": lv, "base_variant": rel(base_variant),
           "base_variant_file_sha256": _sha(Path(base_variant).read_bytes()), "base_shared": rel(base_shared),
           "base_shared_file_sha256": _sha(Path(base_shared).read_bytes())}
    vp = out / f"{name}_variant.json"
    vp.write_text(json.dumps(var, indent=1, sort_keys=True) + "\n")
    cfg = {"name": f"r15_shared_{name}", "what": "shared frozen config of the R15 replacement-aware ML candidate (wrapper over candidate14)",
           "variant_file_sha256": _sha(vp.read_bytes()), "levers": lv,
           "constants": {"segment_s": SEG_S, "safe_buffer_s": SAFE_S, "buffer_target_s": L.BUFFER_TARGET_S, "top_target_s": L.TOP_TARGET_S,
                         "n_rungs": L.N_RUNGS, "real_sizes_sha256": _sha(CAND14.canon(L.SIZES_KBIT).encode())},
           "f1": {"config_file": "cand15/f1_config.json", "config_file_sha256": _sha(F1_CONFIG.read_bytes()), "tau_cal": load_f1_config()["tau_cal"],
                  "tau_cal_population": load_f1_config().get("tau_cal_population"), "ab_frac": AB_FRAC, "abandon_load_s": F1.ABANDON_LOAD_S,
                  "floor_margin_s": F1.FLOOR_MARGIN_S},
           "code_sha256": {"cand15/candidate15.py": _sha(Path(__file__).read_bytes()), "cand15/rcabr15.py": _sha(Path(F1.__file__).read_bytes()),
                           "sim14/candidate14.py": _sha(Path(CAND14.__file__).read_bytes())}}
    if lv.get("srch"):
        cfg["code_sha256"].update(_srch_pins())
    if any(x in lv for x in S16_KEYS):                              # strat16: code (+ the value-function model file) pinned only when a strat16 lever is on
        cfg["code_sha256"].update({f"strat16/{f}": _sha((S16_DIR / f).read_bytes()) for f in ("srch16.py", "vf.py")})
        if lv.get("s16_vf"):
            cfg["s16_vf"] = {"model_file": lv["s16_vf"], "model_file_sha256": _sha((W3 / lv["s16_vf"]).read_bytes())}
    if lv.get("imit"):                                              # L5: the pinned model file + the feature code
        cfg["imit"] = {"model_file": lv["imit_model"], "model_file_sha256": _sha((W3 / lv["imit_model"]).read_bytes()), "mode": lv["imit"],
                       "w": lv.get("imit_w"), "decide_latency_budget_ms": 50}
        cfg["code_sha256"]["imit15/feat.py"] = _sha((IMIT_DIR / "feat.py").read_bytes())
    if "rq" in lv:                                                  # L2: recalibration map + its code pinned (only when the lever is on: other frozen configs unchanged)
        mf = (W3 / lv["rq_map"]) if "rq_map" in lv else (rq_bins_file(lv["rq_bins_x"]) if lv.get("rq_mode") == "bins" else RQ_MAP)
        cfg["rq"] = {"map_file": str(mf.relative_to(W3)), "map_file_sha256": _sha(mf.read_bytes()),
                     "mode": lv.get("rq_mode") or ("slowonly" if "rq_slowonly" in lv else "cond")}
        cfg["code_sha256"]["recal15/rq.py"] = _sha(RQ_PY.read_bytes())
        if "rq_map" in lv:
            cfg["rq"]["early_k"] = lv.get("rq_early")
            cfg["code_sha256"]["recal15/rq_x2.py"] = _sha((W3 / "recal15" / "rq_x2.py").read_bytes())
    if any(x in lv for x in ("ab_hm", "ab_nottp", "ab_nostall")):
        cfg["code_sha256"]["cand15/ablate15.py"] = _sha((HERE / "ablate15.py").read_bytes())
    cfg["sha256"] = CAND14.config_sha(cfg)
    sp = out / f"r15_shared_{name}.json"
    sp.write_text(json.dumps(cfg, indent=1, sort_keys=True) + "\n")
    return vp, sp


def build_frozen15(spec: str | int | dict[str, Any], variant_json: str | Path, shared_json: str | Path) -> Candidate15:
    """Build from a frozen pair; refuses on any hash mismatch (config sha256, variant file, candidate15.py / candidate14.py, base files)."""
    cfg = CAND14.load_frozen(shared_json)                       # checks the config's own sha256
    vp = Path(variant_json)
    if _sha(vp.read_bytes()) != cfg["variant_file_sha256"]:
        raise RuntimeError("variant file differs from the frozen config")
    var = json.loads(vp.read_text())
    if norm_levers(var["levers"]) != cfg["levers"]:
        raise RuntimeError("levers differ between variant and shared config")
    here = {"cand15/candidate15.py": Path(__file__), "cand15/rcabr15.py": Path(F1.__file__), "sim14/candidate14.py": Path(CAND14.__file__)}
    f1 = cfg.get("f1")
    if f1 is None or _sha(F1_CONFIG.read_bytes()) != f1["config_file_sha256"] or load_f1_config()["tau_cal"] != f1["tau_cal"] or AB_FRAC != f1["ab_frac"]:
        raise RuntimeError("F1 calibration config (f1_config.json tau_cal / AB_FRAC) differs from the frozen one")
    if "rq" in cfg["levers"]:
        here["recal15/rq.py"] = RQ_PY
        if "rq" not in cfg or _sha((W3 / cfg["rq"].get("map_file", "recal15/rq_map.json")).read_bytes()) != cfg["rq"]["map_file_sha256"]:
            raise RuntimeError("rq recalibration map differs from the frozen one")
    if "cand15/ablate15.py" in cfg["code_sha256"]:
        here["cand15/ablate15.py"] = HERE / "ablate15.py"
    if cfg["levers"].get("s16_vf"):
        sv = cfg.get("s16_vf")
        if sv is None or sv["model_file"] != cfg["levers"]["s16_vf"] or _sha((W3 / sv["model_file"]).read_bytes()) != sv["model_file_sha256"]:
            raise RuntimeError("strat16 value-function model file differs from the frozen one")
    if cfg["levers"].get("imit"):
        im = cfg.get("imit")
        if im is None or im["model_file"] != cfg["levers"]["imit_model"] or _sha((W3 / im["model_file"]).read_bytes()) != im["model_file_sha256"]:
            raise RuntimeError("imit model file differs from the frozen one")
    for k, want in cfg["code_sha256"].items():
        if k in ("search15/srch15.py", "oracle15/sim_b.py", "oracle15/search_b.py", "imit15/feat.py", "strat16/srch16.py", "strat16/vf.py"):
            if _sha((W3 / k).read_bytes()) != want:
                raise RuntimeError(f"{k} differs from the frozen config")
            continue
        if _sha(here[k].read_bytes()) != want:
            raise RuntimeError(f"{k} differs from the frozen config")
    bv, bs = W3 / var["base_variant"], W3 / var["base_shared"]
    if _sha(bv.read_bytes()) != var["base_variant_file_sha256"] or _sha(bs.read_bytes()) != var["base_shared_file_sha256"]:
        raise RuntimeError("base variant / base shared config differ from the frozen ones")
    if cfg["constants"]["real_sizes_sha256"] != _sha(CAND14.canon(L.SIZES_KBIT).encode()):
        raise RuntimeError("size table differs from the frozen one")
    return build15(spec, var["levers"], bv, bs)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["freeze"])
    ap.add_argument("name")
    ap.add_argument("--repl-scale", type=float, default=0.0)
    ap.add_argument("--repl-guard", default="none")
    ap.add_argument("--qc-s", type=float, default=0.0)
    ap.add_argument("--out", default=None)
    ap.add_argument("--levers-json", default=None, help="full lever dict (e.g. an F1 cell from variants15.json); overrides the three flags")
    a = ap.parse_args()
    lv = json.loads(a.levers_json) if a.levers_json else {"repl_scale": a.repl_scale, "repl_guard": a.repl_guard, "qc_s": a.qc_s}
    print(*freeze15(lv, a.name, a.out))
