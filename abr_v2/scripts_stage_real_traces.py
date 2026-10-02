#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stage the real Norway and Belgium traces into the browser testbed's layout.

The testbed resolves a trace as
``backend/experiments/traces/generated/<profile>/<profile>_seed<N>.json`` with
the schema the generator writes: a per-tick ``data`` array carrying bandwidth,
latency and the cross-layer channels.

The real datasets measure BANDWIDTH ONLY. Neither records RTT, queueing delay,
jitter, loss or cross traffic, so those are written as the same constants the
simulator uses: a technology-typical RTT and neutral values for the rest. They
are NOT synthesised from the bandwidth series, because deriving a queueing
signal from the series the controller is trying to predict would manufacture
the precursor that the synthetic generator supplies by construction, and would
destroy the independence that makes a real-trace run worth running.

Each evaluation window becomes one seed under its dataset's profile, so the
browser campaign runs the same episodes as the trace-level evaluation.

Usage: PYTHONPATH=src python scripts_stage_real_traces.py [--limit N]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from abr.data.real_traces import DATASETS, eval_suite

_RTT_MS = {"norway_3g": 100.0, "belgium_4g": 45.0}
_OUT = "backend/experiments/traces/generated"


def main() -> None:
    """Write every real evaluation window as a testbed trace file."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="stage at most N windows per dataset")
    args = ap.parse_args()

    repo = Path(__file__).resolve().parent.parent
    out_root = repo / _OUT
    suite = eval_suite(repo)
    cites = {d.key: f"{d.citation} (DOI {d.doi})" for d in DATASETS}

    counts: dict[str, int] = {}
    written = []
    for trace in suite:
        key = trace.name.split("/")[0]
        if args.limit and counts.get(key, 0) >= args.limit:
            continue
        seed = counts.get(key, 0)
        counts[key] = seed + 1
        profile = f"real_{key}"
        d = out_root / profile
        d.mkdir(parents=True, exist_ok=True)
        rtt = _RTT_MS[key]
        data = [
            {
                "t": i, "bw": round(s.bandwidth_kbps, 2), "bandwidth": round(s.bandwidth_kbps, 2),
                "latency": rtt, "rtt": rtt,
                # not measured by either dataset; see the module docstring
                "jitter": 0, "packet_loss": 0, "queue_delay": 0, "cross_traffic": 0,
                "phase": "measured",
            }
            for i, s in enumerate(trace.samples)
        ]
        payload = {
            "type": profile, "seed": seed, "duration": len(data),
            "metadata": {
                "schema_version": 3,
                "substrate": "real_measured_trace",
                "source_recording": trace.name,
                "dataset": key,
                "citation": cites[key],
                "unmeasured_channels": ["rtt (constant by technology)", "queue_delay",
                                        "jitter", "packet_loss", "cross_traffic"],
                "note": ("bandwidth is measured; the other channels are constants, not "
                         "derived from the bandwidth series"),
            },
            "data": data,
        }
        path = d / f"{profile}_seed{seed}.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        written.append(path)

    for key, n in sorted(counts.items()):
        print(f"  real_{key}: {n} windows -> {out_root / ('real_' + key)}")
    print(f"  {len(written)} trace files staged")
    print(f"  profiles: {','.join('real_' + k for k in sorted(counts))}")
    print(f"  seeds:    {','.join(str(i) for i in range(max(counts.values())))}")


if __name__ == "__main__":
    main()
