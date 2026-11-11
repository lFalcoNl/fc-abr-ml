#!/usr/bin/env python3
"""Assemble the 6000 registered browser windows with the kit's own selection code (r19_report.load_sessions/assemble from lf/r19-results),
fed from local copies of the 120 branch files (extracted by `git show`). Output: work/windows.json, work/scores.jsonl.gz, work/sel_logs.pkl.gz ({i: {'source','row','logs'}})."""
import sys, json, gzip, pickle, hashlib, subprocess
from pathlib import Path
W = Path('/home/user/desc_work'); KIT = W/'kit'; DATA = W/'data'; OUT = W/'work'; OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(KIT/'realdash14'))
import r19_report as R, r19_identity as ID, score_rows as SR
tips = {}
class Src:
    def fetch(self, b):
        n = b.split('/')[1]
        if not (DATA/n).is_dir(): return None
        t = subprocess.run(['git','-C','/home/user/fc-abr','rev-parse','lf/'+b],capture_output=True,text=True).stdout.strip(); tips[b]=t; return t
    def show(self, ref, rel):
        n = ref.split('/')[-1]; p = DATA/n/Path(rel).name
        return p.read_bytes() if p.exists() else None
vmaf = json.loads((KIT/'pipeline/r14/media/vmaf_table.json').read_text()); ssim = json.loads((KIT/'pipeline/r14/media/ssim_table.json').read_text())
tmp = OUT/'tmp'; tmp.mkdir(exist_ok=True)
ident = ID.load(None)
sess, scores, names, meta = R.load_sessions(Src(), 60, tmp, lambda w, s: R.default_score(w, s, vmaf, ssim))
draw, nat, shas = R.load_draw(KIT/'pipeline/r19/draw', 6000)
windows, lines, part, replay, reasons = R.assemble(sess, scores, names, ident, 6000, 60, draw)
json.dump(windows, open(OUT/'windows.json','w'))
with gzip.open(OUT/'scores.jsonl.gz','wt') as fh:
    for l in lines: fh.write(json.dumps(l)+'\n')
json.dump({'tips': tips, 'part': part, 'reasons': reasons, 'row_sha256': meta['row_sha256'], 'envs': meta['envs'], 'unmatched': R.UNMATCHED[0], 'dup': R.DUP[0]}, open(OUT/'assemble_meta.json','w'), indent=1)
print(part['per_arm'], reasons, meta['row_sha256'], len(tips))
# selected logs + rows (same 'first verified pair' rule as load_sessions)
src_of = {w['i']: w['source'] for w in windows}
need = {}
for i, s in src_of.items(): need.setdefault(s, set()).add(i)
sel = {}
for s, ids in need.items():
    n = s.split('/')[1]; pf, k = n.split('-'); stem = R.ROW_STEM.get(pf, pf)
    rows_all = {}
    for l in (DATA/n/f'{stem}_{k}.jsonl').read_text().splitlines():
        if l.strip():
            r = json.loads(l); rows_all.setdefault(r['i'], []).append(r)
    lp = DATA/n/f'{stem}_{k}.jsonl.logs.jsonl.gz'; used = set()
    if lp.exists():
        for win in SR.iter_windows(lp):
            i = win['i']
            if i not in ids or i in used: continue
            h = hashlib.sha256(json.dumps(win).encode()).hexdigest()
            m = next((r for r in rows_all.get(i, []) if r.get('row_sha256') == h), None)
            if m is None: continue
            used.add(i); sel[i] = {'source': s, 'row': m, 'logs': win['logs']}
    for i in ids - used: sel[i] = {'source': s, 'row': rows_all.get(i, [None])[0], 'logs': {}}
pickle.dump(sel, gzip.open(OUT/'sel_logs.pkl.gz','wb',compresslevel=1))
print('selected', len(sel), sum(1 for v in sel.values() if v['logs']))
