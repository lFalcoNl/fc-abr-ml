"""R16-V task 1d: project the R15 ML-Thr browser stall margin from SEL (sim) + calib300 (browser/sim) only. No reserve_fresh rows read."""
import json, glob, pickle, sys, numpy as np
C = sys.argv[1]; BPKL = sys.argv[2]; R16 = sys.argv[3]
P = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr_tbk0.000126"
def load(pat):
    o = {}
    for f in glob.glob(f"{C}/runs/{pat}"):
        for l in open(f): r = json.loads(l); o[r["i"]] = r["m"]["rebuffer_ratio"]
    return o
sel = json.load(open(f"{C}/lists/sel.json"))["windows"]; strat = {w["i"]: w["stratum"] for w in sel}
ml = load(f"m/sel_s2d_r150k76/{P}.s*of4.jsonl"); thr = load("sel_v2k76imod/dashjs_throughput.s*")
ids = [i for i in strat if i in ml and i in thr]; print("SEL n", len(ids))
rng = np.random.default_rng(16)
for s in ("slow", "normal"):
    ii = [i for i in ids if strat[i] == s]; m = np.array([ml[i] for i in ii]); t = np.array([thr[i] for i in ii])
    print(f"SEL {s} n={len(ii)} ML {m.mean():.5f} Thr {t.mean():.5f} diff {m.mean()-t.mean():+.5f} z_paired {(m-t).mean()/((m-t).std(ddof=1)/np.sqrt(len(ii))):.2f}")
# calib300 browser/sim per arm on ALL slow windows (burned), bootstrap by recording, and projected SEL-slow browser diff
B = pickle.load(open(BPKL, "rb")); sp = json.load(open(f"{R16}/calib300_split.json"))
rec = {}
for wk, off in (("rp13", 0), ("rp9", 100000)):
    for w in json.load(open(f"{C}/lists/calib300_{wk}.json"))["windows"]: rec[w["i"] + off] = w["name"].split("#")[0]
def sims(key):
    o = {}
    for wk, off in (("rp13", 0), ("rp9", 100000)):
        for f in glob.glob(f"{C}/runs/m/calib300_{wk}_r150k76/{key}.s*of4.jsonl"):
            for l in open(f): r = json.loads(l); o[r["i"] + off] = r["m"]["rebuffer_ratio"]
    return o
smm, smt = sims(P), sims("dashjs_throughput")
bm = {i: v["m"]["rebuffer_ratio"] for (i, a), v in B.items() if a == "ml" and v["m"]}; bt = {i: v["m"]["rebuffer_ratio"] for (i, a), v in B.items() if a == "dashjs_throughput" and v["m"]}
cs = [i for i in sp["A"] + sp["B"] if sp["stratum"][str(i)] == "slow" and all(i in d for d in (smm, smt, bm, bt))]
recs = sorted({rec[i] for i in cs}); ri = {r: [k for k, i in enumerate(cs) if rec[i] == r] for r in recs}
X = np.array([[bm[i], smm[i], bt[i], smt[i]] for i in cs])
sl = [i for i in ids if strat[i] == "slow"]; m = np.array([ml[i] for i in sl]); t = np.array([thr[i] for i in sl])
proj = []
for _ in range(4000):
    pk = np.concatenate([ri[recs[j]] for j in rng.integers(0, len(recs), len(recs))]); mu = X[pk].mean(0)
    rm, rt = mu[0] / mu[1], mu[2] / mu[3]
    w = rng.integers(0, len(sl), len(sl)); proj.append((rm * m[w] - rt * t[w]).mean())
mu = X.mean(0); rm, rt = mu[0] / mu[1], mu[2] / mu[3]
print(f"calib300 slow n={len(cs)}: r_ml {rm:.2f} r_thr {rt:.2f} relative {rm/rt:.2f}; browser ML-Thr {mu[0]-mu[2]:+.5f}")
print(f"projected SEL-slow browser ML-Thr = {(rm*m - rt*t).mean():+.5f}, 95% CI (calib ratio + SEL window uncertainty) [{np.percentile(proj,2.5):+.5f}, {np.percentile(proj,97.5):+.5f}], P(>=0) {np.mean(np.array(proj)>=0):.3f}")
for rel in (1.0, 1.18, 1.3, 1.49 / 1.38 * 1.0):
    d = rel * m - t; print(f"  if r_ml/r_thr = {rel:.2f}: SEL-slow diff {d.mean()/1:+.5f} (sim-units of Thr), paired z {d.mean()/(d.std(ddof=1)/np.sqrt(len(d))):.2f}")
