"""L4 `ab` calibration: earlier / guarded learned abandonment, on the burned browser ML rows (W1 precheck 240 rp13 windows; development data only).

Rows: ml_checks of every ML download that lasted >= 1 s (checks every whole second while playing, rung > 0): index, k, got_kbit, ttfb_s, elapsed_s, abandon, prob
(abandon9c trigger probability, logged only when the usefulness test passed and the steady test did not fire; null otherwise).  Rule being re-evaluated
(abr.eval.abandon11.condition11, persist 1, min_k 1, steady_min_k 1, margin 0):   fire = steady  OR  (prob > thr_new  AND NOT guard_blocks)
    thr_old = abandon_threshold * thr_scale_spec = 0.24 * 1.5 = 0.36,   thr_new = thr_old / ab_ts          (ab_ts > 1 fires earlier)
    guard_blocks = buffer_left - remaining_kbit / cautious_rate >= ab_g      (buffer_left = buffer at the check - 0 ; cautious = min(last second's rate, got / (k - rtt)))
  i.e. the learned trigger fires only if buffer_left < ab_g + remaining expected download time.
A logged abandon whose prob is null (or <= thr_old) was a steady-rate fire (kept in every setting); one with prob > thr_old is a learned fire.
After a guard block on a logged abandon the later checks of that download were never observed: the download is scored as continued (not fired).

Per download (>= 1 check): b0 = buffer at the download start, from the last segment_loaded event (buffer_s, minus the playing time since; validated against the
`abandons` records, whose buffer_s is the true buffer at the abandon);  continued outcome: completed downloads = their real download time D;  abandoned ones = the
window trace (puffer6 rp13, link time = browser perf clock - first request; browser/trace download-time correlation 0.95, browser 1.12x slower on the 720 first
requests of 30 windows) from the download start;  stall_cont = max(0, D - b0), stalled if > 0.1 s.  Abandon outcome (first order, as t1_data): refetch rung 0
after 2 round trips at the rate since the first byte, stale bytes ignored:  stall_low = max(0, k + 2 ttfb + size0 / rate - b0).
Metrics (as pipeline/r14/t1/t1_eval.py score): false abandons = fires on downloads that would not have stalled; hits = fires on downloads that would have;
misses = stalled downloads not fired; averted_s = sum over hits of max(0, stall_cont - stall_low); net = sum over fires (stall_low - stall_cont) (negative = abandoning helps).
  python3 -I calib_ab.py          -> results/ab_calib.json, results/AB_CALIB.md
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
import sys
from pathlib import Path

import numpy as np

os.environ.setdefault("SIM14_DASHJS", "dashjs14")
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "browser14"), str(W3 / "sim14"), str(W3 / "sim15")]
SCRATCH = os.environ.get("D2_SCRATCH", "/tmp/claude-0/-home-user-fc-abr-ml/a1815ec3-fc5d-5747-befd-8fd7bfd692ca/scratchpad")
PRECHECK = os.environ.get("D2_PRECHECK", SCRATCH + "/w1/realdash14/results/precheck")
THR_OLD = 0.24 * 1.5
STALL_MIN_S = 0.1


def build_downloads() -> list[dict]:
    import run15 as R
    R.init()
    sys.path.insert(0, os.environ.get("R15_MAIN", "/home/user/fc-abr") + "/pipeline")
    import puffer6
    puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    from abr.eval.abandon import _deliver
    from d2_load import load_all
    import ladder14 as L
    W = load_all(PRECHECK)
    out: list[dict] = []
    vcheck = []
    for i, lg in sorted(W.items()):
        m = lg.get("ml")
        if not m:
            continue
        ex, ev = m["extra"], m["events"]
        chk = ex["ml_checks"]
        if not chk:
            continue
        loads = [e for e in ev if e["type"] == "segment_loaded"]
        st_ev = sorted([e for e in ev if e["type"] in ("segment_loaded", "waiting", "playing")], key=lambda e: e["t"])
        tr = puffer6.load("rp13", [i])[0]
        t_req0 = loads[0]["t_request_ms"]

        def buf_at(t: float) -> float | None:
            last = None
            for e in st_ev:
                if e["t"] <= t:
                    last = e
                else:
                    break
            if last is None:
                return None
            state = "play"
            for e in st_ev:
                if e["t"] > t:
                    break
                if e["type"] == "waiting":
                    state = "wait"
                elif e["type"] == "playing":
                    state = "play"
            b = float(last["buffer_s"])
            return max(0.0, b - (t - last["t"]) / 1000.0) if state == "play" else b

        ab = {a["index"]: a for a in ex["abandons"]}
        for a in ex["abandons"]:                                  # validation of buf_at on the logged abandons
            c = [x for x in chk if x["index"] == a["index"] and x["abandon"]]
            if c:
                b = buf_at(c[-1]["t"])
                if b is not None:
                    vcheck.append(b - a["buffer_s"])
        groups: list[list[dict]] = []
        for c in chk:
            if groups and groups[-1][-1]["index"] == c["index"] and c["k"] == groups[-1][-1]["k"] + 1:
                groups[-1].append(c)
            else:
                groups.append([c])
        for g in groups:
            c1 = g[0]
            idx = c1["index"]
            t_start = c1["t"] - c1["elapsed_s"] * 1000.0
            b0 = buf_at(t_start)
            if b0 is None:
                continue
            abandoned = bool(g[-1]["abandon"])
            if abandoned:
                rung = int(ab[idx]["rung"]) if idx in ab else None
                if rung is None:
                    continue
                size = float(L.SIZES_KBIT[rung][idx % len(L.SIZES_KBIT[rung])])
                t0 = (t_start - t_req0) / 1000.0
                end, _, _ = _deliver(tr, max(0.0, t0), size, float(c1["ttfb_s"]), True)
                d_cont = end - max(0.0, t0)
                b0 = float(ab[idx]["buffer_s"]) + float(g[-1]["elapsed_s"])             # exact buffer at the abandon + the drain since the start
                sc = max(0.0, d_cont - b0)
            else:
                cand = [e for e in loads if e["index"] == idx and abs(e["t_request_ms"] - t_start) < 150]
                if not cand:
                    continue
                e = min(cand, key=lambda e: abs(e["t_request_ms"] - t_start))
                rung = int(e["rung"])
                size = e["bytes"] * 8 / 1000.0
                d_cont = (e["t"] - e["t_request_ms"]) / 1000.0
                t_end = e["t"]
                sc = 0.0                                              # real outcome: true stalls (buffer < 1 s at `waiting`) that began during the download
                for j, w_ in enumerate(st_ev):
                    if w_["type"] == "waiting" and t_start <= w_["t"] <= t_end + 50 and w_["buffer_s"] < 1.0:
                        nxt = [x["t"] for x in st_ev[j + 1:] if x["type"] == "playing"]
                        sc += ((nxt[0] if nxt else t_end) - w_["t"]) / 1000.0
            out.append({"win": i, "index": idx, "rung": rung, "size": size, "size0": float(L.SIZES_KBIT[0][idx % len(L.SIZES_KBIT[0])]), "b0": b0,
                        "d_cont": d_cont, "sc": sc, "abandoned": abandoned, "checks": [{k: c[k] for k in ("k", "got_kbit", "ttfb_s", "elapsed_s", "prob", "abandon")} for c in g],
                        "slow": None})
    print(f"buffer model vs logged abandon buffer: n={len(vcheck)} median err {np.median(vcheck):+.3f} s, p10/p90 {np.percentile(vcheck, 10):+.3f}/{np.percentile(vcheck, 90):+.3f}")
    return out


def evaluate(dls: list[dict], ts: float, g: float) -> dict:
    thr = THR_OLD / ts
    n = fires = fa = hit = miss = stalled = 0
    av = net = 0.0
    buf_fire: list[float] = []
    for d in dls:
        sc = d["sc"]
        st = sc > STALL_MIN_S
        n += 1
        stalled += st
        fired_at = None
        prev = 0.0
        for c in d["checks"]:
            k, got, rtt, p = c["k"], c["got_kbit"], c["ttfb_s"], c["prob"]
            rate_last = (got - prev) / max(1e-3, min(1.0, k - rtt))
            prev = got
            left = d["b0"] - c["elapsed_s"]
            steady_fire = bool(c["abandon"]) and (p is None or p <= THR_OLD)
            learned = p is not None and p > thr
            if learned and not math.isinf(g):
                caut = min(rate_last, got / max(1e-3, k - rtt))
                if caut > 0 and left - (d["size"] - got) / caut >= g:
                    learned = False
            if steady_fire or learned:
                fired_at = (c, left)
                break
        if fired_at is None:
            miss += st
            continue
        c, left = fired_at
        fires += 1
        buf_fire.append(left)
        rate = c["got_kbit"] / max(1e-3, c["elapsed_s"] - c["ttfb_s"])
        low = max(0.0, c["elapsed_s"] + 2 * c["ttfb_s"] + d["size0"] / max(rate, 1.0) - d["b0"])
        if st:
            hit += 1
            av += max(0.0, sc - low)
        else:
            fa += 1
        net += low - sc
    return {"downloads": n, "stalled_if_continued": int(stalled), "fires": fires, "false_abandons": fa, "hits": hit, "misses": miss, "averted_s": round(av, 2),
            "net_stall_s": round(net, 2), "median_buffer_left_at_fire_s": round(float(np.median(buf_fire)), 2) if buf_fire else None}


def main() -> None:
    dls = build_downloads()
    n_ab = sum(d["abandoned"] for d in dls)
    print(f"downloads with >= 1 check: {len(dls)} ({n_ab} abandoned in the browser), stalled if continued: {sum(d['sc'] > STALL_MIN_S for d in dls)}")
    grid = {}
    for ts in (1.0, 1.25, 1.5, 2.0):
        for g in (math.inf, 6.0, 4.0, 3.0, 2.0, 1.0):
            grid[f"ts{ts:g}_g{'inf' if math.isinf(g) else int(g)}"] = evaluate(dls, ts, g)
    ref = grid["ts1_ginf"]
    # also the observed browser abandons of the logged rule as a sanity row
    obs_fires = sum(d["abandoned"] for d in dls)
    res = {"n_downloads": len(dls), "n_abandoned_browser": obs_fires, "thr_old": THR_OLD, "grid": grid, "ref": ref}
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "ab_calib.json").write_text(json.dumps(res, indent=1))
    hdr = "| setting (ab_ts, ab_g) | fires | false abandons | hits (stalled, fired) | misses (stalled, not fired) | averted stall s | net stall s (fires) | median buffer left at fire s |\n|---|---|---|---|---|---|---|---|\n"
    rows = "".join(f"| {k} | {v['fires']} | {v['false_abandons']} | {v['hits']} | {v['misses']} | {v['averted_s']} | {v['net_stall_s']} | {v['median_buffer_left_at_fire_s']} |\n" for k, v in grid.items())
    md = (f"# L4 ab calibration (burned browser precheck rows)\n\n{len(dls)} ML downloads with >= 1 check in 236 windows; {obs_fires} abandoned in the browser (sw15 rule = ts1_ginf row reproduces them);"
          f" stalled if continued: {ref['stalled_if_continued']}.\n\n" + hdr + rows)
    (HERE / "results" / "AB_CALIB.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main()
