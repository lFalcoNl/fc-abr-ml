#!/usr/bin/env python3
"""Program F1: the CURRENT forecaster on the F1 held-out examples, same metrics as train.py.  Development only.

  python3 -I eval_baseline.py --data DIR [--folds 0,1,2,3,4] [--seeds 0] [--max-n N] [--out FILE.json]

The forecaster of the anchor variant srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2 (candidate15 / sim14 frozen sw15 variant): the quantile MLP
pipeline/p8_models/rc8_g8c_s{seed}.pt (R.cand15(seed, lv) builds ml_s{seed}, whose net_path is that file) on features6(context=True), whose table the
planner sorts over the quantile axis (np.sort(..., axis=0)); with lever rq the table is passed through recal15's RQForecaster (mode "cond": the slow / normal
level map by the online W4b flag).  Both are applied here to the stored features6 vectors of the examples (feats), so no simulator is run.
Rows reported: "plain" (no rq), "rq" (anchor), and, for fairness against the new models, plain + pooled split-conformal fitted on the calibration fold
(fold (f + 1) % 5, as train.py).
CAVEAT (printed in the output): rc8_g8c was trained on train6 {0..7999, 10000..29999} -- the very windows of these examples (positions 8000..9999, its only
unseen train6 range, are excluded by the F1 rules) and the rq map was fitted on windows from the same positions, so the baseline is IN-SAMPLE here, i.e.
flattered relative to the new models, which are scored out-of-fold (recording-grouped).
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dataset as D  # noqa: E402
import fcommon as F  # noqa: E402
import metrics as M  # noqa: E402

NET = "pipeline/p8_models/rc8_g8c_s{seed}.pt"
RQ_PY = F.W3 / "recal15" / "rq.py"
RQ_MAP = F.W3 / "recal15" / "rq_map.json"


def load_rq():
    sp = importlib.util.spec_from_file_location("rq15", RQ_PY)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)                      # type: ignore[union-attr]
    return m


def baseline_tables(feats: np.ndarray, seed: int, bs: int = 8192) -> np.ndarray:
    """(N, 15, 12) sorted log relative capacity tables of rc8_g8c_s{seed} (float64)."""
    F.repo_imports()
    from abr.training.capacity6 import load
    net, _ = load(str(F.REPO / NET.format(seed=seed)))
    assert list(net.grid) == F.GRID.tolist() and net.d_in == F.N_FEAT6C
    out = []
    with torch.no_grad():
        for i in range(0, len(feats), bs):
            out.append(net(torch.as_tensor(feats[i:i + bs], dtype=torch.float32)).numpy().reshape(-1, F.NQ, F.NH))
    return np.sort(np.concatenate(out).astype(np.float64), axis=1)


def apply_rq(tables: np.ndarray, slow: np.ndarray) -> np.ndarray:
    rq = load_rq()
    maps = rq.load_map(RQ_MAP)["h"]
    out = np.empty_like(tables)
    for n in range(len(tables)):
        out[n] = rq.apply_map(tables[n], maps["slow" if slow[n] else "normal"])
    return out


def run(a) -> dict:
    data = D.Data(D.shard_files(Path(a.data)))
    folds = [int(x) for x in a.folds.split(",")]
    res: dict = {"caveat": "baseline is in-sample on train6 {0..7999,10000..29999}; new models are scored out-of-fold", "folds": folds, "seeds": {}}
    for seed in [int(s) for s in a.seeds.split(",")]:
        r = {}
        for tf in folds:
            test = np.flatnonzero(data["fold"] == tf)
            cal = np.flatnonzero(data["fold"] == (tf + 1) % F.N_FOLDS)
            rng = np.random.default_rng(0)
            if a.max_n and len(test) > a.max_n:
                test = np.sort(rng.choice(test, a.max_n, replace=False))
            if a.max_n and len(cal) > a.max_n:
                cal = np.sort(rng.choice(cal, a.max_n, replace=False))
            sl = data["slow_on"][test] == 1
            pt = baseline_tables(data["feats"][test], seed)
            pc = baseline_tables(data["feats"][cal], seed) if len(cal) else None
            y, v = data["y"][test], data["valid"][test]
            cf = M.ConformalRecal(False).fit(pc, data["y"][cal], data["valid"][cal]) if len(cal) else None
            caps = {int(p): data.win_cap_of(int(p)) for p in np.unique(data["pos"][test])}
            row = {}
            variants = [("plain", pt), ("rq", apply_rq(pt, sl))] + ([("plain+conformal", cf.apply(pt))] if cf is not None else [])
            for name, tab in variants:
                row[name] = M.summarise(tab, y, v, sl)
                row[name]["dip"] = M.dip_lead(tab, data["lvl"][test], data["t0"][test], data["roll"][test], data["pos"][test], caps, slow=sl)
            r[f"fold{tf}"] = row
        res["seeds"][str(seed)] = r
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1))
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--folds", default="0,1,2,3,4")
    ap.add_argument("--seeds", default="0")
    ap.add_argument("--max-n", type=int, default=None, help="subsample test / calibration examples per fold (rq is a python loop)")
    ap.add_argument("--out", default=None)
    r = run(ap.parse_args())
    for s, rr in r["seeds"].items():
        for f, row in rr.items():
            for name, m in row.items():
                al, sw = m["all"], m.get("slow", {})
                print(f"seed {s} {f} {name:16s} pinball {al['pinball']:.4f} slow {sw.get('pinball', float('nan')):.4f}  "
                      f"cov P05/P10/P20/P50 {al['cov']['P05']['mean']:.3f}/{al['cov']['P10']['mean']:.3f}/{al['cov']['P20']['mean']:.3f}/{al['cov']['P50']['mean']:.3f}  "
                      f"slow P10 {sw.get('cov', {}).get('P10', {}).get('mean', float('nan')):.3f}  dip miss {m['dip']['miss_rate']:.3f} lead {m['dip']['lead_mean_s']:.2f}s")
