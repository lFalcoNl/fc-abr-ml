#!/usr/bin/env python3
"""R11: the real player's progress noise, as whole per-download sequences of real over trace kbit at each second.

    cd abr_v2 && python ../pipeline/r11_noise.py r10b_obs      # -> p11_models/progress_noise.npz

From an observe-only real run (``realplayer11`` Observe mode: no download is ever abandoned, so each checked
download's progress is seen to its end), every checked download gives one sequence: at each whole second k = 1..12
of the download, the kbit the browser had received over the kbit the window's trace delivers by then from the
request plus the measured time to first byte (``abandon._deliver``, as the simulator). Seconds where the trace has
delivered nothing yet, or after the download ended, are NaN. ``abandonnet11.py`` samples these sequences to give
simulated downloads the real player's progress.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))
K = 12


def main() -> None:
    import gate_rp9 as g
    import puffer6
    import r11_progress

    from abr.eval.abandon import _deliver
    tag = sys.argv[1]
    run = REPO / "realplayer11" / "runs"
    idx = json.loads((run / f"{tag}.indices.json").read_text())
    puffer6.FIRST_DAY["rp9"], puffer6.KEEP6["rp9"] = g.first_day(), g.WINDOWS      # burned since R11-start
    puffer6.SEALED_OK = True
    logs = {e["i"]: e["logs"]["ml"]["log"] for e in g.log_lines(run / f"{tag}.jsonl.logs.jsonl.gz")}
    wins = dict(zip(sorted(logs), puffer6.load("rp9", [idx[j] for j in sorted(logs)])))
    sizes = json.loads((REPO / "realplayer" / "media" / "manifest.json").read_text())["sizes_bytes"]
    seqs = []
    for (sid, j), cs in r11_progress.checks_by_download(tag).items():
        pos = int(sid.split("-")[0][1:])
        if pos not in logs or j >= len(logs[pos]):
            continue
        x, w = logs[pos][j], wins[pos]
        size = sizes[x["rung"]][x["k"]] * 8 / 1000.0
        ttfb = next((c["ttfb_s"] for c in cs if c["ttfb_s"] is not None), None)
        if ttfb is None:
            continue
        r = np.full(K, np.nan, np.float32)
        for c in cs:
            k = int(c["sec"])
            if 1 <= k <= K:
                tr = _deliver(w, x["request_t"], size, ttfb, True, stop_at=x["request_t"] + k)[1]
                if tr > 0:
                    r[k - 1] = c["got_kbit"] / tr
        if not np.isnan(r).all():
            seqs.append(r)
    out = np.stack(seqs)
    dest = PIPE / "p11_models" / "progress_noise.npz"
    dest.parent.mkdir(exist_ok=True)
    np.savez(dest, ratio=out, source=np.array([tag]))
    q = [np.nanquantile(out[:, k], [0.1, 0.5, 0.9]).round(3).tolist() for k in range(4)]
    print(f"{len(out)} sequences -> {dest.relative_to(REPO)}; seconds 1-4 q10/50/90: {q}")


if __name__ == "__main__":
    main()
