#!/usr/bin/env python3
"""A7 inventory (audit M7/m8/m9): no content values. Needs the tree-only mirror /tmp/claude-0/audit.git (git init --bare; git remote add origin URL; git fetch --filter=blob:none origin '+refs/heads/*:refs/remotes/o/*')
and the screen branches fetched in this clone. Writes realdash14/results/r16/A7_branch_inventory.txt: merge-base --is-ancestor results for every screen-/screenR-/screenH-/screen2- tip against the kit,
the stage-branch ancestor listing, per-branch file/row counts, and the m9 listing of any non-screen branch carrying runs/screen paths. Excluded explicitly: screen-smoke-0, screen-test-0."""
import subprocess,re,collections,json
LOG=[]
def p(*a):
    t=' '.join(str(x) for x in a); LOG.append(t); print(t)
M='/home/user/fc-abr-ml'; A='/tmp/claude-0/audit.git'
def g(repo,*a,inp=None):
    return subprocess.run(['git','-C',repo,*a],capture_output=True,text=True)
KIT='e575f4ec'
heads=[l.split('refs/remotes/o/')[1] for l in g(A,'for-each-ref','--format=%(refname)','refs/remotes/o').stdout.split()]
tip={h:g(A,'rev-parse',f'refs/remotes/o/{h}').stdout.strip() for h in heads}
scr=[h for h in heads if re.match(r'claude/r14-w1-screen(2|R|H|2H)?-\d+$',h)]
stage=[h for h in heads if h.startswith('claude/r14-w1-stage-')]
kit_full=g(A,'rev-parse',KIT).stdout.strip()
out=[]; bad=[]
desc=0; stage_anc=[]
for h in scr:
    ok=g(A,'merge-base','--is-ancestor',kit_full,tip[h]).returncode==0
    desc+=ok
    if not ok: bad.append(h)
    for s in stage:
        if g(A,'merge-base','--is-ancestor',tip[s],tip[h]).returncode==0: stage_anc.append((h,s))
p(f'screen-/screenR-/screenH-/screen2- tips: {len(scr)}; descend from kit {KIT}: {desc}; NOT descending: {bad}')
p('EXCLUDED explicitly (not part of the screen): claude/r14-w1-screen-smoke-0, claude/r14-w1-screen-test-0 (kit smoke/test runs)')
p(f'stage-branch tips checked: {len(stage)}; screen tips with any stage-branch ancestor: {len(stage_anc)} {stage_anc[:5]}')
# inventory with row counts (from the local clone that holds the blobs)
inv=[];anom=[]
for h in scr:
    t=g(M,'rev-parse','-q','--verify',f'refs/remotes/origin/{h}').stdout.strip()
    if not t: anom.append((h,'tip missing locally')); continue
    files=g(M,'ls-tree','-r','--name-only',t,'--','realdash14/runs/screen').stdout.split()
    rows=0; nj=0
    for f in files:
        if f.endswith('.jsonl'):
            nj+=1; rows+=g(M,'cat-file','blob',f'{t}:{f}').stdout.count('\n')
    other=[f for f in g(M,'ls-tree','-r','--name-only',t,'--','realdash14/runs').stdout.split() if not f.startswith('realdash14/runs/screen/')]
    inv.append((h,t[:8],len(files),nj,rows,len(other)))
    if other: anom.append((h,f'{len(other)} files under realdash14/runs outside runs/screen'))
agg=collections.defaultdict(lambda:[0,0,0,0])
for h,t,nf,nj,r,o in inv:
    k=re.sub(r'-\d+$','',h); a=agg[k]; a[0]+=1; a[1]+=nf; a[2]+=nj; a[3]+=r
p('per prefix [branches, files, jsonl files, row lines]:',{k:v for k,v in agg.items()})
p('anomalies:',anom or 'none')
# non-screen branches carrying runs/screen paths
carry=[]
for h in heads:
    if h in scr: continue
    pp=g(A,'ls-tree','-r','--name-only',f'refs/remotes/o/{h}','--','realdash14/runs/screen').stdout.split()
    if pp: carry.append((h,len(pp)))
p('NON-screen branches carrying realdash14/runs/screen paths:',carry or 'none')
open(str(__import__('pathlib').Path(M)/'realdash14/results/r16/A7_branch_inventory.txt'),'w').write('\n'.join(LOG)+'\n\n# per branch: tip, files, jsonl files, row lines, other runs files\n'+'\n'.join(f'{h}\t{t}\tfiles={nf}\tjsonl={nj}\trows={r}\tother_runs_files={o}' for h,t,nf,nj,r,o in inv)+'\n')
