"""Per-chunk trace of one FC-ABR episode to see WHY it stalls / under-shoots."""
import os, sys
import numpy as np
_HERE = os.path.dirname(os.path.abspath(__file__))
_PEN = os.path.join(os.path.dirname(_HERE), "scopus", "pensieve")
for p in (_HERE, _PEN):
    if p not in sys.path: sys.path.insert(0, p)
from sim import ChunkEnv, load_traces, load_video_sizes
from certificate import FCABRPolicy
from evaluate_fcabr import instrumented_episode

vs = load_video_sizes()
traces = load_traces(allowed_seeds=(999,))
env = ChunkEnv(traces, vs, random_start=False, seed=4242)
names = [t.name for t in traces]

for target, off in [("home_evening_mild_congestion", 17),
                    ("office_wifi_easy", 17),
                    ("starlink_obstruction_cluster", 17)]:
    ti = names.index(target)
    pol = FCABRPolicy(vs, delta=0.1, window=8, horizon=5, method="quantile")
    ep = instrumented_episode(env, pol, ti, start_ptr=off)
    log = {e["i"]: e for e in ep["cert_log"]}
    print("=" * 92)
    print(f"{target}  offset {off}   total rebuf={ep['rebuf_s']:.2f}s  "
          f"mean Mb/s={ep['mean_bitrate_mbps']:.2f}  QoE/chk={ep['reward_per_chunk']:.2f}")
    print(f"{'k':>3}{'rung':>5}{'buf_after':>10}{'rebuf':>8}"
          f"{'LCB Mb/s':>10}{'real Mb/s':>10}{'cert_top':>9}{'safe#':>6}")
    for c in ep["per_chunk"]:
        k = c["k"]; lg = log.get(k, {})
        lcb = lg.get("tp_lcb_bps"); real = c["realized_tp_bps"]
        print(f"{k:>3}{c['quality']:>5}{c['buffer_after']:>10.2f}{c['rebuf']:>8.2f}"
              f"{(lcb/1e6 if lcb else 0):>10.2f}{(real/1e6 if real else 0):>10.2f}"
              f"{lg.get('certified_top',-1):>9}{lg.get('safe_set_size',-1):>6}")
