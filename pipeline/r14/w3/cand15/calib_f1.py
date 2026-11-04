"""F1 tau_cal: calibrate the planner's nominal capacity quantile so that the actual browser download time of the ML's own
new-segment request exceeds the predicted time rtt + size/rate_tau about 10% (P10eff) / 5% (P05eff) of the time on slow windows.

Data: browser14/results/d2_replay_ml.json.gz (the frozen decider replayed on the 240 burned rp13 precheck logs; per decision the planner's
step-0 capacity quantiles rates0 at TAUS6, rtt, size, rung) joined with the browser download time of the first (non-replacement) request of that index
(W1 logs, d2_stalls.build_requests).  Slow windows = browser14/results/precheck240_slow.json.  Decisions with replay != logged rung are dropped.
Population: back-to-back requests (previous request ended <= 1 s before; the burst case) -- also reported for all gaps.
Cross-fit: recordings split into 2 folds (hash of the window position); tau fitted on fold A is scored on fold B and vice versa.
The stored values are the fit on ALL slow back-to-back decisions; the cross-fitted exceedances are stored beside them as the honest check.
  python3 -I calib_f1.py [--logs DIR]   -> cand15/f1_config.json
"""
import argparse
import hashlib
import json
import gzip
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
B14 = HERE.parent / "browser14"
sys.path.insert(0, str(B14))
TAUS = np.array([0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99])


def exceed_curve(rows):
    """P(actual dl > rtt + size/rate_tau) for each tau of the grid."""
    if not rows:
        return np.full(len(TAUS), np.nan)
    ex = np.array([[r["dl"] > r["rtt"] + r["size"] / max(r["rates0"][j], 1.0) for j in range(len(TAUS))] for r in rows], float)
    return ex.mean(0)


def tau_for(rows, target):
    """Nominal tau at which the exceedance (increasing in tau) equals target; linear interpolation on the grid; clamps at the grid ends."""
    e = exceed_curve(rows)
    if e[0] >= target:
        return float(TAUS[0]), False
    if e[-1] < target:
        return float(TAUS[-1]), False
    j = int(np.flatnonzero(e < target)[-1])
    t0, t1, e0, e1 = TAUS[j], TAUS[j + 1], e[j], e[j + 1]
    return float(t0 + (t1 - t0) * (target - e0) / max(e1 - e0, 1e-12)), True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", default=os.environ.get("D2_PRECHECK", "/tmp/claude-0/-home-user-fc-abr-ml/a1815ec3-fc5d-5747-befd-8fd7bfd692ca/scratchpad/w1/realdash14/results/precheck"))
    ap.add_argument("--out", default=str(HERE / "f1_config.json"))
    a = ap.parse_args()
    import d2_stalls as S
    from d2_load import load_all
    rep = json.load(gzip.open(B14 / "results" / "d2_replay_ml.json.gz"))
    slow = set(json.load(open(B14 / "results" / "precheck240_slow.json")))
    logs = load_all(a.logs)
    rows = []
    for ws, dec in rep.items():
        i = int(ws)
        if not isinstance(dec, list) or i not in logs or "ml" not in logs[i] or i not in slow:
            continue
        reqs = S.build_requests(logs[i]["ml"]["extra"])
        first = {}
        for r in reqs:
            if not r["replacement"]:
                first.setdefault(r["index"], r)
        for d in dec:
            r = first.get(d["k"])
            if r is None or "rates0" not in d or d["rung_rep"] != d["rung_log"] or r["rung"] != d["rung_log"] or d["k"] < 2:
                continue
            rows.append({"i": i, "k": d["k"], "dl": r["dl"], "rtt": d["rtt_s"], "size": d["size_kbit"][d["rung_log"]], "rates0": d["rates0"],
                         "gap": r["gap"], "b2b": r["gap"] is not None and r["gap"] <= 1.0})
    fold = lambda i: int(hashlib.sha256(f"f1fold{i}".encode()).hexdigest(), 16) % 2  # noqa: E731
    out = {"what": "F1 calibration of the planner's nominal capacity quantile (tau_cal) vs actual browser download times, slow windows",
           "source": "browser14/results/d2_replay_ml.json.gz + W1 precheck logs; slow list precheck240_slow.json", "taus_grid": TAUS.tolist(),
           "n_windows": len({r["i"] for r in rows}), "n_decisions_all_gaps": len(rows)}
    for pop, sel in (("b2b", lambda r: r["b2b"]), ("all", lambda r: True)):
        R = [r for r in rows if sel(r)]
        out[f"nominal_exceedance_{pop}"] = {"n": len(R), "by_tau": dict(zip(map(str, TAUS.tolist()), np.round(exceed_curve(R), 4).tolist()))}
        for name, target in (("P10eff", 0.10), ("P05eff", 0.05)):
            t_all, ok = tau_for(R, target)
            cf = []
            for f in (0, 1):
                tr, te = [r for r in R if fold(r["i"]) != f], [r for r in R if fold(r["i"]) == f]
                t_f, _ = tau_for(tr, target)
                ex_te = float(np.mean([r["dl"] > r["rtt"] + r["size"] / max(np.interp(t_f, TAUS, r["rates0"]), 1.0) for r in te])) if te else None
                cf.append({"fold_heldout": f, "n_train": len(tr), "n_test": len(te), "tau_fit_on_other_fold": round(t_f, 4), "exceedance_heldout": None if ex_te is None else round(ex_te, 4)})
            ex_all = float(np.mean([r["dl"] > r["rtt"] + r["size"] / max(np.interp(t_all, TAUS, r["rates0"]), 1.0) for r in R]))
            out.setdefault(f"tau_{pop}", {})[name] = {"target_exceedance": target, "tau_cal": round(t_all, 4), "reachable": ok,
                                                      "in_sample_exceedance": round(ex_all, 4), "crossfit": cf}
    out["tau_cal"] = {k: v["tau_cal"] for k, v in out["tau_b2b"].items()}
    out["tau_cal_population"] = "slow windows, back-to-back requests (gap <= 1 s)"
    Path(a.out).write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("n_windows", "n_decisions_all_gaps", "tau_cal", "tau_b2b", "tau_all")}, indent=1))
    print("nominal b2b", out["nominal_exceedance_b2b"]["n"], out["nominal_exceedance_b2b"]["by_tau"])
    print("nominal all", out["nominal_exceedance_all"]["n"], out["nominal_exceedance_all"]["by_tau"])


if __name__ == "__main__":
    main()
