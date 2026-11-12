"""Per-stratum recording-clustered SE (CR0) of paired differences, from committed rows only.
Browser: R19 per-session scores (desc_work/work/scores.jsonl.gz + windows.json).
Simulator: R19 committed rows (desc_work/sim) + R20b (r20b_5) dev rows (cand20/runs/r20b_5_{A,B}).
Prints mean diff, SE, effective per-window SD (SE*sqrt(n)) and n, per stratum, per contrast, per metric."""
import gzip, json, glob, math, sys
import numpy as np

MET = {  # name: (getter, sign: +1 higher better)
    "any_stall": (lambda m: float(m["stall_count"] > 0), -1),
    "vmaf_mean": (lambda m: float(m["vmaf_mean"]), +1),
    "p1203": (lambda m: float(m["p1203_o46"]), +1),
    "stall_count": (lambda m: float(m["stall_count"]), -1),
    "yin_qoe": (lambda m: float(m["yin_qoe_bitrate"]), +1),
    "startup_s": (lambda m: float(m["startup_time_s"]), -1),
    "switches": (lambda m: float(m["switch_count"]), -1),
    "vmaf_p5": (lambda m: float(m["vmaf_p5"]), +1),
}
COMP = ["thr", "bola", "rmpc", "fugu"]


def cr0(d, cl):
    d = np.asarray(d); n = len(d); mu = d.mean()
    u, inv = np.unique(cl, return_inverse=True)
    s = np.bincount(inv, weights=d - mu)
    se = math.sqrt((s ** 2).sum()) / n
    return mu, se, se * math.sqrt(n), n


def adv(a, b, k):  # advantage of arm a over arm b (positive = a better)
    return MET[k][1] * (a - b)


out = {}
# ---------- browser
win = {w["i"]: w for w in json.load(open("/home/user/desc_work/work/windows.json"))}
bmap = {"r19n": "ml", "thr": "dashjs_throughput", "bola": "dashjs_bola", "rmpc": "robustmpc", "fugu": "fugu"}
rows = {}
for line in gzip.open("/home/user/desc_work/work/scores.jsonl.gz", "rt"):
    r = json.loads(line); rows[r["i"]] = r
for st in ["slow", "normal"]:
    for c in COMP:
        for k in MET:
            d, cl = [], []
            for i, r in rows.items():
                if win[i]["stratum"] != st: continue
                A = r["arms"].get("ml"); B = r["arms"].get(bmap[c])
                if not A or not B or A.get("vmaf_mean") is None or B.get("vmaf_mean") is None: continue
                d.append(adv(MET[k][0](A), MET[k][0](B), k)); cl.append(win[i]["recording"])
            out[("browser", st, "r19n-" + c, k)] = cr0(d, cl)
# ---------- simulator
def load(pat):
    R = {}
    for f in sorted(glob.glob(pat)):
        for line in open(f):
            r = json.loads(line); R[r["i"]] = r
    return R
S = "/home/user/desc_work/sim"
sim = {"r19n": load(f"{S}/r19n.s*of4.jsonl"), "thr": load(f"{S}/dashjs_throughput.s*of4.jsonl"),
       "bola": load(f"{S}/dashjs_bola.s*of4.jsonl"), "rmpc": load(f"{S}/released_robustmpc.s*of4.jsonl"),
       "fugu": load(f"{S}/released_fugu.s*of4.jsonl"),
       "r20b": load("/home/user/r20_work/cand20/runs/r20b_5_[AB]/r20b_5.jsonl")}
for st in ["slow", "normal"]:
    pairs = [("r20b", "r19n")] + [("r20b", c) for c in COMP] + [("r19n", c) for c in COMP]
    for a, b in pairs:
        for k in MET:
            d, cl = [], []
            for i, r in sim[a].items():
                if r["stratum"] != st or i not in sim[b]: continue
                d.append(adv(MET[k][0](r["m"]), MET[k][0](sim[b][i]["m"]), k)); cl.append(r["name"].split("#")[0])
            out[("sim", st, f"{a}-{b}", k)] = cr0(d, cl)
print(f"{'run':8}{'stratum':8}{'contrast':12}{'metric':12}{'adv':>11}{'SE':>10}{'SD_eff':>10}{'n':>6}{'adv/SE':>8}")
res = []
for key, (mu, se, sd, n) in out.items():
    print(f"{key[0]:8}{key[1]:8}{key[2]:12}{key[3]:12}{mu:11.4f}{se:10.5f}{sd:10.4f}{n:6d}{(mu/se if se>0 else float('nan')):8.2f}")
    res.append({"run": key[0], "stratum": key[1], "contrast": key[2], "metric": key[3], "adv": mu, "se": se, "sd_eff": sd, "n": n})
json.dump(res, open(sys.argv[1], "w"), indent=0)
