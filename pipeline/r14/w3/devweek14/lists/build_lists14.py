#!/usr/bin/env python3
"""W3 dev-week window lists (traces only). Rerunnable: python3 -B build_lists14.py
Slow rule (W4b, feasibility/slowrule.py rule A, = draw14.is_slow): first 100 s, slow iff min 8-s moving mean < 1500
or median < 6000 kb/s. Lists filled in hash (npz) order per stratum, holdout -> stage_B -> confirm, disjoint by
recording (a window whose recording is used by an earlier list is skipped; within one list a recording may repeat)."""
import hashlib, json, os, sys
import numpy as np
sys.path.insert(0, '/home/user/fc-abr/pipeline')
from common import recording_of
NPZ = '/home/user/fc-abr/datasets/puffer/windows6_dev14x.npz'
SLOWRULE = '/home/user/fc-abr/pipeline/r14/w4/feasibility/slowrule.py'
OUT = os.path.dirname(os.path.abspath(__file__))
H = 100
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
z = np.load(NPZ); names = [str(n) for n in z['names']]; cap = z['cap'][:, :H].astype(float)
csum = np.cumsum(np.pad(cap, ((0, 0), (1, 0))), 1)
m8 = ((csum[:, 8:] - csum[:, :-8]) / 8).min(1)
slow = (m8 < 1500) | (np.median(cap, 1) < 6000)
SPEC = [('holdout14b', 750), ('stageB14', 250), ('confirm14b', 750)]
used, lists, summ = set(), {}, {}
for fn, per in SPEC:
    taken, got = set(), {'slow': [], 'normal': []}
    for p, nm in enumerate(names):
        s = 'slow' if slow[p] else 'normal'
        r = recording_of(nm)
        if len(got[s]) >= per or r in used: continue
        got[s].append(p); taken.add(r)
    used |= taken
    pos = sorted(got['slow'] + got['normal'])
    lists[fn] = {'file': fn + '.json', 'positions': pos, 'names': [names[p] for p in pos],
                 'slow': [bool(slow[p]) for p in pos], 'target_per_stratum': per}
    summ[fn] = {'slow': len(got['slow']), 'normal': len(got['normal']), 'total': len(pos), 'target': 2 * per,
                'recordings': len(taken)}
assert all(not (set(map(recording_of, lists[a]['names'])) & set(map(recording_of, lists[b]['names'])))
           for a in lists for b in lists if a < b)
shas = {}
for fn, d in lists.items():
    p = f'{OUT}/{fn}.json'; json.dump(d, open(p, 'w'), indent=0); shas[fn + '.json'] = sha(p)
json.dump({'lists': summ, 'slow_share_first40000': float(slow.mean()), 'n_windows': len(names),
           'rule': 'min 8-s moving mean<1500 or median<6000 kb/s on first 100 s',
           'sha256': {'windows6_dev14x.npz': sha(NPZ), 'slowrule.py': sha(SLOWRULE), **shas}},
          open(f'{OUT}/lists_summary.json', 'w'), indent=1)
print(json.dumps(summ), slow.mean())
