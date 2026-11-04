import sys, json, gzip
sys.path.insert(0, "/home/user/fc-abr-ml/pipeline/r14/w3/round10")
import run10, run9, sim14, run8
sim14.init(); run8.install_ml(); run9.install()
ref = {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(run9.HERE.parent / "round9/runs/ml_q4.jsonl.gz", "rt"))}
for vid in run10.LEV:
    run9._cur[0] = vid
    for (s, i) in [("rp13", 8), ("rp13", 24), ("rp13", 500)]:
        w = sim14._D["C"].window(s, i)
        m = sim14.score14.score14(sim14.session("ml", w, i % 5), 50)
        print(vid, s, i, round(m["yin_qoe"], 2), round(m["rebuffer_ratio"], 5), "q4:", round(ref[(s, i)]["m"]["yin_qoe"], 2), round(ref[(s, i)]["m"]["rebuffer_ratio"], 5))
