"""R16-V: score a SEL cell with the registered analysis14 (sha 19fbb188) like W3's re-rank: per window, every metric averaged over members
(ML and comparators each over their own members), then analysis14.analyse (B 10000, seed 14050) -> 10 primaries Holm, secondary_ok.
Args: analysis14.py sel_list.json ML_GLOB[,ML_GLOB2] THR_GLOB[,..] BOLA_GLOB[,..] RMPC_GLOB[,..] FUGU_GLOB[,..]  (each ',' = one member)"""
import glob, hashlib, importlib.util, json, sys
import numpy as np
ap = sys.argv[1]; assert hashlib.sha256(open(ap, 'rb').read()).hexdigest().startswith('19fbb188'), 'analysis14 sha mismatch'
spec = importlib.util.spec_from_file_location('analysis14', ap); A = importlib.util.module_from_spec(spec); sys.modules['analysis14'] = A; spec.loader.exec_module(A)
W = {w['i']: w for w in json.load(open(sys.argv[2]))['windows']}
def load(pat):
    o = {}
    for f in glob.glob(pat):
        for l in open(f): r = json.loads(l); o[r['i']] = r
    return o
def members(arg): return [load(p) for p in arg.split(',')]
def avg(ms, i):
    keys = ms[0][i]['m'].keys(); out = {}
    for k in keys:
        v = [m[i]['m'][k] for m in ms]
        out[k] = float(np.mean(v)) if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v) else v[0]
    return out
arms = dict(zip(('ml', 'dashjs_throughput', 'dashjs_bola', 'robustmpc', 'fugu'), (members(a) for a in sys.argv[3:8])))
ids = sorted(set(W).intersection(*[set(m) for ms in arms.values() for m in ms]))
assert len(ids) == len(W), ('incomplete', len(ids), len(W))
rows = [{'i': i, 'name': W[i]['name'], 'arm': a, 'score': avg(ms, i), 'stratum': W[i]['stratum']} for a, ms in arms.items() for i in ids]
res = A.analyse(rows, seed=14050, b=10000, tests=A.default_tests())
g = A.gate(res) if hasattr(A, 'gate') else None
for t in res['primary']:
    print(f"  {t.get('comparator', t.get('arm'))}:{t['metric']:16s} adv {t['advantage']:+.5f} z {t.get('z', float('nan')):6.2f} p_holm {t.get('p_holm', float('nan')):.2g} reject {t['reject']}")
print('primaries rejected', sum(t['reject'] for t in res['primary']), '/', len(res['primary']), '| gate', {k: g[k] for k in ('gate_holds', 'primary_all_rejected', 'secondary_ok')} if g else None)
