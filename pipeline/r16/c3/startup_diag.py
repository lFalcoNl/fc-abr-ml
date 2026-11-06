#!/usr/bin/env python3
"""R16-C3 startup diagnosis on BURNED calib300 browser logs (claude/r14-w1-calib-*, dff65713), slow windows only.
    python pipeline/r16/c3/startup_diag.py --logs DIR_WITH_calib_*.logs.jsonl.gz --slow slow_ids.json --out pipeline/r16/c3/results
Per arm (ml, dashjs_throughput, dashjs_bola): first rungs (first download of index 0-3 and the copy that was played),
time to first frame (first_frame - play_request), seg0-loaded -> first_frame gap, seg0-loaded -> seg1-request gap,
k=1 /decide latency (ML), stalls whose awaited segment is index 0-3 (same rule as realdash14/stall_diag.py: media < 4 D),
and how much of those startup stall seconds the k=1 latency can explain."""
import argparse, collections, json, statistics as st, sys, zlib
from pathlib import Path
ARMS = ("ml", "dashjs_throughput", "dashjs_bola")
OFF = {"rp13": 0, "rp9": 100000}


def iter_windows(path):
    """Window records of a concatenated-gzip JSON-lines log (same reader as claude/r14-w1 realdash14/score_rows.py:iter_windows)."""
    data = Path(path).read_bytes(); pos = 0
    while pos < len(data):
        d = zlib.decompressobj(31); out, ok = b"", False
        try:
            for c in range(pos, len(data), 4096):
                out += d.decompress(data[c:c + 4096])
                if d.eof:
                    ok = True; break
        except zlib.error:
            pass
        lines = out.split(b"\n")
        if not ok:
            lines = lines[:-1]
        for line in lines:
            if line.strip():
                try:
                    yield json.loads(line)
                except ValueError:
                    pass
        if ok:
            pos = min(len(data), c + 4096) - len(d.unused_data); continue
        nxt = data.find(b"\x1f\x8b\x08", pos + 1); pos = nxt if nxt > 0 else len(data)


def stalls_of(ev):
    ff = next(e["t"] for e in ev if e["type"] == "first_frame")
    out, w = [], None
    for e in ev:
        if e["type"] == "waiting" and w is None and e["t"] > ff:
            w = e
        elif e["type"] == "playing" and w is not None:
            out.append((w, e["t"])); w = None
    end = next(e["t"] for e in ev if e["type"] == "session_end")
    if w is not None:
        out.append((w, end))
    return out


def one(L):
    ev = L["events"]
    pr = next(e["t"] for e in ev if e["type"] == "play_request")
    ff = next(e["t"] for e in ev if e["type"] == "first_frame")
    copies = collections.defaultdict(list)
    for e in ev:
        if e["type"] == "segment_loaded":
            copies[int(e["index"])].append(e)
    D = copies[0][0]["media_duration_s"]
    s0 = min(c["t"] for c in copies[0])
    req1 = min((c["t_request_ms"] for c in copies.get(1, []) if c.get("t_request_ms") is not None), default=None)
    first = [sorted(copies[i], key=lambda c: c["t"])[0]["rung"] if i in copies else None for i in range(4)]
    played = [sorted(copies[i], key=lambda c: c["t"])[-1]["rung"] if i in copies else None for i in range(4)]
    dec = {d["k"]: d for d in (L.get("extra") or {}).get("decisions", [])}
    k1 = dec.get(1, {}).get("ms")
    st_rows = []
    for w, p in stalls_of(ev):
        m, buf = w.get("media_time_s", 0.0), w.get("buffer_s") or 0.1
        if m < 4 * D:
            st_rows.append({"t0": w["t"], "dur": (p - w["t"]) / 1000.0, "idx": int(round((m + buf) / D))})
    nrep = sum(len(copies[i]) - 1 for i in range(4) if i in copies)
    return {"ttff": (ff - pr) / 1000.0, "s0_to_ff": (ff - s0) / 1000.0, "s0_to_req1": None if req1 is None else (req1 - s0) / 1000.0,
            "first": first, "played": played, "k1_ms": k1, "startup_stalls": st_rows, "startup_replacements": nrep}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--logs", required=True); ap.add_argument("--slow", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    slow = set(json.loads(Path(a.slow).read_text()))
    W = collections.defaultdict(dict)
    for f in sorted(Path(a.logs).glob("*.logs.jsonl.gz")):
        tag = next(t for t in OFF if t in f.name)
        for win in iter_windows(f):
            i = win["i"] + OFF[tag]
            if i in slow:
                for s in ARMS:
                    if s in win["logs"]:
                        W[i][s] = one(win["logs"][s])
    full = sorted(i for i in W if all(s in W[i] for s in ARMS))
    med = lambda v: round(st.median(v), 3)
    mean = lambda v: round(sum(v) / len(v), 3)
    out = {"n_slow_windows_complete": len(full), "arms": {}}
    for s in ARMS:
        R = [W[i][s] for i in full]
        sts = [x for r in R for x in r["startup_stalls"]]
        o = {"ttff_s": {"median": med([r["ttff"] for r in R]), "mean": mean([r["ttff"] for r in R])},
             "seg0_to_first_frame_s": {"median": med([r["s0_to_ff"] for r in R]), "mean": mean([r["s0_to_ff"] for r in R])},
             "seg0_to_seg1_request_s": {"median": med([r["s0_to_req1"] for r in R if r["s0_to_req1"] is not None]), "mean": mean([r["s0_to_req1"] for r in R if r["s0_to_req1"] is not None])},
             "first_rung_mean_idx0_3": [mean([r["first"][k] for r in R if r["first"][k] is not None]) for k in range(4)],
             "played_rung_mean_idx0_3": [mean([r["played"][k] for r in R if r["played"][k] is not None]) for k in range(4)],
             "startup_stalls": {"count": len(sts), "seconds": round(sum(x["dur"] for x in sts), 2), "windows_with": sum(1 for r in R if r["startup_stalls"]),
                                "by_awaited_idx": dict(collections.Counter(x["idx"] for x in sts))},
             "startup_replacements_per_window": mean([r["startup_replacements"] for r in R])}
        if s == "ml":
            k1 = [r["k1_ms"] for r in R if r["k1_ms"] is not None]
            o["k1_decide_ms"] = {"median": med(k1), "mean": mean(k1), "p90": round(sorted(k1)[int(.9 * len(k1))], 1), "n": len(k1)}
            # Is first_frame blocked by the k=1 decide?  corr of (seg0->ff) with k1 ms
            xs = [(r["k1_ms"] / 1000.0, r["s0_to_ff"], r["s0_to_req1"]) for r in R if r["k1_ms"] is not None and r["s0_to_req1"] is not None]
            o["share_ff_after_k1_decide"] = mean([1.0 if b >= a - 0.05 else 0.0 for a, b, c in xs])
            o["mean_ff_minus_req1_s"] = mean([b - c for a, b, c in xs])
            # first-decision latency: sessions whose k=1 /decide took > 100 ms (cold decider). dash.js holds first_frame AND the
            # segment-1 request until the decide returns, so the delay shifts playback and download together: it adds TTFF, it cannot starve the buffer.
            slow1 = [r for r in R if r["k1_ms"] is not None and r["k1_ms"] > 100]
            o["k1_over_100ms"] = {"sessions": len(slow1), "startup_stall_s": round(sum(x["dur"] for r in slow1 for x in r["startup_stalls"]), 2),
                                  "mean_k1_ms": mean([r["k1_ms"] for r in slow1]) if slow1 else None,
                                  "mean_seg0_to_ff_s": mean([r["s0_to_ff"] for r in slow1]) if slow1 else None,
                                  "pooled_ttff_cost_s_per_window": round(sum(max(0.0, r["s0_to_ff"] - 0.03) for r in slow1) / len(R), 4)}
        out["arms"][s] = o
    # paired startup-stall seconds per window ML - Thr / ML - BOLA
    for b in ("dashjs_throughput", "dashjs_bola"):
        d = [sum(x["dur"] for x in W[i]["ml"]["startup_stalls"]) - sum(x["dur"] for x in W[i][b]["startup_stalls"]) for i in full]
        sd = st.pstdev(d); out[f"paired_startup_stall_s_ml_minus_{b}"] = {"mean": round(sum(d) / len(d), 4), "z": round((sum(d) / len(d)) / (sd / len(d) ** .5), 2) if sd else None}
    # ML windows with startup stalls: list
    out["ml_startup_stall_windows"] = {str(i): {"stalls": W[i]["ml"]["startup_stalls"], "first": W[i]["ml"]["first"], "k1_ms": W[i]["ml"]["k1_ms"],
                                                  "thr_s": round(sum(x["dur"] for x in W[i]["dashjs_throughput"]["startup_stalls"]), 2), "thr_first": W[i]["dashjs_throughput"]["first"],
                                                  "bola_s": round(sum(x["dur"] for x in W[i]["dashjs_bola"]["startup_stalls"]), 2), "bola_first": W[i]["dashjs_bola"]["first"]}
                                       for i in full if W[i]["ml"]["startup_stalls"]}
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "startup_diag.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k != "ml_startup_stall_windows"}, indent=1))


if __name__ == "__main__":
    main()
