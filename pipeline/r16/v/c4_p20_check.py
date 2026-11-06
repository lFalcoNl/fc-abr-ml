"""R16-V: C4 premise check on C2's per-request table (extract.py output, real torch): share of low-buffer rung>=1 slow ML requests whose
delivered rate is below P20, by definition. Arg: req.pkl"""
import pickle, sys, numpy as np
rows = pickle.load(open(sys.argv[1], 'rb'))
for h in 'AB':
    sub = [r for r in rows if r['stratum'] == 'slow' and r['half'] == h and r['k'] >= 4 and r['rung'] >= 1 and r['buf'] < 4]
    thr = np.array([r['size'] / r['br'] for r in sub]); thr_x = np.array([r['size'] / max(1e-3, r['br'] - r['ttfb']) for r in sub]); sim = np.array([r['size'] / r['sim'][0.0] for r in sub])
    q20 = np.array([float(r['paths'][1][:2].mean()) for r in sub]); p20t = np.array([r['pred'][1] for r in sub]); br = np.array([r['br'] for r in sub])
    print(h, len(sub), f"C4-def browser {np.mean(thr < q20):.3f} | same def, sim transport {np.mean(sim < q20):.3f} | browser excl ttfb {np.mean(thr_x < q20):.3f} | planner model (time > P20 time) {np.mean(br > p20t):.3f}")
