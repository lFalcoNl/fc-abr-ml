"""D1 addendum: dash.js fastSwitch replacement downloads (same index downloaded again, earlier download completed) -> results/d1_redownload.json."""
import gzip, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"
ARMS = ["dashjs_throughput", "dashjs_bola", "robustmpc", "fugu", "ml"]
SLOW = set(json.loads(Path(sys.argv[1]).read_text()))      # precheck240_slow.json (W1 fcbc69f7 realdash14/lists)
rows = [json.loads(l) for l in gzip.open(OUT / "d1_rows.jsonl.gz", "rt")]
sess = defaultdict(list)
for r in rows:
    sess[(r["ds"], r["i"], r["arm"])].append(r)
# slow/normal: precheck by W1's list; elsewhere by session trace-rate (median sim rate of the window's requests < 3 Mbit/s => slow)
def med_rate(ss):
    return float(np.median([r["bytes"] * 8 / 1000 / max(r["sim"] - r["rtt"], 1e-3) / 1000 for r in ss]))
win_rate = defaultdict(list)
for (ds, i, a), ss in sess.items():
    win_rate[(ds, i)].append(med_rate(ss))
def cls(ds, i):
    if ds == "precheck":
        return "slow" if i in SLOW else "normal"
    return "slow" if np.median(win_rate[(ds, i)]) < 3.0 else "normal"
res = {"definition": "redownload = 2nd+ completed request of an index (dash.js fastSwitch); slow = precheck: W1 precheck240_slow list; other sets: median trace rate of the window < 3 Mbit/s"}
per = defaultdict(list)
for (ds, i, a), ss in sess.items():
    c = cls(ds, i)
    rd = [r for r in ss if r["redownload"]]
    tb = sum(r["bytes"] for r in ss); tt = sum(r["fetch"] for r in ss)
    per[(c, a)].append({"n_req": len(ss), "n_redl": len(rd), "redl_bytes": sum(r["bytes"] for r in rd), "bytes": tb,
                        "redl_time": sum(r["fetch"] for r in rd), "time": tt,
                        "span": max(r["t0"] + r["fetch"] for r in ss) - min(r["t0"] for r in ss)})
def agg(L, key=None):
    return {"sessions": len(L), "redl_per_session": round(float(np.mean([x["n_redl"] for x in L])), 2),
            "redl_share_of_requests": round(sum(x["n_redl"] for x in L) / sum(x["n_req"] for x in L), 3),
            "redl_byte_share": round(sum(x["redl_bytes"] for x in L) / sum(x["bytes"] for x in L), 3),
            "redl_MB_per_session": round(float(np.mean([x["redl_bytes"] for x in L])) / 1e6, 2),
            "redl_download_s_per_session": round(float(np.mean([x["redl_time"] for x in L])), 1),
            "redl_time_share_of_download_time": round(sum(x["redl_time"] for x in L) / sum(x["time"] for x in L), 3),
            "redl_time_share_of_session_span": round(sum(x["redl_time"] for x in L) / sum(x["span"] for x in L), 3)}
res["per_session_by_class_arm"] = {c: {a: agg(per[(c, a)]) for a in ARMS if per[(c, a)]} for c in ("slow", "normal")}
pp = defaultdict(list)
for (ds, i, a), ss in sess.items():
    if ds == "precheck":
        rd = [r for r in ss if r["redownload"]]
        pp[(cls(ds, i), a)].append({"n_req": len(ss), "n_redl": len(rd), "redl_bytes": sum(r["bytes"] for r in rd), "bytes": sum(r["bytes"] for r in ss),
                                    "redl_time": sum(r["fetch"] for r in rd), "time": sum(r["fetch"] for r in ss),
                                    "span": max(r["t0"] + r["fetch"] for r in ss) - min(r["t0"] for r in ss)})
res["per_session_by_class_arm_precheck_only"] = {c: {a: agg(pp[(c, a)]) for a in ARMS if pp[(c, a)]} for c in ("slow", "normal")}
# browser/sim fetch ratio: redownloads vs new segments, per arm
def ratio(sel):
    f = np.array([r["fetch"] for r in sel]); s = np.array([r["sim"] for r in sel])
    return {"n": len(sel), "med_ratio": round(float(np.median(f / s)), 3), "sum_ratio": round(float(f.sum() / s.sum()), 3), "p90": round(float(np.percentile(f / s, 90)), 2)} if len(sel) else {"n": 0}
new = [r for r in rows if not r["redownload"] and not r["post_abandon"]]
rd = [r for r in rows if r["redownload"]]
res["fetch_ratio_new_vs_redl"] = {a: {"new": ratio([r for r in new if r["arm"] == a]), "redl": ratio([r for r in rd if r["arm"] == a])} for a in ARMS}
# competition: new-segment request issued right after a redownload (prev request in the session was a redl, ended <0.3 s before)
comp = defaultdict(list)
for ss in sess.values():
    for p, r in zip(ss[:-1], ss[1:]):
        if r["redownload"] or r["post_abandon"]:
            continue
        r["_after_redl"] = bool(p["redownload"])
        r["_prev_redl_s"] = p["fetch"] if p["redownload"] else 0.0
for sel_name, sel in [("all", lambda r: True), ("buf_req<4", lambda r: r["buf_req"] is not None and r["buf_req"] < 4), ("stall_in", lambda r: r["stall_in"])]:
    out = {}
    for a in ARMS:
        x = [r for r in new if r["arm"] == a and "_after_redl" in r and sel(r)]
        out[a] = {"n_new_requests": len(x), "frac_issued_right_after_a_redownload": round(float(np.mean([r["_after_redl"] for r in x])), 3) if x else None,
                  "ratio_after_redl": ratio([r for r in x if r["_after_redl"]]), "ratio_not_after_redl": ratio([r for r in x if not r["_after_redl"]])}
    comp[sel_name] = out
res["new_requests_after_redl"] = comp
# stall relevance: requests in progress when a stall begins, and redl time/bytes while buffer < 4 s
st = {}
for a in ARMS:
    sr = [r for r in rows if r["arm"] == a and r["stall_in"]]
    lb = [r for r in rows if r["arm"] == a and r["buf_req"] is not None and r["buf_req"] < 4]
    st[a] = {"stall_in_progress_requests": len(sr), "stall_in_progress_of_which_redownload": sum(r["redownload"] for r in sr),
             "low_buffer_requests(<4s)": len(lb), "low_buffer_of_which_redownload": sum(r["redownload"] for r in lb),
             "redl_share_of_low_buffer_download_time": round(sum(r["fetch"] for r in lb if r["redownload"]) / max(1e-9, sum(r["fetch"] for r in lb)), 3),
             "redl_share_of_low_buffer_bytes": round(sum(r["bytes"] for r in lb if r["redownload"]) / max(1, sum(r["bytes"] for r in lb)), 3)}
res["stall_relevance"] = st
# cumulative-time view: for each stall-in-progress request, share of the previous 10 s of the session's download time spent on redl
sh = defaultdict(list)
for ss in sess.values():
    for r in ss:
        if r["stall_in"]:
            w = [x for x in ss if r["t0"] - 10 <= x["t0"] <= r["t0"]]
            tot = sum(x["fetch"] for x in w)
            if tot > 0:
                sh[r["arm"]].append(sum(x["fetch"] for x in w if x["redownload"]) / tot)
res["redl_share_of_download_time_in_10s_before_stall"] = {a: {"n": len(v), "mean": round(float(np.mean(v)), 3)} for a, v in sh.items()}
(OUT / "d1_redownload.json").write_text(json.dumps(res, indent=1))
print(json.dumps(res["per_session_by_class_arm"], indent=1)[:3500])
