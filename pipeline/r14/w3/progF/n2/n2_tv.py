"""R15 N2 pre-filter (LEDGER 18:45Z, operationalised 23:20Z): a learned terminal value V vs the pick's tv2 heuristic, ranked against clairvoyant regret.
All in sim_b (oracle15, bit-identical to sim15 given rungs) on the TRUE trace:
  gen LIST OUT.npz K/N   states from oracle B (H6 greedy, lam 40) with epsilon 0.25 perturbation; 10 decisions per window; per state the oracle-B return over
                         the next M = 12 segments (V target) [fit data], or the per-rung tv2 / label inputs [eval data, --eval]
  fit A.npz[,B.npz] OUT.pt   2x64 MLP V(features) (torch seed 15); 2-fold cross-fit by recording reported
  eval E.npz[,...] V.pt OUT.json   per-decision Kendall tau-b of tv2 / N2 scores vs -regret; clustered bootstrap of the paired difference
  python3 -I n2_tv.py gen progF/lc/lists/cal_100.json /tmp/n2_fit_0.npz 0/4
  python3 -I n2_tv.py gen progF/lc/lists/eval_E.json /tmp/n2_E_0.npz 0/4 --eval V.pt"""
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parents[1]
sys.path[:0] = [str(W3 / "oracle15"), str(W3 / "cand15"), str(W3 / "search15")]

LAM, H, M, L_LAB, EPS, PER_WIN, K = 40.0, 6, 12, 18, 0.25, 10, 50
PAIRS = False          # N2' (gen --pairs): grouped end states


def feats(E, S, Ctrue=None, rate16=None):
    """V features: buffer (clip 0..30), last rung (one-hot 8), c = log(mean capacity next 16 s / ladder kbps of last rung), rem = min(K-1-nmax, M) / M."""
    last = int(S.last)
    c = math.log(max(rate16, 1.0) / float(E.ladder.bitrates_kbps[last])) if rate16 is not None else 0.0
    oh = [0.0] * E.n
    oh[last] = 1.0
    return [min(max(S.buf, 0.0), 30.0) / 10.0, c, min(K - 1 - S.nmax, M) / M] + oh


def rate16_of(tr, t):
    bw = np.array([s.bandwidth_kbps for s in tr.samples], float)
    n, tick = len(bw), float(tr.tick_s)
    ts = (t + np.arange(16) * tick) / tick
    return float(np.mean(bw[(ts.astype(int)) % n]))


def oracle_return(E, sr, S, nseg, lam=LAM):
    """oracle-B decisions for nseg new segments from S on E's trace: (sum of VMAF of those segments' final rungs) - lam x (stall + startup)."""
    k0, st = S.ptr, 0.0
    for _ in range(nseg):
        if S.nmax >= E.K - 1:
            break
        r = sr.decide(S, lam)
        S, inf = sr.adv(S, r)
        st += inf.rebuf + inf.startup_inc
    return sum(E.vmaf[i][S.final[i]] for i in range(k0, S.nmax + 1)) - lam * st, S


class VNet:
    def __init__(self, path):
        import torch
        d = torch.load(path, weights_only=False)
        self.W = [(np.asarray(w, float), np.asarray(b, float)) for w, b in d["layers"]]
        self.mu, self.sd, self.ymu, self.ysd = (np.asarray(d[k], float) for k in ("mu", "sd", "ymu", "ysd"))

    def __call__(self, X):
        h = (np.atleast_2d(np.asarray(X, float)) - self.mu) / self.sd
        for j, (w, b) in enumerate(self.W):
            h = h @ w.T + b
            if j < len(self.W) - 1:
                h = np.maximum(h, 0.0)
        return h[:, 0] * self.ysd + self.ymu


def end_states(E, S):
    """N2': per first rung r, the end state of the pick's own continuation (RungValues H6 beam 1 jump 2, lam 40, tv off) on E's trace (= values()'s best node)."""
    import srch15 as SR
    sr = SR.RungValues(E, H, 1)
    sr.jump = 2
    seg = E.seg
    lo = max(0, int((seg * (S.nmax + 1) - S.buf) // seg)) if S.playing else 0
    out = []
    for r in range(E.n):
        S1, i1 = sr.adv(S, r)
        nodes = [(sr.vsum(S1, lo) - LAM * (i1.rebuf + i1.startup_inc), S1, i1.rebuf + i1.startup_inc)]
        for _ in range(H):
            if nodes[0][1].nmax >= E.K - 1:
                break
            cand, seen = [], set()
            for _, Sx, stx in nodes:
                kids = tuple([Sx.last] + [min(E.n - 1, max(0, Sx.last + d)) for a in range(1, 3) for d in (-a, a)])
                for rr in dict.fromkeys(kids):
                    S2, i2 = sr.adv(Sx, rr)
                    if S2.key() in seen:
                        continue
                    seen.add(S2.key())
                    st2 = stx + i2.rebuf + i2.startup_inc
                    cand.append((sr.vsum(S2, lo) - LAM * st2, S2, st2))
            cand.sort(key=lambda x: -x[0])
            nodes = cand[:1]
        out.append(nodes[0][1])
    return out


def rung_scores(E, S, tv, V=None):
    """The pick's search (RungValues H6 beam 1 jump 2, lam 40) on the true trace from S: tv2 (V None) or V as the terminal value."""
    import srch15 as SR
    sr = SR.RungValues(E, H, 1)
    sr.jump = 2
    sr.tv, sr.tv_cap = (2.0, 20.0) if V is None else (1.0, 20.0)
    if V is not None:
        tr = E.trace

        def tvf(Sx, _sr=sr):
            if Sx.nmax >= E.K - 1:
                return 0.0
            return float(V([feats(E, Sx, rate16=rate16_of(tr, Sx.t))])[0])
        sr.tvf = tvf
    return np.asarray(sr.values(S, LAM), float)


def gen(lst, out, shard, eval_v=None):
    import run15 as R
    import screen as SC
    import search_b as SB
    import sim_b as B
    SC.set_list(lst)
    R.init()
    mk = SC.loader()
    k, n = map(int, shard.split("/"))
    wins = [w for w in json.loads(Path(lst).read_text())["windows"] if w["i"] % n == k]
    V = VNet(eval_v) if eval_v else None
    rows = {x: [] for x in ("X", "y", "rec", "win", "tv2", "n2", "lab")}
    for w in wins:
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        E = B.Env(tr, K)
        sr = SB.Searcher(E, H, 1)
        rng = np.random.default_rng(15000 + int(w["i"]))
        pick = set(np.linspace(5, K - 6, PER_WIN).astype(int).tolist())
        S = E.init_state()
        for kk in range(K):
            r = sr.decide(S, LAM)
            if rng.random() < EPS:
                r = int(np.clip(r + rng.integers(-2, 3), 0, E.n - 1))
            if kk in pick and S.playing:
                if V is None and PAIRS:                              # N2': the 8 end states of one decision, with their oracle returns (one group)
                    ends = end_states(E, S)
                    rows["X"].append([feats(E, e, rate16=rate16_of(tr, e.t)) for e in ends])
                    rows["y"].append([oracle_return(E, sr, e, M)[0] if e.nmax < E.K - 1 else 0.0 for e in ends])
                elif V is None:
                    y, _ = oracle_return(E, sr, S, M)
                    rows["X"].append(feats(E, S, rate16=rate16_of(tr, S.t)))
                    rows["y"].append(y)
                else:
                    lab = []
                    lo = max(0, int((E.seg * (S.nmax + 1) - S.buf) // E.seg))
                    for r0 in range(E.n):                                   # Jc(r0): r0, then L_LAB oracle-B decisions; VMAF of the decision's unplayed
                        S1, i1 = sr.adv(S, r0)                              # segments through the end (final rungs) - lam x (stall + startup)
                        st2, S2 = oracle_return_lab(E, sr, S1, L_LAB)
                        lab.append(sum(E.vmaf[i][S2.final[i]] for i in range(lo, S2.nmax + 1)) - LAM * (i1.rebuf + i1.startup_inc + st2))
                    rows["lab"].append(lab)
                    rows["tv2"].append(rung_scores(E, S, 2.0).tolist())
                    rows["n2"].append(rung_scores(E, S, 2.0, V).tolist())
                rows["rec"].append(w["rec"])
                rows["win"].append(int(w["i"]))
            S, _ = sr.adv(S, r)
        print("window", w["i"], flush=True)
    np.savez(out, **{k_: np.asarray(v) for k_, v in rows.items() if v})


def oracle_return_lab(E, sr, S, nseg, lam=LAM):
    """(stall + startup s, end state) of nseg oracle-B decisions from S."""
    st = 0.0
    for _ in range(nseg):
        if S.nmax >= E.K - 1:
            break
        r = sr.decide(S, lam)
        S, inf = sr.adv(S, r)
        st += inf.rebuf + inf.startup_inc
    return st, S


def fit(files, out):
    import torch
    d = {}
    for f in files:
        z = np.load(f, allow_pickle=True)
        for k_ in ("X", "y", "rec"):
            d.setdefault(k_, []).append(z[k_])
    X, y, rec = (np.concatenate(d[k_]) for k_ in ("X", "y", "rec"))
    ur = sorted(set(rec.tolist()))
    import random
    rr = list(ur)
    random.Random(15).shuffle(rr)
    fold = np.array([rr.index(x) % 2 for x in rec])

    def train(Xt, yt):
        torch.manual_seed(15)
        Xf = Xt.reshape(-1, Xt.shape[-1])
        mu, sd = Xf.mean(0), Xf.std(0) + 1e-6
        ymu, ysd = yt.mean(), ((yt - yt.mean(-1, keepdims=True)).std() if yt.ndim == 2 else yt.std()) + 1e-6
        net = torch.nn.Sequential(torch.nn.Linear(Xt.shape[-1], 64), torch.nn.ReLU(), torch.nn.Linear(64, 64), torch.nn.ReLU(), torch.nn.Linear(64, 1))
        opt = torch.optim.Adam(net.parameters(), 1e-3)
        xt = torch.tensor((Xt - mu) / sd, dtype=torch.float32)
        tt = torch.tensor((yt - ymu) / ysd, dtype=torch.float32)[..., None]
        g = torch.Generator().manual_seed(15)
        for _ in range(30):
            perm = torch.randperm(len(xt), generator=g)
            for i in range(0, len(xt), 256):
                b = perm[i:i + 256]
                opt.zero_grad()
                if xt.dim() == 3:                                    # N2' within-group loss: centred predictions vs centred targets
                    pr = net(xt[b])[..., 0]
                    loss = (((pr - pr.mean(1, keepdim=True)) - (tt[b][..., 0] - tt[b][..., 0].mean(1, keepdim=True))) ** 2).mean()
                else:
                    loss = ((net(xt[b]) - tt[b]) ** 2).mean()
                loss.backward()
                opt.step()
        layers = [(m.weight.detach().numpy().tolist(), m.bias.detach().numpy().tolist()) for m in net if isinstance(m, torch.nn.Linear)]
        return {"layers": layers, "mu": mu.tolist(), "sd": sd.tolist(), "ymu": float(ymu), "ysd": float(ysd)}

    r2 = []
    for f_ in (0, 1):
        m = train(X[fold != f_], y[fold != f_])
        torch.save(m, "/tmp/_n2_cv.pt")
        Xv, yv = X[fold == f_], y[fold == f_]
        p = VNet("/tmp/_n2_cv.pt")(Xv.reshape(-1, Xv.shape[-1])).reshape(yv.shape)
        if yv.ndim == 2:                                             # within-group R^2 (centred)
            p, yv = p - p.mean(1, keepdims=True), yv - yv.mean(1, keepdims=True)
        r2.append(1 - float(np.mean((p - yv) ** 2) / np.mean((yv - (0 if yv.ndim == 2 else yv.mean())) ** 2)))
    m = train(X, y)
    torch.save(m, out)
    rep = {"n_states": int(len(y)), "recordings": len(ur), "cv_r2_by_recording": r2}
    Path(str(out) + ".json").write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep))


def evaluate(files, out):
    from scipy.stats import kendalltau
    d = {}
    for f in files:
        z = np.load(f, allow_pickle=True)
        for k_ in ("tv2", "n2", "lab", "rec"):
            d.setdefault(k_, []).append(z[k_])
    tv2, n2, lab, rec = (np.concatenate(d[k_]) for k_ in ("tv2", "n2", "lab", "rec"))
    reg = lab.max(1, keepdims=True) - lab
    keep = reg.max(1) > 1e-9
    t_tv, t_n2 = [], []
    for i in np.flatnonzero(keep):
        t_tv.append(kendalltau(tv2[i], -reg[i]).statistic)
        t_n2.append(kendalltau(n2[i], -reg[i]).statistic)
    t_tv, t_n2 = np.nan_to_num(np.asarray(t_tv)), np.nan_to_num(np.asarray(t_n2))
    rc = rec[keep]
    ur = sorted(set(rc.tolist()))
    idx = np.array([ur.index(x) for x in rc])
    rng = np.random.default_rng(14)
    diff = t_n2 - t_tv
    bs = []
    for _ in range(2000):
        w = np.bincount(rng.integers(0, len(ur), len(ur)), minlength=len(ur))[idx].astype(float)
        bs.append(float((w * diff).sum() / w.sum()))
    lo, hi = np.percentile(bs, [2.5, 97.5])
    # also: regret of each method's argmax (descriptive)
    ch_tv, ch_n2 = reg[keep, :][np.arange(keep.sum()), tv2[keep].argmax(1)], reg[keep, :][np.arange(keep.sum()), n2[keep].argmax(1)]
    res = {"decisions": int(keep.sum()), "dropped_all_tied": int((~keep).sum()), "recordings": len(ur), "mean_tau_tv2": float(t_tv.mean()), "mean_tau_N2": float(t_n2.mean()),
           "diff": float(diff.mean()), "diff_ci95": [float(lo), float(hi)], "mean_regret_of_choice_tv2": float(ch_tv.mean()), "mean_regret_of_choice_N2": float(ch_n2.mean()),
           "PASS": bool(diff.mean() > 0 and lo > 0)}
    Path(out).write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if "--pairs" in sys.argv:
        PAIRS = True
        sys.argv.remove("--pairs")
    if cmd == "gen":
        gen(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[6] if len(sys.argv) > 6 and sys.argv[5] == "--eval" else None)
    elif cmd == "fit":
        fit(sys.argv[2].split(","), sys.argv[3])
    else:
        evaluate(sys.argv[2].split(","), sys.argv[3])
