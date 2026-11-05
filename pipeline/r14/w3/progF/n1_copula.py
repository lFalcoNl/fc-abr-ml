"""R15 N1 pre-filter (a) (LEDGER 18:45Z N1; coordinator 18:31Z): is the forecaster's joint path structure across horizons comonotone (rank-locked, as the
pick's 3 scenario paths assume), and does a Gaussian copula with AR(1) correlation in the horizon index, fit on clean-pool calibration windows, describe
held-out recordings?
Data: recal15/collect.py tables with the f100 forecaster + its rq map (calibrated quantiles, as the pick uses them), on progF/lc/lists/cal_100.json
(fit; clean-pool recordings) and progF/lc/lists/eval_E.json (held-out recordings: in no training position, no protected list).
Per decision: PIT u_h of the realized mean rate over [0, h] at h = 2, 3, 4, 6, 8, 12, 16 s against the calibrated quantile table (linear between the 15
TAUS, clipped to [0.005, 0.995]); g_h = Phi^-1(u_h).
Fit on cal: (i) the empirical 7x7 correlation of g; (ii) AR(1) form corr(a, b) = rho^|t_a - t_b| (t in seconds), rho by least squares on (i).
Held-out check on E: for each pair (2 s, h) the conditional exceedances P(u_h < 0.2 | u_2 >= 0.5) and P(u_h >= 0.8 | u_2 < 0.2) (the 'dip after a good
start' / 'recovery after a bad start' cases the comonotone paths assign probability 0), empirical vs predicted by the AR(1) copula (Monte Carlo) and by
the comonotone model (0); plus mean log-likelihood of E's g vectors under AR(1) vs the empirical-correlation copula.
Pass (pre-registered): the AR(1) copula's predicted conditional exceedances are within 0.03 of E's empirical values for every pair, AND E's empirical
values are >= 0.05 for at least one pair (i.e. the comonotone assumption is materially wrong).   python3 -I n1_copula.py CAL.npz[,CAL2.npz...] E.npz"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import norm

W3 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(W3 / "recal15"))
import fit_bins as FB  # noqa: E402
import rq  # noqa: E402

HS = (2, 3, 4, 6, 8, 12, 16)
H = [int(np.flatnonzero(rq.GRID == g)[0]) for g in HS]
TAUS = np.asarray(rq.TAUS, float)
MAP = json.loads((W3 / "progF/lc/models/f100/rq_map.json").read_text())


def pit(files):
    d = {}
    for f in files:
        z = dict(np.load(f))
        for k, v in z.items():
            d.setdefault(k, []).append(v)
    d = {k: np.concatenate(v) for k, v in d.items()}
    maps = {k: np.asarray(v, float) for k, v in MAP["h"].items()}
    th = MAP["bins"] if "bins" in MAP else MAP["thresholds"]
    cal = FB.apply_bins(d["table"].astype(float), FB.bin_of(d["lvl"], th), maps)   # (n, taus, grid) log relative quantiles, as lc_eval
    z = np.log(np.maximum(d["R"].astype(float), 1.0) / d["lvl"][:, None])[:, H]
    u = np.empty_like(z)
    for j, h in enumerate(H):
        q = np.sort(cal[:, :, h], axis=1)
        for i in range(len(z)):
            u[i, j] = np.interp(z[i, j], q[i], TAUS, left=0.0, right=1.0)
    return np.clip(u, 0.005, 0.995)


def ar1(rho):
    t = np.asarray(HS, float)
    return rho ** np.abs(t[:, None] - t[None, :])


def main():
    uc, ue = pit(sys.argv[1].split(",")), pit([sys.argv[2]])
    gc, ge = norm.ppf(uc), norm.ppf(ue)
    C = np.corrcoef(gc.T)
    rhos = np.linspace(0.5, 0.999, 500)
    rho = rhos[int(np.argmin([((ar1(r) - C) ** 2).sum() for r in rhos]))]
    rng = np.random.default_rng(15)
    sim = norm.cdf(rng.multivariate_normal(np.zeros(len(HS)), ar1(rho), 200000))
    out = {"n_cal": int(len(uc)), "n_E": int(len(ue)), "rho_per_s": float(rho), "corr_empirical_cal": np.round(C, 3).tolist(), "pairs": {}}
    ok_all, material = True, False
    for j, h in enumerate(HS[1:], start=1):
        for name, cond, ev in (("dip_after_good", lambda u: u[:, 0] >= 0.5, lambda u: u[:, j] < 0.2),
                               ("recover_after_bad", lambda u: u[:, 0] < 0.2, lambda u: u[:, j] >= 0.8)):
            emp = float(ev(ue)[cond(ue)].mean())
            pred = float(ev(sim)[cond(sim)].mean())
            out["pairs"][f"2s->{h}s {name}"] = {"E_empirical": round(emp, 4), "AR1_pred": round(pred, 4), "comonotone_pred": 0.0, "n_cond_E": int(cond(ue).sum())}
            ok_all &= abs(emp - pred) <= 0.03
            material |= emp >= 0.05
    ll = lambda g, S: float(np.mean(-0.5 * np.einsum("ij,jk,ik->i", g, np.linalg.inv(S), g) - 0.5 * np.log(np.linalg.det(S))))   # noqa: E731
    out["E_mean_loglik"] = {"AR1": ll(ge, ar1(rho)), "empirical_corr": ll(ge, C)}
    out["PASS"] = bool(ok_all and material)
    out["criteria"] = {"AR1 within 0.03 on every pair": bool(ok_all), "comonotone materially wrong (some E exceedance >= 0.05)": bool(material)}
    (W3 / "progF" / "N1_COPULA.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k != "corr_empirical_cal"}, indent=1))


if __name__ == "__main__":
    main()
