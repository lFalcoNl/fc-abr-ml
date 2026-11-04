import sys, json
sys.path.insert(0, "/home/user/fc-abr-ml/pipeline/r14/w3/round9")
import run9, sim14, run8
sim14.init(); run8.install_ml(); run9.install()
for vid in ("c2p","c2q"):
    run9._cur[0] = vid
    for (s, i) in [("rp9", 0), ("rp13", 8), ("rp13", 10), ("rp13", 24)]:
        w = sim14._D["C"].window(s, i)
        ss = sim14.session("ml", w, i % 5)
        m = sim14.score14.score14(ss, 50)
        print(vid, s, i, list(ss.rungs[:4]), round(m["yin_qoe"], 2), round(m["startup_s"], 3), run9._P["c0"][-1:], sim14.STATS["not_playing"])
