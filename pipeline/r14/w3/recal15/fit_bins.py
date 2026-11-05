"""Audit-1 V3: data-driven level-bin recalibration maps (replaces the W4b-copied slow/normal flag of lever rq).  Development only.

The bin of a decision is the tercile of the forecaster's OWN level lvl (kbit/s, the features6 level every forecast is relative to): thresholds = the 1/3 and 2/3
quantiles of lvl over the calibration decisions (collect.py on lists/cal_train6.json: no SEL/CONF/reserve recording), times x (sensitivity 0.7 / 1.3).
One level map per bin (rq.fit_level_map of the PITs), same conventions as fit.py.  Held-out check: 2-fold cross-fit BY RECORDING (fit.py's folds), coverage of
P05/P10/P20/P50 for none / all / cond / bins, reported by window stratum (the stratum is used for REPORTING only, never for the map).
  python3 -I fit_bins.py CAL_TABLES.npz --x 1.0 [--out rq_map_bins_x1.json] [--report coverage_bins_x1.json]"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fit as FT  # noqa: E402
import rq  # noqa: E402

SHOW = FT.SHOW


def thresholds(lvl, x):
    return [float(v) * x for v in np.quantile(lvl, [1 / 3, 2 / 3])]


def bin_of(lvl, th):
    return np.searchsorted(th, lvl, side="right")


def fit_bin_maps(p, b, idx, nb):
    return {f"b{i}": rq.fit_level_map(p[idx[b[idx] == i]]) for i in range(nb)}


def apply_bins(tab, b, maps):
    out = np.empty_like(tab)
    for n in range(len(tab)):
        out[n] = rq.apply_map(tab[n], maps[f"b{b[n]}"])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cal")
    ap.add_argument("--x", type=float, default=1.0)
    ap.add_argument("--out", default=None)
    ap.add_argument("--report", default=None)
    a = ap.parse_args()
    out = Path(a.out or HERE / f"rq_map_bins_x{a.x:g}.json")
    rep_p = Path(a.report or HERE / f"coverage_bins_x{a.x:g}.json")
    d = FT.load(a.cal)
    p = FT.pits(d)
    strata = {"slow_windows": d["stratum"] == 1, "normal_windows": d["stratum"] == 0}
    nb = 3
    held = {m: np.empty_like(d["table"]) for m in ("all", "cond", "bins")}
    th_f = {}
    for f in (0, 1):
        tr, te = np.flatnonzero(d["fold"] != f), np.flatnonzero(d["fold"] == f)
        th = thresholds(d["lvl"][tr], a.x)                          # thresholds fitted on the training fold only
        th_f[str(f)] = th
        b = bin_of(d["lvl"], th)
        maps = FT.fit_maps(d, p, tr)
        bm = fit_bin_maps(p, b, tr, nb)
        sub = {k: v[te] for k, v in d.items() if isinstance(v, np.ndarray) and len(v) == len(p)}
        held["all"][te] = FT.recal(sub, maps, "all")
        held["cond"][te] = FT.recal(sub, maps, "cond")
        held["bins"][te] = apply_bins(d["table"][te], b[te], bm)
    rep = {"x": a.x, "cal_tables_sha256": hashlib.sha256(Path(a.cal).read_bytes()).hexdigest(), "fold_thresholds": th_f,
           "heldout_none": FT.report_cov("none", d, d["table"], strata)}
    for m in held:
        rep[f"heldout_{m}"] = FT.report_cov(m, d, held[m], strata)
    th = thresholds(d["lvl"], a.x)
    b = bin_of(d["lvl"], th)
    bm = fit_bin_maps(p, b, np.arange(len(p)), nb)
    rep["bin_share"] = {sn: [float((b[st] == i).mean()) for i in range(nb)] for sn, st in strata.items()}
    doc = {"what": "audit-1 V3 rq level-bin maps: h[b<i>] (15 taus x 12 horizon columns), bin = number of thresholds lvl reaches; see recal15/rq.py mode 'bins'",
           "taus": rq.TAUS.tolist(), "grid_s": rq.GRID.tolist(), "x": a.x, "bins": th, "bin_rule": "terciles of lvl over the calibration decisions x x",
           "n_decisions": {f"b{i}": int((b == i).sum()) for i in range(nb)}, "cal_list": "recal15/lists/cal_train6.json",
           "cal_tables_sha256": rep["cal_tables_sha256"], "anchor": "c0.4_gnone_q0", "h": {k: np.round(v, 6).tolist() for k, v in bm.items()}}
    out.write_text(json.dumps(doc, indent=1) + "\n")
    rep_p.write_text(json.dumps(rep, indent=1) + "\n")
    print("thresholds", [round(t) for t in th], "bin shares", {k: [round(v, 3) for v in s] for k, s in rep["bin_share"].items()})
    for m in ("none", "all", "cond", "bins"):
        for sn in strata:
            r = rep[f"heldout_{m}"][sn]["coverage"]
            print(f"{m:5s} {sn:15s}", "  ".join(f"{row['col']}: " + " ".join(f"{k}={row[k]:.3f}" for k in ("P05", "P10", "P20", "P50")) for row in r[:2]))


if __name__ == "__main__":
    main()
