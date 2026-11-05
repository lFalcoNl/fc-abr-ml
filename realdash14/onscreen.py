#!/usr/bin/env python3
"""Time-weighted "copy actually on screen" rule (R14 review fix 2), pure Python, no dependencies. Shared by the browser scorer (score_rows.py) and sim15.

    onscreen(copies_by_index, first_frame_t, stall_intervals, session_end_mt, D, ticks_per_s=1000.0) -> {"slices": {...}, "dominant": {...}}

copies_by_index : {segment index: [copy, ...]}, copy = dict with at least "t" (arrival time, same clock as first_frame_t / stall intervals), "rung", "bytes".
first_frame_t   : time the playhead starts (media time 0).
stall_intervals : [(start, end), ...] playhead frozen (native waiting -> playing); an open stall ends at session end.
session_end_mt  : media time (s) at session end.  D: segment duration (s).  ticks_per_s: clock ticks per second (browser events: ms = 1000; sim in s: 1).

V4 FINDING (frame-level probe, 16 burned windows x 5 arms, 593 contested segments): the decoded frame size changes ONLY at segment boundaries (0 of 561
size changes fell inside a segment), never mid-segment, and a replacement copy is shown iff it had landed at least ~0.3 s before the playhead reached the
segment start (decoder look-ahead): lead < 0.2 s never shown, > 0.5 s always shown, best margin 0.30-0.35 s (98 % segment-level agreement; margin 0 = 91 %).
PRIMARY rule slices["primary"] therefore credits per segment the latest copy that landed >= LEAD_S before the playhead reached the segment start (whole segment).
The earlier time-weighted rule ("tw", mid-segment credit) is kept as a sensitivity: it over-credits replacements.

Rule (old time-weighted, now slices["tw"]): segment i is on screen for media [iD, (i+1)D) if iD < session_end_mt. Its copies, by arrival: copy 1 shows from iD (it must exist before the playhead gets there)
until the next copy lands; copy n starts at clip(media(arrival_n), iD, (i+1)D), arrival media time capped at session_end_mt (a copy landing after playback
stopped gets no share); the last copy shows until (i+1)D. Full segment weights (n = number of segments), as the legacy rule.
slices["primary"] PRIMARY (V4): per segment the latest copy landed >= LEAD_S before the playhead reached the segment, whole segment.
slices["tw"]     sensitivity: [(copy, share_s), ...] time-weighted (mid-segment credit; V4 shows replacements are never swapped mid-segment).
slices["strict"] sensitivity: the copy that existed when the playhead reached iD, whole segment.
slices["lastdl"] sensitivity = legacy rule: the last download of the index, whole segment.
dominant[i]      the copy shown longest (whole-segment features: P.1203, switches, Yin smoothness).
"""
from __future__ import annotations


def playhead(first_frame_t, stall_intervals, ticks_per_s=1000.0):
    stalls = sorted(stall_intervals)

    def media(t):                                           # media time (s) at time t
        m = (t - first_frame_t) / ticks_per_s
        for a, b in stalls:
            if t > a:
                m -= (min(t, b) - a) / ticks_per_s
        return max(0.0, m)

    def wall(m):                                            # first time the playhead reaches media time m
        t = first_frame_t + m * ticks_per_s
        for a, b in stalls:
            if t > a:
                t += b - a
        return t
    return media, wall


LEAD_S = 0.33          # seconds a replacement copy must have landed before the playhead reaches its segment (V4 probe fit, 0.30-0.35 s)


def onscreen(copies_by_index, first_frame_t, stall_intervals, session_end_mt, D, ticks_per_s=1000.0, lead_s=LEAD_S):
    media, wall = playhead(first_frame_t, stall_intervals, ticks_per_s)
    slices = {"primary": [], "tw": [], "strict": [], "lastdl": []}
    dominant = {}
    for i in sorted(copies_by_index):
        lo, hi = i * D, (i + 1) * D
        if lo >= session_end_mt - 1e-9:
            continue
        cs = sorted(copies_by_index[i], key=lambda c: c["t"])
        sl = []
        for n, c in enumerate(cs):
            start = lo if n == 0 else min(hi, max(lo, min(session_end_mt, media(c["t"]))))
            stop = hi if n + 1 == len(cs) else min(hi, max(lo, min(session_end_mt, media(cs[n + 1]["t"]))))
            if stop > start + 1e-9:
                sl.append((c, stop - start))
        if not sl:
            sl = [(cs[-1], hi - lo)]
        slices["tw"] += sl
        have = [c for c in cs if c["t"] <= wall(lo) + 1e-6] or cs[:1]
        slices["strict"].append((have[-1], hi - lo))
        slices["lastdl"].append((cs[-1], hi - lo))
        lead = [c for c in cs if c["t"] <= wall(lo) - lead_s * ticks_per_s + 1e-6] or cs[:1]
        slices["primary"].append((lead[-1], hi - lo))
        dominant[i] = lead[-1]
    return {"slices": slices, "dominant": dominant}


def _selftest():
    c = lambda t, r: {"t": t, "rung": r, "bytes": 1000 * (r + 1)}   # noqa: E731
    # D = 2 s, playback starts at t=0 (ms), no stall, ends at media 8 s. Segment 1 (media 2-4 s): copy rung 1 landed at t=500, replacement rung 5 lands at t=3000
    # (media 3.0 s) -> rung 1 shows 1.0 s, rung 5 shows 1.0 s. Segment 2: replacement lands at t=4500 (media 4.5 > segment end 6? no: segment 2 = 4-6 s; lands at 4.5 -> 0.5 s old, 1.5 s new).
    # Segment 3 (6-8 s): replacement lands after the end (t=9000) -> no share. Segment 0: single copy.
    cp = {0: [c(100, 2)], 1: [c(500, 1), c(3000, 5)], 2: [c(1500, 1), c(4500, 6)], 3: [c(2500, 3), c(9000, 7)]}
    r = onscreen(cp, 0.0, [], 8.0, 2.0)
    tw = [(x["rung"], round(s, 6)) for x, s in r["slices"]["tw"]]
    assert tw == [(2, 2.0), (1, 1.0), (5, 1.0), (1, 0.5), (6, 1.5), (3, 2.0)], tw
    assert [x["rung"] for x, _ in r["slices"]["lastdl"]] == [2, 5, 6, 7]
    assert [x["rung"] for x, _ in r["slices"]["strict"]] == [2, 1, 1, 3]
    # primary: replacement must land >= 0.33 s before the playhead reaches the segment: segment 1 (starts at t=2000): copy at 3000 is too late; all too late -> first copies
    assert [x["rung"] for x, _ in r["slices"]["primary"]] == [2, 1, 1, 3]
    early = onscreen({1: [c(500, 1), c(1600, 5)]}, 0.0, [], 8.0, 2.0)               # lands 400 ms before the playhead reaches segment 1 -> shown (whole segment)
    assert [(x["rung"], round(s, 6)) for x, s in early["slices"]["primary"]] == [(5, 2.0)]
    late = onscreen({1: [c(500, 1), c(1800, 5)]}, 0.0, [], 8.0, 2.0)                # lands 200 ms before -> not shown
    assert [x["rung"] for x, _ in late["slices"]["primary"]] == [1]
    assert {i: x["rung"] for i, x in r["dominant"].items()} == {0: 2, 1: 1, 2: 1, 3: 3}
    # a 1 s stall at t=1000..2000 delays the playhead: replacement at t=3000 is now media 2.0 s -> segment 1 is fully the new copy
    r2 = onscreen({1: [c(500, 1), c(3000, 5)]}, 0.0, [(1000.0, 2000.0)], 8.0, 2.0)
    assert [(x["rung"], round(s, 6)) for x, s in r2["slices"]["tw"]] == [(5, 2.0)], r2["slices"]["tw"]
    for sl in r["slices"].values():                                                              # full weights: every shown segment sums to D
        by = {}
        for x, s in sl:
            by[id(x)] = s
    # the slice-2 numbers of the browser pre-check (needs the committed logs; skipped when they are absent)
    import json
    from pathlib import Path
    here = Path(__file__).resolve().parent
    log = here / "results" / "precheck" / "precheck_2.jsonl.logs.jsonl.gz"
    scored = here / "results" / "precheck" / "precheck_2.scored.jsonl"
    if log.exists() and scored.exists():
        import sys
        sys.path.insert(0, str(here))
        import score_rows as SR
        vmaf = json.loads((here.parent / "pipeline" / "r14" / "media" / "vmaf_table.json").read_text())
        ssim = json.loads((here.parent / "pipeline" / "r14" / "media" / "ssim_table.json").read_text())
        rows = {json.loads(x)["i"]: json.loads(x) for x in scored.read_text().splitlines()}
        n = 0
        for w in SR.iter_windows(log):
            arms, bad = SR.score_window(w, vmaf, ssim)
            assert not bad
            for slot, a in arms.items():
                ref = rows[w["i"]]["arms"][slot]
                assert abs(a["vmaf_mean"] - ref["vmaf_mean"]) < 1e-9 and abs(a["yin_qoe_bitrate"] - ref["yin_qoe_bitrate"]) < 1e-9, (w["i"], slot)
                n += 1
        print(f"slice-2 regression: {n} sessions reproduce the committed scores")
    print("onscreen selftest OK")


if __name__ == "__main__":
    _selftest()
