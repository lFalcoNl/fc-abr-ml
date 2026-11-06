"""R16-V: recompute W3's ensemble loss and per-arm r from committed rows. Args: browser.pkl r16_dir half(A|B) dir_member0 [dir_member1 ...]"""
import json, glob, math, pickle, sys, numpy as np
B = pickle.load(open(sys.argv[1], 'rb')); R = sys.argv[2]; h = sys.argv[3]; dirs = sys.argv[4:]
ARMS = {"ml": "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr_tbk0.000126", "dashjs_throughput": "dashjs_throughput",
        "dashjs_bola": "dashjs_bola", "robustmpc": "released_robustmpc", "fugu": "released_fugu"}
ids = [w['i'] for w in json.load(open(f'{R}/lists/calib{h}_slow.json'))['windows']]
def rows(d, key):
    o = {}
    for f in glob.glob(f'{d}/{key}.s*of*.jsonl'):
        for l in open(f): r = json.loads(l); o[r['i']] = r['m']['rebuffer_ratio']
    return o
mem = [{a: rows(d, k) for a, k in ARMS.items()} for d in dirs]
L = 0.0; per = {}
for a in ARMS:
    br = {i: v['m']['rebuffer_ratio'] for (i, s), v in B.items() if s == a and v['m']}
    ii = [i for i in ids if i in br]
    for m in mem: assert set(ii) <= set(m[a]), (a, len(m[a]))
    b = np.mean([br[i] for i in ii]); sm = [np.mean([m[a][i] for i in ii]) for m in mem]
    s = float(np.mean(sm)); L += math.log(s / b) ** 2
    per[a] = (round(b / s, 3), [round(b / x, 2) for x in sm])
mloss = []
for m in mem:
    l = 0.0
    for a in ARMS:
        br = {i: v['m']['rebuffer_ratio'] for (i, s), v in B.items() if s == a and v['m']}; ii = [i for i in ids if i in br]
        l += math.log(np.mean([m[a][i] for i in ii]) / np.mean([br[i] for i in ii])) ** 2
    mloss.append(round(l, 4))
print(h, 'members', len(mem), 'ensemble loss', round(L, 4), 'member losses', mloss, 'sd', round(float(np.std(mloss, ddof=1)), 4) if len(mloss) > 1 else '')
for a, v in per.items(): print('  ', a, 'r', v[0], 'members', v[1])
