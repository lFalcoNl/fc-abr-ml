"""W3 audit fix C: build dev-holdout (deterministic, read-only on data). Rerun: python3 build_holdout14.py"""
import json, gzip, glob, os, hashlib
import numpy as np
ROOT = "/home/user/fc-abr-ml/pipeline/r14"
FC = "/home/user/fc-abr"
OUT = os.path.dirname(os.path.abspath(__file__))
Z = {k: np.load(f"{FC}/datasets/puffer/windows6_{k}.npz") for k in ("rp9", "rp13")}
NAMES = {k: [str(x) for x in Z[k]["names"]] for k in Z}
rec = lambda n: n.split("#")[0]          # == pipeline/common.recording_of
read = {}                                 # source -> set of recordings

def add(src, split, i=None, name=None):
    n = name if name is not None else NAMES[split][int(i)]
    read.setdefault(src, set()).add(rec(n))

def rows(pattern):
    for f in sorted(glob.glob(pattern, recursive=True)):
        if not (f.endswith(".jsonl") or f.endswith(".jsonl.gz")): continue
        op = gzip.open if f.endswith(".gz") else open
        with op(f, "rt") as fh:
            for l in fh:
                if l.strip(): yield json.loads(l)

def from_rows(src, pattern):
    for r in rows(pattern):
        if r.get("name"): add(src, None, name=r["name"])
        elif "i" in r: add(src, r.get("split", "rp9"), r["i"])

# round-0 pilot (rp9 0..199) + its rows
for p in range(200): add("round0_pilot_positions_0_199", "rp9", p)
from_rows("round0_pilot_rows", f"{ROOT}/w3/ladder14/pilot/*.jsonl")
# round-1 dev-train sample
s = json.load(open(f"{ROOT}/w3/round1/devtrain_sample.json"))
for key in ("all", "hard"):
    for sp, i in s[key]: add("round1_devtrain_sample", sp, i)
# rounds 1-7 (runs, check, diag, results) and released_l14
from_rows("rounds1to7_rows", f"{ROOT}/w3/round*/**/*.jsonl*")
from_rows("released_l14_rows", f"{ROOT}/w3/released_l14/rows/*")
# T1 offline data
for fn in ("r10b_obs", "r11c_pilot"):
    for i in json.load(open(f"{FC}/realplayer11/runs/{fn}.indices.json")): add(f"t1_{fn}_indices", "rp9", i)
from_rows("t1_sim_rows", f"{ROOT}/t1/results/sim/*")
from_rows("t1_d3rows", f"{ROOT}/t1/d3rows/**/*")
# W3 baseline
from_rows("w3_baseline_rows", f"{ROOT}/w3/baseline/rows/*")
# W1 browser pilot: rp9 positions range(0,3000,25) (position list only)
for p in range(0, 3000, 25): add("w1_pilot", "rp9", p)
# RP13 mining: every RP13 window (all 4900 browser rows -> whole RP13 week counts as read)
for n in NAMES["rp13"]: add("rp13_mining_all_rp13_week", None, name=n)

allread = sorted(set().union(*read.values()))
rs = set(allread)
odd = [i for i in range(1, 3000, 2)]
kept = [i for i in odd if rec(NAMES["rp9"][i]) not in rs]
dropped = len(odd) - len(kept)
rp9_recs = {rec(n) for n in NAMES["rp9"]}; rp13_recs = {rec(n) for n in NAMES["rp13"]}
json.dump({"n_recordings_read": len(allread), "per_source_recording_counts": {k: len(v) for k, v in sorted(read.items())},
           "recordings": allread}, open(f"{OUT}/read_recordings.json", "w"), indent=1)
N = 2000
if len(kept) >= N: hold, conf = kept[:N], kept[N:]
else: hold, conf = kept, []           # coordinator ruling: keep all as holdout, empty confirm
# trace-only stats
cap = Z["rp9"]["cap"]
med = np.median(cap, axis=1)
def minroll(c):
    k = np.convolve(c, np.ones(8) / 8, "valid"); return k.min()
mr = np.array([minroll(c) for c in cap])
def st(idx):
    idx = np.array(idx); return {"n": len(idx), "hard_median_lt_6Mbps": float((med[idx] < 6000).mean()),
                                  "stall_prone_min8s_lt_1.5Mbps": float((mr[idx] < 1500).mean())}
stats = {"rp9_all": st(range(3000)), "rp9_odd_all": st(odd), "holdout14": st(hold),
         "rp9_odd_dropped": st([i for i in odd if i not in set(kept)])}
json.dump({"rp9": hold, "rp13": [], "counts": {"rp9": len(hold), "rp13": 0},
           "odd_positions_total": {"rp9": 1500, "rp13": 3000},
           "summary": {"rp9_odd_dropped": dropped, "rp9_odd_surviving": len(kept),
                       "rp13_odd_dropped": 3000, "rp13_odd_surviving": 0,
                       "note": "all RP13 recordings count as read (coordinator ruling); holdout is rp9 only; <2000 survive so all kept as holdout, confirm empty",
                       "rp9_recordings_total": len(rp9_recs), "rp9_recordings_read": len(rp9_recs & rs),
                       "rp9_recordings_shared_with_rp13": len(rp9_recs & rp13_recs)},
           "trace_stats": stats}, open(f"{OUT}/holdout14.json", "w"), indent=1)
json.dump({"rp9": conf, "rp13": [], "counts": {"rp9": len(conf), "rp13": 0},
           "note": f"fewer than {N} odd positions survived; all kept as holdout; confirm empty"}, open(f"{OUT}/confirm14.json", "w"), indent=1)
print(json.dumps({k: len(v) for k, v in read.items()}), len(allread), len(kept), dropped); print(json.dumps(stats, indent=1))
