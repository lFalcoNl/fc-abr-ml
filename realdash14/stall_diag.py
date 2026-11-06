#!/usr/bin/env python3
"""R16 stall diagnosis on BURNED calib300 browser logs: where do the ML's browser stalls come from (vs ThroughputRule, BOLA).
    python realdash14/stall_diag.py --logs /tmp/claude-0/calib_final/tmp --slow /tmp/claude-0/calib_final/slow_ids.json --out realdash14/results/r16
Per stall [waiting, playing] (event clock): floor part (b) = Chrome's early trigger (waiting fires with ~0.1 s still buffered) + resume lag after the awaited segment arrived;
the starvation remainder [wait+0.1 s, arrival] goes to the first matching cause: (d) startup (stall starts in the first 4 segments, media time < 8 s), (a) overlap with an in-flight
replacement download (a non-first copy of an index), (c) overlap with a /decide > 100 ms (ML only, from extra.decisions: window [t_end of the previous request, +ms]), (e) the awaited
segment is rung >= 3 (a capacity drop while downloading a high rung), (f) other (low-rung starvation: the link is slower than the lowest rungs need)."""
import argparse, collections, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import score_rows as SR  # noqa: E402
ARMS = ("ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
CAUSES = ("a_replacement", "b_chrome_floor", "c_decision_latency", "d_startup", "e_high_rung_capacity", "f_other")
OFF = {"rp13": 0, "rp9": 100000}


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


def overlap(a, b, ivs):
    return sum(max(0.0, min(b, y) - max(a, x)) for x, y in ivs)


def diagnose(L):
    ev = L["events"]
    copies = collections.defaultdict(list)
    for e in ev:
        if e["type"] == "segment_loaded":
            copies[int(e["index"])].append(e)
    D = next(iter(copies.values()))[0]["media_duration_s"]
    bursts = [(c["t_request_ms"], c["t"]) for cs in copies.values() for c in sorted(cs, key=lambda e: e["t"])[1:] if c.get("t_request_ms") is not None]
    end_of = {int(r["index"]): r["t_end"] for r in (L.get("extra") or {}).get("requests", []) if r.get("t_end") is not None}
    lat = [(end_of[d["k"] - 1], end_of[d["k"] - 1] + d["ms"]) for d in (L.get("extra") or {}).get("decisions", []) if d.get("ms", 0) > 100 and (d["k"] - 1) in end_of]
    tot = {c: 0.0 for c in CAUSES}; rows = []
    for w, p in stalls_of(ev):
        dur = (p - w["t"]) / 1000.0
        m, buf = w.get("media_time_s", 0.0), w.get("buffer_s") or 0.1
        idx = int(round((m + buf) / D))
        arr = [c for c in copies.get(idx, []) if c["t"] >= w["t"]]
        A = min(c["t"] for c in arr) if arr else None
        rung = next((c["rung"] for c in arr if c["t"] == A), None)
        lag = max(0.0, p - A) / 1000.0 if A is not None and A <= p else 0.0
        floor = min(dur, 0.1 + lag); rest = dur - floor
        part = {c: 0.0 for c in CAUSES}; part["b_chrome_floor"] = floor
        s0, s1 = w["t"] + 100.0, (A if A is not None and A <= p else p)
        if m < 4 * D:
            part["d_startup"] = rest
        else:
            ra = min(rest, overlap(s0, s1, bursts) / 1000.0); part["a_replacement"] = ra; rest -= ra
            rc = min(rest, overlap(s0, s1, lat) / 1000.0); part["c_decision_latency"] = rc; rest -= rc
            part["e_high_rung_capacity" if (rung is not None and rung >= 3) else "f_other"] += rest
        for c in CAUSES:
            tot[c] += part[c]
        rows.append({"t_s": round(w["t"] / 1000, 1), "media_s": round(m, 2), "dur_s": round(dur, 2), "buf_s": buf, "awaited_idx": idx, "rung": rung, "lag_s": round(lag, 2), **{c: round(v, 2) for c, v in part.items() if v > 0.005}})
    return tot, rows


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--logs", required=True); ap.add_argument("--slow", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    slow = set(json.loads(Path(a.slow).read_text()))
    per = {s: {c: 0.0 for c in CAUSES} for s in ARMS}; n_st = collections.Counter(); tot_dur = collections.Counter(); wins = collections.defaultdict(dict)
    for f in sorted(Path(a.logs).glob("*.logs.jsonl.gz")):
        w = f.name.split("_")[0]
        for win in SR.iter_windows(f):
            i = win["i"] + OFF[w]
            if i not in slow: continue
            for s, L in win["logs"].items():
                tot, rows = diagnose(L)
                for c in CAUSES: per[s][c] += tot[c]
                n_st[s] += len(rows); tot_dur[s] += sum(r["dur_s"] for r in rows); wins[i][s] = (tot, rows)
    sim, simn = {}, {}
    for s in ("ml", "dashjs_throughput", "dashjs_bola"):
        for w in ("rp13", "rp9"):
            b = subprocess.run(["git", "show", f"7b5a76cf:pipeline/r14/w3/cand15/runs/m/calib300_{w}_r150k76/merged/{s}.jsonl"], capture_output=True, text=True, cwd=ROOT).stdout
            for l in b.splitlines():
                if l.strip():
                    r = json.loads(l); sim.setdefault(s, {})[r["i"] + OFF[w]] = r["m"]["stall_duration_s"]; simn.setdefault(s, {})[r["i"] + OFF[w]] = r["m"]["stall_count"]
    full = [i for i in wins if all(s in wins[i] for s in ("ml", "dashjs_throughput", "dashjs_bola")) and all(i in sim[s] for s in sim)]
    out = {"n_slow_windows_complete": len(full), "per_arm_cause_seconds_all_windows": per, "stalls": dict(n_st), "stall_seconds": dict(tot_dur)}
    sub = {s: {c: sum(wins[i][s][0][c] for i in full) for c in CAUSES} for s in ("ml", "dashjs_throughput", "dashjs_bola")}
    out["per_arm_cause_seconds_complete"] = sub
    out["browser_stall_s"] = {s: sum(sum(wins[i][s][0].values()) for i in full) for s in sub}
    out["sim_stall_s"] = {s: sum(sim[s][i] for i in full) for s in sub}
    out["excess_browser_minus_sim_s"] = {s: out["browser_stall_s"][s] - out["sim_stall_s"][s] for s in sub}
    out["browser_stall_count"] = {s: sum(len(wins[i][s][1]) for i in full) for s in sub}; out["sim_stall_count"] = {s: sum(simn[s][i] for i in full) for s in sub}
    out["floor_s_per_stall"] = {s: sub[s]["b_chrome_floor"] / max(1, out["browser_stall_count"][s]) for s in sub}
    pure = {s: [r for i in full for r in wins[i][s][1] if r["dur_s"] - r.get("b_chrome_floor", 0) < 0.05] for s in sub}      # stalls that are ONLY the Chrome floor (segment arrived < 50 ms after true starvation)
    out["floor_only_stalls"] = {s: {"count": len(v), "seconds": round(sum(r["dur_s"] for r in v), 2), "share_of_stalls": round(len(v) / max(1, out["browser_stall_count"][s]), 3)} for s, v in pure.items()}
    bl = {s: [] for s in sub}
    for f in sorted(Path(a.logs).glob("*.logs.jsonl.gz")):
        w0 = f.name.split("_")[0]
        for win in SR.iter_windows(f):
            if win["i"] + OFF[w0] in full:
                for s in sub:
                    bl[s] += [e["buffer_s"] for e in win["logs"][s]["events"] if e["type"] == "segment_loaded" and e.get("buffer_s") is not None and e["index"] >= 4]
    import statistics as st
    out["buffer_at_segment_load_s"] = {s: {"n": len(v), "p10": round(sorted(v)[len(v) // 10], 2), "median": round(st.median(v), 2), "share_below_0.5s": round(sum(x < 0.5 for x in v) / len(v), 3)} for s, v in bl.items()}
    ex = {i: sum(wins[i]["ml"][0].values()) - sum(wins[i]["dashjs_throughput"][0].values()) for i in full}
    top = sorted(ex, key=lambda i: -ex[i])[:3]; out["example_windows"] = top
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "stall_diag.json").write_text(json.dumps(out, indent=1))
    (Path(a.out) / "examples.json").write_text(json.dumps({str(i): {s: wins[i][s][1] for s in ("ml", "dashjs_throughput", "dashjs_bola")} for i in top}, indent=1))
    print(json.dumps({k: out[k] for k in ("browser_stall_count", "sim_stall_count", "floor_s_per_stall", "n_slow_windows_complete", "browser_stall_s", "sim_stall_s", "excess_browser_minus_sim_s")}, indent=1)); print(json.dumps({s: {c: round(v, 1) for c, v in d.items()} for s, d in sub.items()}, indent=1)); print("examples", top)


if __name__ == "__main__":
    main()
