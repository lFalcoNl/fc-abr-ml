#!/usr/bin/env python3
"""D2: why does the ML arm (frozen sw15) stall ~2.5x as much as dash.js ThroughputRule / BOLA in the real browser?

    python3 d2_stalls.py [--replay results/d2_replay_ml.json.gz] [--out results/d2_stalls.json]

Inputs: W1's precheck logs (240 burned rp13 windows x 5 arms; i = rp13 position), the ML decider replay of d2_replay.py (planner forecast
per decision), sim14/dashjs14.py (ThroughputHistory, quality_for_bitrate = dash.js ThroughputRule). Development data only.
Output: results/d2_stalls.json (all tables + every attributed stall); D2_REPORT.md is written by d2_report.py from that JSON.

Stall: the CTA-2066 interval waiting -> next playing (official score). A "true" stall has buffer_s < 1 at `waiting`; the others are
browser hiccups with a large buffer and are reported but excluded from the attribution (as asked).

Attribution of one true stall (replacement share first, the remainder by ordered rules, first match wins):
  culprit R = the request in flight when the buffer ran empty (t0 <= t_wait < t_end; else the next one to complete).
  B0 = buffer at R's request (ML first downloads: the decision's logged buffer_s; otherwise b_end + download time), D = R's download time.
  replacement: dash.js fastSwitchEnabled re-downloads already-buffered segments after an up-switch. Every replacement download (even partly)
        in the 10 s before the stall used link time to fetch media the buffer already held; as a new segment it would have added 2 s of
        buffer. So min(G, stall duration) is attributed to replacement, G = 2 s x (number of replacement downloads, fractional overlap,
        in the 10 s window ending at the stall start). The remainder of the stall is attributed by the ordered rules below.
  abandon_refetch: R is the refetch after an abandon (the abandon fired too late to make the refetch fit, or the refetch cost the stall).
  over_prediction (a): the forecast said the download fits: ML = even the planner's pessimistic capacity quantile (tau 0.1) predicts
        rtt + size/rate <= B0 for the chosen rung; dash.js arms = their own estimate (0.9 x sliding-window mean, latency) <= B0; but D > B0.
  aggressive (c): not (a), R's rung is above the one dash.js ThroughputRule picks from the same download history, and the ThroughputRule
        rung would have fitted (ttfb + size/measured rate of the actual transfer <= B0).
  missed_abandon (b): R had abandon checks (ML), none fired, and at some check the projected finish exceeded the remaining buffer while
        a ThroughputRule-rung refetch from that moment would have fitted.
  other: the rest; sub-label unavoidable if even rung 0 at the measured rate would not have fitted B0.
Counterfactuals use the measured transfer rate of the actual download (bytes / (end - first byte)).
"""
from __future__ import annotations

import argparse
import collections
import gzip
import json
import math
import os
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("D2_ROOT", "/home/user/fc-abr-ml"))
SCRATCH = os.environ.get("D2_SCRATCH", "/tmp/claude-0/-home-user-fc-abr-ml/a1815ec3-fc5d-5747-befd-8fd7bfd692ca/scratchpad")
PRECHECK = os.environ.get("D2_PRECHECK", SCRATCH + "/w1/realdash14/results/precheck")
sys.path.insert(0, str(HERE))
os.environ.setdefault("LADDER14_BASE", str(ROOT))
for p in (ROOT / "abr_v2" / "src", ROOT / "pipeline", ROOT / "pipeline" / "r14", ROOT / "pipeline" / "r14" / "w3" / "ladder14",
          ROOT / "pipeline" / "r14" / "w3" / "sim14"):
    sys.path.insert(0, str(p))
from d2_load import load_all  # noqa: E402
import dashjs14 as DJ  # noqa: E402
import ladder14 as L  # noqa: E402

ARMS = ("ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
ATTR_ARMS = ("ml", "dashjs_throughput", "dashjs_bola")
H_WIN = 10.0            # s: window before a stall in which replacement downloads are measured
SEG = 2.0
BIT = list(L.BITRATES_KBPS)
GAP_BINS = [(-1e9, 0.05), (0.05, 1.0), (1.0, 3.0), (3.0, 1e9)]
GAP_LABELS = ["<0.05s (back-to-back)", "0.05-1s", "1-3s (buffer at target: paced/idle)", ">3s (long idle)"]


def q(xs, p):
    xs = sorted(x for x in xs if x is not None and not (isinstance(x, float) and math.isnan(x)))
    if not xs:
        return None
    k = (len(xs) - 1) * p
    lo, hi = int(math.floor(k)), int(math.ceil(k))
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


# ------------------------------------------------------------------------------------------------ one session
def stalls_of(ev):
    """CTA-2066 stalls: (t_wait_ms, t_end_ms, buffer_s at waiting)."""
    ff = next(e["t"] for e in ev if e["type"] == "first_frame")
    end = next(e["t"] for e in ev if e["type"] == "session_end")
    out, w = [], None
    for e in sorted(ev, key=lambda e: e["t"]):
        if e["type"] == "waiting" and e["t"] >= ff and w is None:
            w = e
        elif e["type"] in ("playing", "session_end") and w is not None:
            out.append((w["t"], e["t"], w.get("buffer_s")))
            w = None
        elif e["type"] in ("pause", "seek"):
            w = None
    return out, end


def build_requests(ex):
    """Completed requests in completion order with perf-clock times; replacement = index already completed before."""
    seen, out, first_rung = set(), [], {}
    for r in sorted(ex["requests"], key=lambda r: r["t_end"]):
        dl = (r["end"] - r["start"]) / 1000.0
        ttfb = (r["first_byte"] - r["start"]) / 1000.0
        xfer = max((r["end"] - r["first_byte"]) / 1000.0, 1e-3)
        rep = r["index"] in seen
        if not rep:
            first_rung[r["index"]] = r["rung"]
        seen.add(r["index"])
        out.append({"index": r["index"], "rung": r["rung"], "bytes": r["bytes"], "t0": r["t_end"] - dl * 1000.0, "t1": r["t_end"], "dl": dl,
                    "ttfb": ttfb, "xfer": xfer, "kbit": r["bytes"] * 8 / 1000.0, "rate": r["bytes"] * 8 / 1000.0 / xfer, "b_end": r["buffer_s"],
                    "replacement": rep, "upswitch": rep and r["rung"] > first_rung[r["index"]]})
    prev = None
    th = DJ.ThroughputHistory()
    for r in out:
        r["gap"] = None if prev is None else (r["t0"] - prev["t1"]) / 1000.0
        b = r["b_end"]
        r["b0"] = None if b is None else (b + r["dl"] if b > 0 else None)       # b_end == 0: censored (buffer ran empty during the download)
        r["b0_cens"] = b is not None and b <= 0
        # dash.js ThroughputRule from the download history before this request
        safe = th.safe_average()
        lat = th.latency()
        r["thr_safe"] = None if math.isnan(safe) else safe
        r["r_T"] = None if math.isnan(safe) else DJ.quality_for_bitrate(DJ.DECLARED_BPS, safe, lat, SEG)
        r["lat_s"] = None if math.isnan(lat) else lat / 1000.0
        th.push_download(r["kbit"], r["dl"], r["ttfb"])
        prev = r
    return out


def kbit(rung, idx):
    return L.SIZES_KBIT[rung][min(idx, L.N_SEG - 1)]


def analyse_session(arm, i, logs, rep):
    """-> (summary dict, requests, stalls list with attribution)"""
    ev, ex = logs["events"], logs["extra"]
    st, tend = stalls_of(ev)
    reqs = build_requests(ex)
    dec = {d["k"]: d for d in ex.get("decisions", [])}
    fc = {r["k"]: r for r in rep} if isinstance(rep, list) else {}
    aband = {a["index"]: a for a in ex.get("abandons", [])}
    checks = collections.defaultdict(list)
    for c in ex.get("ml_checks", []):
        checks[c["index"]].append(c)
    played = next(e for e in ev if e["type"] == "session_end").get("media_time_s", 0)
    first_seen = set()
    for r in reqs:                                   # ML decision forecast / buffer of first downloads
        r["fc"] = None
        if not r["replacement"] and r["index"] not in first_seen:
            first_seen.add(r["index"])
            d = dec.get(r["index"])
            if d is not None:
                r["b0"], r["b0_cens"] = d["buffer_s"], False
                f = fc.get(r["index"])
                if f is not None and f.get("pred_dl_med") and f["rung_rep"] == f["rung_log"] == r["rung"]:
                    r["fc"] = f
        # forecast of the arm itself, in seconds, for the rung it chose
        if r["fc"] is not None:
            r["P50"], r["P10"] = r["fc"]["pred_dl_med"][r["rung"]], r["fc"]["pred_dl_q10"][r["rung"]]
            r["p_stall"] = r["fc"]["p_stall"][r["rung"]] if r["fc"].get("p_stall") else None
        else:
            r["P50"] = r["P10"] = r["p_stall"] = None
        if r["thr_safe"]:
            r["P_T"] = (r["lat_s"] or r["ttfb"]) + r["kbit"] / r["thr_safe"]    # ThroughputRule-style expected download of the chosen rung
        else:
            r["P_T"] = None
    med_new = statistics.median([r["dl"] for r in reqs if not r["replacement"]]) if any(not r["replacement"] for r in reqs) else 1.0
    bursts, j = [], 0
    while j < len(reqs):                              # a burst = consecutive replacement downloads (one up-switch's flush and refetch)
        if reqs[j]["replacement"]:
            k2 = j
            while k2 + 1 < len(reqs) and reqs[k2 + 1]["replacement"]:
                k2 += 1
            b = reqs[j:k2 + 1]
            bursts.append({"t0": b[0]["t0"], "t1": b[-1]["t1"], "n": len(b), "T": (b[-1]["t1"] - b[0]["t0"]) / 1000.0, "rung": b[0]["rung"], "r_T": b[0]["r_T"],
                           "b0": b[0]["b0"], "ratio_safe": (BIT[b[0]["rung"]] / b[0]["thr_safe"]) if b[0]["thr_safe"] else None, "bytes": sum(x["bytes"] for x in b),
                           "upswitch": any(x["upswitch"] for x in b), "first_index": b[0]["index"], "stall": False})
            j = k2 + 1
        else:
            j += 1
    for (tw, te, bw) in st:
        if bw is not None and bw < 1.0:
            for bu in bursts:
                if bu["t0"] - 500 <= tw <= bu["t1"] + 4000:
                    bu["stall"] = True
    out_st = []
    for (tw, te, bw) in st:
        dur = (te - tw) / 1000.0
        true = bw is not None and bw < 1.0
        s = {"i": i, "arm": arm, "t_wait": tw / 1000.0, "dur": dur, "buffer_at_wait": bw, "true": true}
        if not true:
            out_st.append(s)
            continue
        inflight = [r for r in reqs if r["t0"] <= tw < r["t1"]]
        R = inflight[-1] if inflight else next((r for r in reqs if r["t1"] >= tw), None)
        s["in_flight"] = bool(inflight)
        # replacement bookkeeping in the window before the stall
        lo = tw - H_WIN * 1000
        rep_t = rep_b = n_eff = 0.0
        ups = []
        for r in reqs:
            if r["replacement"] and r["t1"] > lo and r["t0"] < tw:
                ov = (min(r["t1"], tw) - max(r["t0"], lo)) / 1000.0
                rep_t += max(ov, 0)
                n_eff += max(ov, 0) / max(r["dl"], 1e-6)          # fraction of a replacement download that fell in the window
                rep_b += r["bytes"] * max(ov, 0) / max(r["dl"], 1e-6)
                if r["upswitch"]:
                    ups.append(r["index"])
        for h in (5.0, 20.0):
            s[f"G_rep_{int(h)}"] = SEG * sum(max((min(r["t1"], tw) - max(r["t0"], tw - h * 1000)) / 1000.0, 0) / max(r["dl"], 1e-6)
                                             for r in reqs if r["replacement"] and r["t1"] > tw - h * 1000 and r["t0"] < tw)
        s["abandon_prior_8s"] = any(tw - 8000 <= a_["t"] <= tw + 500 for a_ in ex.get("abandons", []))
        s.update(rep_s_before=rep_t, rep_bytes_before=rep_b, rep_upswitch=bool(ups), n_rep_upswitch=len(ups), G_rep=SEG * n_eff, n_rep_eff=n_eff)
        prior = [bu for bu in bursts if bu["t0"] < tw and bu["t1"] > tw - H_WIN * 1000]
        if prior:
            bu = prior[-1]
            s.update(burst_n=bu["n"], burst_T=bu["T"], burst_rung=bu["rung"], burst_rT=bu["r_T"], burst_b0=bu["b0"], burst_ratio_safe=bu["ratio_safe"],
                     burst_lead_s=(tw - bu["t0"]) / 1000.0)
        if R is None:
            s["cause"], s["why"] = "other", "no_request"
            out_st.append(s)
            continue
        # prior idle / stall context
        k = R["index"]
        B0, D = R["b0"], R["dl"]
        s.update(index=k, rung=R["rung"], bytes=R["bytes"], dl=D, ttfb=R["ttfb"], b0=B0, b0_cens=R["b0_cens"], gap_before=R["gap"],
                 replacement=R["replacement"], r_T=R["r_T"], thr_safe=R["thr_safe"], P50=R["P50"], P10=R["P10"], P_T=R["P_T"], p_stall=R["p_stall"],
                 rate=R["rate"], n_checks=len(checks.get(k, [])), abandoned=k in aband)
        # rung 0 / ThroughputRule-rung counterfactual download times at the measured transfer rate
        s["D_cf0"] = R["ttfb"] + kbit(0, k) / R["rate"]
        s["D_cfT"] = None if R["r_T"] is None else R["ttfb"] + kbit(R["r_T"], k) / R["rate"]
        Bn = B0 if B0 is not None else D * 0.5          # censored B0: at most D; use "stalled for sure"
        if R["b0_cens"] or B0 is None:
            Bn = max(0.0, D - dur)                     # the buffer ran out `dur` s before the download ended
        s["B0_used"] = Bn
        prior_aband = [a for kk, a in aband.items() if kk == k]
        # ordered rules
        if prior_aband:
            s["cause"], s["why"] = "abandon_refetch", f"abandoned at buffer {prior_aband[0].get('buffer_s')}"
            s["abandon_buffer"] = prior_aband[0].get("buffer_s")
        else:
            pred = R["P10"] if arm == "ml" else R["P_T"]
            over = pred is not None and pred <= Bn and D > Bn
            aggr = (R["r_T"] is not None and R["rung"] > R["r_T"] and s["D_cfT"] is not None and s["D_cfT"] <= Bn)
            if over:
                s["cause"], s["why"] = "over_prediction", "forecast_fits"
            elif aggr:
                s["cause"], s["why"] = "aggressive", "higher_than_ThroughputRule_and_lower_fits"
            else:
                miss = False
                if arm == "ml" and checks.get(k):
                    for c in checks[k]:
                        if c["abandon"]:
                            continue
                        el = c.get("elapsed_s") or c["k"]
                        got = c["got_kbit"]
                        rate = got / max(el - (c["ttfb_s"] or 0), 1e-3)
                        left = (R["kbit"] - got) / max(rate, 1e-3)
                        buf_left = (B0 if B0 is not None else Bn) - el
                        rT = R["r_T"] if R["r_T"] is not None else 0
                        refetch = (c["ttfb_s"] or 0.15) + kbit(rT, k) / max(rate, 1e-3)
                        if left > buf_left and refetch <= buf_left:
                            miss = True
                            s["missed_check_k"] = c["k"]
                            break
                if miss:
                    s["cause"], s["why"] = "missed_abandon", "projected_overrun_at_check"
                else:
                    s["cause"] = "other"
                    s["why"] = "unavoidable_rung0_does_not_fit" if s["D_cf0"] > Bn else ("no_forecast" if pred is None and arm == "ml" else "fits_by_other_means")
        # replacement share: each replacement download is a link slot that fetched media already buffered; as new segments they would have
        # added SEG seconds each, so min(G_rep, dur) of the stall is attributed to replacement and the rest goes to the cause found above
        a_rep = min(s["G_rep"], dur)
        parts = collections.defaultdict(float)
        parts["replacement"] += a_rep
        parts[s["cause"]] += dur - a_rep
        s["rest_cause"], s["rest_why"] = s["cause"], s.get("why")
        s["parts"] = dict(parts)
        s["cause"] = max(parts, key=parts.get)
        s["why"] = ("culprit_is_replacement " if R["replacement"] else "") + f"rep_share={a_rep / dur:.2f} rest={s['rest_cause']}:{s['rest_why']}"
        out_st.append(s)
    summ = {"i": i, "arm": arm, "n_stalls": len(st), "stall_s": sum((b - a) / 1000.0 for a, b, _ in st),
            "n_true": sum(1 for s in out_st if s["true"]), "true_s": sum(s["dur"] for s in out_st if s["true"]), "played_s": played}
    summ["bursts"] = bursts
    ab = []
    for a_ in ex.get("abandons", []):
        c = [x for x in checks.get(a_["index"], []) if x.get("abandon")]
        ab.append({"index": a_["index"], "rung": a_["rung"], "buffer_s": a_.get("buffer_s"), "elapsed_s": c[0].get("elapsed_s") if c else None,
                   "refetch_delay_s": next(((r["t0"] - a_["t"]) / 1000.0 for r in reqs if r["index"] == a_["index"] and r["t1"] > a_["t"]), None),
                   "stall_after": any(a_["t"] - 500 <= tw <= a_["t"] + 8000 and bw is not None and bw < 1 for tw, _, bw in st)})
    summ["abandons"] = ab
    summ["n_checks"] = len(ex.get("ml_checks", []))
    return summ, reqs, out_st


# ------------------------------------------------------------------------------------------------ tables
def arm_tables(arm, sessions, slow, reqs_by, stalls_by):
    res = {}
    for name, sel in (("all", lambda i: True), ("slow", lambda i: i in slow), ("normal", lambda i: i not in slow)):
        ids = [i for i in sessions[arm] if sel(i)]
        S = [sessions[arm][i] for i in ids]
        n = max(len(S), 1)
        allst = [s for i in ids for s in stalls_by[arm][i]]
        tru = [s for s in allst if s["true"]]
        R = [r for i in ids for r in reqs_by[arm][i]]
        first = [r for r in R if not r["replacement"]]
        rep = [r for r in R if r["replacement"]]
        res[name] = {
            "sessions": len(S), "stall_count_all": sum(x["n_stalls"] for x in S) / n, "stall_s_all": sum(x["stall_s"] for x in S) / n,
            "stall_count_true": len(tru) / n, "stall_s_true": sum(s["dur"] for s in tru) / n,
            "stall_s_hiccup": sum(s["dur"] for s in allst if not s["true"]) / n,
            "sessions_with_true_stall": sum(1 for i in ids if any(s["true"] for s in stalls_by[arm][i])) / n,
            "replacements_per_session": len(rep) / n,
            "replacement_byte_share": sum(r["bytes"] for r in rep) / max(sum(r["bytes"] for r in R), 1),
            "replacement_time_share": sum(r["dl"] for r in rep) / max(sum(r["dl"] for r in R), 1e-9),
            "upswitch_replacements_per_session": sum(1 for r in rep if r["upswitch"]) / n,
            "b0_quantiles": {p: q([r["b0"] for r in first if r["b0"] is not None], p) for p in (0.05, 0.1, 0.25, 0.5, 0.75, 0.9)},
            "share_request_b0_lt4": mean([1.0 if r["b0"] < 4 else 0.0 for r in first if r["b0"] is not None and r["index"] > 0]),
            "share_request_b0_lt2": mean([1.0 if r["b0"] < 2 else 0.0 for r in first if r["b0"] is not None and r["index"] > 0]),
            "share_first_requests_with_gap_gt1s": mean([1.0 if r["gap"] > 1 else 0.0 for r in first if r["gap"] is not None]),
        }
        # rung bitrate / throughput measured by the previous download (first downloads)
        ratios, ratios_safe = [], []
        for i in ids:
            rr = [r for r in reqs_by[arm][i]]
            prev_rate = None
            for r in rr:
                if not r["replacement"] and prev_rate:
                    ratios.append(BIT[r["rung"]] / prev_rate)
                    if r["thr_safe"]:
                        ratios_safe.append(BIT[r["rung"]] / r["thr_safe"])
                prev_rate = r["kbit"] / r["dl"]
        res[name]["rung_over_last_thr"] = {"median": q(ratios, .5), "p75": q(ratios, .75), "p90": q(ratios, .9), "share_gt_1": mean([1.0 if x > 1 else 0.0 for x in ratios]),
                                           "share_gt_0.9": mean([1.0 if x > .9 else 0.0 for x in ratios]), "n": len(ratios)}
        res[name]["rung_over_safe_avg_thr"] = {"median": q(ratios_safe, .5), "p75": q(ratios_safe, .75), "p90": q(ratios_safe, .9),
                                               "share_gt_1": mean([1.0 if x > 1 else 0.0 for x in ratios_safe]), "n": len(ratios_safe)}
        res[name]["mean_rung"] = mean([r["rung"] for r in first])
        res[name]["share_rung_above_ThroughputRule"] = mean([1.0 if r["rung"] > r["r_T"] else 0.0 for r in first if r["r_T"] is not None and r["index"] > 0])
        res[name]["mean_rung_minus_rT"] = mean([r["rung"] - r["r_T"] for r in first if r["r_T"] is not None and r["index"] > 0])
    return res


def burst_tables(arm, ids, sessions):
    B = [b for i in ids for b in sessions[arm][i]["bursts"]]
    n = max(len(B), 1)

    def frac(x):
        return sum(1 for b in x if b["stall"]) / len(x) if x else None
    rs = [b for b in B if b["ratio_safe"] is not None]
    t = {"bursts_per_session": len(B) / max(len(ids), 1), "p_true_stall_per_burst": frac(B), "mean_segments_replaced": mean([b["n"] for b in B]),
         "mean_burst_time_s": mean([b["T"] for b in B]), "median_buffer_at_burst": q([b["b0"] for b in B if b["b0"] is not None], .5),
         "share_new_rung_above_ThroughputRule": mean([1.0 if b["r_T"] is not None and b["rung"] > b["r_T"] else 0.0 for b in B if b["r_T"] is not None]),
         "p_stall_if_rung_above_rT": frac([b for b in B if b["r_T"] is not None and b["rung"] > b["r_T"]]),
         "p_stall_if_rung_le_rT": frac([b for b in B if b["r_T"] is not None and b["rung"] <= b["r_T"]]),
         "n_above_rT": sum(1 for b in B if b["r_T"] is not None and b["rung"] > b["r_T"])}
    bins = [(0, .5), (.5, .7), (.7, .9), (.9, 1.0), (1.0, 99)]
    t["by_ratio_bitrate_over_safe_thr"] = [{"bin": f"{lo}-{hi}", "n": len([b for b in rs if lo <= b["ratio_safe"] < hi]), "bursts_per_session": len([b for b in rs if lo <= b["ratio_safe"] < hi]) / max(len(ids), 1),
                                            "p_stall": frac([b for b in rs if lo <= b["ratio_safe"] < hi])} for lo, hi in bins]
    bb = [(0, 4), (4, 6), (6, 9), (9, 99)]
    t["by_buffer_at_burst"] = [{"bin": f"{lo}-{hi}s", "n": len([b for b in B if b["b0"] is not None and lo <= b["b0"] < hi]),
                                "p_stall": frac([b for b in B if b["b0"] is not None and lo <= b["b0"] < hi])} for lo, hi in bb]
    return t


def attribution(arm, ids, stalls_by, n_sessions):
    tru = [s for i in ids for s in stalls_by[arm][i] if s["true"]]
    by = collections.defaultdict(lambda: {"n": 0, "s": 0.0})
    why = collections.defaultdict(lambda: {"n": 0, "s": 0.0})
    for s in tru:
        parts = s.get("parts") or {s["cause"]: s["dur"]}
        for c, v in parts.items():
            by[c]["n"] += 1 if c == s["cause"] else 0                # n = stalls whose largest part is this cause
            by[c]["s"] += v
        if s["cause"] not in parts:
            by[s["cause"]]["n"] += 1
    n = max(n_sessions, 1)
    tot = sum(s["dur"] for s in tru)
    rp = [s for s in tru if "replacement" in (s.get("parts") or {})]
    for s_ in rp:
        s_["_rep"] = s_["parts"]["replacement"]
    rsplit = {"trigger_rung_above_ThroughputRule": sum(s["_rep"] for s in rp if s.get("burst_rT") is not None and s.get("burst_rung") is not None and s["burst_rung"] > s["burst_rT"]),
              "trigger_rung_le_ThroughputRule": sum(s["_rep"] for s in rp if s.get("burst_rT") is not None and s.get("burst_rung") is not None and s["burst_rung"] <= s["burst_rT"]),
              "no_burst_info": sum(s["_rep"] for s in rp if s.get("burst_rT") is None)}
    # non-exclusive contributing flags
    flags = {
        "stall_follows_upswitch_replacement": sum(s["dur"] for s in tru if s.get("rep_upswitch")),
        "replacement_time_before_ge_1s": sum(s["dur"] for s in tru if s.get("rep_s_before", 0) >= 1.0),
        "forecast_fits (P10 or arm estimate <= B0 < D)": sum(s["dur"] for s in tru if s.get("rest_cause") == "over_prediction"),
        "rung_above_ThroughputRule": sum(s["dur"] for s in tru if s.get("r_T") is not None and s.get("rung") is not None and s["rung"] > s["r_T"]),
        "rung_above_ThroughputRule_and_lower_fits": sum(s["dur"] for s in tru if s.get("D_cfT") is not None and s.get("r_T") is not None and s["rung"] > s["r_T"] and s["D_cfT"] <= s["B0_used"]),
        "rung0_would_fit": sum(s["dur"] for s in tru if s.get("D_cf0") is not None and s["D_cf0"] <= s["B0_used"]),
        "gap_before_gt_1s": sum(s["dur"] for s in tru if (s.get("gap_before") or 0) > 1.0),
        "replacement_s with 5 s window": sum(min(s.get("G_rep_5", 0), s["dur"]) for s in tru if True),
        "replacement_s with 10 s window (used)": sum(min(s.get("G_rep", 0), s["dur"]) for s in tru if True),
        "replacement_s with 20 s window": sum(min(s.get("G_rep_20", 0), s["dur"]) for s in tru if True),
        "G_rep_10s_stalls_with_G_ge_dur (all-or-nothing)": sum(s["dur"] for s in tru if s.get("G_rep", 0) >= s["dur"]),
        "abandon_within_8s_before_stall": sum(s["dur"] for s in tru if s.get("abandon_prior_8s")),
        "abandon_happened_on_culprit_index": sum(s["dur"] for s in tru if s.get("abandoned")),
    }
    return {"n_true_stalls": len(tru), "stall_s_total": tot, "stall_s_per_session": tot / n,
            "by_cause": {c: {"n": v["n"], "s_total": v["s"], "s_per_session": v["s"] / n, "share": v["s"] / tot if tot else 0.0} for c, v in sorted(by.items())},
            "by_cause_why": {},
            "flags_stall_seconds_total_nonexclusive": flags,
            "replacement_cause_split_s_per_session": {k: v / n for k, v in rsplit.items()}}


def forecast_error(ml_reqs, ml_sessions_ids, slow):
    """Planner forecast vs actual download time of ML first downloads, by idle gap before the request."""
    rows = []
    for i in ml_sessions_ids:
        for r in ml_reqs[i]:
            if r["fc"] is not None and not r["replacement"] and r["gap"] is not None and r["index"] > 1:
                rows.append({"i": i, "gap": r["gap"], "D": r["dl"], "P50": r["P50"], "P10": r["P10"], "b0": r["b0"], "rung": r["rung"], "bytes": r["bytes"],
                             "slow": i in slow, "p_stall": r["p_stall"]})
    tabs = {}
    for name, sel in (("all", lambda r: True), ("slow", lambda r: r["slow"]), ("normal", lambda r: not r["slow"])):
        t = []
        for (lo, hi), lab in zip(GAP_BINS, GAP_LABELS):
            x = [r for r in rows if sel(r) and lo <= r["gap"] < hi]
            ratio = [r["D"] / r["P50"] for r in x if r["P50"] > 0]
            t.append({"gap_bin": lab, "n": len(x), "mean_D_s": mean([r["D"] for r in x]), "mean_P50_s": mean([r["P50"] for r in x]), "mean_P10_s": mean([r["P10"] for r in x]),
                      "mean_err_s (D-P50)": mean([r["D"] - r["P50"] for r in x]), "median_err_s": q([r["D"] - r["P50"] for r in x], .5),
                      "median_D_over_P50": q(ratio, .5), "p90_D_over_P50": q(ratio, .9), "share_D_gt_1.5xP50": mean([1.0 if v > 1.5 else 0.0 for v in ratio]),
                      "share_D_gt_P10 (pessimistic forecast beaten)": mean([1.0 if r["D"] > r["P10"] else 0.0 for r in x]),
                      "share_D_gt_b0 (download longer than buffer)": mean([1.0 if r["b0"] is not None and r["D"] > r["b0"] else 0.0 for r in x])})
        tabs[name] = t
    return tabs, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--replay", default=str(HERE / "results" / "d2_replay_ml.json.gz"))
    ap.add_argument("--out", default=str(HERE / "results" / "d2_stalls.json"))
    a = ap.parse_args()
    meta = json.loads((ROOT / "pipeline/r14/w3/sim14/notes14/precheck240.json").read_text())["windows"]
    slow = {p for w, p in meta["slow"]}
    normal = {p for w, p in meta["normal"]}
    A = load_all(PRECHECK)
    with gzip.open(a.replay, "rt") as fh:
        replay = {int(k): v for k, v in json.load(fh).items()}
    ids = sorted(i for i in A if all(arm in A[i] for arm in ARMS))
    sessions = {arm: {} for arm in ARMS}
    reqs_by = {arm: {} for arm in ARMS}
    stalls_by = {arm: {} for arm in ARMS}
    for i in ids:
        for arm in ARMS:
            rep = replay.get(i) if arm == "ml" else None
            s, r, st = analyse_session(arm, i, A[i][arm], rep)
            sessions[arm][i], reqs_by[arm][i], stalls_by[arm][i] = s, r, st
    out = {"windows_all_arms": len(ids), "windows_in_logs": len(A), "windows_expected": 240, "slow_in_set": len(slow & set(ids)), "normal_in_set": len(normal & set(ids)),
           "arms": {}, "attribution": {}, "notes": {}}
    for arm in ARMS:
        out["arms"][arm] = arm_tables(arm, sessions, slow, reqs_by, stalls_by)
    for arm in ATTR_ARMS:
        out["attribution"][arm] = {}
        for name, sel in (("all", lambda i: True), ("slow", lambda i: i in slow), ("normal", lambda i: i not in slow)):
            sid = [i for i in ids if sel(i)]
            out["attribution"][arm][name] = attribution(arm, sid, stalls_by, len(sid))
    # ML replay parity and forecast error
    par = [(r["rung_log"] == r["rung_rep"]) for i in ids if isinstance(replay.get(i), list) for r in replay[i]]
    out["bursts"] = {arm: {name: burst_tables(arm, [i for i in ids if sel(i)], sessions) for name, sel in (("all", lambda i: True), ("slow", lambda i: i in slow), ("normal", lambda i: i not in slow))} for arm in ARMS}
    out["abandon_stats"] = {}
    for arm in ARMS:
        ab = [x for i in ids for x in sessions[arm][i]["abandons"]]
        out["abandon_stats"][arm] = {"abandons_per_session": len(ab) / len(ids), "n": len(ab), "share_followed_by_true_stall_8s": mean([1.0 if x["stall_after"] else 0.0 for x in ab]),
                                     "median_buffer_at_abandon": q([x["buffer_s"] for x in ab if x["buffer_s"] is not None], .5),
                                     "median_refetch_delay_s": q([x["refetch_delay_s"] for x in ab if x["refetch_delay_s"] is not None], .5),
                                     "mean_refetch_delay_s": mean([x["refetch_delay_s"] for x in ab if x["refetch_delay_s"] is not None]),
                                     "share_refetch_delay_gt_3s": mean([1.0 if x["refetch_delay_s"] > 3 else 0.0 for x in ab if x["refetch_delay_s"] is not None]),
                                     "median_elapsed_s_at_abandon": q([x["elapsed_s"] for x in ab if x["elapsed_s"] is not None], .5)}
    out["ml_replay_parity"] = {"decisions": len(par), "match": sum(par), "share": sum(par) / max(len(par), 1),
                               "sessions_failed": sum(1 for i in ids if not isinstance(replay.get(i), list))}
    ml_reqs = reqs_by["ml"]
    tabs, rows = forecast_error(ml_reqs, ids, slow)
    out["ml_forecast_error_by_gap"] = tabs
    # forecast error restricted to downloads that ended in a true stall vs not
    stall_req = {(s["i"], s["index"]) for i in ids for s in stalls_by["ml"][i] if s["true"] and "index" in s}
    out["ml_forecast_error_stall_vs_not"] = {
        "stall_culprits": {"n": sum(1 for r in rows if (r["i"], 0) in stall_req) if False else None}}
    sc = []
    for i in ids:
        for r in ml_reqs[i]:
            if r["fc"] is not None and not r["replacement"] and r["index"] > 1:
                sc.append((((i, r["index"]) in stall_req), r))
    for lab, flag in (("culprit_of_true_stall", True), ("other_first_downloads", False)):
        x = [r for f, r in sc if f == flag]
        out["ml_forecast_error_stall_vs_not"][lab] = {"n": len(x), "median_D_over_P50": q([r["dl"] / r["P50"] for r in x if r["P50"] > 0], .5),
                                                      "mean_D_minus_P50_s": mean([r["dl"] - r["P50"] for r in x]), "share_D_gt_P10": mean([1.0 if r["dl"] > r["P10"] else 0.0 for r in x]),
                                                      "median_gap_before_s": q([r["gap"] for r in x], .5), "median_b0": q([r["b0"] for r in x], .5),
                                                      "median_p_stall_chosen": q([r["p_stall"] for r in x if r["p_stall"] is not None], .5)}
    out["ml_forecast_error_stall_vs_not"].pop("stall_culprits", None)
    out["stalls"] = {arm: [s for i in ids for s in stalls_by[arm][i]] for arm in ATTR_ARMS}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(out, indent=1, default=lambda o: None))
    print("wrote", a.out, "windows", len(ids))
    for arm in ATTR_ARMS:
        at = out["attribution"][arm]["all"]
        print(arm, round(at["stall_s_per_session"], 3), {c: round(v["s_per_session"], 3) for c, v in at["by_cause"].items()})


if __name__ == "__main__":
    main()
