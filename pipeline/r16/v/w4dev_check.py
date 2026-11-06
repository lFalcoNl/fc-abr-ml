"""R16-V: check W1's windows4_dev strict-slow screen list.  Reads: windows4_dev.npz (burned dev traces) names+cap; windows4_test.npz NAMES ONLY;
identity lists (names/recordings) of protected/in-sample sets.  Args: dir"""
import json, sys, numpy as np
S = sys.argv[1]; sys.path.insert(0, S)
from draw14_src import slow_features, is_slow
rec = lambda n: str(n).split('#')[0]
L = json.load(open(f'{S}/prim_w4.json'))['windows']; dev4 = json.load(open(f'{S}/prim_dev4.json'))
z = np.load(f'{S}/w4dev.npz'); names = [str(x) for x in z['names']]; cap = z['cap']
print('list', len(L), 'dev4 ids == list ids:', sorted(dev4) == sorted(w['i'] for w in L), '| unique recordings', len({w['recording'] for w in L}))
print('names match npz[i]:', all(names[w['i']] == w['name'] for w in L), '| recording == prefix:', all(w['recording'] == rec(w['name']) for w in L))
feat_ok = all(abs(slow_features(cap[w['i']])[0] - w['m8_kbps']) < 1e-3 and abs(slow_features(cap[w['i']])[1] - w['median_kbps']) < 1e-3 for w in L)
print('m8/median recomputed match:', feat_ok, '| all strict slow:', all(is_slow(cap[w['i']]) for w in L))
rf = json.load(open(f'{S}/rf.json'))['windows']; rf_rec = {rec(w[2]) for st in rf.values() for w in st}
allslow = [i for i in range(len(names)) if is_slow(cap[i])]
elig = [i for i in allslow if rec(names[i]) not in rf_rec]
print('w4dev strict-slow total', len(allslow), 'after reserve_fresh-recording exclusion', len(elig), '== list:', sorted(elig) == sorted(w['i'] for w in L))
R = {w['recording'] for w in L}
sets = {}
sets['CONF union'] = set(json.load(open(f'{S}/union.json'))['recordings'])
sets['reserve_fresh'] = rf_rec
for f in ('holdout14b', 'stageB14'): sets[f] = {rec(n) for n in json.load(open(f'{S}/{f}.json'))['names']}
for f in ('sel', 'd300'): sets[f] = {rec(w['name']) for w in json.load(open(f'{S}/{f}.json'))['windows']}
sets['calib300'] = {rec(w['name']) for wk in ('rp13', 'rp9') for w in json.load(open(f'{S}/cal_{wk}.json'))['windows']}
sets['windows4_test (names only)'] = {rec(str(n)) for n in np.load(f'{S}/w4test.npz')['names']}
sets['screen primary rp13/rp9 (218)'] = {m['recording'] for m in json.load(open(f'{S}/meta218.json'))}
for k, v in sets.items(): print(f'  vs {k:30s} ({len(v):5d} recs): shared recordings {len(R & v)}')
