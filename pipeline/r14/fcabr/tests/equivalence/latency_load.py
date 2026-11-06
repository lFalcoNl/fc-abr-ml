"""Per-decision latency under load: N copies of latency.py in parallel, one per core (taskset), pooled.

Models a browser machine running N lanes at once (each lane = one decider process). Writes
results/LATENCY_LOAD<N>.json: per configuration, the pooled n/median/p95/p99/max and each lane's p99.

    OMP_NUM_THREADS=1 FCABR_W3=... R15_PLAN_K=76 python3 -I tests/equivalence/latency_load.py N CONFIG [...]
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def main() -> int:
    n, configs = int(sys.argv[1]), sys.argv[2:]
    with tempfile.TemporaryDirectory() as tmp:
        outs = [Path(tmp) / f"lane{i}.json" for i in range(n)]
        procs = [
            subprocess.Popen(
                ["taskset", "-c", str(i), sys.executable, "-I", str(HERE / "latency.py"), *configs],
                env={**os.environ, "FCABR_LATENCY_OUT": str(outs[i]), "OMP_NUM_THREADS": "1"},
                stdout=subprocess.DEVNULL,
            )
            for i in range(n)
        ]
        if any(p.wait() for p in procs):
            raise RuntimeError("a lane failed")
        lanes = [json.loads(o.read_text()) for o in outs]
    res = {}
    for c in configs:
        d = np.concatenate([np.asarray(lane[c]) for lane in lanes])
        res[c] = {
            "lanes": n,
            "n": len(d),
            "median_ms": float(np.median(d)),
            "p95_ms": float(np.percentile(d, 95)),
            "p99_ms": float(np.percentile(d, 99)),
            "max_ms": float(d.max()),
            "lane_p99_ms": [float(np.percentile(lane[c], 99)) for lane in lanes],
        }
        print(c, res[c], flush=True)
    f = HERE / "results" / f"LATENCY_LOAD{n}.json"
    prev = json.loads(f.read_text()) if f.exists() else {}
    f.write_text(json.dumps({**prev, **res}, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
