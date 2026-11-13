import json, numpy as np
sim=json.load(open('sim_states.json')); S=json.load(open('pens_sessions.json'))
B={o['i']:o for o in S}
def q(a): a=np.asarray(a,float); return f"n {len(a)} med {np.median(a):.3f} p25 {np.percentile(a,25):.3f} p75 {np.percentile(a,75):.3f}"
ids=[i for i in B if sim[str(i)]['stratum']=='slow']
for R in (0,5,7):
    bt=[];st=[];bdl=[];sdl=[];bstay=[];sstay=[];brt=[];srt=[];bx=[];sx=[]
    for i in ids:
        for d in B[i]['dec']:
            if d[6]==R:
                bt.append(d[7]/(d[8]*1000)/1000*8*1000); bdl.append(d[8]); brt.append(d[8]/max(d[10],1e-3)); bstay.append(d[3]==R); bx.append((d[8]-d[10]))
        for d in sim[str(i)]['decisions']:
            if d['last_rung']==R:
                st.append(d['kbit']/d['dl_s']); sdl.append(d['dl_s']); srt.append(d['dl_s']/max(d['rtt_ms']/1000,1e-3)); sstay.append(d['rung']==R); sx.append(d['dl_s']-d['rtt_ms']/1000)
    print(f'last rung {R}: measured tput kbps browser {q(bt)}\n            sim {q(st)}')
    print(f'   dl_s browser {q(bdl)} | sim {q(sdl)}')
    print(f'   dl/rtt(ttfb) browser {q(brt)} | sim {q(srt)}')
    print(f'   dl - rtt(ttfb) browser {q(bx)} | sim {q(sx)}')
    print(f'   P(stay at {R}) browser {np.mean(bstay):.3f} sim {np.mean(sstay):.3f}')
