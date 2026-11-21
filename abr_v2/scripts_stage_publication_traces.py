#!/usr/bin/env python3
"""Stage the publication browser campaign's traces: ONE window per independent recording of the
frozen GPS test pool (evidence/gps_scenarios/scenarios.json, eb0711a), chosen by a fixed rule:
the earliest window of the recording (lowest piece, then lowest window index) that the project
loader produces. Profile ``real_pub``, seeds 0..N-1 in pool order. A sha256 manifest is written.
Usage: ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src:. python scripts_stage_publication_traces.py
"""
import hashlib, json, re, sys
from pathlib import Path
sys.argv = sys.argv[:1]
import scripts_score_gps_scenarios as S

repo = Path(__file__).resolve().parent.parent
out = repo / "backend/experiments/traces/generated/real_pub"
out.mkdir(parents=True, exist_ok=True)
T = S._traces(repo)
pool = json.loads(Path("evidence/gps_scenarios/scenarios.json").read_text())["pool"]

def order(c):
    m = re.search(r"_p(\d+)$", c["recording"])
    return (int(m.group(1)) if m else 0, int(c["window"].rsplit("#", 1)[1]))

chosen = {}
for c in pool:
    if c["window"] not in T:
        continue
    k = re.sub(r"_p\d+$", "", c["recording"])
    if k not in chosen or order(c) < order(chosen[k]):
        chosen[k] = c
manifest = []
for seed, (rec, c) in enumerate(sorted(chosen.items(), key=lambda kv: (kv[1]["network"], kv[0]))):
    t = T[c["window"]]
    data = [{"t": i, "bw": round(x.bandwidth_kbps, 2), "bandwidth": round(x.bandwidth_kbps, 2),
             "latency": x.rtt_ms, "rtt": x.rtt_ms, "jitter": 0, "packet_loss": 0, "queue_delay": 0,
             "cross_traffic": 0, "phase": "measured"} for i, x in enumerate(t.samples)]
    (out / f"real_pub_seed{seed}.json").write_text(json.dumps({
        "type": "real_pub", "seed": seed, "duration": len(data),
        "metadata": {"schema_version": 3, "substrate": "real_measured_trace", "source_recording": c["window"],
                     "recording": rec, "network": c["network"], "mode": c["mode"],
                     "note": "bandwidth measured; other channels constant"}, "data": data}))
    manifest.append({"seed": seed, "recording": rec, "window": c["window"], "network": c["network"],
                     "mode": c["mode"], "sha256_bw": hashlib.sha256(json.dumps([d["bw"] for d in data]).encode()).hexdigest(),
                     "file": f"backend/experiments/traces/generated/real_pub/real_pub_seed{seed}.json"})
Path("evidence/browser_audit/publication").mkdir(parents=True, exist_ok=True)
Path("evidence/browser_audit/publication/staged_traces.json").write_text(json.dumps(manifest, indent=1))
from collections import Counter
print(len(manifest), "recordings staged:", dict(Counter(m["network"] for m in manifest)))
