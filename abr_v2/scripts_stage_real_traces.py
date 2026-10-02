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

    # Which windows to stage when a limit is given. Taking the first N per dataset is
    # deterministic but it is the easy PREFIX of the suite order, which would quietly
    # make the browser sample easier than the trace-level analysis it accompanies. The
    # sample is instead an even stride across each dataset's windows, plus, explicitly,
    # the window the trace-level analysis names as the controller's worst episode. That
    # is the opposite of cherry-picking: the known weakness is in the browser sample by
    # construction, and the selection is reproducible from this code alone.
    WORST = "norway_3g/metro/report.2010-09-13_1046CEST#1"
    if args.limit:
        by_key: dict[str, list] = {}
        for t in suite:
            by_key.setdefault(t.name.split("/")[0], []).append(t)
        chosen: list = []
        for key, traces in by_key.items():
            n = min(args.limit, len(traces))
            idx = [round(i * (len(traces) - 1) / max(1, n - 1)) for i in range(n)] if n > 1 else [0]
            picked = [traces[i] for i in dict.fromkeys(idx)]
            forced = [t for t in traces if t.name == WORST]
            if forced and forced[0] not in picked:
                picked[-1] = forced[0]          # spend the last slot on the worst episode
            chosen.extend(picked)
        order = {t.name: i for i, t in enumerate(suite)}
        suite = sorted(chosen, key=lambda t: order[t.name])
        args.limit = 0                           # the selection is already made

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
