import gzip, json, glob, numpy as np
ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]
SIMKEY = {"ml": "r19n", "dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "robustmpc": "released_robustmpc", "fugu": "released_fugu"}
MET = ["yin_qoe_bitrate", "vmaf_mean", "yin_qoe_vmaf", "p1203_o46", "puffer_objective", "ssim_db_mean", "delivered_bitrate_kbps", "stall_count", "stall_duration_s", "rebuffer_ratio",
       "worst_stall_s", "startup_time_s", "switch_count", "switch_magnitude_kbps", "total_bytes", "redownload_bytes", "vmaf_p5", "worst_segment_vmaf"]
LAD = np.array([145, 365, 730, 1100, 2000, 3000, 4500, 6000.0])
def browser():
    S = [json.loads(l) for l in gzip.open('/home/user/desc_work/work/scores.jsonl.gz', 'rt')]
    W = json.load(open('/home/user/desc_work/work/windows.json'))
    return {s['i']: s for s in S}, {w['i']: w for w in W}
def sim(keep_st=False):
    R = {}
    for a, k in SIMKEY.items():
        d = {}
        for f in sorted(glob.glob(f'/home/user/desc_work/sim/{k}.s*of4.jsonl')):
            for l in open(f):
                r = json.loads(l)
                d[r['i']] = r if keep_st else {'m': r['m'], 'stratum': r['stratum']}
        R[a] = d
    return R
def traces():
    z = np.load('/home/user/desc_work/kit/pipeline/r19/draw/draw19_windows.npz', allow_pickle=True)
    return z['cap'], z['rtt'], z['names']
def media():
    a = json.load(open('/home/user/r20_work/headroom/kitsrc/pipeline/r14/media/vmaf_table.json'))
    s = json.load(open('/home/user/r20_work/headroom/kitsrc/pipeline/r14/media/ssim_table.json'))
    return (np.array([a['sizes_bytes'][str(r)] for r in range(8)], float), np.array([a['per_segment'][str(r)] for r in range(8)]),
            np.array([s['ssim_db'][str(r)] for r in range(8)]) if isinstance(s['ssim_db'], dict) else np.array(s['ssim_db']))
