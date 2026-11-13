"""Perfect-short-forecast MPC (a 'realistic' reference between R19n and the clairvoyant bound): at every decision the planner knows the TRUE capacity of the next H seconds only
(beyond H it assumes the mean of those H seconds), searches all 8^5 rung sequences for the next 5 segments in the same player model as oracle.py, objective = Yin bitrate QoE terms
(bitrate - |d bitrate| - mu * stall) + gamma * end buffer (s, capped at 12), executes the first rung on the true trace."""
import json, numpy as np, sys, time, itertools, multiprocessing as mp
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *; import oracle as O
cap, rtt, _ = traces(); sizes, V, _ = media(); skb = sizes * 8 / 1000.0
kk = np.arange(50) % skb.shape[1]; skb50 = skb[:, kk]
D = 5; PATHS = np.array(list(itertools.product(range(8), repeat=D)), dtype=np.int64)       # (32768, 5)
CFG = {'H10_g0': (10, 0.0, 3000.0), 'H10_g100': (10, 100.0, 3000.0), 'H10_g300': (10, 300.0, 3000.0), 'H20_g100': (20, 100.0, 3000.0), 'H10_g300_mu9000': (10, 300.0, 9000.0)}
def make_plan(link, H, gamma, mu):
    def f(k, t, b, prev):
        t0i = int(t); known = link.cap[t0i:t0i + H]; c = np.concatenate([link.cap[:t0i + H], np.full(400, known.mean())])
        cum = np.concatenate([[0.0], np.cumsum(c)]); tt = np.arange(len(cum), dtype=float)
        n = len(PATHS); T = np.full(n, t); B = np.full(n, b); P = np.full(n, prev); val = np.zeros(n)
        depth = min(D, O.K - k)
        for d in range(depth):
            a = PATHS[:, D - depth + d] if depth < D else PATHS[:, d]
            ch = a != P
            dead = np.where(ch, O.QC, 0.0); st = np.maximum(0.0, dead - B); B = np.maximum(B - dead, 0.0); T = T + dead
            r = link.rtt[np.minimum(T.astype(int), len(link.rtt) - 1)]
            dl = np.interp(np.interp(T + r, tt, cum) + skb50[a, k + d], cum, tt) - T
            st = st + np.maximum(0.0, dl - B); B = np.maximum(B - dl, 0.0) + O.SEG; T = T + dl
            val += LAD[a] - np.abs(LAD[a] - LAD[P]) - mu * st
            P = a; w = np.maximum(0.0, B - np.where(P == 7, 30.0, 12.0)); T = T + w; B = B - w
        if k + depth < O.K: val += gamma * np.minimum(B, 12.0)
        j = int(np.argmax(val))
        return int(PATHS[j, D - depth] if depth < D else PATHS[j, 0])
    return f
def one(i):
    link = O.Link(cap[i], rtt[i]); out = {'i': int(i)}
    for nm, (H, g, mu) in CFG.items():
        res = O.rollout(link, skb50, make_plan(link, H, g, mu), 'dash', 2); m = O.metrics(res, V, sizes); m['rungs'] = ''.join(map(str, res['rungs'])); out[nm] = m
    return out
if __name__ == '__main__':
    Wn = json.load(open('/home/user/desc_work/work/windows.json')); rng = np.random.default_rng(2020); ids = []     # same sample as s4_oracle.py (N=400 per stratum)
    for st in ('slow', 'normal'):
        for par in (0, 1):
            pool = [w['i'] for w in Wn if w['stratum'] == st and w['i'] % 2 == par]; ids += sorted(rng.choice(pool, 200, replace=False).tolist())
    t0 = time.time()
    with mp.Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as p, open('/home/user/r20_work/headroom/out/mpc_rows.jsonl', 'w') as fh:
        for n, r in enumerate(p.imap_unordered(one, ids, chunksize=2)):
            fh.write(json.dumps(r) + '\n'); fh.flush()
            if n % 100 == 0: print(n, round(time.time() - t0), flush=True)
