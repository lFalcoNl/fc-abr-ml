#!/usr/bin/env python3
"""D1 (LEDGER main 4c9d1559): browser (W1 dash.js harness, mahimahi) per-segment download time vs sim14's physics.  Development data only.

    python3 -I d1_fetch.py extract     # -> results/d1_rows.jsonl.gz   (one row per completed video request, browser + sim fetch)
    python3 -I d1_fetch.py analyze     # -> results/d1_analysis.json + D1_REPORT.md numbers (tables), model fits

Time alignment: the player waits until START_AT (= trace second 0, mm-link clock minus WARMUP_S) and logs play_request right after.
Event time t is performance.now() ms; segment_loaded.t_request_ms = requestStartDate - timeOrigin.  So the trace time of a
request = (t_request_ms - t_play_request_ms)/1000 (+ OFFSET, the few-ms timer slop and mm-link start-up, scanned in `extract`).
sim = abr.eval.abandon._deliver(win, t0, kbit, rtt_s, wrap=True): what simulator.player_step/fetch_a1 (and physics5.penalized) use for a
non-abandoned fetch, with rtt_s = the window sample's rtt at the request time (sample.rtt_ms).  A variant with the browser link's
fixed RTT (2 x median/2 ms) is also stored.
"""
from __future__ import annotations

import datetime as dt
import glob
import gzip
import json
import math
import statistics
import sys
import zlib
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"
MAIN = Path("/home/user/fc-abr")
for p in (str(MAIN / "abr_v2" / "src"), str(MAIN / "pipeline"), str(MAIN / "third_party" / "itu_p1203")):
    if p not in sys.path:
        sys.path.insert(0, p)
W1 = Path("/tmp/claude-0/-home-user-fc-abr-ml/a1815ec3-fc5d-5747-befd-8fd7bfd692ca/scratchpad/w1/realdash14/results")
SETS = [("pilot_rp13", "rp13", "pilot", "pilot_rp13_*.jsonl"), ("pilot_rp9", "rp9", "pilot", "pilot_rp9_*.jsonl"),
        ("parity40", "rp13", "parity40", "parity40_*.jsonl"), ("precheck", "rp13", "precheck", "precheck_?*.jsonl")]
SEG_S = 2.0


def iter_windows(path: Path, stats: dict):
    """Concatenated-gzip JSON lines with torn members: resync at the next gzip header (score_rows.iter_windows, copied)."""
    data = path.read_bytes()
    pos = 0
    while pos < len(data):
        d = zlib.decompressobj(31)
        out, ok = b"", False
        try:
            for c in range(pos, len(data), 4096):
                out += d.decompress(data[c:c + 4096])
                if d.eof:
                    ok = True
                    break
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
                    stats["dropped_lines"] += 1
        if ok:
            pos = min(len(data), c + 4096) - len(d.unused_data)
            continue
        stats["damaged_members"] += 1
        nxt = data.find(b"\x1f\x8b\x08", pos + 1)
        pos = nxt if nxt > 0 else len(data)


def load_windows(week: str, idx: list[int]) -> dict[int, object]:
    import puffer6
    if week == "rp9":
        import gate_rp9 as g
        puffer6.FIRST_DAY["rp9"], puffer6.KEEP6["rp9"] = g.first_day(), g.WINDOWS
    else:
        puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    return dict(zip(idx, puffer6.load(week, idx), strict=True))


def session_rows(win, L, offset: float, ds: str, split: str, i: int, arm: str):
    from abr.eval.abandon import _deliver
    ev, ex = L["events"], L["extra"]
    reqs = ex["requests"]
    seg = [e for e in ev if e["type"] == "segment_loaded"]
    if len(seg) != len(reqs) or not seg:
        return None, "len_mismatch"
    pr = next((e["t"] for e in ev if e["type"] == "play_request"), None)
    if pr is None or any(e.get("t_request_ms") is None for e in seg):
        return None, "no_time"
    origin = reqs[0]["start"] - seg[0]["t_request_ms"]        # epoch ms of performance.timeOrigin
    link_rtt = 2.0 * L["link"]["delay_ms"] / 1000.0
    ff = next((e["t"] for e in ev if e["type"] == "first_frame"), None)
    # stall starts: 'waiting' after first frame with buffer < 1 s (buffer from the closest request completion before it)
    stalls = [e["t"] for e in ev if e["type"] == "waiting" and ff is not None and e["t"] > ff]
    aband = ex.get("abandons", [])
    n = len(win.samples)
    srv = L.get("server", [])
    rows, prev_end, seen = [], None, set()
    for k, (r, s) in enumerate(zip(reqs, seg)):
        t_start_ms = s["t_request_ms"]
        t_end_ms = r["end"] - origin
        tr0 = (t_start_ms - pr) / 1000.0 + offset
        size_kbit = r["bytes"] * 8 / 1000.0
        samp = win.samples[int(max(0, tr0) / win.tick_s) % n]
        rtt_s = samp.rtt_ms / 1000.0
        e1, _, cap1 = _deliver(win, tr0, size_kbit, rtt_s, True)
        e2, _, _ = _deliver(win, tr0, size_kbit, link_rtt, True)
        e0, _, _ = _deliver(win, tr0, size_kbit, 0.0, True)
        fetch = (r["end"] - r["start"]) / 1000.0
        ttfb = (r["first_byte"] - r["start"]) / 1000.0
        bc = r["buffer_s"]
        gap = None if prev_end is None else max(0.0, (t_start_ms - prev_end) / 1000.0)
        # buffer at request: completion-time buffer excludes the segment itself and has drained by the fetch time
        buf_req = (bc + fetch) if (bc is not None and bc > 0.05) else None
        stall_in = any(t_start_ms <= t <= t_end_ms + 50 for t in stalls)
        post_ab = any(prev_end is not None and prev_end <= a["t"] <= t_start_ms + 5 and a.get("index") == r["index"] for a in aband)
        redl = r["index"] in seen
        seen.add(r["index"])
        # server record: same segment index, arrival closest to start
        sv = None
        best = 1e9
        for q in srv:
            if q.get("seg") == r["index"] and q.get("bytes") == r["bytes"]:
                dd = abs(q["arrival"] * 1000 - r["start"])
                if dd < best:
                    best, sv = dd, q
        tcp = (sv or {}).get("tcp") or {}
        if best > 2000:
            tcp = {}
        rows.append({"ds": ds, "split": split, "i": i, "arm": arm, "k": k, "index": r["index"], "rung": r["rung"], "bytes": r["bytes"],
                     "t0": round(tr0, 3), "fetch": fetch, "ttfb": ttfb, "sim": e1 - tr0, "sim_link": e2 - tr0, "sim_nortt": e0 - tr0,
                     "rtt": rtt_s, "link_rtt": link_rtt, "capped": cap1, "gap": gap, "buf_c": bc, "buf_req": buf_req, "stall_in": stall_in,
                     "post_abandon": post_ab, "redownload": redl,
                     "cwnd": tcp.get("cwnd"), "inflight": tcp.get("in_flight"), "min_rtt_us": tcp.get("min_rtt_us"),
                     "tcp_rate": tcp.get("delivery_rate_Bps")})
        prev_end = max(prev_end, t_end_ms) if prev_end is not None else t_end_ms
    return rows, None


def extract(offsets=(-0.075,)) -> None:
    OUT.mkdir(exist_ok=True)
    out = gzip.open(OUT / "d1_rows.jsonl.gz", "wt")
    summ = {"sets": {}, "skipped": defaultdict(int), "damaged": {}}
    for tag, week, split, pat in SETS:
        names, files = {}, sorted(f for f in glob.glob(str(W1 / split / pat)) if "scored" not in f and "logs" not in f)
        for f in files:
            for line in open(f):
                r = json.loads(line)
                names[r["i"]] = r["name"]
        wins = load_windows(week, sorted(names))
        bad = [i for i in names if wins[i].name != names[i]]
        assert not bad, f"window names differ for {tag}: {bad[:5]}"
        stats = {"damaged_members": 0, "dropped_lines": 0}
        nw = nreq = 0
        seen_i = set()
        for f in files:
            for w in iter_windows(Path(f + ".logs.jsonl.gz"), stats):
                i = w["i"]
                if i in seen_i or i not in wins:
                    continue
                seen_i.add(i)
                nw += 1
                for arm, L in w["logs"].items():
                    rows, err = session_rows(wins[i], L, offsets[0], tag, split, i, arm)
                    if err:
                        summ["skipped"][err] += 1
                        continue
                    for r in rows:
                        out.write(json.dumps(r) + "\n")
                    nreq += len(rows)
        summ["sets"][tag] = {"windows_rows": len(names), "windows_with_logs": nw, "requests": nreq, **stats}
        print(tag, summ["sets"][tag], flush=True)
    out.close()
    summ["skipped"] = dict(summ["skipped"])
    (OUT / "d1_extract_summary.json").write_text(json.dumps(summ, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "extract"
    if cmd == "extract":
        extract()
    else:
        sys.path.insert(0, str(HERE))
        import d1_analyze
        d1_analyze.main()
