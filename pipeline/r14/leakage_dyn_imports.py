#!/usr/bin/env python3
"""Dynamic dependency check: import a gate's simulator and browser code paths (no sealed command, no network, no
simulation), record every repository module in sys.modules and every repository file opened (audit hook), and compare
with the lock keys."""
import json, os, sys
from pathlib import Path
REPO = Path(os.environ.get("FCABR_REPO") or next(q for q in Path(__file__).resolve().parents if (q / "pipeline" / "lock_r13.py").is_file())); PIPE = REPO / 'pipeline'
gate = sys.argv[1]
opened = set()
def hook(ev, args):
    if ev == 'open':
        p = args[0]
        if isinstance(p, (str, bytes, os.PathLike)):
            try:
                rp = Path(os.fsdecode(p)).resolve()
                if REPO in rp.parents and '__pycache__' not in rp.parts: opened.add(str(rp.relative_to(REPO)))
            except Exception: pass
sys.addaudithook(hook)
sys.path.insert(0, str(PIPE)); sys.path.insert(0, str(REPO / 'abr_v2' / 'src'))
os.chdir(REPO / 'abr_v2')
if gate == 'gate_r13':
    import gate_r13 as g                        # module import only; main() is never called
    import specs13, r13, claim13, cand13
    ml = g.ml_specs()
    pool = specs13.pool()
    pols = {k: specs13.build(v) for k, v in {**ml, **pool}.items()}
    tcp = specs13.tcp_stats()
    sys.path.insert(0, str(REPO / 'realplayer13'))
    import control, play
    ms = control.MeasuredSession('ml_s0', 'x')     # builds the ML policy + its rule; no network until observe()
    for c in control.COMPARATORS: control.MeasuredSession(c, 'x')
    import gate_rp9                                # log_lines
    locks = ['R13.lock']
    print('ml specs:', sorted(ml)); print('pool:', sorted(pool))
    print('ml_s0 spec file refs:', {k: v for k, v in ml['ml_s0'].items() if isinstance(v, str) and ('/' in v or v.endswith(('.pt', '.npz', '.json')))})
elif gate == 'gate_rp10':
    import gate_rp10 as g
    import r11, specs8, claim_rp10, puffer6
    sys.path.insert(0, str(REPO / 'realplayer11'))
    import control, play
    ms = control.MeasuredSession('r11c_s0') if hasattr(control, 'MeasuredSession') else None
    for c in control.COMPARATORS:
        try: control.MeasuredSession(c)
        except TypeError: control.MeasuredSession(c, 'x')
    import gate_rp9
    locks = ['RP10.lock']
mods = sorted({str(Path(m.__file__).resolve().relative_to(REPO)) for m in list(sys.modules.values())
               if getattr(m, "__file__", None) and REPO in Path(m.__file__).resolve().parents and Path(m.__file__).resolve().is_file()})
lockkeys = {}
for lk in sorted(PIPE.glob('*.lock')):
    lockkeys[lk.name] = set(json.loads(lk.read_text())['sha256'])
own = set().union(*(lockkeys[l] for l in locks))
anyk = set().union(*lockkeys.values())
print(f'\n== {gate}: {len(mods)} repository modules actually imported ==')
for m in mods:
    tag = 'OK' if m in own else ('ANY:' + ','.join(sorted(n for n, s in lockkeys.items() if m in s)) if m in anyk else 'UNLOCKED')
    print(f'  {tag:10s} {m}')
print('\n== imported modules NOT in', locks, '==')
for m in mods:
    if m not in own: print('  ', m, '(in other lock)' if m in anyk else '(in NO lock)')
data = sorted(p for p in opened if not p.endswith('.py'))
print(f'\n== {len(data)} non-.py repository files opened while building the policies ==')
for p in data:
    tag = 'OK' if p in own else ('ANY' if p in anyk else ('MEDIA' if p.startswith('realplayer/media/') else 'UNLOCKED'))
    print(f'  {tag:8s} {p}')
json.dump({'modules': mods, 'opened': sorted(opened)}, open(Path(__file__).resolve().parent / f'leakage_dyn_{gate}.json', 'w'), indent=1)
