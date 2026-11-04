"""D1 analysis: ratio tables and candidate download-time models (see d1_fetch.py).  Reads results/d1_rows.jsonl.gz."""
from __future__ import annotations

import gzip
import itertools
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"
MSS_KBIT = 1448 * 8 / 1000.0
ARMS = ["dashjs_throughput", "dashjs_bola", "robustmpc", "fugu", "ml"]


def load_rows():
    return [json.loads(l) for l in gzip.open(OUT / "d1_rows.jsonl.gz", "rt")]


def stat(f, s):
    f, s = np.asarray(f, float), np.asarray(s, float)
    if len(f) == 0:
        return {"n": 0}
    r = f / s
    return {"n": int(len(f)), "med_ratio": round(float(np.median(r)), 4), "gmean_ratio": round(float(np.exp(np.mean(np.log(r)))), 4),
            "sum_ratio": round(float(f.sum() / s.sum()), 4), "p10": round(float(np.percentile(r, 10)), 3), "p90": round(float(np.percentile(r, 90)), 3),
            "med_f_minus_s": round(float(np.median(f - s)), 4), "med_fetch": round(float(np.median(f)), 3)}


def table(rows, keyf, order=None):
    g = defaultdict(list)
    for r in rows:
        k = keyf(r)
        if k is not None:
            g[k].append(r)
    keys = order or sorted(g)
    return {str(k): stat([x["fetch"] for x in g[k]], [x["sim"] for x in g[k]]) for k in keys if k in g}


def binf(edges, labels, getter):
    def f(r):
        v = getter(r)
        if v is None:
            return None
        for lo, hi, lab in zip(edges[:-1], edges[1:], labels):
            if lo <= v < hi:
                return lab
        return None
    return f


def enrich(r):
    sr = r["bytes"] * 8 / 1000.0 / max(r["sim"] - r["rtt"], 1e-3) / 1000.0     # Mbit/s the sim delivers at (trace rate)
    r["eff_mbps"] = sr
    r["bdp_ratio"] = r["bytes"] * 8 / 1000.0 / max(sr * 1000.0 * r["rtt"], 1e-9)   # size / (trace rate x RTT)


# ---------------------------------------------------------------------------------------------------- models
def _bw(win, t, n):
    return win.samples[int(max(0.0, t) / win.tick_s) % n].bandwidth_kbps


def pred_ss(win, t0, size_kbit, rtt, cw, c0, cmax):
    """Fluid slow-start model. First byte after one RTT + c0; sending window cw (packets) doubles per RTT up to cmax; rate = min(trace, cw*MSS/RTT).
    Returns (fetch_s, cwnd at the end)."""
    n = len(win.samples)
    t = t0 + rtt + c0
    rem = size_kbit
    guard = 0
    while rem > 1e-9:
        bw = _bw(win, t, n)
        rate_cw = cw * MSS_KBIT / rtt
        tick_end = (int(t / win.tick_s) + 1) * win.tick_s
        if rate_cw >= bw or cw >= cmax:
            rate = min(bw, rate_cw)
            dt = tick_end - t
            if rate * dt >= rem:
                t += rem / rate
                rem = 0.0
            else:
                rem -= rate * dt
                t = tick_end
            if bw <= rate_cw:
                cw = min(cmax, cw * 2 ** ((t - t0) / rtt * 0.0))     # trace-limited: cwnd kept (no growth modelled)
        else:
            dt = min(rtt / 2.0, tick_end - t)
            if rate_cw * dt >= rem:
                t += rem / rate_cw
                rem = 0.0
            else:
                rem -= rate_cw * dt
                t += dt
                cw = min(cmax, cw * 2 ** (dt / rtt))
        guard += 1
        if guard > 5000 or t - t0 > 120:
            break
    return t - t0, cw


def predict_sessions(sessions, wins, model, p):
    """sessions: {(ds,i,arm): [rows]} -> fills r['pred']. model: 'sim' | 'const' | 'ss'."""
    for (ds, i, arm), rows in sessions.items():
        win = wins[(ds, i)]
        cw = p.get("iw", 10)
        for r in rows:
            if model == "sim":
                r["pred"] = r["sim"]
            elif model == "const":
                r["pred"] = r["sim"] * p.get("a", 1.0) + p["c"]
            else:
                if r["gap"] is not None and r["gap"] > p["reset_after"]:
                    cw = min(cw, p["iw"])
                f, cw = pred_ss(win, r["t0"], r["bytes"] * 8 / 1000.0, r["rtt"], cw, p["c0"], p["cmax"])
                r["pred"] = f


def err_stats(rows):
    if not rows:
        return {"n": 0}
    e = np.array([abs(r["pred"] - r["fetch"]) for r in rows])
    return {"n": len(rows), "med_abs_err_s": round(float(np.median(e)), 4), "p90_abs_err_s": round(float(np.percentile(e, 90)), 4),
            "mean_abs_err_s": round(float(e.mean()), 4), "sum_pred": round(sum(r["pred"] for r in rows), 1),
            "sum_actual": round(sum(r["fetch"] for r in rows), 1)}


def main():
    sys.path.insert(0, str(HERE))
    rows = load_rows()
    for r in rows:
        enrich(r)
    clean = [r for r in rows if not (r["post_abandon"] or r["redownload"])]
    res: dict = {"n_rows": len(rows), "n_clean": len(clean), "n_post_abandon": sum(r["post_abandon"] for r in rows),
                 "n_redownload": sum(r["redownload"] for r in rows), "n_stall_in": sum(r["stall_in"] for r in rows)}
    # ---------------- ratio tables (clean rows: first downloads / non-abandon-refetch)
    gapb = binf([0, 0.3, 1, 2, 5, 1e9], ["<0.3", "0.3-1", "1-2", "2-5", ">5"], lambda r: r["gap"])
    sizeb = binf([0, 1e5, 3e5, 6e5, 1e6, 1.5e6, 1e9], ["<100kB", "100-300kB", "300-600kB", "0.6-1MB", "1-1.5MB", ">1.5MB"], lambda r: r["bytes"])
    bwb = binf([0, 2, 5, 10, 20, 50, 100, 1e9], ["<2", "2-5", "5-10", "10-20", "20-50", "50-100", ">100"], lambda r: r["eff_mbps"])
    rttb = binf([0, 0.04, 0.06, 0.08, 0.12, 1e9], ["<40ms", "40-60", "60-80", "80-120", ">120ms"], lambda r: r["rtt"])
    bdpb = binf([0, 1, 2, 4, 8, 16, 1e9], ["<1", "1-2", "2-4", "4-8", "8-16", ">16"], lambda r: r["bdp_ratio"])
    kb = binf([0, 1, 2, 5, 1e9], ["k=0", "k=1", "k=2-4", "k>=5"], lambda r: r["k"])
    res["overall"] = stat([r["fetch"] for r in clean], [r["sim"] for r in clean])
    res["by_gap"] = table([r for r in clean if r["gap"] is not None], gapb, ["<0.3", "0.3-1", "1-2", "2-5", ">5"])
    res["by_size"] = table(clean, sizeb, ["<100kB", "100-300kB", "300-600kB", "0.6-1MB", "1-1.5MB", ">1.5MB"])
    res["by_sim_rate_mbps"] = table(clean, bwb, ["<2", "2-5", "5-10", "10-20", "20-50", "50-100", ">100"])
    res["by_rtt"] = table(clean, rttb, ["<40ms", "40-60", "60-80", "80-120", ">120ms"])
    res["by_size_over_bdp"] = table(clean, bdpb, ["<1", "1-2", "2-4", "4-8", "8-16", ">16"])
    res["by_request_number"] = table(clean, kb, ["k=0", "k=1", "k=2-4", "k>=5"])
    res["by_arm"] = table(clean, lambda r: r["arm"], ARMS)
    res["by_split"] = table(clean, lambda r: r["split"] + "/" + r["ds"])
    res["gap_x_size"] = {g: table([r for r in clean if gapb(r) == g], sizeb, ["<100kB", "100-300kB", "300-600kB", "0.6-1MB", "1-1.5MB", ">1.5MB"])
                         for g in ["<0.3", "1-2", "2-5", ">5"]}
    res["gap_x_rate"] = {g: table([r for r in clean if gapb(r) == g], bwb, ["<2", "2-5", "5-10", "10-20", "20-50", "50-100", ">100"])
                         for g in ["<0.3", "1-2", "2-5"]}
    res["by_arm_x_gap"] = {a: table([r for r in clean if r["arm"] == a and r["gap"] is not None], gapb, ["<0.3", "0.3-1", "1-2", "2-5", ">5"]) for a in ARMS}
    # server-side cwnd at request arrival by gap
    cw = defaultdict(list)
    for r in rows:
        if r["cwnd"] is not None and r["gap"] is not None:
            cw[gapb(r)].append((r["cwnd"], r["inflight"] or 0.0))
    res["server_cwnd_pkts_at_arrival_by_gap"] = {g: {"n": len(v), "median": float(np.median([x[0] for x in v])), "p10": float(np.percentile([x[0] for x in v], 10))}
                                                   for g, v in cw.items()}
    res["ttfb"] = {"median_s": float(np.median([r["ttfb"] for r in rows])), "median_ttfb_minus_link_rtt_s": float(np.median([r["ttfb"] - r["link_rtt"] for r in rows])),
                   "median_ttfb_over_link_rtt": float(np.median([r["ttfb"] / r["link_rtt"] for r in rows]))}
    # sustained-throughput check: big, back-to-back, trace-limited requests
    ref = [r for r in clean if r["bytes"] > 900000 and r["gap"] is not None and r["gap"] < 0.3 and r["fetch"] > 1.0]
    res["alignment_check_big_backtoback_gt1s"] = stat([r["fetch"] for r in ref], [r["sim"] for r in ref])
    # ---------------- stall-relevant
    sets = {"buf_req<4": lambda r: r["buf_req"] is not None and r["buf_req"] < 4.0,
            "buf_req<2": lambda r: r["buf_req"] is not None and r["buf_req"] < 2.0,
            "stall_in_progress": lambda r: r["stall_in"]}
    res["stall_relevant"] = {}
    for nm, sel in sets.items():
        sub = [r for r in clean if sel(r)]
        res["stall_relevant"][nm] = {"all_arms": stat([r["fetch"] for r in sub], [r["sim"] for r in sub]),
                                      "by_arm": table(sub, lambda r: r["arm"], ARMS)}
    sub = [r for r in clean if sets["buf_req<4"](r) and r["gap"] is not None]
    res["stall_relevant"]["buf_req<4_by_gap"] = table(sub, gapb, ["<0.3", "0.3-1", "1-2", "2-5", ">5"])
    res["stall_relevant"]["buf_req<4_by_rate"] = table([r for r in clean if sets["buf_req<4"](r)], bwb, ["<2", "2-5", "5-10", "10-20", "20-50", "50-100", ">100"])
    # ---------------- models: fit on pilot + parity40, test on precheck
    import d1_fetch as D
    need = defaultdict(set)
    wk = {"pilot_rp13": "rp13", "pilot_rp9": "rp9", "parity40": "rp13", "precheck": "rp13"}
    for r in rows:
        need[(wk[r["ds"]], r["ds"])].add(r["i"])
    wins = {}
    for (week, ds), idx in need.items():
        w = D.load_windows(week, sorted(idx))
        for i, x in w.items():
            wins[(ds, i)] = x
    sess = defaultdict(list)
    for r in rows:
        sess[(r["ds"], r["i"], r["arm"])].append(r)
    fit_keys = [k for k in sess if k[0] != "precheck"]
    test_keys = [k for k in sess if k[0] == "precheck"]
    rng = np.random.default_rng(14)
    sub_keys = [fit_keys[j] for j in rng.permutation(len(fit_keys))[:260]]        # subsample of fit sessions for the grid search
    fit_sub = {k: sess[k] for k in sub_keys}
    fit_all = {k: sess[k] for k in fit_keys}
    test = {k: sess[k] for k in test_keys}

    def score(sessions, model, p, selname=None):
        predict_sessions(sessions, wins, model, p)
        rr = [r for ss in sessions.values() for r in ss if not (r["post_abandon"] or r["redownload"])]
        if selname:
            rr = [r for r in rr if sets[selname](r)]
        return rr

    def loss(rr):
        e = np.array([abs(r["pred"] - r["fetch"]) for r in rr])
        return float(e.mean())

    models = {}
    # sim as is
    models["sim14 (as is)"] = ("sim", {})
    # M1: constant (and scale) on sim: grid
    best = (1e9, None)
    for a, c in itertools.product([1.0, 1.02, 1.04, 1.06, 1.08], [0.0, 0.005, 0.01, 0.015, 0.02, 0.03, 0.04, 0.06]):
        l = loss(score(fit_sub, "const", {"a": a, "c": c}))
        if l < best[0]:
            best = (l, {"a": a, "c": c})
    models["M1 sim*a+c"] = ("const", best[1])
    best1c = (1e9, None)
    for c in [0.0, 0.005, 0.01, 0.015, 0.02, 0.03, 0.04, 0.06]:
        l = loss(score(fit_sub, "const", {"a": 1.0, "c": c}))
        if l < best1c[0]:
            best1c = (l, {"a": 1.0, "c": c})
    models["M1c sim+c"] = ("const", best1c[1])
    # M2: slow-start with cwnd persistence / reset after idle
    grid = []
    res["ss_grid"] = []
    best = (1e9, None)
    for iw, ra, cmax, c0 in itertools.product([10, 16], [0.3, 1.0, 1e9], [200, 350, 600, 1e6], [0.0, 0.01, 0.025]):
        p = {"iw": iw, "reset_after": ra, "cmax": cmax, "c0": c0}
        l = loss(score(fit_sub, "ss", p))
        res["ss_grid"].append({**p, "loss_mean_abs_err": round(l, 5)})
        if l < best[0]:
            best = (l, p)
    models["M2 slow-start (best, reset-after-idle threshold fitted)"] = ("ss", best[1])
    # best restricted to the SSAI hypothesis (reset after RTO-like idle <= 1 s)
    bestr = (1e9, None)
    for g in res["ss_grid"]:
        if g["reset_after"] <= 1.0 and g["loss_mean_abs_err"] < bestr[0]:
            bestr = (g["loss_mean_abs_err"], {k: g[k] for k in ("iw", "reset_after", "cmax", "c0")})
    models["M2r slow-start-after-idle (reset if idle<=1s thr, best)"] = ("ss", bestr[1])
    res["models"] = {}
    for nm, (m, p) in models.items():
        rf = score(fit_all, m, p)
        rt = score(test, m, p)
        entry = {"params": p, "fit_all": err_stats(rf), "test_precheck_all": err_stats(rt)}
        for sn in sets:
            entry["test_precheck_" + sn] = err_stats([r for r in rt if sets[sn](r)])
            entry["test_precheck_" + sn + "_by_arm"] = {a: err_stats([r for r in rt if r["arm"] == a and sets[sn](r)]) for a in ARMS}
        entry["test_precheck_by_gap"] = {g: err_stats([r for r in rt if gapb(r) == g]) for g in ["<0.3", "0.3-1", "1-2", "2-5", ">5"]}
        # ratio of predicted/actual in tails: mean over all precheck (sum)
        res["models"][nm] = entry
        print(nm, p, entry["test_precheck_all"], flush=True)
    (OUT / "d1_analysis.json").write_text(json.dumps(res, indent=1))
    print("wrote d1_analysis.json")


if __name__ == "__main__":
    main()
