import sys, json
sys.path.insert(0, "/home/user/fc-abr-ml/pipeline/r14/w3/round9")
import run9, sim14, run8
sim14.init(); run8.install_ml(); run9.install()
import gzip
ref = {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(run8.HERE / "runs/ml_n2.jsonl.gz", "rt"))}
for vid in run9.LEVERS:
    run9._cur[0] = vid
    for (s, i) in [("rp9", 0), ("rp13", 8)]:
        w = sim14._D["C"].window(s, i)
        m = sim14.score14.score14(sim14.session("ml", w, i % 5), 50)
        print(vid, s, i, round(m["yin_qoe"], 2), round(m["vmaf_mean"], 3), m["switches"], "n2:", round(ref[(s, i)]["m"]["yin_qoe"], 2))
