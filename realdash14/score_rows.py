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
sys.path.insert(0, str(Path(__file__).resolve().parent))
import onscreen as OS  # noqa: E402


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
    """Event log -> inputs of the pure module onscreen.py (shared with sim15); returns the slices per rule, the dominant-copy log and the replacement-burst stall seconds."""
    media, wall, mt, stalls = _playhead(ev)
    ff = next(e["t"] for e in ev if e["type"] == "first_frame")
    copies = {}
    for e in ev:
        if e["type"] == "segment_loaded":
            copies.setdefault(int(e["index"]), []).append(e)
    D = next(iter(copies.values()))[0]["media_duration_s"]
    r = OS.onscreen(copies, ff, stalls, mt, D)
    rules, dom = r["slices"], r["dominant"]
    # stall seconds inside replacement bursts: stall time overlapping the in-flight interval of a replacement (non-first) download of an index
    bursts = sorted((c["t_request_ms"], c["t"]) for cs in copies.values() for c in sorted(cs, key=lambda e: e["t"])[1:] if c.get("t_request_ms") is not None)
    in_burst = 0.0
    for a, b in stalls:
        for x, y in bursts:
            in_burst += max(0.0, min(b, y) - max(a, x)) / 1000.0
    return {"dominant_log": [e for e in ev if e["type"] != "segment_loaded"] + [dom[i] for i in sorted(dom)], "rules": rules, "mt": mt,
            "stall_in_replacement_s": in_burst, "replacement_downloads": len(bursts)}


def rule_metrics(rules, vmaf, ssim, reb, st):
    """PRIMARY (time-weighted on-screen) vmaf_mean / Yin / SSIM-dB terms and the two sensitivities (strict in-time, last download). Yin q = NOMINAL ladder
    rate of the rung on screen (DECISIONS 17:20Z item 6); quality sums are time-weighted, smoothness runs over the per-segment dominant-copy sequence."""
    ladder = vmaf["ladder_kbps"]
    Y = S.yin_qoe
    out = {}
    for name, sl in rules.items():
        if not sl:
            continue
        sfx = "" if name == "primary" else "_" + name
        v = [(vmaf["per_segment"][str(c["rung"])][int(c["index"])], d) for c, d in sl]
        rn = [(float(ladder[int(c["rung"])]), d) for c, d in sl]
        rd = [(c["bytes"] * 8 / c["media_duration_s"] / 1e3, d) for c, d in sl]
        dom = {}                                                  # per segment index: the slice shown longest (primary: one slice per segment)
        for k, (c, d) in enumerate(sl):
            if c["index"] not in dom or d > sl[dom[c["index"]]][1]:
                dom[c["index"]] = k
        order = [dom[i] for i in sorted(dom)]
        seq = lambda q: [q[k][0] for k in order]                  # noqa: E731
        out["vmaf_mean" + sfx] = sum(q * d for q, d in v) / sum(d for _, d in v)
        out["yin_qoe_bitrate" + sfx] = _linear(rn, reb, st, *Y.WEIGHTS["balanced"], seq(rn))
        if name != "primary":
            continue
        for preset, w in Y.WEIGHTS.items():
            if preset != "balanced":
                out[f"yin_qoe_bitrate_{preset}"] = _linear(rn, reb, st, *w, seq(rn))
        out["yin_qoe_bitrate_delivered"] = _linear(rd, reb, st, *Y.WEIGHTS["balanced"], seq(rd))
        out["yin_qoe_bitrate_twsplit"] = _linear(rn, reb, st, *Y.WEIGHTS["balanced"])      # sensitivity: mid-segment switches count as switches
        out["yin_qoe_vmaf"] = _linear(v, reb, st, Y.LAMBDA_V, Y.MU_V, Y.MU_S_V, seq(v))
        out["worst_segment_vmaf"] = min(q for q, _ in v)
        if ssim is not None:
            sd = [(float(ssim["ssim_db"][str(c["rung"])][int(c["index"])]), d) for c, d in sl]
            out["ssim_db_mean"] = sum(q * d for q, d in sd) / sum(d for _, d in sd)
            q = seq(sd)
            out["ssim_db_abs_change"] = sum(abs(b - a) for a, b in zip(q, q[1:])) / (len(q) - 1) if len(q) > 1 else 0.0
            out["ssim_db_rungmix_part"], out["ssim_db_switch_part"] = S.ssim_db_split([int(sl[k][0]["rung"]) for k in order], q)   # R15: smoothness in the gate = real switching
            out["puffer_objective"] = _linear(sd, reb, 0.0, Y.PUFFER_SSIM_DIFF_COEFF, Y.PUFFER_REBUFFER_LENGTH_COEFF, 0.0, q)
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


def score_window(w, vmaf, ssim=None):
    """Per-slot scores of one window record {"i", "logs"} (time-weighted on-screen rule is primary). Returns (arms, number of failed sessions)."""
    arms, bad = {}, 0
    for slot, L in w["logs"].items():
        try:
            ev = [e for e in L["events"] if not (e["type"] == "quality_change" and (e.get("from_rung") is None or e.get("to_rung") is None))]   # first rendered quality: no "from" (logs of before the player fix)
            raw = ev
            shown = onscreen(ev, vmaf)                    # PRIMARY: time-weighted "copy actually on screen" rule; sensitivities beside it
            ev = shown["dominant_log"]
            arms[slot] = S.score(ev, vmaf, ssim=ssim)          # dominant-copy log: switches, P.1203 and the legacy fields come from the copy shown longest
            arms[slot]["total_bytes"], arms[slot]["redownload_bytes"] = S._bytes(raw)      # bytes over the UNFILTERED log (every download)
            arms[slot].update(rule_metrics(shown["rules"], vmaf, ssim, arms[slot]["stall_duration_s"], arms[slot]["startup_time_s"]))
            arms[slot]["primary"] = {k: arms[slot][k] for k in S.PRIMARY}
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
    ap.add_argument("--ssim", default=str(ROOT / "pipeline" / "r14" / "media" / "ssim_table.json"))
    ap.add_argument("--out")
    a = ap.parse_args()
    run = Path(a.run)
    names = {}
    for line in run.read_text().splitlines():
        r = json.loads(line)
        names[r["i"]] = r["name"]
    vmaf = json.loads(Path(a.vmaf).read_text())
    ssim = json.loads(Path(a.ssim).read_text())
    out = Path(a.out or str(run).replace(".jsonl", ".scored.jsonl"))
    n = bad = 0
    with out.open("w") as fh:
        for w in iter_windows(Path(str(run) + ".logs.jsonl.gz")):
            arms, nb = score_window(w, vmaf, ssim)
            bad += nb
            if len(arms) == len(w["logs"]):
                fh.write(json.dumps({"i": w["i"], "name": names.get(w["i"], str(w["i"])), "arms": arms}) + "\n")
                n += 1
    print(f"{n} windows scored, {bad} sessions failed -> {out}")


if __name__ == "__main__":
    main()
