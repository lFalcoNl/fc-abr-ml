#!/usr/bin/env python3
"""Reconstruction of the R19n k=2 trigger for the 6000 SIMULATOR sessions from committed values only (no simulator run).
Sim rows (lf/r19-sim conf_r19_none_j0/r19n.s*of4.jsonl) do not carry the trigger state; they carry st.copies = per segment [(rung, arrival wall time)].
Download of segment 0: starts at t=0 (start_delay_s 0, manifest opts), dl0 = t(copy 0 of seg 0). Segment 1: request time = t(seg 0) + dead, dead = qc_delay_s (0.36) if rung1 != rung0 else 0 (sim15.py, gaps 0);
dl1 = t(first copy of seg 1) - request time. size = fcabr media size of (rung, index) (kbit); goodput = size/dl (sim15: measured_tp = size_kbit / final_dl_s, never-abandon);
rtt_ms = trace rtt sample at int(request time) of draw19_windows.npz (tick 1 s) (sim15: ps.last_rtt_ms = sample.rtt_ms).
These two Downloads are fed as Observation k=1, k=2 to the frozen controller (seed = i % 5, 'imod') and its own _cp_fast / cap_read are read. Parity: replayed rungs of segments 1 and 2 vs the row's first copies."""
import sys, json, glob
import numpy as np
W = '/home/user/desc_work'
sys.path.insert(0, W + '/cand/pipeline/r14/fcabr')
import torch; torch.set_num_threads(1)
from fcabr.variants import named
from fcabr.state import Download, Observation
z = np.load(W + '/kit/pipeline/r19/draw/draw19_windows.npz'); draw = json.load(open(W + '/kit/pipeline/r19/draw/draw19.json'))['windows']
ix = {(str(a), int(b)): j for j, (a, b) in enumerate(zip(z['set'], z['pos']))}
rows = {}
for f in sorted(glob.glob(W + '/sim/r19n.s*of4.jsonl')):
    for l in open(f):
        r = json.loads(l); rows[r['i']] = r
ctls = {s: named.build_named(s, 'r19n') for s in range(5)}
c0 = ctls[0]; m = c0.media; TOP = sum(m.sizes_kbit[-1]) / (len(m.sizes_kbit[-1]) * m.segment_s); FR = c0.first_rung(); v = c0._cp; GUARD = c0.cfg.forecast.regime_slow_median_kbps
QC = 0.36
out = {}
for w in draw:
    i = w['i']; r = rows[i]; cp = r['st']['copies']; seed = i % 5; assert w['seed'] == seed
    j = ix[(w['set'], w['pos'])]; assert str(z['names'][j]) == w['name'] == r['name']
    rtt = z['rtt'][j]
    r0, t0 = cp[0][0]; r1, t1 = cp[1][0]
    treq1 = t0 + (QC if r1 != r0 else 0.0); dl1 = t1 - treq1
    s0 = m.sizes_kbit[r0][0]; s1 = m.sizes_kbit[r1][1]
    D0 = Download(s0, t0, float(rtt[0]), s0 / t0); D1 = Download(s1, dl1, float(rtt[int(treq1) % len(rtt)]), s1 / dl1 if dl1 > 1e-9 else 0.0)
    c = ctls[seed]; c.reset()
    # buffer / playing after segment 0 in sim15: buffer = segment_s, playing as soon as buffer >= startup buffer; the trigger does not use either
    rung1 = c.decide(Observation(1, m.segment_s, True, r0, D0))
    rung2 = c.decide(Observation(2, max(0.0, m.segment_s - (t1 - t0)) + m.segment_s, True, r1, D1))
    gp = D1.goodput_kbps
    out[i] = dict(stratum=w['stratum'], name=w['name'], seg0_rung=r0, seg1_rung=r1, dl1_s=dl1, seg1_goodput_kbps=gp, flag=bool(c._cp_fast), cap_read=None if c.cap_read is None else float(c.cap_read),
                  cond_fast=bool(gp > v.fast_factor * TOP), cond_cap=bool(c.cap_read is not None and c.cap_read > v.cap_factor and gp >= GUARD), on_k2=bool(c._cp_fast and r1 == FR),
                  replay_rung1=int(rung1), row_rung1=int(r1), replay_rung2=int(rung2), row_rung2=int(cp[2][0][0]), first_rung_row=r['st'].get('first_rung'), abandons=r['st'].get('abandons'))
json.dump({'top_kbps': TOP, 'first_rung': FR, 'guard': GUARD, 'sessions': out}, open(W + '/work/sim_trigger.json', 'w'))
S = list(out.values()); n = len(S)
print(n, 'flag', sum(s['flag'] for s in S), 'fast', sum(s['cond_fast'] for s in S), 'cap', sum(s['cond_cap'] for s in S), 'parity1', sum(s['replay_rung1'] == s['row_rung1'] for s in S), 'parity2', sum(s['replay_rung2'] == s['row_rung2'] for s in S), 'seg1!=seg0', sum(s['seg1_rung'] != s['seg0_rung'] for s in S))
