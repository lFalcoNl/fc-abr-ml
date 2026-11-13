#!/usr/bin/env python3
"""One pass over the R19 selected browser logs -> out/sessions.pkl.gz : per (window, arm) compact timeline relative to the play request (= trace second 0).
segs: (t_loaded_s, index, rung, buffer_s, dl_s or None); stalls: (start_s, end_s) after first frame; ff: first frame s."""
import pickle, gzip, json, sys
sel = pickle.load(gzip.open('/home/user/desc_work/work/sel_logs.pkl.gz', 'rb'))
ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]
out = {}; shown = 0
for i, v in sel.items():
    rec = {}
    for a in ARMS:
        Lg = v['logs'].get(a)
        if not Lg: continue
        ev = Lg['events']
        if shown < 1:
            shown += 1
            print({e['type'] for e in ev}); print([e for e in ev if e['type'] == 'segment_loaded'][:3]); print([e for e in ev if e['type'] != 'segment_loaded'][:12]); print(list(Lg.keys()), list((Lg.get('extra') or {}).keys())); sys.stdout.flush()
        t0 = next((e['t'] for e in ev if e['type'] == 'play_request'), None)
        ff = next((e['t'] for e in ev if e['type'] == 'first_frame'), None)
        if t0 is None or ff is None: continue
        segs = sorted(((e['t'] - t0) / 1000, e['index'], e['rung'], e.get('buffer_s'), (e.get('t_request_ms')), e.get('bytes')) for e in ev if e['type'] == 'segment_loaded')
        stalls, s0 = [], None
        for e in ev:
            if e['t'] <= ff: continue
            if e['type'] == 'waiting' and s0 is None: s0 = e['t']
            elif e['type'] == 'playing' and s0 is not None: stalls.append(((s0 - t0) / 1000, (e['t'] - t0) / 1000)); s0 = None
        if s0 is not None: stalls.append(((s0 - t0) / 1000, None))
        tend = max(e['t'] for e in ev)
        rec[a] = {'ff': (ff - t0) / 1000, 'segs': segs, 'stalls': stalls, 'end': (tend - t0) / 1000, 'played_s': Lg.get('played_s')}
    out[int(i)] = rec
pickle.dump(out, gzip.open('/home/user/r20_work/headroom/out/sessions.pkl.gz', 'wb', compresslevel=3))
print(len(out))
