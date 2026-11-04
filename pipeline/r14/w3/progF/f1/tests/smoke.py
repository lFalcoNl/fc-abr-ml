#!/usr/bin/env python3
"""Smoke run on <= 3 train6 recordings, 1 epoch (timings + sizes for projections).  NOT a result: tiny data.

  cd /home/user/fc-abr-ml && python3 -I pipeline/r14/w3/progF/f1/tests/smoke.py OUT_DIR [--epochs 1]

Picks the first three recordings (allowed positions only) with 2..4 windows, at least one of them containing a slow ground-truth window; builds the dataset
(all behaviours), trains each architecture for --epochs on recording A, early-stops on B, tests on C (and conformal-calibrates on B), evaluates the CURRENT
forecaster (rc8_g8c_s0, plain and rq) on C.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

F1 = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(F1))
import dataset as D  # noqa: E402
import eval_baseline as EB  # noqa: E402
import fcommon as F  # noqa: E402
import metrics as M  # noqa: E402
import models as MD  # noqa: E402
import train as T  # noqa: E402


def pick_recordings(n: int = 3) -> list[list[int]]:
    z = np.load(F.CACHE / "windows6_train6.npz")
    names = [str(x) for x in z["names"]]
    by: dict[str, list[int]] = {}
    for p in F.TRAIN6_POSITIONS:
        by.setdefault(F.recording_of(names[p]), []).append(p)
    cands = [ps for ps in by.values() if 2 <= len(ps) <= 4]
    chosen: list[list[int]] = []
    slow_seen = False
    for ps in cands:
        slow = any(F.w4b_window(z["cap"][p]) for p in ps)
        if len(chosen) == n - 1 and not slow_seen and not slow:
            continue                                       # make sure one slow recording is among the three
        chosen.append(ps)
        slow_seen |= slow
        if len(chosen) == n:
            break
    return chosen


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--epochs", type=int, default=1)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    F.repo_imports()
    recs = pick_recordings()
    positions = sorted(p for ps in recs for p in ps)
    print("recordings (positions):", recs)
    rep: dict = {"positions": recs}
    t = time.time()
    D.build(0, 1, out, D.behaviour_specs(), 1, 10 ** 6, 1, positions)           # one block holding all chosen positions
    rep["dataset_seconds"] = time.time() - t
    files = D.shard_files(out)
    rep["disk_bytes"] = sum(f.stat().st_size for f in files)
    data = D.Data(files)
    rep["n_examples"], rep["n_windows"], rep["n_recordings"] = len(data), len(positions), len(set(data["rec_id"].tolist()))
    rep["sec_per_window_all_behaviours"] = rep["dataset_seconds"] / len(positions)
    rep["bytes_per_example"] = rep["disk_bytes"] / len(data)
    print(f"dataset: {len(data)} examples, {rep['dataset_seconds']:.0f}s ({rep['sec_per_window_all_behaviours']:.1f}s/window), {rep['disk_bytes'] / 1e6:.2f} MB")
    rid = data["rec_id"]
    order = [int(np.unique(rid[data["pos"] == ps[0]])[0]) for ps in recs]
    sp = {"train": np.flatnonzero(rid == order[0]), "es": np.flatnonzero(rid == order[1]), "cal": np.flatnonzero(rid == order[1]),
          "test": np.flatnonzero(rid == order[2])}
    rep["split_sizes"] = {k: len(v) for k, v in sp.items()}
    rep["slow_on_share_test"] = float(data["slow_on"][sp["test"]].mean())
    rep["models"] = {}
    for arch in ("gru", "tcn", "transformer", "mlp"):
        t = time.time()
        net, info = T.fit(data, sp["train"], sp["es"], arch, epochs=a.epochs, bs=256, patience=5)
        ev, _ = T.evaluate(net, data, sp)
        sec = info["history"][0]["sec"]
        rep["models"][arch] = {"params": info["params"], "epoch_seconds": sec, "ex_per_s_train": len(sp["train"]) / sec, "eval": ev}
        r = ev["raw"]["all"]
        print(f"{arch}: params {info['params']} epoch {sec:.1f}s ({len(sp['train']) / sec:.0f} ex/s) test pinball {r['pinball']:.4f} cov P05/P10/P20/P50 "
              f"{r['cov']['P05']['mean']:.3f}/{r['cov']['P10']['mean']:.3f}/{r['cov']['P20']['mean']:.3f}/{r['cov']['P50']['mean']:.3f} (SMOKE, tiny data)")
    # current forecaster on the same test examples
    test = sp["test"]
    sl = data["slow_on"][test] == 1
    pt = EB.baseline_tables(data["feats"][test], 0)
    caps = {int(p): data.win_cap_of(int(p)) for p in np.unique(data["pos"][test])}
    rep["baseline"] = {}
    for name, tab in (("plain", pt), ("rq", EB.apply_rq(pt, sl))):
        s = M.summarise(tab, data["y"][test], data["valid"][test], sl)
        s["dip"] = M.dip_lead(tab, data["lvl"][test], data["t0"][test], data["roll"][test], data["pos"][test], caps, slow=sl)
        rep["baseline"][name] = s
        r = s["all"]
        print(f"baseline {name}: pinball {r['pinball']:.4f} cov P05/P10/P20/P50 {r['cov']['P05']['mean']:.3f}/{r['cov']['P10']['mean']:.3f}/"
              f"{r['cov']['P20']['mean']:.3f}/{r['cov']['P50']['mean']:.3f} dip n={s['dip']['n_onsets']} miss {s['dip']['miss_rate']:.2f} (SMOKE, tiny data)")
    (out / "smoke_report.json").write_text(json.dumps(rep, indent=1, default=float))


if __name__ == "__main__":
    main()
