#!/usr/bin/env python3
"""One pass over the selected logs (work/sel_logs.pkl.gz) -> work/slim.json: per (window, arm) the few logged values used by the descriptive statistics."""
import pickle, gzip, json, collections
W = '/home/user/desc_work/work/'
sel = pickle.load(gzip.open(W + 'sel_logs.pkl.gz', 'rb'))
out = {}; envs = collections.Counter(); misc = collections.Counter()
for i, v in sel.items():
    row = v['row']; envs[json.dumps(row.get('env'), sort_keys=True)] += 1
    rec = {'source': v['source'], 'lane': row.get('lane'), 'order': row.get('order'), 'arms': {}}
    for slot, a in row['arms'].items():
        r = {'row': {k: a.get(k) for k in ('arm', 'cpu_busy', 'dropped', 'first_rung', 'error', 'attempts') if k in a}}
        L = v['logs'].get(slot)
        if L:
            ev = L['events']; ex = L.get('extra') or {}; meta = ex.get('meta') or {}
            misc[('dashjs', meta.get('dashjs'))] += 1; misc[('tcp_cc', ex.get('tcp_cc'))] += 1; misc[('ended_by', meta.get('ended_by'))] += 1
            misc[('link_keys', tuple(sorted((L.get('link') or {}).keys())))] += 1
            st = json.loads(meta['settings']) if meta.get('settings') else {}
            misc[('fastSwitchEnabled_at_end', slot, (st.get('buffer') or {}).get('fastSwitchEnabled'))] += 1
            ff = next((e['t'] for e in ev if e['type'] == 'first_frame'), None)
            pr = next((e['t'] for e in ev if e['type'] == 'play_request'), None)
            sl = [e for e in ev if e['type'] == 'segment_loaded']
            s0 = next((e['t'] for e in sl if e['index'] == 0), None)
            seen = set(); repl = 0; repl_noreq = 0
            for e in sorted(sl, key=lambda e: e['t']):
                if e['index'] in seen:
                    repl += 1; repl_noreq += e.get('t_request_ms') is None
                seen.add(e['index'])
            dec = ex.get('decisions') or []
            r.update(first_frame=ff, play_request=pr, seg0_loaded=s0, n_loaded=len(sl), n_index=len(seen), replacements_events=repl, repl_no_treq=repl_noreq,
                     dec_ms=[d.get('ms') for d in dec], dec_k=[d.get('k') for d in dec], dec_fs=[d.get('fast_switch') for d in dec] if slot == 'ml' else None,
                     n_waiting=sum(1 for e in ev if e['type'] == 'waiting'), n_abandons=len(ex.get('abandons') or []), n_ml_checks=len(ex.get('ml_checks') or []),
                     ml_abandon_true=sum(1 for c in ex.get('ml_checks') or [] if c.get('abandon')), played_s=L.get('played_s'), link=L.get('link'), wait_ms=meta.get('wait_ms'),
                     candidate=meta.get('candidate') if slot == 'ml' else None)
        rec['arms'][slot] = r
    out[i] = rec
ml = {i: {'requests': v['logs']['ml']['extra']['requests'], 'decisions': v['logs']['ml']['extra']['decisions'], 'native': v['logs']['ml']['extra']['native'], 'ml_checks': v['logs']['ml']['extra']['ml_checks'], 'ev': [e for e in v['logs']['ml']['events'] if e['type'] != 'segment_loaded']} for i, v in sel.items() if v['logs'].get('ml')}
json.dump(ml, open(W + 'ml_calls.json', 'w'))
json.dump({'envs': dict(envs), 'misc': {json.dumps(k): n for k, n in misc.items()}, 'windows': out}, open(W + 'slim.json', 'w'))
print(len(out), envs, sorted(misc.items(), key=str)[:40])
