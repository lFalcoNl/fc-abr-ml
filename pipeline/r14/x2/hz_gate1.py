"""Outage hazard gate 1 (pre-registered in LEDGER_X2.md, section HZ): does a causal hazard classifier add information beyond the pick's own forecast?

Hazard h: MLP 64-64 (BCE, Adam 1e-3, wd 1e-4, 20 epochs, batch 512, seed 0) on OBSERVATION features only: features6 (28: goodput history relative to the level,
sizes, log level, spread, RTT now/min, history length, 7 session-context features), buffer / 12, last rung one-hot, log(360.5 / level).  2 folds by recording
(sha256 % 2, the X2 folds); out-of-fold logits.
Baseline B0 (the pick's forecast at the same horizon): logistic regression on log(min and mean of each scenario path P05/P20/P50 over ticks 2..7 / 360.5) (6 features).
B1 = B0 features + the out-of-fold hazard logit.  B0 and B1 fitted on fold 1-f, evaluated on fold f.
Primary: delta log-loss = LL(B0) - LL(B1) per decision, pooled 0.5 slow + 0.5 normal, recording-clustered bootstrap (B = 2000, within stratum, seed 14).
PASS iff the lower 95% bound > 0.  Secondary (reported, not gating): the same on the onset subset (y0 = 0), the P05-only baseline, AUC of h, B0, B1, base rate.
  python3 -I hz_gate1.py"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from collect import DATA  # noqa: E402
from gate import pooled_boot  # noqa: E402

R1 = 360.5


def load():
    parts = [dict(np.load(f)) for f in sorted((DATA / "hz").glob("s*of*.npz"))]
    return {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}


def obs_features(d):
    f6 = d["f6"].astype(float)
    oh = np.eye(8)[d["last"].astype(int)]
    return np.column_stack([f6, d["buf"] / 12.0, oh, np.log(R1 / 1000.0) - f6[:, 16]])       # f6[:, 16] = log(level / 1000) (rcabr6.features6, N_PAST = 8)


def fc_features(d, which=(0, 1, 2)):
    sc = d["scen"].astype(float)[:, :, 2:8]
    cols = []
    for s in which:
        cols += [np.log(np.maximum(sc[:, s].min(1), 1.0) / R1), np.log(np.maximum(sc[:, s].mean(1), 1.0) / R1)]
    return np.column_stack(cols)


def fit_mlp(X, y, seed=0):
    import torch
    torch.manual_seed(seed)
    mu, sd = X.mean(0), X.std(0) + 1e-6
    Xt = torch.tensor((X - mu) / sd, dtype=torch.float32); yt = torch.tensor(y, dtype=torch.float32)
    net = torch.nn.Sequential(torch.nn.Linear(X.shape[1], 64), torch.nn.ReLU(), torch.nn.Linear(64, 64), torch.nn.ReLU(), torch.nn.Linear(64, 1))
    opt = torch.optim.Adam(net.parameters(), lr=1e-3, weight_decay=1e-4)
    g = torch.Generator().manual_seed(seed)
    for _ in range(20):
        perm = torch.randperm(len(y), generator=g)
        for i in range(0, len(y), 512):
            b = perm[i:i + 512]
            loss = torch.nn.functional.binary_cross_entropy_with_logits(net(Xt[b])[:, 0], yt[b])
            opt.zero_grad(); loss.backward(); opt.step()

    def pred(Z):
        with torch.no_grad():
            return net(torch.tensor((Z - mu) / sd, dtype=torch.float32))[:, 0].numpy().astype(float)
    return pred


def fit_logit(X, y):
    from scipy.optimize import minimize
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = np.column_stack([np.ones(len(X)), (X - mu) / sd])

    def f(w):
        z = Z @ w
        ll = np.logaddexp(0, z) - y * z
        g = Z.T @ (1 / (1 + np.exp(-z)) - y)
        return ll.mean() + 1e-6 * w @ w, g / len(y) + 2e-6 * w
    w = minimize(f, np.zeros(Z.shape[1]), jac=True, method="L-BFGS-B").x
    return lambda X2: np.column_stack([np.ones(len(X2)), (X2 - mu) / sd]) @ w


def ll(z, y):
    return np.logaddexp(0, z) - y * z


def auc(s, y):
    from scipy.stats import rankdata
    r = rankdata(s); n1 = y.sum(); n0 = len(y) - n1
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)) if n1 and n0 else float("nan")


def main():
    d = load()
    y = d["y"].astype(float)
    Xo = obs_features(d)
    h = np.zeros(len(y))
    for fo in (0, 1):
        tr, te = d["fold"] != fo, d["fold"] == fo
        h[te] = fit_mlp(Xo[tr], y[tr], seed=fo)(Xo[te])
    out = {"n": int(len(y)), "base_rate": {"slow": float(y[d["slow"]].mean()), "normal": float(y[~d["slow"]].mean())}}
    for name, which in (("P05_P20_P50", (0, 1, 2)), ("P05", (0,))):
        F = fc_features(d, which)
        z0, z1 = np.zeros(len(y)), np.zeros(len(y))
        for fo in (0, 1):
            tr, te = d["fold"] != fo, d["fold"] == fo
            z0[te] = fit_logit(F[tr], y[tr])(F[te])
            F1 = np.column_stack([F, h])
            z1[te] = fit_logit(F1[tr], y[tr])(F1[te])
        for sub, m in (("all", np.ones(len(y), bool)), ("onset_y0eq0", ~d["y0"])):
            dl = ll(z0[m], y[m]) - ll(z1[m], y[m])
            est, lo, hi = pooled_boot(dl, d["slow"][m], d["rec"][m])
            base = pooled_boot(ll(z0[m], y[m]), d["slow"][m], d["rec"][m])[0]
            out[f"{name}/{sub}"] = {"d_logloss": est, "ci": [lo, hi], "rel_gain": est / base, "pass": bool(lo > 0),
                                    "auc_h": auc(h[m], y[m]), "auc_B0": auc(z0[m], y[m]), "auc_B1": auc(z1[m], y[m]),
                                    "auc_B0_slow": auc(z0[m & d["slow"]], y[m & d["slow"]]), "auc_B1_slow": auc(z1[m & d["slow"]], y[m & d["slow"]]), "n": int(m.sum())}
    out["GATE1_PASS"] = out["P05_P20_P50/all"]["pass"]
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
