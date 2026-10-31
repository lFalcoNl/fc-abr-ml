#!/usr/bin/env python3
"""R13 development screen: r11c seed 0 with RC-ABR 13 options on a subset of a development split (simulator v5).

    cd abr_v2 && python ../pipeline/r13_variants.py rp9 600 '{"max_up": 2}' '{"max_up_after": 2, "after_n": 3}' ...

Prints per variant the means of the main metrics on windows 0..n-1 (r11c seed 0 = '{}'), rows cached in
p13_runs/<split>/screen_<hash>.jsonl."""
from __future__ import annotations

import hashlib
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))
import numpy as np  # noqa: E402

import r13  # noqa: E402

K = ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "bitrate_mbps", "switches", "p1203", "ssim_db", "abandons")
_G: dict = {}


def _init(split, n, spec):
    import torch

    import specs13
    torch.set_num_threads(1)
    _G.update(w=r13.r9.windows(split, list(range(n))), p=specs13.build(spec), tcp=specs13.tcp_stats())


def _one(i):
    return {"i": i, "m": r13.play_one(_G["p"], _G["w"][i], _G["tcp"])}


def main():
    split, n = sys.argv[1], int(sys.argv[2])
    import cand13
    base = cand13.specs("r11c")["ml_s0"]
    for v in sys.argv[3:]:
        extra = json.loads(v)
        spec = {**base, **extra}
        h = hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:10]
        path = r13.RUNS / split / f"screen_{h}.jsonl"
        done = {}
        if path.exists():
            done = {e["i"]: e["m"] for e in map(json.loads, path.read_text().splitlines())}
        todo = [i for i in range(n) if i not in done]
        if todo:
            path.parent.mkdir(parents=True, exist_ok=True)
            with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_init,
                                     initargs=(split, n, spec)) as ex, path.open("a") as fh:
                for r in ex.map(_one, todo, chunksize=4):
                    fh.write(json.dumps(r) + "\n")
                    done[r["i"]] = r["m"]
        print(f"{v:45s} " + " ".join(f"{k} {np.mean([done[i][k] for i in range(n)]):.4f}" for k in K), flush=True)


if __name__ == "__main__":
    main()
