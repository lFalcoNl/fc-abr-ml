"""
gate_premise.py -- P1 GATE: measured joint-premise / certificate-violation rate on
EVERY cliff, sim held-out seed 999 AND browser reserved {13,37,71,91}, from frozen
logs only. No new runs.

The theorem conditions on "rung certified": P(stall within H | rung certified) <= delta.
So the theorem-faithful browser estimator counts a violation only when a stall follows a
decision whose chosen rung was actually certified (safe_set_size>=1 and chosen<=certified_top).
When the certificate's safe set is EMPTY it made no safety promise, so a subsequent stall is
the certificate correctly withdrawing, not a violation. We also report the liberal
(any-mid-play-stall) rate and the per-session steady-stall cells so the choice of estimator
hides nothing.

delta reference = headline nominal risk budget 0.30.
Writes _work/fcabr/analysis/results/gate_premise.json.
"""
from __future__ import annotations
import json, os, glob, statistics

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_CAMP = os.path.join(_FCABR, "browser", "calib2", "campaign_results")
_POC2 = os.path.join(_FCABR, "poc2_results.json")

DELTA = 0.30
HORIZON = 1  # headline H
RESERVED = [13, 37, 71, 91]
CLIFFS = ["lte_5g_handover", "starlink_obstruction_cluster", "dsl_crosstalk_retrain",
          "train_tunnel_fades", "wifi_roam_congested_ap"]
EMPTY = 0.25      # buffer(s) at/below which playback is stalled
ESTABLISHED = 8.0  # buffer(s) first reached => pre-roll buffering finished


# ---------------- sim cliffs (frozen poc2) -------------------------------- #
def sim_gate():
    poc2 = json.load(open(_POC2))
    cc = poc2["cliff_coverage_headline"]["precursor"]
    out = {}
    for nm in CLIFFS:
        v = cc.get(nm, {})
        vr = v.get("violation_rate")
        out[nm] = {"violation_rate": vr, "coverage": v.get("coverage"),
                   "le_delta": (vr is not None and vr <= DELTA)}
    return out


# ---------------- browser cliffs (frozen sidecars + sessions) ------------- #
def session_stall_events(res):
    """(startup_events, steady_events) via the frozen steady_stall_split rule."""
    prev = 0; su = sd = 0
    for r in res:
        st = r.get("stalls", 0) or 0
        if st > prev:
            su_side = (r.get("sample_time_s") or 999) <= 10
            if su_side:
                su += 1
            else:
                sd += 1
        prev = st
    return su, sd


def analyze_session(sess_path, side_path):
    sess = json.load(open(sess_path))
    side = json.load(open(side_path))
    decs = side["decisions"]
    res = sess.get("results", [])
    _, steady_ev = session_stall_events(res)

    established = False
    prev_buf = None
    prev_certified = False
    midplay_certified = 0
    strict_viol = 0     # stall-transition preceded by a CERTIFIED decision
    liberal_viol = 0    # any mid-play stall-transition
    # RTT premise (H=1): realised RTT next decision > rtt_ub of this decision
    rtt_checked = rtt_fail = 0
    for k, d in enumerate(decs):
        buf = d.get("buffer_before", 0.0) or 0.0
        certified = (d.get("safe_set_size", 0) >= 1
                     and d.get("chosen", 0) <= d.get("certified_top", 0))
        if buf >= ESTABLISHED:
            established = True
        if established and certified:
            midplay_certified += 1
        # stall transition: buffer drops from >EMPTY to <=EMPTY during mid-play
        if established and prev_buf is not None and prev_buf > EMPTY and buf <= EMPTY:
            liberal_viol += 1
            if prev_certified:
                strict_viol += 1
        # RTT premise look-ahead (H=1)
        if established and certified and k + 1 < len(decs):
            rub = d.get("rtt_ub_s")
            rnext = decs[k + 1].get("rtt_meas_ms")
            if rub is not None and rnext is not None:
                rtt_checked += 1
                if (rnext / 1000.0) > rub + 1e-9:
                    rtt_fail += 1
        prev_buf = buf
        prev_certified = certified
    return {"midplay_certified": midplay_certified, "strict_viol": strict_viol,
            "liberal_viol": liberal_viol, "steady_ev": steady_ev,
            "rtt_checked": rtt_checked, "rtt_fail": rtt_fail}


def browser_gate():
    out = {}
    rtt_tot_checked = rtt_tot_fail = 0
    for nm in CLIFFS:
        mc = sv = lv = steady_cells = 0
        rc = rf = 0
        n_sess = 0
        for sd in RESERVED:
            sess = glob.glob(os.path.join(_CAMP, f"R*_fcabr_{nm}_seed{sd}.json"))
            sess = [x for x in sess if "fcabr_dec" not in x]
            side = glob.glob(os.path.join(_CAMP, f"R*_fcabr_{nm}_seed{sd}.fcabr_dec.json"))
            if not sess or not side:
                continue
            a = analyze_session(sess[0], side[0])
            mc += a["midplay_certified"]; sv += a["strict_viol"]; lv += a["liberal_viol"]
            steady_cells += (1 if a["steady_ev"] > 0 else 0)
            rc += a["rtt_checked"]; rf += a["rtt_fail"]
            n_sess += 1
        rtt_tot_checked += rc; rtt_tot_fail += rf
        strict_rate = sv / mc if mc else 0.0
        out[nm] = {
            "n_sessions": n_sess,
            "midplay_certified_decisions": mc,
            "strict_certificate_violations": sv,
            "strict_violation_rate": round(strict_rate, 5),
            "strict_le_delta": strict_rate <= DELTA,
            "liberal_stall_transitions": lv,
            "liberal_rate": round(lv / mc, 5) if mc else 0.0,
            "sessions_with_steady_stall": steady_cells,
            "rtt_premise_checked": rc, "rtt_premise_fail": rf,
            "rtt_empirical_miscoverage": round(rf / rc, 5) if rc else None,
        }
    out["_rtt_premise_overall"] = {
        "checked": rtt_tot_checked, "fail": rtt_tot_fail,
        "empirical_miscoverage": round(rtt_tot_fail / rtt_tot_checked, 5) if rtt_tot_checked else None}
    return out


def main():
    sim = sim_gate()
    browser = browser_gate()
    sim_pass = all(v["le_delta"] for v in sim.values())
    browser_pass = all(browser[c]["strict_le_delta"] for c in CLIFFS)
    verdict = {
        "delta": DELTA,
        "sim_all_cliffs_le_delta": sim_pass,
        "browser_all_cliffs_strict_le_delta": browser_pass,
        "GATE_PASS": bool(sim_pass and browser_pass),
        "sim_max_cliff_violation": max(v["violation_rate"] for v in sim.values()),
        "browser_max_cliff_strict_violation": max(browser[c]["strict_violation_rate"] for c in CLIFFS),
        "browser_max_cliff_liberal_rate": max(browser[c]["liberal_rate"] for c in CLIFFS),
    }
    out = {"delta_reference": DELTA, "horizon": HORIZON,
           "sim_seed999_cliffs": sim, "browser_reserved_cliffs": browser,
           "verdict": verdict}
    os.makedirs(os.path.join(_HERE, "results"), exist_ok=True)
    p = os.path.join(_HERE, "results", "gate_premise.json")
    json.dump(out, open(p, "w"), indent=2)
    print(json.dumps({"verdict": verdict}, indent=2))
    print("wrote", p)


if __name__ == "__main__":
    main()
