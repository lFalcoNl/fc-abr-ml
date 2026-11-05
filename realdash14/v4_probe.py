#!/usr/bin/env python3
"""V4: which copy of a segment is really on screen? Frame-level probe analysis (runs recorded with RD14_PROBE=1: extra.frames = decoded frame size at each size change).

    python realdash14/v4_probe.py RUN.jsonl.logs.jsonl.gz [...] --out v4_probe.json

Rungs 2/3 and 5/6 share a resolution, so a replacement inside such a pair is invisible to this probe; every replacement that crosses a resolution class
(0, 1, {2,3}, 4, {5,6}, 7) is observable. Per session and contested segment (copies of different resolution) the observed size at each 24-fps media instant is
compared with the size each rule predicts: primary (V4 rule: latest copy landed >= LEAD_S before the segment), tw (copy = latest arrived by the playhead's wall time), strict (copy present when the playhead reached the segment),
lastdl (legacy: last download), plus 'idr' = the replacement shows from the NEXT segment boundary only (alias of strict for a segment already started).
Also reported: where observed size changes fall relative to segment boundaries, and the observed delay between a replacement's arrival and its first frame.
"""
from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import onscreen as OS  # noqa: E402
import score_rows as SR  # noqa: E402

FPS, D = 24, 2.0


def res_map(vmaf: dict) -> dict[int, str]:
    return {int(k): v for k, v in vmaf["resolution"].items()}


def observed_at(frames, m):
    """Decoded frame size (string) at media time m from the size-change list (sorted by mt)."""
    cur = None
    for f in frames:
        if f["mt"] <= m + 1e-6:
            cur = f"{f['w']}x{f['h']}"
        else:
            break
    return cur


def analyse_session(ev, frames, R):
    """Returns per-session stats dict, or None when the session carries no frames."""
    if not frames:
        return None
    media, wall, mt, stalls = SR._playhead(ev)
    ff = next(e["t"] for e in ev if e["type"] == "first_frame")
    copies = {}
    for e in ev:
        if e["type"] == "segment_loaded":
            copies.setdefault(int(e["index"]), []).append(e)
    rules = OS.onscreen(copies, ff, stalls, mt, D)["slices"]
    out = {"segments": 0, "contested": 0, "samples": 0, "agree": collections.Counter(), "delays_s": [], "changes_at_boundary": 0, "changes_mid_segment": 0, "replacements": 0,
           "replacements_resolution_changing": 0}
    frames = sorted(frames, key=lambda f: f["mt"])
    for f in frames[1:]:
        r = (f["mt"] % D)
        (out.__setitem__("changes_at_boundary", out["changes_at_boundary"] + 1) if min(r, D - r) < 0.05 else out.__setitem__("changes_mid_segment", out["changes_mid_segment"] + 1))
    pred = {}
    for name, sl in rules.items():
        t = 0.0
        per = collections.defaultdict(list)
        for c, share in sl:
            per[int(c["index"])].append((c, share))
        pred[name] = per
    for i, cs in sorted(copies.items()):
        lo = i * D
        if lo >= mt - 1e-9:
            continue
        out["segments"] += 1
        cs = sorted(cs, key=lambda e: e["t"])
        res_set = {R[int(c["rung"])] for c in cs}
        out["replacements"] += max(0, len(cs) - 1)
        if len(res_set) < 2:
            continue
        out["contested"] += 1
        out["replacements_resolution_changing"] += sum(1 for a, b in zip(cs, cs[1:]) if R[int(a["rung"])] != R[int(b["rung"])])
        for k in range(int(D * FPS)):
            m = lo + (k + 0.5) / FPS
            if m >= mt:
                break
            o = observed_at(frames, m)
            out["samples"] += 1
            for name in ("primary", "tw", "strict", "lastdl"):
                acc, p = 0.0, None
                for c, share in pred[name][i]:
                    if m < lo + acc + share + 1e-9:
                        p = R[int(c["rung"])]
                        break
                    acc += share
                p = p or R[int(pred[name][i][-1][0]["rung"])]
                out["agree"][name] += int(p == o)
        for a, b in zip(cs, cs[1:]):                       # observed delay of the replacement: first frame with the new size at/after the arrival
            if R[int(a["rung"])] == R[int(b["rung"])]:
                continue
            m0 = max(lo, media(b["t"]))
            if m0 >= lo + D or m0 >= mt:
                out["delays_s"].append(None)                # landed after the segment's display: never shown by construction
                continue
            seen = next((f["mt"] for f in frames if f["mt"] >= m0 - 1e-6 and f"{f['w']}x{f['h']}" == R[int(b["rung"])] and f["mt"] < lo + D + 1e-6), None)
            out["delays_s"].append(None if seen is None else seen - m0)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("logs", nargs="+")
    ap.add_argument("--vmaf", default=str(HERE.parent / "pipeline" / "r14" / "media" / "vmaf_table.json"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    R = res_map(json.loads(Path(a.vmaf).read_text()))
    agg = collections.defaultdict(lambda: collections.Counter())
    delays = collections.defaultdict(list)
    n_sessions = collections.Counter()
    for p in a.logs:
        for w in SR.iter_windows(Path(p)):
            for slot, L in w["logs"].items():
                ev = [e for e in L["events"] if not (e["type"] == "quality_change" and (e.get("from_rung") is None or e.get("to_rung") is None))]
                try:
                    s = analyse_session(ev, (L.get("extra") or {}).get("frames"), R)
                except Exception as e:                      # reported, never swallowed
                    print(f"window {w['i']} {slot}: {type(e).__name__}: {e}", file=sys.stderr)
                    continue
                if s is None:
                    continue
                n_sessions[slot] += 1
                for k in ("segments", "contested", "samples", "changes_at_boundary", "changes_mid_segment", "replacements", "replacements_resolution_changing"):
                    agg[slot][k] += s[k]
                for k, v in s["agree"].items():
                    agg[slot]["agree_" + k] += v
                delays[slot] += s["delays_s"]
    res = {}
    for slot in sorted(agg):
        c = agg[slot]
        d = [x for x in delays[slot] if x is not None]
        res[slot] = {"sessions": n_sessions[slot], **{k: c[k] for k in ("segments", "contested", "samples", "replacements", "replacements_resolution_changing",
                                                                        "changes_at_boundary", "changes_mid_segment")},
                     "frame_agreement": {r: (c["agree_" + r] / c["samples"] if c["samples"] else None) for r in ("primary", "tw", "strict", "lastdl")},
                     "replacement_never_visible_or_after_segment": sum(1 for x in delays[slot] if x is None), "replacement_visible": len(d),
                     "delay_s_median": sorted(d)[len(d) // 2] if d else None, "delay_s_p90": sorted(d)[int(0.9 * (len(d) - 1))] if d else None}
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
