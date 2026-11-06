"""R16-V independent recomputation of the R16 browser screen verdict (DECISIONS 55a781c9 rules a-d) from the committed screen logs.
Scoring: W1's score_rows.score_window (the shared scorer). Everything else is independent: branch discovery (all screen/screenR/screen2 refs),
dedupe (first session by start time per (arm, window)), complete-case pairing, recording-clustered bootstrap B=4000 seed 16.
Args: W1_TREE  OUTJSON   (git refs read from the repo of the current working directory)"""
import collections, gzip, json, subprocess, sys
from pathlib import Path
import numpy as np
W1 = Path(sys.argv[1]); sys.path.insert(0, str(W1 / 'realdash14'))
import score_rows as SR
vmaf = json.loads((W1 / 'pipeline/r14/media/vmaf_table.json').read_text()); ssim = json.loads((W1 / 'pipeline/r14/media/ssim_table.json').read_text())
OFF = {'rp13': 0, 'rp9': 100000, 'dev4': 200000}
LABELS = ['r15', 'c1a', 'c1b', 'c2a', 'c4']
def git(*a): return subprocess.run(['git', *a], capture_output=True).stdout
refs = [l.split()[1] for l in git('ls-remote', 'origin', 'refs/heads/claude/r14-w1-screen*').decode().splitlines()]
LISTS = {'primary': 'screen_primary', 'secondary': 'screen200'}
want = {k: {w: set(json.loads(p.read_text())) for w in OFF if (p := W1 / f'realdash14/lists/{v}_{w}.json').exists()} for k, v in LISTS.items()}
halfB = set(json.loads((W1 / 'realdash14/lists/calib300_halfB_slow_ids.json').read_text()))
S = {k: collections.defaultdict(dict) for k in LISTS}; T = {k: collections.defaultdict(dict) for k in LISTS}; dups = collections.Counter(); name = {}
SEEN = set()
tmp = Path(sys.argv[2]).with_suffix('.tmp'); tmp.mkdir(exist_ok=True)
for ref in refs:
    br = ref.removeprefix('refs/heads/')
    subprocess.run(['git', 'fetch', '-q', 'origin', f'+{br}:refs/remotes/origin/{br}'])
    tree = [l.split() for l in git('ls-tree', '-r', f'origin/{br}', 'realdash14/runs/screen/').decode().splitlines()]
    files = [(t[3], t[2]) for t in tree if t[3].endswith('.logs.jsonl.gz')]
    for f, blob in files:
        if blob in SEEN: continue                       # identical log already scored (branches carry each other's files)
        SEEN.add(blob)
        base = f.rsplit('/', 1)[1].removesuffix('.jsonl.logs.jsonl.gz')          # screen_<label>_<week>_<K>  or  screen200_... etc
        parts = base.split('_')
        L, w = parts[-3], parts[-2]
        if L not in LABELS or w not in OFF: continue
        lp = tmp / (br.replace('/', '_') + '_' + base + '.gz'); lp.write_bytes(git('show', f'origin/{br}:{f}'))
        for l in git('show', f'origin/{br}:' + f.removesuffix('.logs.jsonl.gz')).decode().splitlines():   # companion rows file: window names (recording = name before '#')
            if l.strip():
                r = json.loads(l); name.setdefault(r['i'] + OFF[w], r['name'])
        for win in SR.iter_windows(lp):
            i = win['i'] + OFF[w]
            for k in LISTS:
                if win['i'] not in want[k].get(w, set()): continue
                arms, bad = SR.score_window(win, vmaf, ssim)
                for slot, sc in arms.items():
                    if sc is None: continue
                    key = L if slot == 'ml' else slot
                    if slot != 'ml' and L != 'r15': continue
                    reqs = ((win['logs'][slot].get('extra') or {}).get('requests')) or []
                    ts = reqs[0]['start'] if reqs and reqs[0].get('start') else float('inf')
                    if i in S[k][key]:
                        dups[(k, key)] += 1
                        if ts >= T[k][key][i]: continue
                    S[k][key][i] = sc; T[k][key][i] = ts
def rec(i):
    assert i in name, ('no window name for', i)
    return str(name[i]).split('#')[0]
def boot(d, ids, B=4000, seed=16):
    recs = sorted({rec(i) for i in ids}); by = {r: [n for n, i in enumerate(ids) if rec(i) == r] for r in recs}
    rng = np.random.default_rng(seed); v = np.asarray(d, float)
    bs = np.array([v[np.concatenate([by[recs[p]] for p in rng.integers(0, len(recs), len(recs))])].mean() for _ in range(B)])
    return float(v.mean()), [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
def diff(k, a, b, m, ids=None):
    ii = sorted(set(S[k][a]) & set(S[k][b]) & (ids if ids is not None else set(S[k][a])))
    d = [S[k][a][i][m] - S[k][b][i][m] for i in ii]
    return (len(ii), *boot(d, ii)) if ii else (0, None, None)
out = {'n_rows': {k: {a: len(v) for a, v in S[k].items()} for k in S}, 'duplicates_dropped': {f'{k}:{a}': n for (k, a), n in dups.items()}, 'cands': {}}
for L in LABELS[1:]:
    a = diff('primary', L, 'r15', 'rebuffer_ratio'); v = diff('primary', L, 'r15', 'vmaf_mean')
    ct = diff('primary', L, 'dashjs_throughput', 'rebuffer_ratio'); rt = diff('primary', 'r15', 'dashjs_throughput', 'rebuffer_ratio')
    d = diff('secondary', L, 'r15', 'rebuffer_ratio', halfB)
    ok = None if a[1] is None else {'a': a[2][1] < 0, 'b': v[1] >= -0.1, 'c': ct[1] <= rt[1], 'd': d[1] is not None and d[1] <= 0}
    out['cands'][L] = {'cand_minus_r15_reb': a, 'cand_minus_r15_vmaf': v, 'cand_minus_thr': ct, 'r15_minus_thr': rt, 'halfB_cand_minus_r15': d, 'rules': ok,
                       'PASS': bool(ok and all(ok.values())) if L != 'c1b' else 'descriptive'}
    print(L, json.dumps(out['cands'][L]))
out['distinct_log_files'] = len(SEEN)
print('rows', out['n_rows'], 'distinct log files', len(SEEN)); print('dups', out['duplicates_dropped'])
json.dump(out, open(sys.argv[2], 'w'), indent=1)
