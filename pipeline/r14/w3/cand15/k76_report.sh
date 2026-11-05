#!/bin/bash
# Horizon cell (LEDGER 0e1847da): the pick and the released Puffer arms with the planning horizon bound to the video length 76 (sessions still end at 50).
# Rows: runs/sel_v2k76ms (pick, instances 0-4), runs/sel_v2k76 (released_robustmpc, released_fugu); Thr from runs/sel_v2, fixed BOLA from runs/sel_v2bf
# (no horizon).  Registered estimator: instance i mod 5 -> runs/sel_v2k76imod; scored raw + sym; paired K76 - K50 pick (both imod) printed.
#   k76_report.sh      -> results/sel_v2k76imod/{SCREEN.json,SCREEN_sym.json,K76.md}
set -e
cd "$(dirname "$0")"
P=srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2
python3 -I rescore_main_keys.py runs/sel_v2k76ms "$P" > logs/k76_rm.log 2>&1
python3 -I rescore_main_keys.py runs/sel_v2k76 released_robustmpc,released_fugu >> logs/k76_rm.log 2>&1
for k in 0 1 2 3; do python3 -I rescore_v4.py runs/sel_v2k76ms $k/4 "$P" > logs/k76_v4_$k.log 2>&1 & done
python3 -I rescore_v4.py runs/sel_v2k76 0/1 released_robustmpc,released_fugu > logs/k76_v4c.log 2>&1 &
wait
rm -rf runs/sel_v2k76imod && mkdir -p runs/sel_v2k76imod
python3 - <<EOF
import glob, json
rows = [json.loads(l) for f in glob.glob("runs/sel_v2k76ms/$P.sd*.jsonl") for l in open(f)]
pick = sorted((r for r in rows if r["seed"] == r["i"] % 5), key=lambda r: r["i"])
assert len(pick) == 1200, len(pick)
open("runs/sel_v2k76imod/$P.jsonl", "w").write("".join(json.dumps(r) + "\n" for r in pick))
EOF
cp runs/sel_v2/dashjs_throughput*.jsonl runs/sel_v2bf/dashjs_bola*.jsonl runs/sel_v2k76/released_*.jsonl runs/sel_v2k76imod/
python3 -I score_screen.py --list sel --rows sel_v2k76imod --calibrated rawsym --only "$P" > logs/k76_score.log 2>&1
python3 - <<EOF > results/sel_v2k76imod/K76.md
import json
import numpy as np
P = "$P"
A = {json.loads(l)["i"]: json.loads(l) for l in open(f"runs/sel_v2k76imod/{P}.jsonl")}
B = {json.loads(l)["i"]: json.loads(l) for l in open(f"runs/sel_v2msimod/{P}.jsonl")}
rng = np.random.default_rng(15)
print("| metric | K76 - K50 pick (imod, paired, recording-clustered 95% CI) |")
print("|---|---|")
for f, nd in (("vmaf_mean", 3), ("rebuffer_ratio", 5), ("yin_qoe_bitrate", 1)):
    rec = {}
    for i in B:
        rec.setdefault(B[i]["name"].split("#")[0], []).append(A[i]["m"][f] - B[i]["m"][f])
    g = list(rec.values()); s = np.array([sum(x) for x in g]); c = np.array([len(x) for x in g])
    ix = rng.integers(0, len(g), (4000, len(g))); bs = s[ix].sum(1) / c[ix].sum(1)
    print(f"| {f} | {s.sum() / c.sum():+.{nd}f} [{np.percentile(bs, 2.5):+.{nd}f}, {np.percentile(bs, 97.5):+.{nd}f}] |")
for m, fn in (("raw", "SCREEN.json"), ("sym", "SCREEN_sym.json")):
    v = json.load(open(f"results/sel_v2k76imod/{fn}"))["variants"][P]
    z = v["z"] if isinstance(v["z"], list) else list(v["z"].values())
    print(f"\n{m}: {v['primary_passed']}/12 | " + ", ".join(f"{t['comparator']}:{t['metric']} {x:.2f}" for t, x in zip(v["primary"], z)))
EOF
echo K76_DONE
