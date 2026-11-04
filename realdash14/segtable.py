#!/usr/bin/env python3
"""Merged per-download and per-stall tables over the burned browser runs (pilot, parity40, precheck) for W3's diagnosis.
    python realdash14/segtable.py  -> results/segtable/{downloads,stalls,abandons}.csv.gz
downloads: one row per segment download (re-downloads included, flagged by `final`=1 for the last download of an index)."""
import csv, glob, gzip, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from score_rows import iter_windows

R = Path(__file__).parent / "results"
runs = sorted(glob.glob(str(R / "pilot/pilot_*.jsonl")) + glob.glob(str(R / "parity40/parity40_*.jsonl")) + glob.glob(str(R / "precheck/precheck_[0-9]*.jsonl")))
runs = [r for r in runs if not r.endswith(".scored.jsonl") and not r.endswith(".logs.jsonl.gz")]
out = R / "segtable"
D = csv.writer(gzip.open(out / "downloads.csv.gz", "wt"))
S = csv.writer(gzip.open(out / "stalls.csv.gz", "wt"))
A = csv.writer(gzip.open(out / "abandons.csv.gz", "wt"))
D.writerow("run window arm index rung req_t_ms first_byte_t_ms finish_t_ms bytes buffer_s_at_request idle_gap_ms final".split())
S.writerow("run window arm start_t_ms duration_ms buffer_s_before hiccup_buf_gt_1s".split())
A.writerow("run window arm index k from_rung to_rung elapsed_s got_kbit kind source".split())
nw = 0
for run in runs:
    name = Path(run).name.replace(".jsonl", "")
    p = Path(run + ".logs.jsonl.gz")
    if not p.exists():
        continue
    for w in iter_windows(p):
        nw += 1
        for arm, L in w["logs"].items():
            ev = L["events"]
            segs = [e for e in ev if e["type"] == "segment_loaded"]
            reqs = (L.get("extra") or {}).get("requests") or []
            last = {}
            for e in segs:
                last[e["index"]] = e["t"]
            prev_end = None
            for n, e in enumerate(segs):
                rq = reqs[n] if len(reqs) == len(segs) else {}
                t0 = e.get("t_request_ms")
                fb = (t0 + rq["first_byte"] - rq["start"]) if rq and t0 is not None else ""
                gap = round(t0 - prev_end, 1) if (t0 is not None and prev_end is not None) else ""
                D.writerow([name, w["i"], arm, e["index"], e["rung"], t0, fb, e["t"], e["bytes"], e.get("buffer_s"), gap, int(last[e["index"]] == e["t"])])
                prev_end = e["t"]
            # stalls: native waiting -> playing
            wait = None; bufb = None
            for e in ev:
                if e["type"] == "segment_loaded":
                    bufb = e.get("buffer_s")
                elif e["type"] == "waiting" and wait is None:
                    wait = e; wb = e.get("buffer_s", bufb)
                elif e["type"] == "playing" and wait is not None:
                    S.writerow([name, w["i"], arm, wait["t"], round(e["t"] - wait["t"], 1), wb, int(wb is not None and wb > 1)])
                    wait = None
            x = L.get("extra") or {}
            for a in x.get("abandons") or []:
                A.writerow([name, w["i"], arm, a.get("index"), a.get("k"), a.get("from_rung"), a.get("to_rung"), a.get("elapsed_s"), a.get("got_kbit"), "abandon", "extra.abandons"])
            for c in x.get("ml_checks") or []:
                A.writerow([name, w["i"], arm, c.get("index"), c.get("k"), "", c.get("rung") if c.get("abandon") else "", c.get("elapsed_s"), c.get("got_kbit"),
                            "fire" if c.get("abandon") else "check", "extra.ml_checks"])
print(len(runs), "runs", nw, "windows ->", out)
