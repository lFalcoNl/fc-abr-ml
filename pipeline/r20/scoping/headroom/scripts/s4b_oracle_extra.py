"""Extra offline-planner runs on the same sample: (1) stall-averse QoE objective (bitrate QoE with stall price x10: 30000 per s) and a VMAF objective with R19n-like
weights (VMAF - 40/s stall - 1 |dVMAF|);  (2) grid convergence: 40 windows with a 0.25 s grid for qoe_dash."""
import json, numpy as np, sys, time, multiprocessing as mp
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *; import oracle as O
cap, rtt, _ = traces(); sizes, V, _ = media(); skb = sizes * 8 / 1000.0
kk = np.arange(50) % skb.shape[1]; skb50 = skb[:, kk]; V50 = V[:, kk]; L50 = np.repeat(LAD[:, None], 50, 1)
def one(i):
    link = O.Link(cap[i], rtt[i]); out = {'i': int(i)}
    for nm, (q, lam, mu, mode) in {'qoe_stallx10_dash': (L50, 1.0, 30000.0, 'dash'), 'vmaf40_dash': (V50, 1.0, 40.0, 'dash')}.items():
        P = O.solve(link, skb50, q, lam, mu, mode, 2); res = O.rollout(link, skb50, O.plan_from(P), mode, 2); m = O.metrics(res, V, sizes); m['rungs'] = ''.join(map(str, res['rungs'])); out[nm] = m
    P = O.solve(link, skb50, L50, 1.0, 3000.0, 'dash', 2); best = None            # free first rung: the policy for k >= 1 does not depend on it, roll all 8
    for fr in range(8):
        res = O.rollout(link, skb50, O.plan_from(P), 'dash', fr); m = O.metrics(res, V, sizes); m['first_rung'] = fr; m['rungs'] = ''.join(map(str, res['rungs']))
        if best is None or m['yin_qoe_bitrate'] > best['yin_qoe_bitrate']: best = m
    out['qoe_dash_freefirst'] = best
    return out
def fine(i):
    O.DT = 0.25; O.NT = 680; O.DB = 0.25; O.NB = 129
    link = O.Link(cap[i], rtt[i]); P = O.solve(link, skb50, L50, 1.0, 3000.0, 'dash', 2); res = O.rollout(link, skb50, O.plan_from(P), 'dash', 2); m = O.metrics(res, V, sizes)
    return {'i': int(i), 'qoe_dash_fine': m}
if __name__ == '__main__':
    Wn = json.load(open('/home/user/desc_work/work/windows.json')); rng = np.random.default_rng(2020); ids = []     # every second window of the s4_oracle.py sample (100 per stratum and half)
    for st in ('slow', 'normal'):
        for par in (0, 1):
            pool = [w['i'] for w in Wn if w['stratum'] == st and w['i'] % 2 == par]; ids += sorted(rng.choice(pool, 200, replace=False).tolist())[::2]
    t0 = time.time()
    with mp.Pool(2) as p, open('/home/user/r20_work/headroom/out/oracle_rows_extra.jsonl', 'w') as fh:
        for n, r in enumerate(p.imap_unordered(one, sorted(ids), chunksize=2)):
            fh.write(json.dumps(r) + '\n'); fh.flush()
            if n % 100 == 0: print(n, round(time.time() - t0), flush=True)
    rng = np.random.default_rng(7); sub = rng.choice(sorted(ids), 40, replace=False).tolist()
    with mp.Pool(2) as p: fr = p.map(fine, sub)
    json.dump(fr, open('/home/user/r20_work/headroom/out/oracle_fine.json', 'w')); print('done', round(time.time() - t0), flush=True)
