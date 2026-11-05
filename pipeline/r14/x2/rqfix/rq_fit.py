"""Fixes 2/3: fit the ON-POLICY rq level-bin maps from rq_collect.py data (the pick's own decisions on the clean-pool calibration windows).

  op   (fix 3)     terciles of the forecaster's level lvl (thresholds from these decisions), one level map per bin from the PITs of ALL decisions in the bin
  ope  (fix 2 + 3) same thresholds; maps b<i> from decisions k >= 5 and maps e<i> from the first decisions k <= 4 (served with rq_early 4)
PIT, level map and application: recal15/rq.py unchanged (pit, fit_level_map, apply_map) on the RAW forecaster table.
Held-out check: 2-fold cross-fit BY RECORDING (fold = sha1(recording) % 2, as recal15/fit.py), coverage of P05/P20/P50 at the 2-s and 8-s columns for
  cur (the pick's map rq_map_bins_x1.json, fitted off-policy on c0.4_gnone_q0 sessions with t0 = t + wait), op, ope; by stratum (reporting only) x phase
  (k <= 4 / k >= 5).
  python3 -I rq_fit.py DATA_DIR TAG       -> w3/recal15/rq_map_x2op_<TAG>.json, rq_map_x2ope_<TAG>.json, x2/results/rqfit_<TAG>.json"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
X2 = HERE.parent
W3 = X2.parent / "w3"
sys.path.insert(0, str(W3 / "recal15"))
import rq  # noqa: E402

COLS = {"2s": 1, "8s": 5}
QS = {"P05": 2, "P20": 4, "P50": 7}
EARLY = 4


def load(dd):
    parts = [dict(np.load(f, allow_pickle=False)) for f in sorted(Path(dd).glob("s*of*.npz"))]
    d = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
    d["fold"] = np.array([int(hashlib.sha1(str(r).encode()).hexdigest()[:8], 16) % 2 for r in d["rec"]])
    return d


def thresholds(lvl):
    return [float(v) for v in np.quantile(lvl, [1 / 3, 2 / 3])]


def fit(d, idx, kind):
    p = d["pit"]
    th = thresholds(d["lvl"][idx])
    b = np.searchsorted(th, d["lvl"], side="right")
    maps = {}
    for i in range(3):
        if kind == "op":
            maps[f"b{i}"] = rq.fit_level_map(p[idx[b[idx] == i]])
        else:
            late, early = idx[(b[idx] == i) & (d["k"][idx] > EARLY)], idx[(b[idx] == i) & (d["k"][idx] <= EARLY)]
            maps[f"b{i}"] = rq.fit_level_map(p[late])
            maps[f"e{i}"] = rq.fit_level_map(p[early])
    return th, maps


def apply(d, idx, th, maps, kind):
    b = np.searchsorted(th, d["lvl"][idx], side="right")
    out = np.empty((len(idx),) + d["raw"].shape[1:])
    for n, (j, bi) in enumerate(zip(idx, b)):
        key = f"e{bi}" if (kind == "ope" and d["k"][j] <= EARLY) else f"b{bi}"
        out[n] = rq.apply_map(d["raw"][j].astype(float), maps[key])
    return out


def coverage(d, tabs, idx):
    res = {}
    for cn, c in COLS.items():
        for qn, q in QS.items():
            res[f"{qn}@{cn}"] = float((d["z"][idx, c] < tabs[:, q, c]).mean())
    return res


def main():
    dd, tag = sys.argv[1], sys.argv[2]
    d = load(dd)
    n = len(d["k"])
    d["pit"] = np.array([rq.pit(d["raw"][i].astype(float), d["z"][i].astype(float)) for i in range(n)])
    cur = rq.load_map(W3 / "recal15" / "rq_map_bins_x1.json")
    held = {m: np.empty((n,) + d["raw"].shape[1:]) for m in ("op", "ope")}
    for f in (0, 1):
        tr, te = np.flatnonzero(d["fold"] != f), np.flatnonzero(d["fold"] == f)
        for m in held:
            th, maps = fit(d, tr, m)
            held[m][te] = apply(d, te, th, maps, m)
    allidx = np.arange(n)
    curt = apply(d, allidx, cur["bins"], cur["h"], "op")
    rawt = d["raw"].astype(float)
    groups = {}
    for sn, sv in (("slow", 1), ("normal", 0)):
        for ph, pm in (("k<=4", d["k"] <= EARLY), ("k>=5", d["k"] > EARLY)):
            groups[f"{sn} {ph}"] = np.flatnonzero((d["stratum"] == sv) & pm)
    rep = {"n": int(n), "windows": int(len(np.unique(d["win"]))), "data_sha": hashlib.sha256(b"".join(Path(f).read_bytes() for f in sorted(Path(dd).glob("s*of*.npz")))).hexdigest()}
    for m, T in (("raw", rawt), ("cur", curt), ("op", held["op"]), ("ope", held["ope"])):
        rep[m] = {g: coverage(d, T[ix], ix) for g, ix in groups.items()}
        err = []
        for g, ix in groups.items():
            cv = rep[m][g]
            err += [abs(cv[f"{qn}@{cn}"] - float(qn[1:]) / 100) for cn in COLS for qn in QS]
        rep[m]["mean_abs_cov_err"] = float(np.mean(err))
    for m in ("op", "ope"):
        th, maps = fit(d, allidx, m)
        doc = {"what": f"X2 fix {'3' if m == 'op' else '2+3'}: on-policy rq level-bin maps (x2/rqfix/rq_fit.py {m}); bins = terciles of lvl over the pick's own decisions",
               "taus": rq.TAUS.tolist(), "grid_s": rq.GRID.tolist(), "bins": th, "early_k": EARLY if m == "ope" else None, "cal_list": "progF/lc/lists/cal_100.json",
               "data_sha256": rep["data_sha"], "forecaster": tag, "t0": "decision time t (srch scenario origin)",
               "h": {k: np.round(v, 6).tolist() for k, v in maps.items()}}
        (W3 / "recal15" / f"rq_map_x2{m}_{tag}.json").write_text(json.dumps(doc, indent=1) + "\n")
    (X2 / "results").mkdir(exist_ok=True)
    (X2 / "results" / f"rqfit_{tag}.json").write_text(json.dumps(rep, indent=1))
    for m in ("raw", "cur", "op", "ope"):
        print(m, "mean |cov err|", round(rep[m]["mean_abs_cov_err"], 4))
        for g in groups:
            print("   ", g, {k: round(v, 3) for k, v in rep[m][g].items()})


if __name__ == "__main__":
    main()
