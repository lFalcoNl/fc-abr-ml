#!/usr/bin/env python3
"""R19n vs R15 on the smoke windows (descriptive; no test, no claim).

    python3 realdash14/r19n_compare.py SCORED.jsonl GROUPS.json CHECKLOG_DIR OUT_PREFIX
SCORED.jsonl: score_rows.py output of the run with slots ml (R19n) and ml_r15. The k=2 trigger flag is read by replaying the recorded /decide calls of every ml session
through a fresh R19n session (decider14.make_session; same env as the run) and reading the controller's flag and capacity read after decision k=2; the replayed rungs
are compared with the recorded ones (they must agree)."""
import collections, json, statistics as st, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decider14 as D  # noqa: E402

scored, groups, chk, out = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3]), sys.argv[4]
gid = {i: g for g in ("abandon_slow", "other_slow", "normal") for i in groups[g]}
rows = {}
for l in scored.read_text().splitlines():
    r = json.loads(l); rows[r["i"]] = r
# replay
sessions = collections.defaultdict(list)
for f in sorted(chk.glob("decisions_*.jsonl")):
    for l in f.read_text().splitlines():
        r = json.loads(l); sessions[r["sid"]].append(r)
flag, cap, mismatch = {}, {}, []
for sid, calls in sessions.items():
    if not sid.endswith("-ml"):
        continue
    i = int(sid[1:].split("-")[0])
    ms = D.make_session(calls[0]["policy"], sid)
    n = 0
    for c in sorted(calls, key=lambda x: x["t"]):
        body = {k: v for k, v in c.items() if k in ("path", "buffer_s", "playing", "last", "sec", "got_kbit", "ttfb_s")}
        rep = D.answer(ms, body)
        if c["path"] == "/decide":
            n += 1
            if rep["rung"] != c["rung"]:
                mismatch.append((i, n, c["rung"], rep["rung"]))
            if n == 2:                                           # decision k=2 (the second /decide call: dash.js never asks for k=0)
                flag[i] = bool(getattr(ms.policy, "_cp_fast", None)); cap[i] = getattr(ms.policy, "cap_read", None)
res = {"replay_rung_mismatches": mismatch[:10], "n_replayed": len(flag), "trigger_k2": {}, "metrics": {}}
for g in ("all", "abandon_slow", "other_slow", "normal"):
    ids = [i for i in flag if g == "all" or gid[i] == g]
    res["trigger_k2"][g] = f"{sum(flag[i] for i in ids)}/{len(ids)}"
KEYS = ("startup_time_s", "stall_count", "stall_duration_s", "vmaf_mean", "delivered_bitrate_kbps")
for g in ("all", "abandon_slow", "other_slow", "normal"):
    ids = [i for i in rows if (g == "all" or gid.get(i) == g) and "ml" in rows[i]["arms"] and "ml_r15" in rows[i]["arms"]]
    d = {"n": len(ids)}
    for k in KEYS:
        a = [rows[i]["arms"]["ml"][k] for i in ids]; b = [rows[i]["arms"]["ml_r15"][k] for i in ids]
        if a:
            d[k] = {"r19n_mean": round(st.fmean(a), 4), "r15_mean": round(st.fmean(b), 4), "diff_mean": round(st.fmean(x - y for x, y in zip(a, b)), 4),
                    "r19n_median": round(st.median(a), 4), "r15_median": round(st.median(b), 4)}
    trig = [i for i in ids if flag.get(i)]
    d["windows_with_trigger"] = len(trig)
    if trig:
        d["diff_mean_vmaf_trigger_windows"] = round(st.fmean(rows[i]["arms"]["ml"]["vmaf_mean"] - rows[i]["arms"]["ml_r15"]["vmaf_mean"] for i in trig), 4)
        d["diff_mean_bitrate_trigger_windows"] = round(st.fmean(rows[i]["arms"]["ml"]["delivered_bitrate_kbps"] - rows[i]["arms"]["ml_r15"]["delivered_bitrate_kbps"] for i in trig), 2)
    res["metrics"][g] = d
res["flag_by_window"] = {str(i): {"group": gid.get(i), "flag": flag[i], "cap_read_over_top": cap[i]} for i in sorted(flag)}
Path(out + ".json").write_text(json.dumps(res, indent=1) + "\n")
L = ["# R19n vs R15 in the browser, same 40 windows (descriptive, no test)", "", f"k=2 trigger firing (replayed from the recorded calls; replay rung mismatches: {len(mismatch)}), simulator reference 12/40 (normal 12/15): " + "; ".join(f"{g} {v}" for g, v in res["trigger_k2"].items()), ""]
for g, d in res["metrics"].items():
    L += [f"## {g} (n={d['n']}, trigger windows {d['windows_with_trigger']})", "", "| metric | R19n mean | R15 mean | diff mean | R19n median | R15 median |", "|---|---|---|---|---|---|"]
    L += [f"| {k} | {d[k]['r19n_mean']} | {d[k]['r15_mean']} | {d[k]['diff_mean']} | {d[k]['r19n_median']} | {d[k]['r15_median']} |" for k in KEYS if k in d]
    if "diff_mean_vmaf_trigger_windows" in d:
        L.append(f"\nIn the trigger windows: mean VMAF diff {d['diff_mean_vmaf_trigger_windows']}, mean delivered-bitrate diff {d['diff_mean_bitrate_trigger_windows']} kbps.")
    L.append("")
Path(out + ".md").write_text("\n".join(L) + "\n")
print("\n".join(L))
