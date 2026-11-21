#!/usr/bin/env python3
"""Replay of the R19n k=2 ramp trigger from the recorded /decide calls of the browser ML sessions (R19_PREREG L116: "trigger firing rate (k=2) replayed from the recorded calls").
The decider's own call log (RD14_CHECKLOG) was not committed, so each call is rebuilt from the page log exactly as arms.js builds it:
  done[k-1] = first completed download of segment k-1 (extra.requests, in completion order);
  last = {rung, bytes, fetch_s=(end-firstStart)/1000, final_s=(end-start)/1000, ttfb_s=(first_byte-start)/1000}; firstStart = start of the earliest logged attempt of that index (abandons list or request);
  buffer_s = extra.decisions[k].buffer_s (logged right after the synchronous call); playing = first native 'playing' event time <= t_end of done[k-1] (k=1: False).
The calls are fed to the frozen controller (fcabr tree 4c6f982e..., config r19n, seed = the session's logged meta.candidate.seed (svc:ml_s<i%5>)) through fcabr.adapters.DeciderSession / realplayer13.decider.answer semantics.
After the k=2 call the controller's own state is read: _cp_fast (trigger flag), cap_read. Parity: replayed rung vs logged rung for k=1..KMAX.
usage: replay_trigger.py SHARD NSHARDS"""
import sys, json
W = '/home/user/desc_work'
sys.path.insert(0, W + '/cand/pipeline/r14/fcabr')
import torch; torch.set_num_threads(1)
from fcabr.variants import named
from fcabr.adapters import DeciderSession
shard, n = int(sys.argv[1]), int(sys.argv[2]); KMAX = 9
ML = json.load(open(W + '/work/ml_calls.json')); SL = json.load(open(W + '/work/slim.json'))['windows']
CT = {s: named.build_named(s, 'r19n') for s in range(5)}; DS = {s: DeciderSession(c) for s, c in CT.items()}; ctl = CT[0]
m = ctl.media; TOP = sum(m.sizes_kbit[-1]) / (len(m.sizes_kbit[-1]) * m.segment_s); FR = ctl.first_rung(); GUARD = ctl.cfg.forecast.regime_slow_median_kbps
v = ctl._cp
out = {}
for i in range(6000):
    if i % n != shard: continue
    ex = ML.get(str(i))
    if not ex: out[i] = {'status': 'no_log'}; continue
    cand = SL[str(i)]['arms']['ml'].get('candidate') or {}; seed = int(cand['seed']); ctl = CT[seed]; ds = DS[seed]; assert SL[str(i)]['arms']['ml']['row']['arm'] == f'svc:ml_s{seed}'
    reqs = ex.get('requests') or []; decs = {d['k']: d for d in ex.get('decisions') or []}
    first_start = {}
    done, seen = [], set()
    for r in reqs:
        idx = r['index']
        first_start.setdefault(idx, r['start'])
        if idx in seen: continue
        seen.add(idx); done.append(r)
    tplay = next((x['t'] for x in ex.get('native') or [] if x.get('e') == 'playing'), None)
    rec = {'status': 'ok', 'seed': seed, 'n_done': len(done), 'n_dec': len(decs), 'done_in_order': all(d['index'] == j for j, d in enumerate(done)), 'parity': {}, 'on_k': []}
    if len(done) < 2 or 2 not in decs or not rec['done_in_order']:
        rec['status'] = 'no_k2'; rec['seg1_goodput_kbps'] = None
        if len(done) >= 2:
            d = done[1]; fs = (d['end'] - d['start']) / 1000; rec['seg1_goodput_kbps'] = d['bytes'] * 8 / 1000 / fs if fs > 0 else None
        out[i] = rec; continue
    ds.session.reset()
    for k in range(1, KMAX + 1):
        if k not in decs or k > len(done): break
        d = done[k - 1]
        size_kbit = d['bytes'] * 8 / 1000.0; fetch_s = (d['end'] - first_start[d['index']]) / 1000; final_s = (d['end'] - d['start']) / 1000; ttfb = (d['first_byte'] - d['start']) / 1000
        ds.session.record(int(d['rung']), size_kbit, float(fetch_s), float(final_s), float(ttfb))
        playing = bool(k > 1 and tplay is not None and tplay <= d['t_end'])
        rung = ds.session.decide(float(decs[k]['buffer_s']), playing)
        rec['parity'][k] = [int(rung), int(decs[k]['rung']), bool(ds.session.fast_switch), decs[k].get('fast_switch'), bool(ds.session.checking), decs[k].get('check')]
        if k == 2:
            gp = size_kbit / final_s if final_s > 1e-9 else 0.0
            rec.update(seg1_goodput_kbps=gp, seg1_rung=int(d['rung']), seg0_rung=int(done[0]['rung']), flag=bool(ctl._cp_fast), cap_read=None if ctl.cap_read is None else float(ctl.cap_read),
                       cond_fast=bool(gp > v.fast_factor * TOP), cond_cap=bool(ctl.cap_read is not None and ctl.cap_read > v.cap_factor and gp >= GUARD),
                       seg0_goodput_kbps=(done[0]['bytes'] * 8 / 1000) / ((done[0]['end'] - done[0]['start']) / 1000) if done[0]['end'] > done[0]['start'] else None)
        if k >= 2 and ctl._cp_fast and k <= v.k_max and int(d['rung']) == FR: rec['on_k'].append(k)
    out[i] = rec
json.dump({'top_kbps': TOP, 'first_rung': FR, 'guard': GUARD, 'fast_factor': v.fast_factor, 'cap_factor': v.cap_factor, 'k_max': v.k_max, 'sessions': out}, open(f'{W}/work/replay_{shard}of{n}.json', 'w'))
print('done', shard, len(out))
