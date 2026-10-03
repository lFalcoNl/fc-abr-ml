#!/usr/bin/env python3
"""Does a GPS route map predict fades that throughput history cannot? TRAIN+VAL recordings only.

Data: the Norway HSDPA logs (per second: bandwidth, latitude, longitude), every recording EXCEPT
the frozen held-out ones (evidence/data_v11/eval_manifest.json), so nothing from the test pool is
read. Routes are directional folders (bus.ljansbakken-oslo, metro.kalbakken-jernbanetorget, ...).

Event (healthy-link fade onset): the mean bandwidth of the last 3 s is >= 2 Mb/s and some second
in the next HORIZON s is below the lowest rung (0.2 Mb/s).

Predictors, all causal at decision time:
  level    log of the last-3-s mean bandwidth (the best single predictor in the v10/v11 studies)
  map      for every OTHER trip of the same route (leave-one-recording-out): its point nearest to
           the current position (within 150 m); from there, whether that trip faded within
           HORIZON s and its minimum bandwidth over that span. Features: share of other trips that
           faded, mean of their log-minimum, number of trips found.
Logistic regression, cross-validated grouped by recording; AUC by the rank statistic, on the
healthy decisions. Gate (V12 plan): level+map AUC >= 0.80 and >= level AUC + 0.07.

Usage (abr_v2/): PYTHONPATH=src python scripts_gps_fade_feasibility.py evidence/v12/gps_fade_feasibility.json
"""
from __future__ import annotations

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scripts_gps_scenarios as G  # noqa: E402

HORIZON = 12
HEALTHY_KBPS = 2000.0
FLOOR_KBPS = 200.0
RADIUS_M = 150.0
import os
BLOCK = os.environ.get("FADE_LABEL", "block") == "block"


def _xy(lat, lon, lat0):
    """Equirectangular metres (fine at city scale)."""
    return np.column_stack([np.radians(lon) * 6371000.0 * math.cos(math.radians(lat0)),
                            np.radians(lat) * 6371000.0])


def load():
    man = json.loads((Path(__file__).resolve().parent / "evidence/data_v11/eval_manifest.json").read_text())
    held = {w["name"].split("#")[0].split("/")[-1] for w in man["eval_suite"]["windows"]}
    recs = []
    for f in sorted((G.ROOT / "norway_hsdpa_full").glob("*/*.log")):
        if f.stem in held:
            continue
        s = _hold_fill(f.read_text())
        bw = np.array([x[0] for x in s])
        lat = np.array([x[1] for x in s])
        lon = np.array([x[2] for x in s])
        recs.append({"route": f.parent.name, "name": f"{f.parent.name}/{f.stem}", "bw": bw,
                     "lat": lat, "lon": lon})
    return recs, sorted(held)


def _hold_fill(text: str):
    """Per-second (kbps, lat, lon). A log line reports bytes over ``dt`` ms; its rate holds for
    every second it spans (G._hsdpa_like zero-filled those seconds, inventing dead time)."""
    rows = []
    for line in text.splitlines():
        p = line.split()
        if len(p) < 6:
            continue
        try:
            t0, la, lo = float(p[0]), float(p[2]), float(p[3])
        except ValueError:
            try:
                t0, la, lo = float(p[0]), 0.0, 0.0
            except ValueError:
                continue
        nbytes, dt = float(p[4]), float(p[5])
        t0 = t0 / (1000.0 if t0 > 1e11 else 1.0)
        rows.append((t0, la, lo, nbytes * 8.0 / dt if dt > 0 else 0.0))
    if not rows:
        return []
    out, start = [], int(rows[0][0])
    cur = rows[0]
    j = 0
    for s in range(start, int(rows[-1][0]) + 1):
        while j < len(rows) and int(rows[j][0]) <= s:
            cur = rows[j]
            j += 1
        out.append((cur[3], cur[1], cur[2]))
    return out


def future_min(bw: np.ndarray, h: int) -> np.ndarray:
    """LABEL: min over the next h s of the 4-s (one segment) block means (BLOCK=True), or of
    single seconds (BLOCK=False)."""
    if len(bw) < h + 4:
        return np.full(len(bw), np.nan)
    if BLOCK:
        k = np.convolve(bw, np.ones(4) / 4.0, mode="valid")   # k[i] = mean bw[i:i+4]
        out = np.full(len(bw), np.nan)
        for i in range(len(bw) - h):
            out[i] = k[i + 1:i + 1 + h - 3].min()
        return out
    return _future_min_seconds(bw, h)


def _future_min_seconds(bw: np.ndarray, h: int) -> np.ndarray:
    out = np.full(len(bw), np.nan)
    for i in range(len(bw) - h):
        out[i] = bw[i + 1:i + 1 + h].min()
    return out


def features(recs):
    lat0 = float(np.nanmean(np.concatenate([r["lat"][r["lat"] != 0] for r in recs])))
    for r in recs:
        ok = (r["lat"] != 0) & (r["lon"] != 0)
        r["xy"] = _xy(r["lat"], r["lon"], lat0)
        r["ok"] = ok
        r["fmin"] = future_min(r["bw"], HORIZON)
        r["tree"] = cKDTree(r["xy"][ok]) if ok.sum() > 10 else None
        r["okidx"] = np.where(ok)[0]
    by_route = defaultdict(list)
    for r in recs:
        by_route[r["route"]].append(r)
    X, y, grp, route = [], [], [], []
    for gi, r in enumerate(recs):
        others = [o for o in by_route[r["route"]] if o is not r and o["tree"] is not None]
        bw = r["bw"]
        for i in range(3, len(bw) - HORIZON):
            lvl = bw[i - 3:i].mean()
            if lvl < HEALTHY_KBPS or not r["ok"][i] or np.isnan(r["fmin"][i]):
                continue
            faded, logmin = [], []
            for o in others:
                d, j = o["tree"].query(r["xy"][i])
                if d > RADIUS_M:
                    continue
                k = o["okidx"][j]
                if np.isnan(o["fmin"][k]):
                    continue
                faded.append(o["fmin"][k] < FLOOR_KBPS)
                logmin.append(math.log(max(o["fmin"][k], 1.0)))
            n = len(faded)
            X.append([math.log(lvl), float(np.mean(faded)) if n else 0.5,
                      float(np.mean(logmin)) if n else math.log(HEALTHY_KBPS), math.log1p(n)])
            y.append(r["fmin"][i] < FLOOR_KBPS)
            grp.append(gi)
            route.append(r["route"])
    return np.asarray(X), np.asarray(y, dtype=float), np.asarray(grp), np.asarray(route)


def auc(score, y):
    pos, neg = score[y == 1], score[y == 0]
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    ranks = np.argsort(np.argsort(np.concatenate([pos, neg]))) + 1
    return float((ranks[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def logreg_cv(X, y, grp, folds=5, seed=0):
    """Grouped-by-recording CV with the project's own L2 logistic regression
    (scripts_fade_predictability.logreg), so the AUCs compare with the v10/v11 studies."""
    from scripts_fade_predictability import logreg
    recs = np.unique(grp)
    rng = np.random.default_rng(seed)
    rng.shuffle(recs)
    pred = np.zeros(len(y))
    for f in range(folds):
        te = np.isin(grp, recs[f::folds])
        pred[te] = logreg(X[~te], y[~te])(X[te])
    return pred


def main() -> None:
    out = Path(sys.argv[1])
    recs, held = load()
    X, y, grp, route = features(recs)
    res = {"label": "block" if BLOCK else "second", "recordings": len(recs), "held_out_excluded": held, "decisions": int(len(y)),
           "fade_onsets": int(y.sum()), "horizon_s": HORIZON}
    p_level = logreg_cv(X[:, :1], y, grp)
    p_map = logreg_cv(X[:, 1:], y, grp)
    p_both = logreg_cv(X, y, grp)
    res.update(auc_level=auc(p_level, y), auc_map=auc(p_map, y), auc_level_plus_map=auc(p_both, y),
               map_coverage=float((X[:, 3] > 0).mean()))
    res["gate_pass"] = bool(res["auc_level_plus_map"] >= 0.80
                            and res["auc_level_plus_map"] >= res["auc_level"] + 0.07)
    res["per_route"] = {}
    for rt in sorted(set(route)):
        m = route == rt
        res["per_route"][rt] = {"decisions": int(m.sum()), "onsets": int(y[m].sum()),
                                "auc_level": auc(p_level[m], y[m]),
                                "auc_level_plus_map": auc(p_both[m], y[m])}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "per_route"}, indent=1))
    for rt, v in res["per_route"].items():
        print(f"{rt:45s} n={v['decisions']:6d} onsets={v['onsets']:4d} level={v['auc_level']:.3f} "
              f"level+map={v['auc_level_plus_map']:.3f}")


if __name__ == "__main__":
    main()
