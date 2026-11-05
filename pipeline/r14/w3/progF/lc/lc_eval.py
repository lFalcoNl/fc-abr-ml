"""Forecaster learning curve: held-out forecast quality from collect.py tables (recal15/collect.py on lists/eval_E.json).  Development only.
Target z = log(max(R, 1) / lvl) (fit.py's convention); quantiles = the planner's sorted table (raw) and the table after the subset's rq bins map
(calibrated, as the pick uses it).  Horizons 2, 3, 4, 6, 8, 12, 16 s (rq.GRID within 2-20 s).  Pinball = mean over the 15 TAUS and those horizons;
coverage P05/P20/P50 = share of z below the quantile.  Per-window sums are written so fractions can be compared clustered by recording.
  python3 -I lc_eval.py TABLES.npz RQ_MAP.json OUT.json"""
import json
import sys
from pathlib import Path

import numpy as np

W3 = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(W3 / "recal15"))
import fit_bins as FB  # noqa: E402
import rq  # noqa: E402

H = [int(np.flatnonzero(rq.GRID == g)[0]) for g in (2, 3, 4, 6, 8, 12, 16)]
TQ = {"P05": 0.05, "P20": 0.2, "P50": 0.5}


def main():
    d = dict(np.load(sys.argv[1]))
    m = json.loads(Path(sys.argv[2]).read_text())
    maps = {k: np.asarray(v, float) for k, v in m["h"].items()}
    th = m["bins"] if "bins" in m else m["thresholds"]
    tab = d["table"].astype(float)
    cal = FB.apply_bins(tab, FB.bin_of(d["lvl"], th), maps)
    z = np.log(np.maximum(d["R"].astype(float), 1.0) / d["lvl"][:, None])[:, H]
    taus = np.asarray(rq.TAUS, float)
    out = {"n_decisions": int(len(z)), "horizons_s": [2, 3, 4, 6, 8, 12, 16], "per_window": {}}
    for name, T in (("raw", tab), ("cal", cal)):
        q = T[:, :, H]                                                   # (n, taus, horizons)
        e = z[:, None, :] - q
        pin = np.maximum(taus[None, :, None] * e, (taus[None, :, None] - 1) * e).mean(axis=(1, 2))
        cov = {k: (z < q[:, int(np.flatnonzero(np.isclose(taus, t))[0]), :]).mean(axis=1) for k, t in TQ.items()}
        for sname, sel in (("pooled", np.ones(len(z), bool)), ("slow", d["stratum"] == 1)):
            out[f"{name}_{sname}"] = {"pinball": float(pin[sel].mean()), **{f"cov_{k}": float(v[sel].mean()) for k, v in cov.items()},
                                      "n": int(sel.sum())}
        for w in np.unique(d["win"]):
            s = d["win"] == w
            r = out["per_window"].setdefault(str(int(w)), {"n": int(s.sum()), "slow": int(d["stratum"][s][0]), "rec": str(d["rec"][s][0])})
            r[f"{name}_pin_sum"] = float(pin[s].sum())
            for k, v in cov.items():
                r[f"{name}_{k}_sum"] = float(v[s].sum())
    Path(sys.argv[3]).write_text(json.dumps(out))
    print({k: v for k, v in out.items() if k != "per_window"})


if __name__ == "__main__":
    main()
