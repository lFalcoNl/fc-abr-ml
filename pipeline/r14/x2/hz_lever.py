"""Outage hazard lever, gate 2 (LEDGER_X2.md section HZ, gate 2).  Development only.

Model (fit on the gate-1 train6 data, $X2_DATA/hz; no SEL data):  h = mean logit of the two fold MLPs of gate 1 (same recipe, seeds 0/1);
p = B1 = logistic(P05/P20/P50 path features over ticks 2..7, h) fitted on all decisions with the OUT-OF-FOLD h.  p = P(true capacity < 360.5 kb/s on a tick
2..7 s ahead | causal inputs).  Saved to models/hz.npz.
Deciders (harness.Probe callables; the pick's search runs unchanged first):
  'mix'    comb' = (1 - p) comb + p J_out, J_out = the pick's search values on ONE extra scenario: the P05 path with ticks 2..7 set to min(P05, 180 kb/s)
           (half the rung-1 rate); argmax comb', ties lower.
  'guard'  if p > 0.2: rung = min(pick's rung, last rung) (no up-switch while the hazard is high); else the pick's rung.
  python3 -I hz_lever.py fit
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
R1 = 360.5
C_OUT = 180.0
TAU = 0.2
MODEL = HERE / "models" / "hz.npz"


def path_feats(scen: np.ndarray) -> np.ndarray:
    sc = np.asarray(scen, float)[..., 2:8]
    cols = []
    for s in range(3):
        cols += [np.log(np.maximum(sc[..., s, :].min(-1), 1.0) / R1), np.log(np.maximum(sc[..., s, :].mean(-1), 1.0) / R1)]
    return np.stack(cols, -1)


def obs_feats(f6: np.ndarray, buf: Any, last: Any) -> np.ndarray:
    f6 = np.atleast_2d(np.asarray(f6, float))
    buf = np.atleast_1d(np.asarray(buf, float)); last = np.atleast_1d(np.asarray(last, int))
    return np.column_stack([f6, buf / 12.0, np.eye(8)[last], np.log(R1 / 1000.0) - f6[:, 16]])


def fit() -> None:
    import torch
    import hz_gate1 as G
    d = G.load()
    y = d["y"].astype(float)
    Xo = obs_feats(d["f6"], d["buf"], d["last"])
    assert np.allclose(Xo, G.obs_features(d))
    arrs: dict[str, Any] = {}
    h_oof = np.zeros(len(y))
    for fo in (0, 1):
        tr, te = d["fold"] != fo, d["fold"] == fo
        torch.manual_seed(fo)
        mu, sd = Xo[tr].mean(0), Xo[tr].std(0) + 1e-6
        Xt = torch.tensor((Xo[tr] - mu) / sd, dtype=torch.float32); yt = torch.tensor(y[tr], dtype=torch.float32)
        net = torch.nn.Sequential(torch.nn.Linear(Xo.shape[1], 64), torch.nn.ReLU(), torch.nn.Linear(64, 64), torch.nn.ReLU(), torch.nn.Linear(64, 1))
        opt = torch.optim.Adam(net.parameters(), lr=1e-3, weight_decay=1e-4)
        g = torch.Generator().manual_seed(fo)
        for _ in range(20):
            perm = torch.randperm(len(yt), generator=g)
            for i in range(0, len(yt), 512):
                b = perm[i:i + 512]
                loss = torch.nn.functional.binary_cross_entropy_with_logits(net(Xt[b])[:, 0], yt[b])
                opt.zero_grad(); loss.backward(); opt.step()
        lin = [m for m in net if isinstance(m, torch.nn.Linear)]
        arrs[f"mu{fo}"], arrs[f"sd{fo}"] = mu, sd
        for i, m in enumerate(lin):
            arrs[f"W{fo}{i}"] = m.weight.detach().numpy().astype(np.float64); arrs[f"b{fo}{i}"] = m.bias.detach().numpy().astype(np.float64)
        h_oof[te] = _mlp(arrs, fo, Xo[te])
    F1 = np.column_stack([path_feats(d["scen"]), h_oof])
    lg = G.fit_logit(F1, y)
    # recover the logistic's affine map on raw features: z = a + F1 @ w
    a = float(lg(np.zeros((1, F1.shape[1])))[0])
    w = np.array([float(lg(np.eye(F1.shape[1])[j:j + 1])[0]) - a for j in range(F1.shape[1])])
    assert np.allclose(lg(F1[:100]), a + F1[:100] @ w)
    arrs["la"], arrs["lw"] = np.array(a), w
    MODEL.parent.mkdir(exist_ok=True)
    np.savez(MODEL, **arrs)
    p = 1 / (1 + np.exp(-(a + F1 @ w)))
    print("fit ok; mean p", float(p.mean()), "share p > tau", float((p > TAU).mean()), "slow", float((p[d["slow"]] > TAU).mean()))


def _mlp(z: Any, fo: int, X: np.ndarray) -> np.ndarray:
    h = (X - z[f"mu{fo}"]) / z[f"sd{fo}"]
    for i in range(3):
        h = h @ z[f"W{fo}{i}"].T + z[f"b{fo}{i}"]
        if i < 2:
            h = np.maximum(h, 0.0)
    return h[:, 0]


class Hazard:
    def __init__(self, path: Path = MODEL) -> None:
        self.z = dict(np.load(path))

    def p(self, rec: dict) -> float:
        X = obs_feats(rec["f6"], rec["buf"], rec["last"])
        h = 0.5 * (_mlp(self.z, 0, X)[0] + _mlp(self.z, 1, X)[0])
        f = np.concatenate([path_feats(rec["scen"]), [h]])
        return float(1 / (1 + np.exp(-(float(self.z["la"]) + f @ self.z["lw"]))))


class Decider:
    def __init__(self, mode: str) -> None:
        assert mode in ("mix", "guard")
        self.mode, self.hz = mode, Hazard()

    def __call__(self, rec: dict, probe: Any) -> int:
        import student as ST
        p = self.hz.p(rec)
        rec["p_hz"] = p
        r = int(rec["r_pick"])
        if self.mode == "guard":
            return min(r, int(rec["last"])) if p > TAU else r
        traces, St = probe._cur
        import srch15 as SR
        t0 = traces[0]
        bw = np.array([s.bandwidth_kbps for s in t0.samples], float)
        bw[2:8] = np.minimum(bw[2:8], C_OUT)
        tr = SR.make_trace(bw, float(t0.samples[0].rtt_ms), "outage")
        Jo = np.asarray(probe.srch.values_on([tr], St), float)[0]
        return ST.first_max((1.0 - p) * np.asarray(rec["comb"], float) + p * Jo)


if __name__ == "__main__":
    if sys.argv[1:] == ["fit"]:
        fit()
