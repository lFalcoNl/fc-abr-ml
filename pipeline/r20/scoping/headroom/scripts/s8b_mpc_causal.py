"""2 x 2 probe in the simple player model: forecast (CAUSAL = RobustMPC-style harmonic mean of the last 5 segment throughputs divided by 1 + max recent error,
vs PERFECT knowledge of the next 10 s) x objective (bitrate-linear Yin terms vs VMAF-like: VMAF - |dVMAF| - 40 per stall s, the scale of R19n's objective).
Same 5-segment exhaustive search as s8_mpc.py.  No ML forecaster is involved: this isolates what the planning objective alone does to each metric."""
import json, numpy as np, sys, time, itertools, multiprocessing as mp
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *; import oracle as O
cap, rtt, _ = traces(); sizes, V, _ = media(); skb = sizes * 8 / 1000.0
kk = np.arange(50) % skb.shape[1]; skb50 = skb[:, kk]; V50 = V[:, kk]; L50 = np.repeat(LAD[:, None], 50, 1)
D = 5; PATHS = np.array(list(itertools.product(range(8), repeat=D)), dtype=np.int64)
# name: (forecast, q table, mu, gamma)
CFG = {'causal_bitrate_mu9000': ('hm', L50, 9000.0, 300.0), 'causal_bitrate_mu3000': ('hm', L50, 3000.0, 300.0), 'causal_vmaf_mu40': ('hm', V50, 40.0, 1.0), 'perfect10_vmaf_mu40': ('perfect', V50, 40.0, 1.0)}
def make_plan(link, fc, q, mu, gamma, H=10):
    hist = []; errs = []; state = {'pred': None}
    def f(k, t, b, prev):
        if fc == 'perfect':
            t0i = int(t); known = link.cap[t0i:t0i + H]; c = np.concatenate([link.cap[:t0i + H], np.full(400, known.mean())]); rconst = None
        else:
            if hist:
                h = hist[-5:]; hm = len(h) / sum(1.0 / x for x in h); e = max(errs[-5:]) if errs else 0.0; pred = hm / (1.0 + e)
            else: pred = 730.0
            state['pred'] = pred; t0i = int(t); c = np.concatenate([link.cap[:t0i], np.full(600, pred)])       # past irrelevant; future = constant prediction (rtt folded into the measured throughput)
        cum = np.concatenate([[0.0], np.cumsum(c)]); tt = np.arange(len(cum), dtype=float)
        n = len(PATHS); T = np.full(n, t); B = np.full(n, b); P = np.full(n, prev); val = np.zeros(n); depth = min(D, O.K - k)
        for d in range(depth):
            a = PATHS[:, D - depth + d]
            ch = a != P; dead = np.where(ch, O.QC, 0.0); st = np.maximum(0.0, dead - B); B = np.maximum(B - dead, 0.0); T = T + dead
            r = link.rtt[np.minimum(T.astype(int), len(link.rtt) - 1)] if fc == 'perfect' else 0.0
            dl = np.interp(np.interp(T + r, tt, cum) + skb50[a, k + d], cum, tt) - T
            st = st + np.maximum(0.0, dl - B); B = np.maximum(B - dl, 0.0) + O.SEG; T = T + dl
            val += q[a, k + d] - np.abs(q[a, k + d] - q[P, k + d - 1]) - mu * st
            P = a; w = np.maximum(0.0, B - np.where(P == 7, 30.0, 12.0)); T = T + w; B = B - w
        if k + depth < O.K: val += gamma * np.minimum(B, 12.0)
        a0 = int(PATHS[int(np.argmax(val)), D - depth])
        if fc != 'perfect':                                         # what the player will measure for this download (throughput incl. rtt), and the prediction error
            ts = t + (O.QC if a0 != prev else 0.0); dl = float(link.dl(ts, skb50[a0, k])); thr = skb50[a0, k] / max(dl, 1e-6)
            errs.append(abs(state['pred'] - thr) / thr if hist else 0.0); hist.append(thr)
        return a0
    if fc != 'perfect':                                             # seed the history with segment 0 (start rung 2)
        d0 = float(link.dl(0.0, skb50[2, 0])); hist.append(skb50[2, 0] / max(d0, 1e-6))
    return f
def one(i):
    link = O.Link(cap[i], rtt[i]); out = {'i': int(i)}
    for nm, (fc, q, mu, g) in CFG.items():
        res = O.rollout(link, skb50, make_plan(link, fc, q, mu, g), 'dash', 2); m = O.metrics(res, V, sizes); m['rungs'] = ''.join(map(str, res['rungs'])); out[nm] = m
    return out
if __name__ == '__main__':
    Wn = json.load(open('/home/user/desc_work/work/windows.json')); rng = np.random.default_rng(2020); ids = []
    for st in ('slow', 'normal'):
        for par in (0, 1):
            pool = [w['i'] for w in Wn if w['stratum'] == st and w['i'] % 2 == par]; ids += sorted(rng.choice(pool, 200, replace=False).tolist())
    t0 = time.time()
    with mp.Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as p, open('/home/user/r20_work/headroom/out/mpc_causal_rows.jsonl', 'w') as fh:
        for n, r in enumerate(p.imap_unordered(one, ids, chunksize=2)):
            fh.write(json.dumps(r) + '\n'); fh.flush()
            if n % 100 == 0: print(n, round(time.time() - t0), flush=True)
