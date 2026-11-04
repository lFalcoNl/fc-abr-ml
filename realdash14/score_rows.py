#!/usr/bin/env python3
"""Score the event logs of a play14 run with W2's score_session.py -> window rows for W4's analysis14.py.

    python realdash14/score_rows.py RUN.jsonl [--vmaf pipeline/r14/media/vmaf_table.json] [--out RUN.scored.jsonl]

RUN.jsonl.logs.jsonl.gz holds, per window, per slot, the event log (``events``). Output rows: {"i", "name", "arms": {slot: score}} where
score is score_session.score() (primary + secondary + worst-case). A session whose log cannot be scored is reported and the
window is left out (analysis14 refuses incomplete windows unless told to drop them).
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "metrics"))
sys.path.insert(0, str(ROOT / "third_party" / "itu_p1203"))
import score_session as S  # noqa: E402


def _playhead(ev):
    """Wall time (ms, event clock) -> media time (s), rebuilt from first_frame and the waiting/playing events; matches session_end.media_time_s."""
    ff = next(e["t"] for e in ev if e["type"] == "first_frame")
    stalls, w = [], None
    for e in ev:
        if e["type"] == "waiting" and w is None and e["t"] > ff:
            w = e["t"]
        elif e["type"] == "playing" and w is not None:
            stalls.append((w, e["t"])); w = None
    end = next(e["t"] for e in ev if e["type"] == "session_end")
    if w is not None:
        stalls.append((w, end))

    def media(t):                                           # media time at wall time t
        m = (t - ff) / 1000.0
        for a, b in stalls:
            m -= (min(t, b) - a) / 1000.0 if t > a else 0.0
        return max(0.0, m)

    def wall(m):                                            # first wall time the playhead reaches media time m (stall-free before)
        t = ff + m * 1000.0
        for a, b in stalls:
            if t > a:
                t += b - a
        return t
    return media, wall, next(e["media_time_s"] for e in ev if e["type"] == "session_end"), stalls


def onscreen(ev, vmaf):
    """Per segment index, the copy shown at each media instant = the latest download of that index that had landed. Returns the slice list per rule
    (primary time-weighted, strict in-time = copy present when the playhead reaches the segment start, last-download = old rule) and the metrics."""
    media, wall, mt, stalls = _playhead(ev)
    copies = {}
    for e in ev:
        if e["type"] == "segment_loaded":
            copies.setdefault(int(e["index"]), []).append(e)
    D = next(iter(copies.values()))[0]["media_duration_s"]
    rules = {"tw": [], "strict": [], "lastdl": []}
    dom = {}
    for i in sorted(copies):
        lo, hi = i * D, (i + 1) * D                             # full segment weights (as the legacy rule); a copy landing after the playhead stopped (media(t) > mt) gets no share
        if lo >= mt - 1e-9:
            continue
        cs = sorted(copies[i], key=lambda e: e["t"])
        # time-weighted: copy c shows from max(lo, media(landing)) until the next copy lands
        sl = []
        for n, c in enumerate(cs):
            start = lo if n == 0 else min(hi, max(lo, min(mt, media(c["t"]))))
            stop = hi if n + 1 == len(cs) else min(hi, max(lo, min(mt, media(cs[n + 1]["t"]))))
            if stop > start + 1e-9:
                sl.append((c, stop - start))
        if not sl:
            sl = [(cs[-1], hi - lo)]
        rules["tw"] += sl
        have = [c for c in cs if c["t"] <= wall(lo) + 1e-6] or cs[:1]
        rules["strict"].append((have[-1], hi - lo))
        rules["lastdl"].append((cs[-1], hi - lo))
        dom[i] = max(sl, key=lambda x: x[1])[0]               # dominant copy: whole-segment features (P.1203, switches) use the copy shown longest
    # stall seconds inside replacement bursts: stall time overlapping the in-flight interval of a replacement (non-first) download of an index
    bursts = sorted((c["t_request_ms"], c["t"]) for cs in copies.values() for c in sorted(cs, key=lambda e: e["t"])[1:] if c.get("t_request_ms") is not None)
    in_burst = 0.0
    for a, b in stalls:
        for x, y in bursts:
            in_burst += max(0.0, min(b, y) - max(a, x)) / 1000.0
    n_repl = len(bursts)
    return {"dominant_log": [e for e in ev if e["type"] != "segment_loaded"] + [dom[i] for i in sorted(dom)], "rules": rules, "mt": mt,
            "stall_in_replacement_s": in_burst, "replacement_downloads": n_repl}


def rule_metrics(rules, vmaf, reb, st):
    """PRIMARY (time-weighted) vmaf_mean / Yin terms, and the two sensitivities (strict in-time, last download)."""
    out = {}
    for name, sl in rules.items():
        if not sl:
            continue
        v = [(vmaf["per_segment"][str(c["rung"])][int(c["index"])], d) for c, d in sl]
        r = [(c["bytes"] * 8 / c["media_duration_s"] / 1e3, d) for c, d in sl]
        sfx = "" if name == "tw" else "_" + name
        out["vmaf_mean" + sfx] = sum(q * d for q, d in v) / sum(d for _, d in v)
        # smoothness on the whole-segment sequence (dominant copy = shown longest) so that the primary differs from the legacy rule only in the copy credited
        seg_r, seg_v = {}, {}
        for (c, d), (rr, _), (vv, _) in zip(sl, r, v):
            if c["index"] not in seg_r or d > seg_r[c["index"]][1]:
                seg_r[c["index"]], seg_v[c["index"]] = (rr, d), (vv, d)
        sr = [seg_r[i][0] for i in sorted(seg_r)]; sv = [seg_v[i][0] for i in sorted(seg_v)]
        out["yin_qoe_bitrate" + sfx] = _linear(r, reb, st, S.yin_qoe.LAMBDA, S.yin_qoe.MU, S.yin_qoe.MU_S, sr)
        if name == "tw":
            out["yin_qoe_bitrate_twsplit"] = _linear(r, reb, st, S.yin_qoe.LAMBDA, S.yin_qoe.MU, S.yin_qoe.MU_S)   # sensitivity: mid-segment switches count as switches
            out["yin_qoe_vmaf"] = _linear(v, reb, st, S.yin_qoe.LAMBDA_V, S.yin_qoe.MU_V, S.yin_qoe.MU_S_V, sv)
            out["worst_segment_vmaf"] = min(q for q, _ in v)
    return out


def _linear(qd, reb, st, lam, mu, mus, seq=None):
    """Yin linear QoE with time-weighted quality sum; smoothness over `seq` (per-segment dominant-copy values) when given, else over the slices."""
    tot = sum(d for _, d in qd)
    n = tot / 2.0
    q = [x for x, _ in qd] if seq is None else seq
    smooth = sum(abs(b - a) for a, b in zip(q, q[1:]))
    return (sum(q * d / 2.0 for q, d in qd) - lam * smooth - mu * reb - mus * st) / n


def iter_windows(path: Path):
    """Window records of a concatenated-gzip JSON-lines log. A container restart during an append leaves a torn gzip member;
    resynchronise at the next gzip header and keep every window that decodes (torn ones are counted and reported)."""
    data = path.read_bytes()
    pos, dropped = 0, 0
    while pos < len(data):
        d = zlib.decompressobj(31)
        out, ok = b"", False
        try:                                   # chunked, so the readable head of a torn member is kept
            for c in range(pos, len(data), 4096):
                out += d.decompress(data[c:c + 4096])
                if d.eof:
                    ok = True
                    break
        except zlib.error:
            pass
        lines = out.split(b"\n")
        if not ok:
            lines = lines[:-1]                 # last line of a torn member is incomplete
        for line in lines:
            if line.strip():
                try:
                    yield json.loads(line)
                except ValueError:
                    dropped += 1
        if ok:
            pos = min(len(data), c + 4096) - len(d.unused_data)
            continue
        dropped += 1
        nxt = data.find(b"\x1f\x8b\x08", pos + 1)
        pos = nxt if nxt > 0 else len(data)
    if dropped:
        print(f"{path.name}: {dropped} damaged segment(s) skipped", file=sys.stderr)


def score_window(w, vmaf):
    """Per-slot scores of one window record {"i", "logs"} (time-weighted on-screen rule is primary). Returns (arms, number of failed sessions)."""
    arms, bad = {}, 0
    for slot, L in w["logs"].items():
        try:
            ev = [e for e in L["events"] if not (e["type"] == "quality_change" and (e.get("from_rung") is None or e.get("to_rung") is None))]   # first rendered quality: no "from" (logs of before the player fix)
            shown = onscreen(ev, vmaf)                    # PRIMARY: time-weighted "copy actually on screen" rule; sensitivities beside it
            waste = sum(e["bytes"] for e in ev if e["type"] == "segment_loaded") - sum(e["bytes"] for e in shown["dominant_log"] if e["type"] == "segment_loaded")
            ev = shown["dominant_log"]
            arms[slot] = S.score(ev, vmaf)
            arms[slot].update(rule_metrics(shown["rules"], vmaf, arms[slot]["stall_duration_s"], arms[slot]["startup_time_s"]))
            arms[slot]["primary"] = {k: arms[slot][k] for k in S.PRIMARY}
            arms[slot]["redownload_bytes"] = waste
            arms[slot]["stall_in_replacement_s"] = shown["stall_in_replacement_s"]
            arms[slot]["replacement_downloads"] = shown["replacement_downloads"]
            arms[slot]["first_rung"] = next((e["rung"] for e in L["events"] if e["type"] == "segment_loaded" and e["index"] == 0), None)   # first download of segment 0 (all arms must start alike)
        except Exception as e:                       # reported, never swallowed
            print(f"window {w['i']} {slot}: cannot score ({type(e).__name__}: {e})", file=sys.stderr)
            bad += 1
    return arms, bad


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--vmaf", default=str(ROOT / "pipeline" / "r14" / "media" / "vmaf_table.json"))
    ap.add_argument("--out")
    a = ap.parse_args()
    run = Path(a.run)
    names = {}
    for line in run.read_text().splitlines():
        r = json.loads(line)
        names[r["i"]] = r["name"]
    vmaf = json.loads(Path(a.vmaf).read_text())
    out = Path(a.out or str(run).replace(".jsonl", ".scored.jsonl"))
    n = bad = 0
    with out.open("w") as fh:
        for w in iter_windows(Path(str(run) + ".logs.jsonl.gz")):
            arms, nb = score_window(w, vmaf)
            bad += nb
            if len(arms) == len(w["logs"]):
                fh.write(json.dumps({"i": w["i"], "name": names.get(w["i"], str(w["i"])), "arms": arms}) + "\n")
                n += 1
    print(f"{n} windows scored, {bad} sessions failed -> {out}")


if __name__ == "__main__":
    main()
