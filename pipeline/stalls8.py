#!/usr/bin/env python3
"""Where the ML stalls (Part B diagnostic, open splits only): per-decision predicted stall risk against outcome.

    cd abr_v2 && python ../pipeline/stalls8.py <spec.json> --split trainsel|dev6|devcheck [--n 500] [--save out.npz]

Rolls out one ml6 spec under physics v4 with rule A1 and, at every playing decision, records for every rung the
model's own probability that the next download outlasts the buffer it starts with (the DP's h = 0 mixture: capacity
quantile atoms with weight 1 - ttp_mix, the TTP bins with weight ttp_mix), the chosen and delivered rung, the
abandonment, the start buffer, the download time and the stall. Prints the calibration of the chosen rung's
predicted risk and a breakdown of the stalls.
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


def risk(pol: Any, state: Any) -> tuple[np.ndarray, np.ndarray]:
    """(per-rung predicted P(download > start buffer), per-rung median predicted download time)."""
    from abr.config import REAL_TIME_PLAYBACK
    from abr.policy.rcabr6 import features6
    from abr.policy.ttp_mpc import BIN_TIMES, history_features, with_size
    lad, cfg = pol._lad, pol.cfg
    sizes, dls, rtts = pol._hist.sizes_kbit, pol._hist.dls_s, pol._hist.rtts_ms
    feats, lvl = features6(sizes, dls, rtts, cfg.context)
    table = np.sort(pol._fc(feats), axis=0)
    rates = pol.segment_rates(np.exp(table) * lvl)[:, 0]
    start = min(state.buffer_s, lad.buffer_cap_s - lad.segment_duration_s) if REAL_TIME_PLAYBACK else state.buffer_s
    size = np.asarray(state.sizes_ahead_kbit[0])
    dl = state.rtt_ms / 1000.0 + size[None, :] / rates[:, None]                       # (taus, rungs)
    p_fc = (pol._w[:, None] * (dl > start)).sum(axis=0)
    med = dl[len(dl) // 2]
    if cfg.ttp_mix > 0:
        hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                              min(rtts) if rtts else state.rtt_ms)
        p_t = pol._ttp[0].probs(np.stack([with_size(hf, s) for s in size]))
        p_ttp = (p_t * (BIN_TIMES[None, :] > start)).sum(axis=1)
        return (1 - cfg.ttp_mix) * p_fc + cfg.ttp_mix * p_ttp, med
    return p_fc, med


def _part(job: tuple[dict[str, Any], str, list[int]]) -> list[dict[str, Any]]:
    import torch
    torch.set_num_threads(1)
    import ml8
    import roster8
    from abr.config import Config
    from abr.eval.simulator import PlayerState, _sample_at, build_state, n_segments_for, player_step
    from abr.policy.lcb import ConformalLCB
    spec, split, pos = job
    lad = Config().ladder
    pol = roster8.build(spec)
    out = []
    for p, w in zip(pos, ml8.windows(split, pos), strict=True):
        ps = PlayerState(lcb=ConformalLCB(Config().policy.step_delta))
        pol.reset()
        for k in range(n_segments_for(w, lad)):
            rung, rec = 0, None
            if k:
                state = build_state(ps, _sample_at(w, ps.t_s), 10, None, "v4", lad)
                rung = max(0, min(lad.n_rungs - 1, int(pol.decide(state))))
                if state.playing:
                    pr, med = risk(pol, state)
                    rec = {"w": p, "k": k, "buf": state.buffer_s, "rung": rung, "p": pr.tolist(), "med": med.tolist(),
                           "last": state.last_rung}
            step = player_step(ps, w, lad, rung, abandon=True)
            if rec is not None:
                rec.update(got=step.rung, ab=step.abandoned, dl=step.download_time_s, stall=step.rebuffer_s)
                out.append(rec)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--split", default="trainsel")
    ap.add_argument("--n", type=int, default=500)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--save", default="")
    a = ap.parse_args()
    spec = json.loads(Path(a.spec).read_text())
    pos = list(range(a.n))
    parts = [pos[i::a.workers * 4] for i in range(a.workers * 4)]
    with ProcessPoolExecutor(a.workers) as ex:
        recs = [r for part in ex.map(_part, [(spec, a.split, p) for p in parts]) for r in part]
    p = np.array([r["p"][r["rung"]] for r in recs])
    st = np.array([r["stall"] for r in recs])
    print(f"{len(recs)} playing decisions in {a.n} windows; {int((st > 1e-6).sum())} stalls, "
          f"{len({r['w'] for r in recs if r['stall'] > 1e-6})} stalled windows")
    print("predicted P(stall) of the chosen rung -> realised stall frequency")
    for lo, hi in ((0, 1e-4), (1e-4, 0.005), (0.005, 0.02), (0.02, 0.05), (0.05, 0.1), (0.1, 0.2), (0.2, 1.01)):
        m = (p >= lo) & (p < hi)
        if m.any():
            print(f"  [{lo:.4f},{hi:.3f})  n={int(m.sum()):6d}  mean pred {p[m].mean():.4f}  realised {(st[m] > 1e-6).mean():.4f}"
                  f"  stall s/decision {st[m].mean():.4f}")
    s = [r for r in recs if r["stall"] > 1e-6]
    if s:
        print("stalls: rung chosen -> delivered, abandoned, start buffer, download s, stall s, pred P, lowest rung's P")
        for r in sorted(s, key=lambda r: -r["stall"])[:40]:
            print(f"  w{r['w']:5d} k{r['k']:2d}  {r['rung']}->{r['got']} ab={int(r['ab'])}  buf {r['buf']:5.2f}  "
                  f"dl {r['dl']:6.2f}  stall {r['stall']:6.2f}  p {r['p'][r['rung']]:.4f}  p0 {r['p'][0]:.4f}  "
                  f"med {r['med'][r['rung']]:.2f}")
        rungs = np.array([r["rung"] for r in s])
        print("chosen rung of stalls:", np.bincount(rungs, minlength=len(recs[0]["p"])).tolist(),
              " abandoned:", int(sum(r["ab"] for r in s)),
              " stalls with the lowest rung chosen:", int((rungs == 0).sum()))
    if a.save:
        np.savez(a.save, **{k: np.array([r[k] for r in recs]) for k in recs[0]})


if __name__ == "__main__":
    main()
