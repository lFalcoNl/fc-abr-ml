#!/usr/bin/env python3
"""Mechanical gate for the win-all retrain. Scores the retrained model
(heldout_iso_v2 = new ML + cached classics) under linear QoE, compares it to the
9/10 baseline (heldout_isolated), and decides PROMOTE vs REVERT.

PROMOTE only if ALL hold:
  - ML wins 10/10 at mu=R_max,
  - fake_recovery is now a win (delta >= 0),
  - no baseline win regresses to a loss,
  - suite rebuffering reduction stays >= 90% (no stall blow-up).
Otherwise REVERT (restore _work/model_backup_9of10; the honest 9/10 stands)."""
import json, glob, os, statistics, sys

R_MAX = 16.0
CLS = ["ewma_throughput", "robust_mpc", "bola_enhanced"]; ML = "advanced_full"


def lin_qoe(res, stall):
    q = [(s.get("target_bitrate") or s.get("bitrate") or 0) / 1000.0 for s in res]
    if not q: return 0.0
    sm = sum(abs(q[i]-q[i-1]) for i in range(1, len(q))) / len(q)
    return sum(q)/len(q) - R_MAX*stall/len(q) - sm


def score(folder):
    per = {}
    stall = {a: 0.0 for a in CLS+[ML]}
    for f in glob.glob(f"{folder}/*.json"):
        try: d = json.load(open(f))
        except: continue
        m = d.get("metadata", {}); a = m.get("algo") or m.get("algorithm"); p = m.get("profile")
        if a not in CLS+[ML] or not p or not d.get("results"): continue
        st = d["summary"].get("stall_seconds", 0) or 0
        per.setdefault(p, {}).setdefault(a, []).append((lin_qoe(d["results"], st), st))
    traces = {}; stall_tot = {a: 0.0 for a in CLS+[ML]}
    for p, algos in per.items():
        if ML not in algos: continue
        mlq = statistics.mean(q for q, _ in algos[ML])
        bc = max(CLS, key=lambda a: statistics.mean(q for q, _ in algos[a]) if a in algos else -9)
        bcq = statistics.mean(q for q, _ in algos[bc])
        traces[p] = {"ml": round(mlq, 3), "bc": round(bcq, 3), "win": mlq >= bcq,
                     "delta": round((mlq-bcq)/abs(bcq)*100, 0) if abs(bcq) > 0.05 else 999}
        for a in algos:
            stall_tot[a] += statistics.mean(s for _, s in algos[a])
    cl_stall = statistics.mean(stall_tot[a] for a in CLS) or 1
    reb = round((1 - stall_tot[ML]/cl_stall)*100, 1)
    return traces, sum(1 for t in traces.values() if t["win"]), reb


base, base_w, base_reb = score("backend/heldout_isolated")
new, new_w, new_reb = score("backend/heldout_iso_v2")

print(f"{'trace':<30}{'baseline ML→Δ':>20}{'retrained ML→Δ':>22}  change")
regress = []
for p in sorted(base):
    b = base[p]; n = new.get(p)
    if not n: print(f"{p:<30}  (missing in retrained)"); continue
    tag = ""
    if b["win"] and not n["win"]: tag = "  <-- REGRESSED to loss"; regress.append(p)
    elif not b["win"] and n["win"]: tag = "  <-- FIXED (now wins)"
    print(f"{p:<30}{b['ml']:>8.2f} ({b['delta']:+.0f}%){n['ml']:>10.2f} ({n['delta']:+.0f}%){tag}")
print(f"\nbaseline: {base_w}/10 wins, rebuffering -{base_reb}%   |   retrained: {new_w}/10 wins, rebuffering -{new_reb}%")

fr = new.get("fake_recovery_mobile", {})
ok = (new_w >= 10 and fr.get("win") and not regress and new_reb >= 90)
print("\n" + "="*68)
if ok:
    print("GATE: PROMOTE — retrained model wins 10/10, fake_recovery fixed, no "
          f"regression, rebuffering -{new_reb}%. Keep the new model.")
else:
    reasons = []
    if new_w < 10: reasons.append(f"only {new_w}/10 wins")
    if not fr.get("win"): reasons.append("fake_recovery still a loss")
    if regress: reasons.append(f"regressed: {', '.join(regress)}")
    if new_reb < 90: reasons.append(f"rebuffering only -{new_reb}%")
    print(f"GATE: REVERT — {'; '.join(reasons)}. Restore _work/model_backup_9of10; the honest 9/10 stands.")
    sys.exit(2)
