#!/usr/bin/env python3
"""Static import-graph walk of a gate script: every repository .py file it can import (module-level and inside
functions), resolved against the sys.path roots the gate itself uses; then lock coverage from the *.lock JSON keys."""
import ast, json, re, sys
import os
from pathlib import Path
REPO = Path(os.environ.get("FCABR_REPO") or next(q for q in Path(__file__).resolve().parents if (q / "pipeline" / "lock_r13.py").is_file()))
PIPE = REPO / 'pipeline'

def roots_for(gate):
    # order mirrors what the gate and its imports put on sys.path (script dir first, then abr_v2/src, cwd abr_v2)
    r = [PIPE, REPO/'abr_v2'/'src', REPO/'abr_v2']
    if gate == 'gate_r13.py': r += [REPO/'realplayer13']
    if gate == 'gate_rp10.py': r += [REPO/'realplayer11']
    r += [REPO/'realplayer', REPO]
    return r

def resolve(mod, cur, level, roots):
    parts = mod.split('.') if mod else []
    bases = []
    if level:
        b = cur.parent
        for _ in range(level - 1): b = b.parent
        bases = [b]
    else:
        bases = roots
    hits = []
    for b in bases:
        p = b.joinpath(*parts) if parts else b
        if parts and p.with_suffix('.py').is_file(): hits.append(p.with_suffix('.py'))
        elif (p / '__init__.py').is_file(): hits.append(p / '__init__.py')
        # package __init__ files along the path
    return hits

def walk(gate):
    roots = roots_for(gate)
    start = PIPE / gate
    seen, edges, amb, dyn = {start: 'root'}, [], [], []
    todo = [start]
    while todo:
        f = todo.pop()
        try: tree = ast.parse(f.read_text())
        except Exception as e: print('PARSE FAIL', f, e); continue
        src = f.read_text()
        if re.search(r'importlib|__import__', src): dyn.append(str(f.relative_to(REPO)))
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                for a in node.names: names.append((a.name, 0, None))
            elif isinstance(node, ast.ImportFrom):
                names.append((node.module or '', node.level, [a.name for a in node.names]))
            for mod, level, subs in names:
                cands = []
                parts = mod.split('.') if mod else []
                for k in range(1, len(parts) + 1):            # packages along the dotted path
                    cands += resolve('.'.join(parts[:k]), f, level, roots)
                if level and not parts: cands += resolve('', f, level, roots)
                if subs:
                    for s in subs:
                        cands += resolve((mod + '.' + s) if mod else s, f, level, roots)
                # ambiguity: same top module found under several roots
                if not level and parts:
                    found = [b for b in roots if (b.joinpath(*parts).with_suffix('.py').is_file() or (b.joinpath(*parts)/'__init__.py').is_file())]
                    if len(found) > 1: amb.append((str(f.relative_to(REPO)), mod, [str(x.relative_to(REPO)) for x in found]))
                for c in cands:
                    c = c.resolve()
                    if REPO not in c.parents: continue
                    edges.append((str(f.relative_to(REPO)), str(c.relative_to(REPO))))
                    if c not in seen:
                        seen[c] = str(f.relative_to(REPO)); todo.append(c)
    return seen, edges, amb, dyn

def lock_sets():
    out = {}
    for lk in sorted(PIPE.glob('*.lock')):
        try: out[lk.name] = set(json.loads(lk.read_text())['sha256'])
        except Exception as e: print('lock parse fail', lk, e)
    return out

# which .lock each lock script writes
def script_to_lock():
    m = {}
    for s in PIPE.glob('lock*.py'):
        t = s.read_text()
        mm = re.search(r'LOCK\s*=\s*REPO\s*/\s*"pipeline"\s*/\s*"([^"]+)"', t)
        if mm: m[s.name] = mm.group(1)
    return m

if __name__ == '__main__':
    gate = sys.argv[1]
    gate_locks = sys.argv[2].split(',')
    s2l = script_to_lock()
    locks = lock_sets()
    gate_cov = set()
    for ls in gate_locks:
        lk = s2l.get(ls)
        if lk and lk in locks: gate_cov |= locks[lk]
        else: print('WARN: no lock file for', ls, lk)
    any_cov = set().union(*locks.values())
    seen, edges, amb, dyn = walk(gate)
    files = sorted(str(p.relative_to(REPO)) for p in seen)
    print(f'== {gate}: {len(files)} repository .py files reachable by import ==')
    unc_gate = [f for f in files if f not in gate_cov]
    unc_any = [f for f in files if f not in any_cov]
    cov_by = {}
    for f in files:
        cov_by[f] = sorted(n for n, s in locks.items() if f in s)
    for f in files:
        tag = 'OK ' if f in gate_cov else ('ANY' if f in any_cov else 'UNLOCKED')
        print(f'  {tag:8s} {f}   <- {seen[REPO/f]}   locks={",".join(cov_by[f]) if cov_by[f] else "-"}')
    print(f'\n== NOT covered by the gate\'s own lock chain ({",".join(gate_locks)}): {len(unc_gate)} ==')
    for f in unc_gate: print('  ', f, '<-', seen[REPO/f])
    print(f'\n== NOT covered by ANY *.lock: {len(unc_any)} ==')
    for f in unc_any: print('  ', f, '<-', seen[REPO/f])
    print('\n== ambiguous module names (same name under several roots) ==')
    for a in sorted(set((x[0], x[1], tuple(x[2])) for x in amb)): print('  ', a)
    print('\n== files using importlib/__import__ ==', dyn)
    json.dump({'files': files, 'uncovered_gate': unc_gate, 'uncovered_any': unc_any, 'edges': edges,
               'parent': {str(k.relative_to(REPO)): v for k, v in seen.items()}},
              open(Path(__file__).resolve().parent / f'leakage_walk_{gate}.json', 'w'), indent=1)
