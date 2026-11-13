"""R19n browser stalls attributed to the request in flight; two counterfactuals on the trace (link model = simulator's):
 (1) hindsight: the same request at rung 0 from its start;  (2) abandonment: every 0.5 s after 1 s, if the projected finish (bytes so far / elapsed) would
 outlast the buffer held at request and less than half is in, drop it and fetch rung 0.  Only the stalling request is changed (later effects ignored)."""
import json, pickle, gzip, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *; import oracle as O
S, W = browser(); cap, rtt, _ = traces(); sizes, V, _ = media()
X = pickle.load(gzip.open('/home/user/r20_work/headroom/out/sessions.pkl.gz', 'rb'))
slim = json.load(open('/home/user/desc_work/work/slim.json'))['windows']
res = {}
for st in ('slow', 'normal'):
    for half in ('A', 'B', 'all'):
        tot = 0.0; attr = 0.0; cf0 = 0.0; cfa = 0.0; nsess = 0; by_r = np.zeros(8); by_d = np.zeros(4); by_buf = np.zeros(4); nab = 0; nreq = 0; sess_st = []; sess_cf = []
        for i in range(6000):
            if W[i]['stratum'] != st or 'ml' not in X[i] or (half != 'all' and (i % 2 == 0) != (half == 'A')): continue
            x = X[i]['ml']; t0 = slim[str(i)]['arms']['ml']['play_request']; segs = x['segs']; link = O.Link(cap[i], rtt[i]); nsess += 1
            stalls = [(b, x['end'] if e is None else e) for b, e in x['stalls']]; s_tot = sum(e - b for b, e in stalls); tot += s_tot; s_cf = s_tot
            prev = None
            for s in segs:
                if s[4] is None or prev is None: prev = s; continue
                tr = (s[4] - t0) / 1000; tl = s[0]; nreq += 1
                ov = sum(max(0.0, min(e, tl) - max(b, tr)) for b, e in stalls)
                if ov > 0.05:
                    attr += ov; d = tl - tr; buf = max((prev[3] or 0.0) - max(tr - prev[0], 0.0), 0.0)
                    by_r[s[2]] += ov; by_d[np.searchsorted([4, 8, 16], d)] += ov; by_buf[np.searchsorted([2, 6, 12], buf)] += ov
                    k0 = sizes[0, s[1] % 76] * 8 / 1000; kk = s[5] * 8 / 1000
                    d0 = float(link.dl(max(tr, 0), k0)); a = max(0.0, min(ov, ov - (max(0.0, d - buf) - max(0.0, d0 - buf)))) if s[2] > 0 else ov
                    # hindsight rung 0: stall of this request becomes max(0, d0 - buf) (scaled to the observed overlap)
                    obs = max(d - buf, 1e-9); c0 = ov * min(1.0, max(0.0, d0 - buf) / obs) if s[2] > 0 else ov; cf0 += c0
                    ca = ov
                    if s[2] > 0:
                        dm = float(link.dl(max(tr, 0), kk))                         # model duration of the real request
                        for e in np.arange(1.0, max(dm, 1.0), 0.5):
                            got = float(np.interp(max(tr, 0) + e, link.tt, link.cum) - np.interp(max(tr, 0) + min(e, link.rtt[int(max(tr, 0))]), link.tt, link.cum))
                            if got < 0.5 * kk and (got <= 0 or e * kk / got > max(buf, 1.0)):
                                fin = e + float(link.dl(max(tr, 0) + e, k0)); ca = ov * min(1.0, max(0.0, fin - buf) / max(dm - buf, 1e-9)); nab += 1; break
                    cfa += ca; s_cf -= (ov - ca)
                prev = s
            sess_st.append(s_tot); sess_cf.append(max(s_cf, 0.0))
        r = {'sessions': nsess, 'stall_s_per_session': tot / nsess, 'attributed_share': attr / max(tot, 1e-9), 'by_inflight_rung_share': (by_r / max(attr, 1e-9)).round(3).tolist(),
             'by_download_duration_share [<4,4-8,8-16,>16 s]': (by_d / max(attr, 1e-9)).round(3).tolist(), 'by_buffer_at_request_share [<2,2-6,6-12,>12 s]': (by_buf / max(attr, 1e-9)).round(3).tolist(),
             'cf_hindsight_rung0_stall_s_per_session': (tot - attr + cf0) / nsess, 'cf_abandon_stall_s_per_session': (tot - attr + cfa) / nsess, 'abandon_triggers_per_session (stalling requests only)': nab / nsess,
             'share_sessions_stall_over_2s': float(np.mean(np.array(sess_st) > 2)), 'cf_abandon_share_sessions_stall_over_2s': float(np.mean(np.array(sess_cf) > 2)),
             'p99_stall_s': float(np.percentile(sess_st, 99)), 'cf_abandon_p99_stall_s': float(np.percentile(sess_cf, 99))}
        res[f'{st}/{half}'] = r; print(st, half, json.dumps(r))
json.dump(res, open('/home/user/r20_work/headroom/out/s7_abandon.json', 'w'), indent=1)
