#!/usr/bin/env python3
"""Decider-path parity of the ML arm on W3's synthetic outage traces (pipeline/r14/w3/sim14: traces/synth_*.json, expected_synth.json).

    python realdash14/synth_parity.py state            # offline: W3's recorded states -> my CandidateSession -> same rung?
    python realdash14/synth_parity.py live OUTDIR      # browser: every trace x seed through dash.js/mahimahi (one play at a time on the box)
    python realdash14/synth_parity.py report OUTDIR    # compare live logs with expected (rungs, abandon fires and second, stalls)
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SIM = ROOT / "pipeline" / "r14" / "w3" / "sim14"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "realplayer13"))
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))
sys.path.insert(0, str(ROOT / "pipeline" / "r14"))
EXP = json.loads((SIM / os.environ.get("SYNTH_EXPECTED", f"expected_synth_{os.environ.get('RD14_CANDIDATE', 'sw15')}.json")).read_text())["traces"]
TRACES = sorted(EXP)


def state_mode() -> int:
    import decider14 as D
    bad = tot = 0
    for tr in TRACES:
        for seed in sorted(EXP[tr]):
            ms = D.make_session(f"ml_s{seed}", f"{tr}-{seed}")
            r0 = D.answer(ms, {"path": "/decide", "k": 0, "buffer_s": 0.0, "playing": False, "last": None})["rung"]     # chunk 0: the candidate's first rung
            if "first_rung" in EXP[tr][seed] and r0 != EXP[tr][seed]["first_rung"]:
                bad += 1
                print(tr, seed, "FIRST RUNG", r0, "expected", EXP[tr][seed]["first_rung"])
            tot += 1
            last = None
            miss = []
            for k, d in enumerate(EXP[tr][seed]["decisions"], start=1):
                s = json.loads(d["state"])
                if True:
                    size, fetch, tp = s["size_history_kbit"][-1], s["download_history_s"][-1], s["throughput_history_kbps"][-1]
                    last = {"rung": s["last_rung"], "bytes": round(size * 1000 / 8), "fetch_s": fetch, "final_s": size / tp,
                            "ttfb_s": s["rtt_ms"] / 1000.0, "abandoned": False}
                got = D.answer(ms, {"path": "/decide", "k": k, "buffer_s": s["buffer_s"], "playing": s["playing"], "last": last})["rung"]
                tot += 1
                if got != d["rung"]:
                    bad += 1
                    miss.append((k, d["rung"], got))
            print(tr, seed, "decisions", len(EXP[tr][seed]["decisions"]), "mismatches", len(miss), miss[:4])
    print(f"STATE-LEVEL: {tot} decisions, {bad} mismatches")
    return 1 if bad else 0


def live_mode(outdir: str) -> None:
    import harness14 as h
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    h.stage()
    server, decider = h.SegmentServer(), None
    try:
        decider = h.Decider14(0)
        for tr in TRACES:
            t = json.loads((SIM / "traces" / f"{tr}.json").read_text())
            for seed in sorted(EXP[tr]):
                f = out / f"{tr}_s{seed}.json"
                if f.exists():
                    continue
                res = h.run_session(decider, f"{tr}-s{seed}", f"svc:ml_s{seed}", t["bandwidth_kbps"], t["rtt_ms"], None, 100.0)
                f.write_text(json.dumps({k: res[k] for k in ("events", "extra", "server", "link", "arm")}))
                print(tr, seed, h.summary(res), flush=True)
    finally:
        server.close()
        if decider:
            decider.close()


def report_mode(outdir: str) -> None:
    rows = []
    for tr in TRACES:
        for seed in sorted(EXP[tr]):
            f = Path(outdir) / f"{tr}_s{seed}.json"
            if not f.exists():
                continue
            L = json.loads(f.read_text())
            ex = EXP[tr][seed]
            first: dict[int, int] = {}
            for e in L["events"]:
                if e["type"] == "segment_loaded":
                    pass
            reqs = L["extra"]["requests"]                          # per download (re-downloads repeat an index)
            dec = {d["k"]: d["rung"] for d in L["extra"]["decisions"]}
            first0 = next((q["rung"] for q in reqs if q["index"] == 0), None)          # chunk 0 is requested with the player's initial quality (rule not consulted)
            live_r = [first0] + [dec.get(k) for k in range(1, 50)]
            exp_r = ex["rungs"]
            div = next((k for k in range(50) if live_r[k] != exp_r[k]), None)
            fires_live = [(c["index"], c["k"]) for c in L["extra"]["ml_checks"] if c["abandon"]]
            fires_exp = [(i, d["fire_second"]) for i, d in enumerate([x for x in ex["downloads"] if x["active"] or x["fired"]]) if d["fired"]]
            stalls = 0
            w = None
            for e in L["events"]:
                if e["type"] == "waiting":
                    w = e["t"]
                elif e["type"] == "playing" and w is not None:
                    stalls += 1
                    w = None
            rows.append((tr, seed, div, len(fires_live), ex["fires"], [s for _, s in fires_live], [s for _, s in fires_exp], stalls, ex["stalls"]))
            print(f"{tr} s{seed}: first rung divergence at k={div}; fires live {len(fires_live)} (sec {[s for _, s in fires_live]}) vs sim {ex['fires']} (sec {[s for _, s in fires_exp]}); stall events live {stalls} vs sim {ex['stalls']}")


if __name__ == "__main__":
    m = sys.argv[1]
    if m == "state":
        sys.exit(state_mode())
    elif m == "live":
        live_mode(sys.argv[2])
    else:
        report_mode(sys.argv[2])
