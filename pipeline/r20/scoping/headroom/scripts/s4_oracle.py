import json, numpy as np, sys, time, multiprocessing as mp
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *; import oracle as O
cap, rtt, _ = traces(); sizes, V, _ = media(); skb = sizes * 8 / 1000.0
kk = np.arange(50) % skb.shape[1]; skb50 = skb[:, kk]; V50 = V[:, kk]; L50 = np.repeat(LAD[:, None], 50, 1)
OBJ = {'qoe_dash': (L50, 1.0, 3000.0, 'dash'), 'qoe_free30': (L50, 1.0, 3000.0, 'free30'), 'vmafqoe_dash': (V50, 1.0, 100.0, 'dash'), 'vmafmax_dash': (V50, 0.0, 1000.0, 'dash')}
def one(i):
    link = O.Link(cap[i], rtt[i]); out = {'i': int(i)}
    for nm, (q, lam, mu, mode) in OBJ.items():
        P = O.solve(link, skb50, q, lam, mu, mode, 2)
        res = O.rollout(link, skb50, O.plan_from(P), mode, 2); m = O.metrics(res, V, sizes); m['rungs'] = ''.join(map(str, res['rungs'])); out[nm] = m
    best = None
    for r in range(8):                                   # best constant rung in hindsight (after the start segment)
        res = O.rollout(link, skb50, lambda k, t, b, prev, r=r: r, 'dash', 2); m = O.metrics(res, V, sizes); m['rung'] = r
        out.setdefault('const', []).append(m)
    return out
if __name__ == '__main__':
    W = json.load(open('/home/user/desc_work/work/windows.json')); rng = np.random.default_rng(2020)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    ids = []
    for st in ('slow', 'normal'):
        for par in (0, 1):
            pool = [w['i'] for w in W if w['stratum'] == st and w['i'] % 2 == par]; ids += sorted(rng.choice(pool, N // 2, replace=False).tolist())
    t0 = time.time()
    with mp.Pool(4) as p, open('/home/user/r20_work/headroom/out/oracle_rows.jsonl', 'w') as fh:
        for n, r in enumerate(p.imap_unordered(one, ids, chunksize=2)):
            fh.write(json.dumps(r) + '\n'); fh.flush()
            if n % 50 == 0: print(n, round(time.time() - t0), flush=True)
