"""Deterministic synthetic outage traces (development only). Trace format = abr.data.traces.Trace (1 s ticks, 200 s).
    python3 synth_traces.py   -> writes traces/synth_<id>.json and synth_traces.json (sha256 of each JSON file)
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DUR_S = 200
RTT_MS = 60.0
# id -> (base kbps, [(start_s, length_s), ...]); outage = bandwidth_kbps 0.0 for those seconds
SPECS = {
    "a_5s_at40": (8000.0, [(40, 5)]),
    "b_15s_at40": (8000.0, [(40, 15)]),
    "c_10s_at0": (8000.0, [(0, 10)]),
    "d_5s_at30_and_70": (8000.0, [(30, 5), (70, 5)]),
    "e_15s_at40_2mbps": (2000.0, [(40, 15)]),
}


def series(tid: str) -> tuple[list[float], list[float]]:
    base, outs = SPECS[tid]
    bw = [base] * DUR_S
    for s, n in outs:
        for t in range(s, s + n):
            bw[t] = 0.0
    return bw, [RTT_MS] * DUR_S


def trace(tid: str):
    from abr.data.traces import Trace, TraceSample
    bw, rtt = series(tid)
    return Trace(name=f"synth_{tid}", seed=0, tick_s=1.0,
                 samples=tuple(TraceSample(bandwidth_kbps=b, rtt_ms=r, queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                               for b, r in zip(bw, rtt)))


def write() -> dict:
    (HERE / "traces").mkdir(exist_ok=True)
    hashes = {}
    for tid in SPECS:
        bw, rtt = series(tid)
        p = HERE / "traces" / f"synth_{tid}.json"
        p.write_text(json.dumps({"name": f"synth_{tid}", "tick_s": 1.0, "duration_s": DUR_S, "bandwidth_kbps": bw, "rtt_ms": rtt}, indent=0) + "\n")
        hashes[f"traces/{p.name}"] = hashlib.sha256(p.read_bytes()).hexdigest()
    (HERE / "synth_traces.json").write_text(json.dumps({"files": hashes, "specs": {k: {"base_kbps": v[0], "outages_start_len_s": v[1], "rtt_ms": RTT_MS, "duration_s": DUR_S} for k, v in SPECS.items()}}, indent=1) + "\n")
    return hashes


if __name__ == "__main__":
    print(json.dumps(write(), indent=1))
