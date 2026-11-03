"""Re-analysis of RP9's final look (burned week 2024-07, development data) with the registered statistic and
alternatives. Read-only on the main checkout."""
import json, sys, numpy as np
from scipy.stats import norm, t as tdist, skew
P="/home/user/fc-abr/pipeline/p9_runs/sealed_rp9/"
BOOT=10000
SUPERIOR=("qoe_lin","rebuffer_s","rebuffer_ratio","stall_count","longest_stall_s","stalled")
NI={"startup_s":(0.10,0.25),"bitrate_mbps":(0.02,0.0)}
HIGHER={"qoe_lin":True,"bitrate_mbps":True}
COMPS=("ttp_mpc","ttp_mpc6","mpc","robustmpc","bola","pensieve_puffer")
TESTS=SUPERIOR+tuple(NI)

def cb(diff, clusters, ni_margin, alpha, seed):
    """verbatim port of common.clustered_bootstrap (common.py:230-244)"""
    ids = sorted(set(clusters))
    idx = {c: np.flatnonzero(np.array(clusters) == c) for c in ids}
    sums = np.array([diff[idx[c]].sum() for c in ids]); cnts = np.array([len(idx[c]) for c in ids])
    rng = np.random.default_rng(seed)
    pick = rng.integers(0, len(ids), size=(BOOT, len(ids)))
    means = sums[pick].sum(1) / cnts[pick].sum(1)
    obs = float(diff.mean())
    lo, hi = np.quantile(means, [alpha/2, 1-alpha/2])
    p_sup = (1 + int(np.sum(means <= 0.0))) / (BOOT + 1)
    p_ni = (1 + int(np.sum(means <= -ni_margin))) / (BOOT + 1)
    return obs, float(lo), float(hi), p_sup, p_ni, means, sums, cnts

def alt(diff, clusters, margin, seed):
    obs, lo, hi, p_sup, p_ni, means, sums, cnts = cb(diff, clusters, margin, 0.05, seed)
    h0 = -margin
    p_pct = (1+np.sum(means <= h0))/(BOOT+1)                        # registered (percentile) p
    p_basic = (1+np.sum(means - obs >= obs - h0))/(BOOT+1)          # basic/centered bootstrap p
    # cluster-robust linearised SE of the ratio-of-sums mean
    G=len(sums); N=cnts.sum(); e = sums - obs*cnts
    se = np.sqrt(G/(G-1)*np.sum(e**2))/N
    z = (obs - h0)/se
    p_t = float(tdist.sf(z, G-1))
    # cluster sign-flip randomisation test of the sharp null mean = h0
    rng=np.random.default_rng(seed+7)
    centered = sums - h0*cnts
    signs = rng.choice([-1.0,1.0], size=(BOOT, G))
    stat = (signs*centered).sum(1)/N
    p_flip = (1+np.sum(stat >= centered.sum()/N))/(BOOT+1)
    # unclustered percentile bootstrap (windows iid)
    rng=np.random.default_rng(seed+11)
    pick=rng.integers(0,len(diff),size=(BOOT,len(diff)))
    m_u = diff[pick].mean(1)
    p_unc = (1+np.sum(m_u <= h0))/(BOOT+1)
    se_iid = diff.std(ddof=1)/np.sqrt(len(diff))
    return dict(obs=obs, p_pct=p_pct, p_basic=p_basic, p_t=p_t, p_flip=p_flip, p_unc=p_unc, se=se, se_iid=se_iid,
                deff=(se/se_iid)**2, skew_boot=float(skew(means)), zero_share=float(np.mean(diff==0)), G=G)

rows=[json.loads(l) for l in open(P+"rows_look3.jsonl") if l.strip()]
assert [r["i"] for r in rows]==list(range(3000)), "rows_look3 not in window order"
cl=[r["name"].split("#")[0] for r in rows]
look=json.load(open(P+"look3.json"))["real"]
print(f"rows {len(rows)} clusters {len(set(cl))}")
# 1) reproduce the registered numbers (seed 9950, alpha 0.04518)
maxdev=0.0; mism=0
for c in COMPS:
    for m in TESTS:
        a=np.array([r["real"]["ml"][m] for r in rows]); b=np.array([r["real"][c][m] for r in rows])
        diff=(a-b) if HIGHER.get(m) else (b-a)
        margin=max(NI[m][0]*abs(b.mean()),NI[m][1]) if m in NI else 0.0
        obs,lo,hi,p_sup,p_ni,*_=cb(diff,cl,margin,0.04518,9950)
        p=p_ni if m in NI else p_sup
        reg=look["comparators"][c]["tests"][m]
        dev=max(abs(p-reg["p"]),abs(obs-reg["diff"]),abs(lo-reg["ci"][0]),abs(hi-reg["ci"][1]))
        maxdev=max(maxdev,dev); mism+= dev>1e-9
print(f"reproduction of look3.json (seed 9950): max abs deviation over 48 tests x (p,diff,ci) = {maxdev:.2e}; mismatches {mism}")
# 2) alternatives, seed 9950
print(f"{'comp':16s}{'metric':16s}{'diff':>10s}{'p_pct':>8s}{'p_basic':>8s}{'p_t':>8s}{'p_flip':>8s}{'p_unc':>8s}{'deff':>6s}{'skew':>7s}{'zero%':>6s}")
agg=[]
for c in COMPS:
    for m in TESTS:
        a=np.array([r["real"]["ml"][m] for r in rows]); b=np.array([r["real"][c][m] for r in rows])
        diff=(a-b) if HIGHER.get(m) else (b-a)
        margin=max(NI[m][0]*abs(b.mean()),NI[m][1]) if m in NI else 0.0
        d=alt(diff,cl,margin,9950); agg.append((c,m,d))
        flag = " <-- basic/flip > 0.05" if (d["p_basic"]>=0.05 or d["p_flip"]>=0.05) and d["p_pct"]<0.05 else ""
        print(f"{c:16s}{m:16s}{d['obs']:+10.5f}{d['p_pct']:8.4f}{d['p_basic']:8.4f}{d['p_t']:8.4f}{d['p_flip']:8.4f}{d['p_unc']:8.4f}{d['deff']:6.2f}{d['skew_boot']:7.2f}{100*d['zero_share']:6.1f}{flag}")
ratios=[(d["p_basic"]/d["p_pct"],c,m) for c,m,d in agg if d["p_pct"]<0.2]
print("basic/percentile p ratio: median %.2f max %.2f (%s %s)"%(np.median([r[0] for r in ratios]), max(ratios)[0], max(ratios)[1], max(ratios)[2]))
print("design effect: median %.2f max %.2f"%(np.median([d["deff"] for _,_,d in agg]), max(d["deff"] for _,_,d in agg)))
