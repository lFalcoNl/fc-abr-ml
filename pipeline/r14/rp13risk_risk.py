import os, pathlib
HERE = pathlib.Path(__file__).resolve().parent
REPO = os.environ.get("FCABR_REPO") or str(next(q for q in HERE.parents if (q / "pipeline" / "lock_r13.py").is_file()))
"""RP13 risk model, per primary test (claim13: 10 metrics x 6 comparators), from committed look files and development data.
Method (stated in audit_rp13risk.md): browser margin ~ N(mu, SE^2 + tau^2 + se_shift^2),
mu = test13 5-seed-mean margin (physics v5, 3000 windows, 2023-02) + browser-minus-v5 shift (RP9's week per window; RP10 look2
real minus sim for the second week), SE = the browser's clustered SE at 6000 windows, tau = between-week SD of the simulator
margin (confirm13, test13, rp9-v5), se_shift = the shift's SE. Pass needs the one-sided p < 0.05: approx. margin > 1.645 SE
(superiority) or margin + NI margin > 1.645 SE (non-inferiority). P(pass) = Phi((mu + ni - 1.645 SE) / sqrt(SE^2 + tau^2 + se_shift^2))."""
import json, math, numpy as np
from math import erf, sqrt
Phi=lambda x: 0.5*(1+erf(x/sqrt(2)))
P=REPO+'/pipeline/'
t13=json.load(open(P+'p13_runs/sealed_test13/look.json'))['seed_13050']['units']
c13=json.load(open(P+'p13_runs/sealed_confirm13/look.json'))['seed_13050']['units']
rp10=json.load(open(P+'p11_runs/sealed_rp10/look2.json'))
rp9=json.load(open(P+'p9_runs/sealed_rp9/look3.json'))
gap=json.load(open(str(HERE)+'/rp13risk_gap_v5.json'))
z95=1.95996; z_rp10=2.4089  # two-sided (1-alpha) quantiles: alpha 0.05 (test13/confirm13), 0.01609 (RP10 look 2)
z_rp9=2.0017               # alpha 0.04518 (RP9 look 3)
def se_from(t,z): return (t['ci'][1]-t['ci'][0])/(2*z)
COMPS=['fugu','bba','mpc','robustmpc','bola','pensieve_puffer']
OLD=['mpc','robustmpc','bola','pensieve_puffer']
METS=['qoe_lin','rebuffer_s','rebuffer_ratio','stall_count','longest_stall_s','stalled','p1203','startup_s','bitrate_mbps','ssim_db']
PARTB=['qoe_lin','rebuffer_s','rebuffer_ratio','stall_count','longest_stall_s','stalled','startup_s','bitrate_mbps']
# browser/sim SE ratio per metric on RP9's week (old comparators), to inflate sim-derived SEs for fugu/bba
ratio={}
for m in PARTB+['p1203']:
    rs=[]
    for c in OLD:
        g=gap[f'{c}|{m}']
        # v5 SE unknown per window here; use RP9 look3 real vs sim CI widths (both at alpha .04518) for PARTB metrics
        if m in PARTB:
            r_=rp9['real']['comparators'][c]['tests'][m]; s_=rp9['sim_not_registered']['comparators'][c]['tests'][m]
            if se_from(s_,z_rp9)>0: rs.append(se_from(r_,z_rp9)/se_from(s_,z_rp9))
    ratio[m]=float(np.median(rs)) if rs else 1.3
ratio['p1203']=1.3; ratio['ssim_db']=1.3
# hand-entered browser evidence for the new comparators (LEDGER.jsonl R13-pilot1/2/3; see the report for the quotes)
PILOT={('bba','p1203'):(-0.035,0.020,'pilot1 40 w: ML real-sim -0.054 vs BBA -0.009; pilots 2/3 81 w: browser +0.024 vs sim ~+0.04 (s13_dry 40 w) -> shift ~-0.035'),
       ('bba','ssim_db'):(-0.012,0.030,'pilot2 81 w: browser -0.13 dB vs simulator -0.1175 (s13_dry, 40 other windows)'),
       ('bba','qoe_lin'):(0.0,0.3,'pilot2 +1.23 / pilot3 +1.24 on 81 w vs s13_dry sim +1.19 (40 w): no measured shift'),
       ('fugu','qoe_lin'):(0.0,0.5,'pilot1 40 w: Fugu browser QoE 4.76 vs sim 4.71 (LEDGER R13-dev1): no measured shift')}
rows=[]
for c in COMPS:
    for m in METS:
        tt=t13['mean']['comparators'][c]['tests'][m]; tc=c13['mean']['comparators'][c]['tests'][m]
        mu_sim=tt['diff']; se_sim3000=se_from(tt,z95); ni=tt['margin']
        weeks=[tt['diff'],tc['diff']]
        src=[]
        if c in OLD and m!='ssim_db':
            g=gap[f'{c}|{m}']; weeks.append(g['v5_unit'])
            sh1=g['shift']; se1=g['se_shift']; src.append('RP9 per-window')
            # browser SE at 6000 from RP9 real (3000) and RP10 real (4000)
            se_b=g['se_browser_3000']*sqrt(3000/6000)
            if m in PARTB:
                r10=rp10['real']['comparators'][c]['tests'][m]; s10=rp10['sim_not_registered']['comparators'][c]['tests'][m]
                sh2=r10['diff']-s10['diff']; src.append('RP10 look2 real-sim(v4)')
                se_b=max(se_b, se_from(r10,z_rp10)*sqrt(4000/6000))
                shift=(sh1+sh2)/2; se_shift=max(se1, abs(sh1-sh2)/2)
            else:
                shift=sh1; se_shift=se1
        else:
            se_b=se_sim3000*sqrt(3000/6000)*ratio.get(m,1.3)
            if (c,m) in PILOT:
                shift,se_shift,note=PILOT[(c,m)]; src.append('pilot (LEDGER prose): '+note)
            else:
                shift=0.0; se_shift=0.3*abs(mu_sim) if mu_sim!=0 else 0.0; src.append('ASSUMED shift 0 +- 30% of margin (no browser data)')
        mu=mu_sim+shift
        tau=float(np.std(weeks,ddof=1)) if len(weeks)>1 else 0.0
        tau=max(tau,0.1*abs(mu_sim))
        sd=sqrt(se_b**2+tau**2+se_shift**2)
        p_nov=Phi((mu+ni-1.645*se_b)/se_b) if se_b>0 else 1.0           # no between-week or shift uncertainty
        p=Phi((mu+ni-1.645*se_b)/sd) if sd>0 else 1.0
        rows.append(dict(comp=c,metric=m,test=tt['test'],mu_sim=mu_sim,se_sim3000=se_sim3000,confirm13=tc['diff'],weeks=weeks,ni=ni,shift=shift,se_shift=se_shift,mu=mu,se_b6000=se_b,tau=tau,p_nov=p_nov,p=p,src='; '.join(src)))
rows.sort(key=lambda r:r['p'])
print('%-16s %-15s %3s %9s %9s %8s %8s %9s %8s %8s %7s %7s'%('comp','metric','T','test13','confirm13','shift','se_sh','mu_proj','SE6000','tau','P_nov','P'))
for r in rows:
    print('%-16s %-15s %3s %9.4f %9.4f %8.4f %8.4f %9.4f %8.4f %8.4f %7.3f %7.3f  %s'%(r['comp'],r['metric'],r['test'],r['mu_sim'],r['confirm13'],r['shift'],r['se_shift'],r['mu'],r['se_b6000'],r['tau'],r['p_nov'],r['p'],r['src'][:60]))
# joint: product over comparator groups (tests within a comparator's stall family are strongly correlated: take the min within family)
fam={'stall':['rebuffer_s','rebuffer_ratio','stall_count','longest_stall_s','stalled']}
joint=1.0; parts=[]
for c in COMPS:
    pc={r['metric']:r['p'] for r in rows if r['comp']==c}
    pst=min(pc[m] for m in fam['stall'])
    others=[pc[m] for m in METS if m not in fam['stall']]
    pg=pst*np.prod(others)
    parts.append((c,pst,others,pg)); joint*=pg
print('\njoint (independent comparator groups; within a comparator the 5 stall tests counted once by their minimum):')
for c,pst,others,pg in parts: print('  %-16s stall-family %.3f  others %s  group %.3f'%(c,pst,' '.join('%.3f'%o for o in others),pg))
print('  product over groups = %.3f ; min over all tests = %.3f'%(joint, min(r['p'] for r in rows)))
json.dump(rows,open(str(HERE)+'/rp13risk_risk.json','w'),indent=1)
print('\nbrowser/sim SE ratios (RP9 look3, median over old comparators):',{k:round(v,2) for k,v in ratio.items()})
