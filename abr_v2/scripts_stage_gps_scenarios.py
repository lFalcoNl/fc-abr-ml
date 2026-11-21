#!/usr/bin/env python3
"""Stage the 10 committed GPS scenarios (evidence/gps_scenarios/scenarios.json, eb0711a) into the
browser testbed as profile ``real_gps``, seed = level - 1, from the SAME project loader the
simulation used, and write a sha256 manifest of every staged bandwidth series for the audit.
Channels the datasets do not measure are constants (see scripts_stage_real_traces.py).
Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src:. python scripts_stage_gps_scenarios.py
"""
import hashlib, json, sys
from pathlib import Path
sys.argv = sys.argv[:1]
import scripts_score_gps_scenarios as S

repo = Path(__file__).resolve().parent.parent
out = repo / "backend/experiments/traces/generated/real_gps"
out.mkdir(parents=True, exist_ok=True)
T = S._traces(repo)
sc = json.loads(Path("evidence/gps_scenarios/scenarios.json").read_text())["scenarios"]
manifest = []
for s in sorted(sc, key=lambda x: x["level"]):
    t = T[s["window"]]
    seed = s["level"] - 1
    data = [{"t": i, "bw": round(x.bandwidth_kbps, 2), "bandwidth": round(x.bandwidth_kbps, 2),
             "latency": x.rtt_ms, "rtt": x.rtt_ms, "jitter": 0, "packet_loss": 0, "queue_delay": 0,
             "cross_traffic": 0, "phase": "measured"} for i, x in enumerate(t.samples)]
    payload = {"type": "real_gps", "seed": seed, "duration": len(data),
               "metadata": {"schema_version": 3, "substrate": "real_measured_trace",
                            "source_recording": s["window"], "level": s["level"],
                            "network": s["network"], "mode": s["mode"],
                            "note": "bandwidth measured; other channels constant"},
               "data": data}
    path = out / f"real_gps_seed{seed}.json"
    path.write_text(json.dumps(payload))
    h = hashlib.sha256(json.dumps([d["bw"] for d in data]).encode()).hexdigest()
    manifest.append({"level": s["level"], "seed": seed, "window": s["window"], "network": s["network"],
                     "mode": s["mode"], "seconds": len(data), "sha256_bw": h, "file": str(path.relative_to(repo))})
    print(f"  L{s['level']:2d} -> {path.name} ({s['network']} {s['mode']}, {len(data)} s)")
Path("evidence/browser_audit/staged_traces.json").write_text(json.dumps(manifest, indent=1))
