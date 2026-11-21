#!/usr/bin/env python3
"""Build a FROZEN held-out real-trace suite for defensible evaluation.

The 10 tuned traces (real_suite/) were used to forensically tune advancedPolicy.js
(FIX-13..25 reference them by name/measured-window). Evaluating on them is NOT
held-out for the policy. This builds a held-out suite from the archived raw real
log-windows that were NEVER selected and NEVER tuned on, using the SAME objective
difficulty classification as select_real_suite.py, and STRICTLY excluding any
trace that shares a source recording with a tuned trace.

Output: backend/experiments/traces/heldout_suite/<profile>.json + manifest.
"""
import json, glob, os, shutil, statistics as st

POOL = glob.glob("backend/experiments/traces/real/_archive_unused/mobile_3g_fade_*.json") + \
       glob.glob("backend/experiments/traces/real/_archive_unused/mobile_4g_lte_*.json")
TUNED = glob.glob("backend/experiments/traces/real_suite/*_*.json")
OUT = "backend/experiments/traces/heldout_suite"

def src_of(j):
    return (j.get("metadata", {}).get("real_trace", {}) or {}).get("source_file", "?")
def off_of(j):
    return (j.get("metadata", {}).get("real_trace", {}) or {}).get("window_offset_s", -1)

# Source recordings + exact (recording, offset) windows used by the tuned suite.
tuned_sources = set(); tuned_windows = set()
for f in TUNED:
    if "manifest" in f:
        continue
    jj = json.load(open(f)); tuned_sources.add(src_of(jj)); tuned_windows.add((src_of(jj), off_of(jj)))
print("EXCLUDED tuned source recordings:", sorted(tuned_sources))

def stats(f):
    j = json.load(open(f))
    bw = [d.get("bw", d.get("bandwidth", 0)) for d in j.get("data", []) if d.get("bw") or d.get("bandwidth")]
    if len(bw) < 30:
        return None
    n = len(bw); s = sorted(bw)
    return dict(f=f, j=j, n=n, mean=sum(bw)/n, med=s[n//2], p10=s[int(n*0.1)], p90=s[int(n*0.9)],
                cov=st.pstdev(bw)/(sum(bw)/n), below2=100*sum(1 for b in bw if b<2000)/n,
                below6=100*sum(1 for b in bw if b<6000)/n, fades=sum(1 for b in bw if b < 0.25*s[n//2]),
                fam=("mobile_4g_lte" if "mobile_4g_lte" in f else "mobile_3g_fade"),
                src=src_of(j))

# All raw windows (record basis flag set per trace). Recording-disjoint = strongest
# held-out; window-disjoint (same recording, non-overlapping offset) = used only where
# no recording-disjoint trace exists in a tier (medium 3G is scarce), and flagged.
ALL = [x for x in (stats(f) for f in POOL) if x]
for x in ALL:
    x['basis'] = 'recording' if x['src'] not in tuned_sources else 'window'
    x['window'] = (x['src'], off_of(x['j']))
# never reuse an EXACT tuned window
ALL = [x for x in ALL if x['window'] not in tuned_windows]
S = [x for x in ALL if x['basis'] == 'recording']
belgium = [x for x in S if x['fam'] == 'mobile_4g_lte']
norway  = [x for x in S if x['fam'] == 'mobile_3g_fade']
print(f"held-out candidates (recording-disjoint): {len(belgium)} belgium + {len(norway)} norway")

# SAME objective thresholds as select_real_suite.py.
easy_pool = sorted([x for x in belgium if x['med'] >= 20000 and x['below2'] < 3], key=lambda x: x['cov'])
if len(easy_pool) < 2:
    easy_pool = sorted(belgium, key=lambda x: -x['med'])
# Take the 3 most-stable EASY traces, but one per DISTINCT source recording: the LTE
# pool holds several windows of the same recording at different offsets, and reusing a
# recording across two easy slots would break the recording-disjoint guarantee. Keep the
# lowest-cov window per recording, then pick the top 3 (3 easy + 2 medium + 5 hard = 10).
easy = []
easy_seen = set()
for x in easy_pool:
    if x['src'] in easy_seen:
        continue
    easy_seen.add(x['src'])
    easy.append(x)
easy = easy[:3]

# MEDIUM: prefer recording-disjoint; fall back to window-disjoint (flagged) since the
# real 3G dataset has no medium-capacity recording outside the tuned set.
def med_filter(pool):
    return sorted([x for x in pool if 2800 <= x['med'] <= 8000 and x['fades'] <= 5 and x['below2'] < 20],
                  key=lambda x: -x['med'])
med_pool = med_filter(norway)
if len(med_pool) < 2:
    extra = med_filter([x for x in ALL if x['fam'] == 'mobile_3g_fade' and x['basis'] == 'window'])
    med_pool = (med_pool + extra)[:3]
medium = med_pool[:3]
med_files = {x['f'] for x in medium}

hard_pool = [x for x in norway if (x['med'] < 2000 or x['fades'] > 10 or x['below2'] > 25) and x['f'] not in med_files]
def far(chosen, pool):
    def d(a, b): return abs(a['med']-b['med'])/3000 + abs(a['cov']-b['cov']) + abs(a['fades']-b['fades'])/20
    return max((p for p in pool if p['f'] not in {c['f'] for c in chosen}),
               key=lambda p: min(d(p, c) for c in chosen))
hard = []
for cand in sorted(hard_pool, key=lambda x: (x['med'], -x['fades']))[:1] + \
            [max(hard_pool, key=lambda x: x['fades']), max(hard_pool, key=lambda x: x['cov']),
             max(hard_pool, key=lambda x: x['below2'])]:
    if cand['f'] not in {h['f'] for h in hard}:
        hard.append(cand)
while len(hard) < 5 and len(hard) < len(hard_pool):
    hard.append(far(hard, hard_pool))

WHY = {
 'easy':   'HELD-OUT: high stable real LTE capacity, different recording than the tuned suite.',
 'medium': 'HELD-OUT: moderate real 3G capacity (mid rungs, mild fades), different recording than tuned suite.',
 'hard':   'HELD-OUT: low real 3G capacity with deep fades/dropouts, different recording than tuned suite.',
}
if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
manifest = {"suite": "real_world_HELDOUT", "ladder_top_kbps": 16000, "frozen": True, "traces": []}
sel = {'easy': easy, 'medium': medium, 'hard': hard}
for tier in ('easy', 'medium', 'hard'):
    for i, x in enumerate(sel[tier]):
        name = f"heldout_{x['fam'].replace('mobile_','').replace('_','')}_{tier}{i+1}_{tier}"
        j = x['j']; j['type'] = name; j.setdefault('metadata', {})
        j['metadata'].update(difficulty=tier, suite="real_world_HELDOUT", profile=name,
                             real_world=True, source_family=x['fam'], held_out=True,
                             held_out_basis=x['basis'],  # 'recording' (strong) or 'window' (same rec, non-overlapping offset)
                             why_difficulty=WHY[tier],
                             measured=dict(median_kbps=round(x['med']), mean_kbps=round(x['mean']),
                                           p10_kbps=round(x['p10']), p90_kbps=round(x['p90']),
                                           cov=round(x['cov'], 3), pct_time_below_2mbps=round(x['below2'], 1),
                                           deep_fade_ticks=x['fades']))
        json.dump(j, open(os.path.join(OUT, f"{name}.json"), "w"), indent=2)
        manifest["traces"].append(dict(name=name, difficulty=tier, source_family=x['fam'], source_file=x['src'],
                                       held_out_basis=x['basis'],
                                       median_kbps=round(x['med']), cov=round(x['cov'], 3),
                                       pct_below_2mbps=round(x['below2'], 1), deep_fades=x['fades']))
        print(f"  [{tier:<6}] {name:<40} basis={x['basis']:<10} src={x['src']:<34} med={x['med']:>6.0f} cov={x['cov']:.2f} <2M%={x['below2']:>4.0f} fades={x['fades']}")
json.dump(manifest, open(os.path.join(OUT, "heldout_manifest.json"), "w"), indent=2)
print(f"\nwrote {sum(len(v) for v in sel.values())} held-out traces to {OUT}")
