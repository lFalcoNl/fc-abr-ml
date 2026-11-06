"""R16-V: check W1's browser screen primary list against protected and in-sample sets, using IDENTITY lists only (window names/recordings;
no rows, no traces, no outcomes).  Args: dir with meta.json prim_{rp13,rp9}.json cal_{rp13,rp9}.json rf.json conf.json"""
import json, sys
S = sys.argv[1]
rec = lambda n: n.split('#')[0]
meta = json.load(open(f'{S}/meta.json'))
rf = json.load(open(f'{S}/rf.json'))['windows']
rf_names = {w[2] for st in rf.values() for w in st}; rf_rec = {rec(n) for n in rf_names}
conf = json.load(open(f'{S}/conf.json'))['windows']; cf_names = {w['name'] for w in conf}; cf_rec = {rec(n) for n in cf_names}
cal = {}
for w in ('rp13', 'rp9'):
    d = json.load(open(f'{S}/cal_{w}.json')); ww = d['windows'] if isinstance(d, dict) else d
    for x in ww: cal[x['name']] = w
cal_rec = {rec(n) for n in cal}
names = {m['name'] for m in meta}; recs = {m['recording'] for m in meta}
print('primary', len(meta), 'unique names', len(names), 'recordings', len(recs), 'classes', {c: sum(m['class'] == c for m in meta) for c in sorted({m['class'] for m in meta})},
      'weeks', {w: sum(m['week'] == w for m in meta) for w in ('rp13', 'rp9')})
print('recording field == name prefix:', all(m['recording'] == rec(m['name']) for m in meta))
print('vs reserve_fresh: names', len(names & rf_names), 'recordings', len(recs & rf_rec), f'(rf {len(rf_names)} windows, {len(rf_rec)} recordings)')
print('vs CONF: names', len(names & cf_names), 'recordings', len(recs & cf_rec), f'(CONF {len(cf_names)} windows)')
print('  CONF-overlapping primary windows:', sorted((m['week'], m['i'], m['class']) for m in meta if m['recording'] in cf_rec))
print('vs calib300: names', len(names & set(cal)), 'recordings', len(recs & cal_rec), f'(calib {len(cal)})')
for w in ('rp13', 'rp9'):
    L = json.load(open(f'{S}/prim_{w}.json')); L = L['windows'] if isinstance(L, dict) else L
    ids = sorted(x['i'] if isinstance(x, dict) else x for x in L); mi = sorted(m['i'] for m in meta if m['week'] == w)
    print(w, 'list ids == meta ids:', ids == mi, len(ids))
print('calib300 ∩ CONF: names', len(set(cal) & cf_names), 'recordings', len(cal_rec & cf_rec))
