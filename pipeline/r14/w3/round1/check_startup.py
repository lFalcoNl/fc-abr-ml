"""Exercise the startup subclass (g1) on 2 windows: decides during the fill, no crash. Not scored."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import grid_run as G
G._init()
p = G._S["pilot"]
smp = json.loads(G.C.SAMPLE.read_text())
for s, i in (smp["all"][0], smp["hard"][0]):
    w = G.C.window(s, i)
    for arm in ("g0_s0", "g1_s0"):
        G.policy(arm)
        r = p.play_window(arm, w)["m"]
        print(s, i, arm, {k: round(r[k], 3) for k in ("yin_qoe", "vmaf_mean", "startup_s", "stall_count", "bitrate_kbps")})
    # rungs in the fill
    from abr.eval.simulator import simulate
    from p4 import sim_config
    from abr.config import Config
    pol = p._S["pols"]["g1_s0"][0]
    ses = simulate(pol, w, Config().ladder, sim_config(True))
    print("g1 first 6 rungs", list(ses.rungs[:6]))
