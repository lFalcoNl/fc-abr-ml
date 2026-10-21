#!/usr/bin/env python3
"""Coverage of the RC-ABR capacity forecaster's quantiles on open data (Part B diagnostic).

    cd abr_v2 && python ../pipeline/calib8.py <net.pt> --split trainsel|dev6 [--n 400]

Rolls out RC-ABR 6 (candidate h1's settings, the given forecaster) under physics v4 with rule A1, and at every
decision compares each forecast quantile of the mean capacity over each horizon with the realised mean. Prints the
share of realisations below each quantile (calibrated: equal to the quantile level), per horizon, and saves the
per-situation log-ratio residuals so a conformal correction can be fitted (``--save``).
"""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))


def _part(job: tuple[str, str, list[int]]) -> np.ndarray:
    import torch
    torch.set_num_threads(1)
    import ml8
    from abr.config import REAL_TIME_PLAYBACK, Config
    from abr.policy.rcabr6 import features6
    from forecast8 import rollout_a1
    net_path, split, pos = job
    cand = json.loads((PIPE / "candidates6" / "h1.json").read_text())
    import roster8
    pol = roster8.build({"kind": "ml6", "net_path": net_path, "ttp_net": cand["seeds"][0]["ttp_net"], **cand["settings"]})
    grid = pol._grid
    out = []
    for w in ml8.windows(split, pos):
        bw = np.asarray([s.bandwidth_kbps for s in w.samples])
        n = len(bw)

        def record(ps: Any, state: Any) -> None:
            if not state.playing:
                return
            hist = pol._hist
            sizes = hist.sizes_kbit + [state.size_history_kbit[-1]]
            dls = hist.dls_s + [state.download_history_s[-1]]
            rtts = hist.rtts_ms + [state.rtt_ms]
            feats, lvl = features6(sizes, dls, rtts)
            table = np.sort(pol._fc(feats), axis=0)                     # (taus, horizons) log(capacity / lvl)
            t0 = int(ps.t_s)
            real = []
            for g in grid:
                idx = np.arange(t0, t0 + int(g))
                idx = idx % n if REAL_TIME_PLAYBACK else np.minimum(idx, n - 1)
                real.append(np.log(max(bw[idx].mean(), 1.0) / lvl))
            out.append(np.asarray(real)[None, :] - table)               # residual: realised minus forecast quantile

        rollout_a1(pol, w, Config().ladder, record)
    return np.stack(out) if out else np.zeros((0, 15, len(grid)))


def main() -> None:
    from abr.policy.rcabr6 import TAUS6
    ap = argparse.ArgumentParser()
    ap.add_argument("net")
    ap.add_argument("--split", default="trainsel")
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--save", default="")
    a = ap.parse_args()
    pos = list(range(a.n))
    parts = [pos[i::16] for i in range(16)]
    with ProcessPoolExecutor(4) as ex:
        res = np.concatenate(list(ex.map(_part, [(a.net, a.split, p) for p in parts])))
    cover = (res < 0).mean(axis=0)                                       # share of realisations below each quantile
    import torch
    grid = torch.load(str(PIPE.parent / a.net), map_location="cpu")["grid"]
    print(f"{len(res)} situations; share of realised mean capacity below each forecast quantile")
    print("tau    " + " ".join(f"{g:>6g}s" for g in grid))
    for qi, t in enumerate(TAUS6):
        print(f"{t:5.2f}  " + " ".join(f"{cover[qi, j]:7.3f}" for j in range(len(grid))))
    if a.save:
        np.save(a.save, res.astype(np.float32))


if __name__ == "__main__":
    main()
