#!/usr/bin/env python3
"""Curate a REAL-WORLD difficulty suite (2 easy / 3 medium / 5 hard) from the ingested
Norway-HSDPA (3G) + Belgium-4G real traces, classified by ACTUAL network condition for
the 144p->4K ladder (top rung 16 Mbps). Emits tier-labeled trace files + a manifest,
mirroring the synthetic suite's difficulty structure. Archives the rest.

Difficulty rationale (ladder [200..16000] kbps):
  easy   = sustains high rungs almost always (median high, low CoV, ~0% time <2 Mbps)
  medium = sustains mid rungs (1.5-6 Mbps), some volatility/fades, must adapt to avoid stalls
  hard   = low capacity and/or deep fades/drops (median <2 Mbps, high <2 Mbps exposure)
"""
import json, glob, os, shutil, statistics as st

SRC = glob.glob("backend/experiments/traces/real/mobile_3g_fade/*.json") + \
      glob.glob("backend/experiments/traces/real/mobile_4g_lte/*.json")
OUT = "backend/experiments/traces/real_suite"
ARCH = "backend/experiments/traces/real/_archive_unused"

def stats(f):
    j = json.load(open(f))
    bw = [d.get("bw", d.get("bandwidth", 0)) for d in j.get("data", []) if d.get("bw") or d.get("bandwidth")]
    if len(bw) < 30:
        return None
    n = len(bw); s = sorted(bw)
    return dict(f=f, j=j, n=n, mean=sum(bw)/n, med=s[n//2], p10=s[int(n*0.1)], p90=s[int(n*0.9)],
                cov=st.pstdev(bw)/(sum(bw)/n), below2=100*sum(1 for b in bw if b<2000)/n,
                below6=100*sum(1 for b in bw if b<6000)/n, fades=sum(1 for b in bw if b < 0.25*s[n//2]),
                fam=f.split('/')[-2])

S = [x for x in (stats(f) for f in SRC) if x]

belgium = [x for x in S if x['fam'] == 'mobile_4g_lte']
norway  = [x for x in S if x['fam'] == 'mobile_3g_fade']

# EASY (2): Belgium, highest+stable; pick most-stable and a strong-but-slightly-variable for variety
easy_pool = sorted([x for x in belgium if x['med'] >= 20000 and x['below2'] < 3], key=lambda x: x['cov'])
easy = [easy_pool[0], easy_pool[len(easy_pool)//2]]

# MEDIUM (3): genuinely moderate — sustains mid rungs (median 2.8-8 Mbps), LOW fades, low stall exposure
med_pool = sorted([x for x in norway if 2800 <= x['med'] <= 8000 and x['fades'] <= 5 and x['below2'] < 20],
                  key=lambda x: -x['med'])
medium = [med_pool[0], med_pool[len(med_pool)//2], med_pool[-1]] if len(med_pool) >= 3 else med_pool
med_files = {x['f'] for x in medium}

# HARD (5): low capacity / deep fades / high stall exposure; exclude anything already chosen as medium
hard_pool = [x for x in norway if (x['med'] < 2000 or x['fades'] > 10 or x['below2'] > 25) and x['f'] not in med_files]
deepest_fade = max(hard_pool, key=lambda x: x['fades'])
lowest_med   = min(hard_pool, key=lambda x: x['med'])
spikiest     = max(hard_pool, key=lambda x: x['cov'])
sustained_lo = max(hard_pool, key=lambda x: x['below2'])
import math
def pick_far(chosen, pool):  # pick the one most different from chosen on (med,cov,fades)
    def d(a, b): return abs(a['med']-b['med'])/3000 + abs(a['cov']-b['cov']) + abs(a['fades']-b['fades'])/20
    return max((p for p in pool if p['f'] not in {c['f'] for c in chosen}),
               key=lambda p: min(d(p, c) for c in chosen))
hard = []
for cand in [deepest_fade, lowest_med, spikiest, sustained_lo]:
    if cand['f'] not in {h['f'] for h in hard}:
        hard.append(cand)
while len(hard) < 5:
    hard.append(pick_far(hard, hard_pool))

NAME = {
 'easy':   ['belgium_lte_stable_high', 'belgium_lte_strong'],
 'medium': ['norway_hsdpa_good_coverage', 'norway_hsdpa_suburban_moderate', 'norway_hsdpa_mild_fades'],
 'hard':   ['norway_hsdpa_tunnel_deepfades', 'norway_hsdpa_lowband_collapse',
            'norway_hsdpa_spiky_dropouts', 'norway_hsdpa_sustained_low', 'norway_hsdpa_handover_gaps'],
}
WHY = {
 'easy':   'High, stable real LTE capacity (sustains the 4K rung almost always).',
 'medium': 'Moderate real 3G capacity that sustains mid rungs (1.5-6 Mbps) with mild fades; the policy must adapt to avoid stalls but cannot reach the top rungs.',
 'hard':   'Low real 3G capacity with deep fades / dropouts (high time below 2 Mbps); stall avoidance dominates.',
}

if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
os.makedirs(ARCH, exist_ok=True)

manifest = {"suite": "real_world_2easy_3medium_5hard", "ladder_top_kbps": 16000, "traces": []}
sel = {'easy': easy, 'medium': medium, 'hard': hard}
selected_files = set()
for tier in ('easy', 'medium', 'hard'):
    for i, x in enumerate(sel[tier]):
        name = f"{NAME[tier][i]}_{tier}"
        j = x['j']
        j['type'] = name
        j.setdefault('metadata', {})
        j['metadata'].update(difficulty=tier, suite="real_world_v1", profile=name,
                             real_world=True, source_family=x['fam'],
                             why_difficulty=WHY[tier],
                             measured=dict(median_kbps=round(x['med']), mean_kbps=round(x['mean']),
                                           p10_kbps=round(x['p10']), p90_kbps=round(x['p90']),
                                           cov=round(x['cov'], 3), pct_time_below_2mbps=round(x['below2'], 1),
                                           deep_fade_ticks=x['fades']))
        outp = os.path.join(OUT, f"{name}.json")
        json.dump(j, open(outp, "w"), indent=2)
        selected_files.add(x['f'])
        manifest["traces"].append(dict(name=name, difficulty=tier, source_family=x['fam'],
                                       median_kbps=round(x['med']), cov=round(x['cov'], 3),
                                       pct_below_2mbps=round(x['below2'], 1), deep_fades=x['fades']))
        print(f"  [{tier:<6}] {name:<34} med={x['med']:>6.0f} p10={x['p10']:>6.0f} cov={x['cov']:.2f} <2M%={x['below2']:>4.0f} fades={x['fades']}")

json.dump(manifest, open(os.path.join(OUT, "real_suite_manifest.json"), "w"), indent=2)

# archive everything not selected
for x in S:
    if x['f'] not in selected_files:
        shutil.move(x['f'], os.path.join(ARCH, os.path.basename(x['f'])))
print(f"\nwrote {len(selected_files)} traces to {OUT} (2 easy / 3 medium / 5 hard); archived {len(S)-len(selected_files)}.")
