"""Fit / evaluate the L2 quantile recalibration (rq.py) on the tables collected by collect.py.  Development only.

  python3 -I fit.py CAL_TABLES.npz [SEL_TABLES.npz] --out rq_map.json --report COVERAGE.json

1. coverage of the CURRENT forecaster, per quantile level, on slow / normal windows (stratum = W4b of the window's first 100 s): horizon column 2 s (the next
   segment), 8 s, and the mean over the 12 columns; plus the delivered rate of the next segment (chosen rung's size, from the decision origin) vs step_rates[:, 0].
2. 2-fold cross-fit BY RECORDING (fold = sha1(recording) mod 2): the level map is fitted on the other fold, applied to the held-out fold, coverage re-measured.
   Variants: "all" (one map), "cond" (map of the online slow flag, slow / normal) -- the lever rq, "slowonly" (slow map when flagged, identity otherwise) -- rq_slowonly.
3. the final map = fitted on all calibration decisions (-> rq_map.json), and (if given) its coverage on the SEL windows (never fitted on them).
Coverage of level tau = P(realised < forecast quantile at tau); target = tau.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rq  # noqa: E402

TAUS = rq.TAUS
SHOW = {"P05": 2, "P10": 3, "P20": 4, "P50": 7, "P80": 10, "P95": 12}      # index in TAUS


def load(path):
    d = dict(np.load(path))
    d["table"] = d["table"].astype(float)
    d["z"] = np.log(np.maximum(d["R"].astype(float), 1.0) / d["lvl"][:, None])
    d["fold"] = np.array([int(hashlib.sha1(str(r).encode()).hexdigest()[:8], 16) % 2 for r in d["rec"]])
    return d


def pits(d):
    out = np.empty(d["z"].shape)
    for n in range(len(out)):
        out[n] = rq.pit(d["table"][n], d["z"][n])
    return out


def recal(d, maps, mode):
    """recalibrated tables (N, 15, 12) under mode all / cond / slowonly / none."""
    if mode == "none":
        return d["table"]
    out = np.empty_like(d["table"])
    for n in range(len(out)):
        slow = d["slow"][n] == 1
        if mode == "all":
            h = maps["all"]
        elif mode == "cond":
            h = maps["slow" if slow else "normal"]
        else:
            h = maps["slow"] if slow else None
        out[n] = d["table"][n] if h is None else rq.apply_map(d["table"][n], h)
    return out


def fit_maps(d, p, idx):
    m = {"all": rq.fit_level_map(p[idx])}
    for name, flag in (("slow", 1), ("normal", 0)):
        sel = idx[d["slow"][idx] == flag]
        m[name] = rq.fit_level_map(p[sel])
    return m


def coverage(d, tab, idx):
    """dict: columns -> per-tau coverage arrays (15,) for the decisions idx."""
    z, t = d["z"][idx], tab[idx]
    cov = (z[:, None, :] < t).mean(0)                                       # (15, 12)
    nxt = (d["rate_next"][idx][:, None] < np.exp(t[:, :, 1]) * d["lvl"][idx][:, None]).mean(0)   # next segment's delivered rate vs step_rates[:, 0]
    return {"2s": cov[:, 1], "8s": cov[:, 5], "mean12": cov.mean(1), "next_seg_rate": nxt}


def table(cov_by):
    rows = []
    for key in ("2s", "8s", "mean12", "next_seg_rate"):
        rows.append({"col": key, **{k: round(float(cov_by[key][i]), 4) for k, i in SHOW.items()}})
    return rows


def report_cov(name, d, tab, strata):
    out = {}
    for sn, st in strata.items():
        idx = np.flatnonzero(st)
        out[sn] = {"n_decisions": int(len(idx)), "n_windows": int(len(set(d["win"][idx]))), "coverage": table(coverage(d, tab, idx))}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cal")
    ap.add_argument("sel", nargs="?")
    ap.add_argument("--out", default=str(HERE / "rq_map.json"))
    ap.add_argument("--report", default=str(HERE / "coverage.json"))
    a = ap.parse_args()
    d = load(a.cal)
    print("cal decisions", len(d["win"]), "windows", len(set(d["win"])), flush=True)
    p = pits(d)
    strata = {"slow_windows": d["stratum"] == 1, "normal_windows": d["stratum"] == 0}
    rep = {"cal_file": Path(a.cal).name, "n_decisions": int(len(p)), "n_windows": int(len(set(d["win"]))), "n_recordings": int(len(set(d["rec"]))),
           "online_flag_share": {"slow_windows": float(d["slow"][d["stratum"] == 1].mean()), "normal_windows": float(d["slow"][d["stratum"] == 0].mean())},
           "in_sample_current": report_cov("cur", d, d["table"], strata)}
    # cross-fit by recording
    held = {m: np.empty_like(d["table"]) for m in ("all", "cond", "slowonly")}
    for f in (0, 1):
        tr, te = np.flatnonzero(d["fold"] != f), np.flatnonzero(d["fold"] == f)
        maps = fit_maps(d, p, tr)
        for m in held:
            sub = {k: v[te] for k, v in d.items() if isinstance(v, np.ndarray) and len(v) == len(p)}
            held[m][te] = recal(sub, maps, m)
        print("fold", f, "train", len(tr), "test", len(te), flush=True)
    rep["heldout_current"] = rep["in_sample_current"]
    for m in held:
        rep[f"heldout_{m}"] = report_cov(m, d, held[m], strata)
    # by-fold stability of the conditional variant: slow windows P10, 2 s column
    rep["heldout_cond_by_fold"] = {}
    for f in (0, 1):
        te = d["fold"] == f
        rep["heldout_cond_by_fold"][str(f)] = {sn: table(coverage(d, held["cond"], np.flatnonzero(st & te)))[0] for sn, st in strata.items()}
    # final map
    maps = fit_maps(d, p, np.arange(len(p)))
    doc = {"what": "L2 forecaster quantile recalibration: level map h[flag] (15 taus x 12 horizon columns), see recal15/rq.py",
           "taus": TAUS.tolist(), "grid_s": rq.GRID.tolist(), "n_decisions": {k: int((d["slow"] == v).sum()) for k, v in (("slow", 1), ("normal", 0))},
           "cal_list": "recal15/lists/cal_train6.json", "cal_tables_sha256": hashlib.sha256(Path(a.cal).read_bytes()).hexdigest(),
           "anchor": "c0.4_gnone_q0", "h": {k: np.round(v, 6).tolist() for k, v in maps.items()}}
    Path(a.out).write_text(json.dumps(doc, indent=1) + "\n")
    maps_r = {k: np.round(v, 6) for k, v in maps.items()}
    rep["final_map_in_sample"] = {m: report_cov(m, d, recal(d, maps_r, m), strata) for m in ("cond",)}
    if a.sel:
        s = load(a.sel)
        sstr = {"slow_windows": s["stratum"] == 1, "normal_windows": s["stratum"] == 0}
        rep["sel"] = {"n_decisions": int(len(s["win"])), "n_windows": int(len(set(s["win"]))), "current": report_cov("cur", s, s["table"], sstr)}
        for m in ("all", "cond", "slowonly"):
            rep["sel"][m] = report_cov(m, s, recal(s, maps_r, m), sstr)
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    # print
    def show(title, blk):
        print("\n" + title)
        for sn, v in blk.items():
            print(f"  {sn} (n_dec {v['n_decisions']}, n_win {v['n_windows']})")
            for r in v["coverage"]:
                print("    ", r)
    show("CURRENT (cal)", rep["in_sample_current"])
    for m in held:
        show(f"HELD-OUT {m}", rep[f"heldout_{m}"])
    if a.sel:
        show("SEL current", rep["sel"]["current"])
        for m in ("all", "cond", "slowonly"):
            show(f"SEL {m} (final map)", rep["sel"][m])


if __name__ == "__main__":
    main()
