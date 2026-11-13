"""Check the simple player model against the simulator: replay R19n's simulator rung sequence (sessions without replacement requests) and compare."""
import json, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *; import oracle as O
cap, rtt, _ = traces(); sizes, V, _ = media(); skb = sizes * 8 / 1000.0
skb50 = skb[:, np.arange(50) % skb.shape[1]]
R = sim(keep_st=True)['ml']
dif = []; n = 0
for i in range(0, 6000, 7):
    r = R[i]; st = r['st']
    if st['redo_requests'] != 0: continue
    seq = [c[-1][0] for c in st['copies']]; tsim = [c[-1][1] for c in st['copies']]
    res = O.rollout(O.Link(cap[i], rtt[i]), skb50, lambda k, t, b, prev: seq[k], 'dash', seq[0])
    m = O.metrics(res, V, sizes)
    dif.append((r['stratum'] == 'slow', res['stall_s'], r['m']['stall_duration_s'], res['startup_s'], r['m']['startup_time_s'], res['done'][-1], tsim[-1], m['yin_qoe_bitrate'], r['m']['yin_qoe_bitrate'], m['vmaf_mean'], r['m']['vmaf_mean'],
                np.max(np.abs(np.array(res['done']) - np.array(tsim)))))
d = np.array(dif, float)
for s, nm in ((1, 'slow'), (0, 'normal')):
    x = d[d[:, 0] == s]
    print(nm, 'n', len(x), '| stall model/sim', x[:, 1].mean().round(3), x[:, 2].mean().round(3), '| startup', x[:, 3].mean().round(3), x[:, 4].mean().round(3), '| t_last', x[:, 5].mean().round(2), x[:, 6].mean().round(2),
          '| QoE', x[:, 7].mean().round(1), x[:, 8].mean().round(1), '| VMAF', x[:, 9].mean().round(2), x[:, 10].mean().round(2), '| max |dt| median', np.median(x[:, 11]).round(3), 'p90', np.percentile(x[:, 11], 90).round(3),
          '| stall abs diff mean', np.abs(x[:, 1] - x[:, 2]).mean().round(3))
