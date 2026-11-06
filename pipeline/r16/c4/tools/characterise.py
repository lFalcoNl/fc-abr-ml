#!/usr/bin/env python3
"""R16 C4 step 1: characterise low-rung starvation on BURNED calib300 browser logs (slow stratum), ML vs Thr vs BOLA.

    python pipeline/r16/c4/tools/characterise.py --logs DIR --w1 W1_WORKTREE --fcabr W6_FCABR_DIR --split SPLIT --out pipeline/r16/c4

DIR holds calib_rp13_K.jsonl.logs.jsonl.gz / calib_rp9_K... from claude/r14-w1-calib-0..21 (dff65713 kit).
Per window and arm: stall seconds by W1's STALL_DIAG causes (realdash14/stall_diag.diagnose), rung of each segment's
first request, buffer at each load, per-request delivered throughput (bytes*8 / (end-start)), and for the ML a
replay of every /decide through the frozen R15 controller (identity checked) to read the forecast it acted on
(P05/P20/P50 of the mean capacity over the first grid horizon >= 2 s) and the planner's combined value per rung.
No CONF / reserve_fresh / holdout500 / stageB500 data is read.
"""
import argparse, collections, json, statistics as st, sys  # forecast rows: TAUS index 2 = P05, 4 = P20, 7 = P50
from pathlib import Path

LADDER = [145, 365, 730, 1100, 2000, 3000, 4500, 6000]
OFF = {"rp13": 0, "rp9": 100000}
ARMS = {"ml": "ML", "dashjs_throughput": "Thr", "dashjs_bola": "BOLA"}


def firsts(L):
    out = {}
    for r in L["extra"]["requests"]:
        out.setdefault(int(r["index"]), r)
    return out


def arm_summary(L, diagnose):
    tot, stalls = diagnose(L)
    fr = firsts(L)
    loads = [e for e in L["events"] if e["type"] == "segment_loaded"]
    seen, rungs, bufs = set(), [], []
    for e in loads:
        if e["index"] in seen:
            continue
        seen.add(e["index"]); rungs.append(int(e["rung"])); bufs.append(e.get("buffer_s"))
    thr = [r["bytes"] * 8 / max(1.0, r["end"] - r["start"]) for i, r in sorted(fr.items()) if i >= 1]
    b4 = [b for i, b in enumerate(bufs) if i >= 4 and b is not None]
    after = rungs[4:]
    return {
        "stall_s": round(sum(tot.values()), 2), "f_s": round(tot["f_other"], 2), "n_stalls": len(stalls),
        "cause_s": {k: round(v, 2) for k, v in tot.items() if v > 0.005},
        "rungs": "".join(map(str, rungs)),
        "share_r0_k4": round(sum(r == 0 for r in after) / max(1, len(after)), 3),
        "share_r12_k4": round(sum(r in (1, 2) for r in after) / max(1, len(after)), 3),
        "buf_med_k4": round(st.median(b4), 2) if b4 else None,
        "buf_p10_k4": round(sorted(b4)[len(b4) // 10], 2) if b4 else None,
        "buf_lt1_k4": round(sum(b < 1.0 for b in b4) / max(1, len(b4)), 3),
        "thr_med_kbps": round(st.median(thr), 1) if thr else None,
        "thr_p20_kbps": round(sorted(thr)[len(thr) // 5], 1) if thr else None,
        "kbit_total": round(sum(r["bytes"] for r in L["extra"]["requests"]) * 8 / 1000, 1),
        "stalls": stalls,
    }


def ml_replay(L, i, Controller, DeciderSession, CFG, np):
    """Replay the ML's /decide calls (inputs from the request log) through the frozen controller; per decision the
    forecast quantiles it saw and the planner's combined value per rung."""
    rq = L["extra"]["requests"]; off = rq[0]["end"] - rq[0]["t_end"]
    ff = next(e["t"] for e in L["events"] if e["type"] == "first_frame")
    first = firsts(L)
    ctl = Controller.build(i % 5, CFG)
    ds = DeciderSession(ctl)
    seen = []
    orig = ctl.forecaster.forecast

    def spy(h):
        f = orig(h); seen.append(f); return f
    ctl.forecaster.forecast = spy
    out = []
    for d in L["extra"]["decisions"]:
        k = d["k"]; p = first.get(k - 1)
        if p is None:
            break
        t = (p["end"] - p["start"]) / 1000
        ds.record(type("D", (), {"rung": p["rung"], "size_kbit": p["bytes"] * 8 / 1000, "fetch_s": t, "final_s": t, "rtt_ms": (p["first_byte"] - p["start"])})())
        playing = k in first and (first[k]["start"] - off) >= ff
        r = ds.decide(d["buffer_s"], playing)
        f = seen[-1]; j = int(np.searchsorted(f.grid_s, 2.0))
        lg = ctl.log[-1]
        out.append({"k": k, "logged": d["rung"], "replay": r, "buf": round(d["buffer_s"], 2), "playing": playing,
                    "last_thr": round(p["bytes"] * 8 / max(1.0, p["end"] - p["start"]), 1),
                    "q05": round(float(f.rates[2, j]), 1), "q20": round(float(f.rates[4, j]), 1), "q50": round(float(f.rates[7, j]), 1),
                    "comb": [round(x, 2) for x in lg.combined]})
    nxt = {x["k"]: x for x in out}
    for x in out:   # delivered throughput of this decision's own request (the next decision's last_thr)
        x["own_thr"] = nxt[x["k"] + 1]["last_thr"] if x["k"] + 1 in nxt else None
    return out


def main():
    ap = argparse.ArgumentParser()
    for a in ("--logs", "--w1", "--fcabr", "--split", "--out"):
        ap.add_argument(a, required=True)
    ap.add_argument("--top", type=int, default=12)
    a = ap.parse_args()
    sys.path.insert(0, str(Path(a.w1) / "realdash14")); sys.path.insert(0, a.fcabr)
    import numpy as np
    import score_rows as SR
    import stall_diag as SD
    from fcabr.adapters import DeciderSession
    from fcabr.controller import Controller
    CFG = str(Path(a.fcabr) / "fcabr/configs/srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch.json")
    sp = json.loads(Path(a.split).read_text()); half = {i: "A" for i in sp["A"]} | {i: "B" for i in sp["B"]}
    slow = {int(i) for i, s in sp["stratum"].items() if s == "slow"}
    W, logs = {}, {}
    for f in sorted(Path(a.logs).glob("*.logs.jsonl.gz")):
        wk = "rp13" if "_rp13_" in f.name else "rp9"
        for win in SR.iter_windows(f):
            i = win["i"] + OFF[wk]
            if i not in slow or not all(s in win["logs"] for s in ARMS):
                continue
            W[i] = {ARMS[s]: arm_summary(win["logs"][s], SD.diagnose) for s in ARMS}
            logs[i] = win["logs"]["ml"]
    ids = sorted(W)
    # starving windows: ML low-rung starvation (cause f) seconds above both Thr and BOLA's? no: rank by ML f seconds
    rank = sorted(ids, key=lambda i: -W[i]["ML"]["f_s"])
    starving = [i for i in rank if W[i]["ML"]["f_s"] >= 1.0]
    top = rank[: a.top]
    rep = {}
    agree = tot = 0
    for i in starving:
        rep[i] = ml_replay(logs[i], i, Controller, DeciderSession, CFG, np)
        tot += len(rep[i]); agree += sum(x["logged"] == x["replay"] for x in rep[i])

    def pool(ws, arm, key):
        v = [W[i][arm][key] for i in ws if W[i][arm][key] is not None]
        return round(sum(v) / max(1, len(v)), 3)
    keys = ("stall_s", "f_s", "n_stalls", "share_r0_k4", "share_r12_k4", "buf_med_k4", "buf_p10_k4", "buf_lt1_k4", "thr_med_kbps", "kbit_total")
    out = {"n_slow_complete": len(ids), "n_starving_ml_f_ge_1s": len(starving), "starving_ids": starving,
           "starving_half": dict(collections.Counter(half.get(i, "?") for i in starving)),
           "replay_identical": [agree, tot],
           "pooled_starving_mean": {arm: {k: pool(starving, arm, k) for k in keys} for arm in ARMS.values()},
           "pooled_all_slow_mean": {arm: {k: pool(ids, arm, k) for k in keys} for arm in ARMS.values()},
           "f_s_sum": {arm: {"starving": round(sum(W[i][arm]["f_s"] for i in starving), 1), "all": round(sum(W[i][arm]["f_s"] for i in ids), 1)} for arm in ARMS.values()}}
    # ML decision-level facts on the starving windows (playing, k >= 4)
    D = [x for i in starving for x in rep[i] if x["playing"] and x["k"] >= 4]
    def frac(c):
        return round(sum(1 for x in D if c(x)) / max(1, len(D)), 3)
    out["ml_decisions_starving"] = {
        "n": len(D),
        "share_rung0": frac(lambda x: x["replay"] == 0),
        "share_rung12": frac(lambda x: x["replay"] in (1, 2)),
        "share_rung>=1_and_q20<rung1(365)": frac(lambda x: x["replay"] >= 1 and x["q20"] < LADDER[1]),
        "share_rung>=1_and_q20<bitrate(rung)": frac(lambda x: x["replay"] >= 1 and x["q20"] < LADDER[x["replay"]]),
        "share_rung>=1_and_q05<bitrate(rung)": frac(lambda x: x["replay"] >= 1 and x["q05"] < LADDER[x["replay"]]),
        "share_rung>=1_and_buf<4": frac(lambda x: x["replay"] >= 1 and x["buf"] < 4),
        "share_rung>=1_and_buf<4_and_q20<bitrate(rung)": frac(lambda x: x["replay"] >= 1 and x["buf"] < 4 and x["q20"] < LADDER[x["replay"]]),
        "median_buf": round(st.median(x["buf"] for x in D), 2) if D else None,
        "median_q20_over_bitrate_when_rung>=1": round(st.median(x["q20"] / LADDER[x["replay"]] for x in D if x["replay"] >= 1), 3) if D else None,
        "median_own_thr_over_q20_rung>=1_buf<4": round(st.median(x["own_thr"] / x["q20"] for x in D if x["replay"] >= 1 and x["buf"] < 4 and x["own_thr"]), 3) if D else None,
        "share_own_thr_below_q20_rung>=1_buf<4": round(sum(x["own_thr"] < x["q20"] for x in D if x["replay"] >= 1 and x["buf"] < 4 and x["own_thr"]) / max(1, sum(1 for x in D if x["replay"] >= 1 and x["buf"] < 4 and x["own_thr"])), 3) if D else None,
        "median_value_gap_chosen_minus_rung0": round(st.median(x["comb"][x["replay"]] - x["comb"][0] for x in D if x["replay"] >= 1), 2) if D else None,
    }
    # stall-preceding decisions: the decision that requested the awaited segment of every ML cause-f stall
    pre = []
    for i in starving:
        byk = {x["k"]: x for x in rep[i]}
        for s in W[i]["ML"]["stalls"]:
            if s.get("f_other", 0) > 0 and s["awaited_idx"] in byk:
                x = byk[s["awaited_idx"]]; pre.append({"i": i, "k": x["k"], "rung": x["replay"], "buf": x["buf"], "q05": x["q05"], "q20": x["q20"], "q50": x["q50"], "last_thr": x["last_thr"], "f_s": s["f_other"]})
    out["ml_decisions_before_f_stalls"] = {
        "n": len(pre), "f_s": round(sum(p["f_s"] for p in pre), 1),
        "by_rung": {r: {"n": sum(p["rung"] == r for p in pre), "f_s": round(sum(p["f_s"] for p in pre if p["rung"] == r), 1)} for r in range(3)},
        "share_buf<4": round(sum(p["buf"] < 4 for p in pre) / max(1, len(pre)), 3),
        "median_buf": round(st.median(p["buf"] for p in pre), 2) if pre else None,
        "share_q20<bitrate(rung)_rung>=1": round(sum(p["rung"] >= 1 and p["q20"] < LADDER[p["rung"]] for p in pre) / max(1, len(pre)), 3),
        "f_s_rung>=1_and_q20<bitrate*(1.0)": round(sum(p["f_s"] for p in pre if p["rung"] >= 1 and p["q20"] < LADDER[p["rung"]]), 1),
        "examples": pre[:25],
    }
    out["top_windows"] = {i: {"half": half.get(i), **{arm: {k: v for k, v in W[i][arm].items() if k != "stalls"} for arm in ARMS.values()}} for i in top}
    out["top_ml_decisions"] = {i: rep[i] for i in top[:4] if i in rep}
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "CHARACTERISE.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k not in ("top_windows", "top_ml_decisions", "starving_ids")}, indent=1)[:6000])
    for i in top:
        t = out["top_windows"][i]
        print(i, t["half"], {arm: (t[arm]["stall_s"], t[arm]["f_s"], t[arm]["rungs"][4:40], t[arm]["buf_med_k4"], t[arm]["thr_med_kbps"]) for arm in ARMS.values()})


if __name__ == "__main__":
    main()
