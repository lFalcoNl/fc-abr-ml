"""R14 X1 B0 gate (LEDGER_X1 cells B, amendments 1 and 3): does the TCP_INFO delivery_rate (as the browser reports it) add forecast information beyond
the ML forecaster's own inputs (features6)?  Offline, clean calibration windows only (collect_x1 on progF/lc/lists/cal_100.json).
  X0 = feats (28);  X1 = feats + [log(rate_tcp / lvl), rtt_ms / 100, min_rtt_ms / 100],  rate_tcp = R1 rate x exp(e), e ~ browser log(dr / cap_end)
  sampled within the previous-transfer duration bin (x1/tcp_browser_burned.npz), seed 15.
  target z = log(R / lvl) at the 12 horizons; model = MLP 2 x 128 (ReLU), 15 x 12 quantile outputs, pinball loss, Adam 1e-3, 12 epochs, batch 1024;
  2-fold cross-fit by recording (fit.py fold rule: sha1(rec) mod 2), 3 seeds.
  Pass iff held-out pinball on slow windows, horizons <= 8 s, is >= 3% lower with X1 (mean over seeds) AND lower in both folds.
  Also: equivalent w = 1 - MAE_X1 / MAE_X0 of the P50 (slow, h <= 8 s).
  python3 -I b0_gate.py CAL.npz BROWSER.npz OUT.json"""
import hashlib
import json
import sys

import numpy as np
import torch

TAUS = np.array([0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99])
GRID = np.array([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48], float)
HMASK = GRID <= 8
BINS = (0.0, 0.5, 2.0, np.inf)


def noisy_rate(r1_rate, dur, br, rng):
    e = np.empty(len(r1_rate))
    for lo, hi in zip(BINS[:-1], BINS[1:]):
        m = (dur >= lo) & (dur < hi)
        pool = br["lr"][(br["dur"] >= lo) & (br["dur"] < hi)]
        e[m] = rng.choice(pool, size=int(m.sum()))
    return r1_rate * np.exp(e)


def fit_predict(Xtr, Ytr, Xte, seed, epochs=12):
    torch.manual_seed(seed)
    mu, sd = Xtr.mean(0), Xtr.std(0) + 1e-6
    xt, yt = torch.tensor((Xtr - mu) / sd, dtype=torch.float32), torch.tensor(Ytr, dtype=torch.float32)
    net = torch.nn.Sequential(torch.nn.Linear(xt.shape[1], 128), torch.nn.ReLU(), torch.nn.Linear(128, 128), torch.nn.ReLU(),
                              torch.nn.Linear(128, len(TAUS) * len(GRID)))
    opt = torch.optim.Adam(net.parameters(), 1e-3)
    tau = torch.tensor(TAUS, dtype=torch.float32)[None, :, None]
    g = torch.Generator().manual_seed(seed)
    for _ in range(epochs):
        perm = torch.randperm(len(xt), generator=g)
        for i in range(0, len(xt), 1024):
            b = perm[i:i + 1024]
            q = net(xt[b]).view(-1, len(TAUS), len(GRID))
            d = yt[b][:, None, :] - q
            loss = torch.maximum(tau * d, (tau - 1) * d).mean()
            opt.zero_grad(); loss.backward(); opt.step()
    with torch.no_grad():
        q = net(torch.tensor((Xte - mu) / sd, dtype=torch.float32)).view(-1, len(TAUS), len(GRID)).numpy()
    return np.sort(q, axis=1)


def pinball(q, y):
    d = y[:, None, :] - q
    return np.maximum(TAUS[None, :, None] * d, (TAUS[None, :, None] - 1) * d)          # (n, taus, horizons)


def main():
    cal, brf, out = sys.argv[1:4]
    d = dict(np.load(cal))
    br = dict(np.load(brf))
    rng = np.random.default_rng(15)
    lvl = d["lvl"]
    ok = np.isfinite(d["R"]).all(1) & (d["R"] > 0).all(1) & (d["r1"][:, 0] > 0)
    d = {k: v[ok] for k, v in d.items()}
    lvl = d["lvl"]
    Y = np.log(d["R"] / lvl[:, None])
    rate = noisy_rate(d["r1"][:, 0], d["r1"][:, 3], br, rng)
    X0 = d["feats"].astype(np.float64)
    X1 = np.column_stack([X0, np.log(np.maximum(rate, 1.0) / lvl), d["r1"][:, 1] / 100.0, d["r1"][:, 2] / 100.0])
    fold = np.array([int(hashlib.sha1(str(r).encode()).hexdigest()[:8], 16) % 2 for r in d["rec"]])
    slow = d["stratum"] == 1
    res = {"n": int(len(Y)), "n_slow": int(slow.sum()), "per": []}
    for seed in range(3):
        for f in (0, 1):
            tr, te = fold != f, fold == f
            row = {"seed": seed, "fold": f}
            for nm, X in (("X0", X0), ("X1", X1)):
                q = fit_predict(X[tr], Y[tr], X[te], 100 * seed + f)
                pb = pinball(q, Y[te])
                s = slow[te]
                row[nm] = {"pin_slow_h8": float(pb[s][:, :, HMASK].mean()), "pin_all": float(pb.mean()), "pin_normal_h8": float(pb[~s][:, :, HMASK].mean()),
                           "mae50_slow_h8": float(np.abs(q[s][:, 7, :][:, HMASK] - Y[te][s][:, HMASK]).mean())}
            res["per"].append(row)
            print(json.dumps(row), flush=True)
    P = res["per"]
    red = [1 - r["X1"]["pin_slow_h8"] / r["X0"]["pin_slow_h8"] for r in P]
    by_fold = {f: float(np.mean([1 - r["X1"]["pin_slow_h8"] / r["X0"]["pin_slow_h8"] for r in P if r["fold"] == f])) for f in (0, 1)}
    res["pinball_reduction_slow_h8_mean"] = float(np.mean(red))
    res["pinball_reduction_by_fold"] = by_fold
    res["pinball_reduction_normal_h8"] = float(np.mean([1 - r["X1"]["pin_normal_h8"] / r["X0"]["pin_normal_h8"] for r in P]))
    res["w_eq_mae50_slow_h8"] = float(np.mean([1 - r["X1"]["mae50_slow_h8"] / r["X0"]["mae50_slow_h8"] for r in P]))
    res["PASS"] = bool(res["pinball_reduction_slow_h8_mean"] >= 0.03 and all(v > 0 for v in by_fold.values()))
    open(out, "w").write(json.dumps(res, indent=1))
    print({k: v for k, v in res.items() if k != "per"})


if __name__ == "__main__":
    main()
