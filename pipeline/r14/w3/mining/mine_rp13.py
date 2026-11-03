#!/usr/bin/env python3
"""Failure-mode mining of ML (r11c) vs comparators on burned RP13 (real browser). Descriptive only.
Rerun:  python3 mine_rp13.py   (writes mining.json and MINING.md next to this file)

REGIME RULE (fixed before looking at outcomes), from first 200 s of trace, kbps:
  priority deep-fade > low > volatile > high > stable
  deep-fade: min over 8-s rolling mean < 0.25 * median
  low: median < 3000 ; volatile: CV(std/mean) >= 0.5 ; high: median >= 20000 ; stable: rest
  startup flag (orthogonal): mean of first 4 s < 0.5 * median
MATERIAL (comparator better than ML): qoe_lin by >1.0; rebuffer_s by >0.5; stall_count by >=1; startup_s by >0.5
LOSS WINDOW: vs robustmpc or bba, ML worse by >0.5 s rebuffer_s or >1.0 qoe_lin (real).
CAUSE (per window x comparator, from ML browser log; first match):
  rebuffer loss (ML rebuf - c rebuf > 0.5 s, ML has stalls):
     a = some stalled segment is an abandoned download, or directly follows an abandoned one (rung-0 refetch)
     b = stall on a download without abandonment
  otherwise (qoe-only loss, or rebuffer loss without logged stall):
     c = ML startup_s - c startup_s > 0.5
     a = ML log has >=1 abandonment (quality drop after abandon)
     d = quality/other (no stall excess, no startup excess, no abandonment)
"""
import sys, os, glob, gzip, json, datetime as dt, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/fc-abr'
RUN = ROOT + '/pipeline/p13_runs/sealed_rp13'
DL = '/home/user/fc-abr-ml/pipeline/r14/t1/results/rp13_ml_downloads.jsonl.gz'
sys.path[:0] = [ROOT + '/pipeline', ROOT + '/abr_v2/src']
import puffer6
puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
puffer6.SEALED_OK = True
from abr.config import Config

COMPS = ['robustmpc', 'fugu', 'bba', 'mpc', 'bola', 'pensieve_puffer']
ARMS = ['ml'] + COMPS
METS = {'qoe_lin': (+1, 1.0), 'rebuffer_s': (-1, 0.5), 'stall_count': (-1, 1.0), 'startup_s': (-1, 0.5)}
REG = ['deep-fade', 'low', 'volatile', 'high', 'stable']
rng = np.random.default_rng(12345)

rows = [json.loads(l) for l in open(RUN + '/rows_final.jsonl')]
rows.sort(key=lambda r: r['i'])
N = len(rows)
ids = [r['i'] for r in rows]
seed_of = {r['i']: [s for a, s in r['order'] if a == 'ml'][0] for r in rows}

# ---- regimes
wins = puffer6.load('rp13', ids)
feat = {}
for r, w in zip(rows, wins):
    bw = np.array([s.bandwidth_kbps for s in w.samples][:200], float)
    med = float(np.median(bw)); mean = float(bw.mean())
    roll = np.convolve(bw, np.ones(8) / 8, 'valid')
    f = dict(mean=mean, median=med, p10=float(np.percentile(bw, 10)), cv=float(bw.std() / mean) if mean > 0 else 0.0,
             frac_lt1m=float((bw < 1000).mean()), fade=float(roll.min() / med) if med > 0 else 0.0,
             start4=float(bw[:4].mean()), n=len(bw))
    f['startup_flag'] = f['start4'] < 0.5 * med
    if f['fade'] < 0.25: g = 'deep-fade'
    elif med < 3000: g = 'low'
    elif f['cv'] >= 0.5: g = 'volatile'
    elif med >= 20000: g = 'high'
    else: g = 'stable'
    f['regime'] = g
    feat[r['i']] = f
reg = np.array([feat[i]['regime'] for i in ids])
sflag = np.array([feat[i]['startup_flag'] for i in ids])

# ---- bootstrap cells
def boot(d):
    n = len(d)
    idx = rng.integers(0, n, (2000, n))
    m = d[idx].mean(1)
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))

def val(src, arm, met):
    return np.array([r[src][arm][met] for r in rows], float)

cells, flagged = [], []
groups = [('all', np.ones(N, bool))] + [(g, reg == g) for g in REG] + [('startup-flag', sflag)]
for src in ('real', 'sim'):
    for gname, mask in groups:
        n = int(mask.sum())
        if n == 0: continue
        for c in COMPS:
            for met, (sgn, thr) in METS.items():
                a = val(src, 'ml', met)[mask]; b = val(src, c, met)[mask]
                d = a - b
                lo, hi = boot(d)
                better = (b - a > thr) if sgn > 0 else (a - b >= thr if met == 'stall_count' else a - b > thr)
                # c better than ML: qoe: c-ML>thr ; lower-better: ML-c>thr (>= for stall_count)
                if sgn > 0: better = (b - a) > thr
                cell = dict(src=src, regime=gname, comp=c, metric=met, n=n, diff=float(d.mean()), lo=lo, hi=hi,
                            n_c_better=int(better.sum()))
                cell['flag'] = bool((hi < 0) if sgn > 0 else (lo > 0))
                cells.append(cell)
                if cell['flag'] and src == 'real' and gname not in ('all', 'startup-flag'): flagged.append(cell)

# ---- tails (real)
tails = {}
for arm in ARMS:
    t = {}
    for met in ('rebuffer_s', 'startup_s'):
        v = val('real', arm, met)
        k = int(np.ceil(0.1 * len(v)))
        t[met] = dict(mean=float(v.mean()), p90=float(np.percentile(v, 90)), p99=float(np.percentile(v, 99)),
                      max=float(v.max()), worst_decile_mean=float(np.sort(v)[-k:].mean()))
    tails[arm] = t

# ---- logs
logs = {}
want = set(ids)
for f in glob.glob(RUN + '/shards/m*.logs.jsonl.gz'):
    for l in gzip.open(f, 'rt'):
        j = json.loads(l)
        if j['i'] in want:
            logs[j['i']] = {a: dict(log=[{k: e[k] for k in ('k', 'rung', 'bytes', 'fetch_s', 'ttfb_s', 'buffer_before_s', 'request_t', 'abandoned', 'abandoned_info')}
                                         for e in v['log']], stalls=v['stalls'], startup_s=v['startup_s']) for a, v in j['logs'].items() if a in ('ml', 'robustmpc', 'bba')}
dls = {}
for l in gzip.open(DL, 'rt'):
    x = json.loads(l)
    dls[(x['i'], x['seed'], x['k'])] = x

def mean_rung(lg):
    r = [e['rung'] for e in lg['log']]
    return float(np.mean(r)) if r else float('nan')

def attribute(i, c):
    row = rows[ids.index(i)] if False else rowmap[i]
    ml = logs[i]['ml']; R, C = row['real']['ml'], row['real'][c]
    ab = {e['k'] for e in ml['log'] if e['abandoned']}
    ent = {e['k']: e for e in ml['log']}
    rebuf_loss = R['rebuffer_s'] - C['rebuffer_s'] > 0.5
    info = dict(i=i, comp=c, regime=feat[i]['regime'], seed=seed_of[i],
                ml_rebuf=R['rebuffer_s'], c_rebuf=C['rebuffer_s'], ml_qoe=R['qoe_lin'], c_qoe=C['qoe_lin'],
                ml_startup=R['startup_s'], c_startup=C['startup_s'], ml_abandons=len(ab),
                ml_mean_rung=mean_rung(ml), c_mean_rung=mean_rung(logs[i][c]), ml_stalls=len(ml['stalls']))
    if rebuf_loss and ml['stalls']:
        st = max(ml['stalls'], key=lambda s: s['end'] - s['start'])
        k = st['seg']
        a_hit = [s for s in ml['stalls'] if s['seg'] in ab or (s['seg'] - 1) in ab]
        e = ent.get(k, {})
        d = dls.get((i, seed_of[i], k))
        info.update(stall_seg=k, stall_dur=st['end'] - st['start'], stall_rung=e.get('rung'),
                    stall_buf_at_req=e.get('buffer_before_s'), stall_fetch_s=e.get('fetch_s'),
                    stall_fetch_trace_s=d['fetch_trace_s'] if d else None,
                    stall_seg_abandoned=bool(e.get('abandoned')), prev_abandoned=(k - 1) in ab)
        info['cause'] = 'a' if a_hit else 'b'
    elif R['startup_s'] - C['startup_s'] > 0.5:
        info['cause'] = 'c'
    elif ab:
        info['cause'] = 'a'
    else:
        info['cause'] = 'd'
    return info

rowmap = {r['i']: r for r in rows}
loss = {}
for c in ('robustmpc', 'bba'):
    for i in ids:
        R, C = rowmap[i]['real']['ml'], rowmap[i]['real'][c]
        if (R['rebuffer_s'] - C['rebuffer_s'] > 0.5) or (C['qoe_lin'] - R['qoe_lin'] > 1.0):
            loss[(i, c)] = attribute(i, c)
causes = {}
for c in ('robustmpc', 'bba', 'union'):
    L = [v for (i, cc), v in loss.items() if cc == c] if c != 'union' else None
    if c == 'union':
        seen = {}
        for (i, cc), v in sorted(loss.items(), key=lambda kv: (kv[0][1] != 'robustmpc', kv[0][0])):
            seen.setdefault(i, v)
        L = list(seen.values())
    cnt = collections.Counter(v['cause'] for v in L)
    byreg = {g: dict(collections.Counter(v['cause'] for v in L if v['regime'] == g)) for g in REG}
    causes[c] = dict(n_windows=len(L), by_cause={k: cnt.get(k, 0) for k in 'abcd'}, by_regime=byreg)
examples = {}
union = {}
for (i, cc), v in sorted(loss.items(), key=lambda kv: (kv[0][1] != 'robustmpc', kv[0][0])):
    union.setdefault(i, v)
for cz in 'abcd':
    L = [v for v in union.values() if v['cause'] == cz]
    key = (lambda v: v['ml_rebuf'] - v['c_rebuf']) if cz in 'ab' else ((lambda v: v['c_qoe'] - v['ml_qoe']))
    L.sort(key=key, reverse=True)
    # 5 spread across severity: worst, and quantiles
    pick = [L[int(q * (len(L) - 1))] for q in (0, .25, .5, .75, 1.0)] if L else []
    examples[cz] = pick

# ---- global ML behaviour stats on loss windows vs all (abandon frequency)
abn_all = float(np.mean([len([e for e in logs[i]['ml']['log'] if e['abandoned']]) > 0 for i in ids]))

out = dict(n_windows=N, regime_sizes={g: int((reg == g).sum()) for g in REG}, startup_flag_n=int(sflag.sum()),
           frac_windows_ml_abandons=abn_all, cells=cells, flagged_real=flagged, tails=tails, causes=causes,
           examples=examples, n_loss_pairs=len(loss), n_loss_windows=len(union))
json.dump(out, open(HERE + '/mining.json', 'w'), indent=1, default=float)

# ---- markdown
M = []
M.append('# RP13 failure-mode mining (descriptive, burned data)\n')
M.append('Rules: see docstring of mine_rp13.py. Diff = mean(ML) - mean(comparator); positive diff is bad for ML on rebuffer/stall/startup, negative bad on qoe. Bootstrap 2000 resamples of windows, 95% CI.\n')
M.append('## Regime sizes\n\n' + ' | '.join(f'{g}: {int((reg==g).sum())}' for g in REG) + f' | startup-flag (any regime): {int(sflag.sum())} | total {N}\n')
M.append('## Flagged cells (real, CI entirely on comparator side)\n')
M.append('| regime | comp | metric | n | diff | 95% CI | n c better |\n|---|---|---|---|---|---|---|')
for c in flagged: M.append(f"| {c['regime']} | {c['comp']} | {c['metric']} | {c['n']} | {c['diff']:.3f} | [{c['lo']:.3f}, {c['hi']:.3f}] | {c['n_c_better']} |")
M.append('\n## Per-regime cells (real | sim): diff [CI] (n c better); * = flagged\n')
for met in METS:
    M.append(f'### {met}\n\n| regime | n | ' + ' | '.join(COMPS) + ' |\n|---|---|' + '---|' * len(COMPS))
    for gname, mask in groups:
        if not mask.sum(): continue
        cs = []
        for c in COMPS:
            q = {s: next(x for x in cells if x['src'] == s and x['regime'] == gname and x['comp'] == c and x['metric'] == met) for s in ('real', 'sim')}
            cs.append(' / '.join(f"{q[s]['diff']:+.2f} [{q[s]['lo']:+.2f},{q[s]['hi']:+.2f}] ({q[s]['n_c_better']}){'*' if q[s]['flag'] else ''}" for s in ('real', 'sim')))
        M.append(f"| {gname} | {int(mask.sum())} | " + ' | '.join(cs) + ' |')
    M.append('')
M.append('## Tails (real)\n\n| arm | metric | mean | p90 | p99 | max | worst-decile mean |\n|---|---|---|---|---|---|---|')
for arm in ARMS:
    for met in ('rebuffer_s', 'startup_s'):
        t = tails[arm][met]
        M.append(f"| {arm} | {met} | {t['mean']:.3f} | {t['p90']:.3f} | {t['p99']:.3f} | {t['max']:.3f} | {t['worst_decile_mean']:.3f} |")
M.append('\n## Loss-window causes (ML worse than c by >0.5 s rebuffer or >1.0 qoe)\n')
for c, v in causes.items():
    M.append(f"- {c}: {v['n_windows']} windows; causes {v['by_cause']}; by regime {v['by_regime']}")
M.append(f"\nShare of all windows where ML abandons at least once: {abn_all:.3f}\n")
M.append('## Examples (5 per cause; severity-spread; vs robustmpc else bba)\n')
for cz, L in examples.items():
    M.append(f'### cause {cz}\n')
    for v in L:
        s = f"- i={v['i']} {v['regime']} vs {v['comp']}: rebuf ML {v['ml_rebuf']:.2f} vs {v['c_rebuf']:.2f}; qoe {v['ml_qoe']:.2f} vs {v['c_qoe']:.2f}; startup {v['ml_startup']:.2f} vs {v['c_startup']:.2f}; mean rung {v['ml_mean_rung']:.2f} vs {v['c_mean_rung']:.2f}; ML abandons {v['ml_abandons']}"
        if 'stall_seg' in v:
            ft = v['stall_fetch_trace_s']
            s += f"; stall seg {v['stall_seg']} {v['stall_dur']:.2f}s rung {v['stall_rung']} buf@req {v['stall_buf_at_req']:.2f} fetch {v['stall_fetch_s']:.2f}s vs trace-pred {('%.2f' % ft) if ft is not None else 'n/a'}; abandoned={v['stall_seg_abandoned']} prev_abandoned={v['prev_abandoned']}"
        M.append(s)
    M.append('')
open(HERE + '/MINING.md', 'w').write('\n'.join(M))
print('done', out['regime_sizes'], out['causes']['union'])
