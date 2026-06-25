#!/usr/bin/env python3
"""Authoritative paper dataset under the STANDARD linear QoE (Yin/Pensieve).
Reads all four algorithms from one or two result folders, computes per-trace
linear QoE at mu=R_max (primary) and mu=4.3 (sensitivity), the metric-independent
metrics, deltas, tier aggregates and a normalized comparison matrix.
Env: ML_DIR, CL_DIR (defaults to the held-out multi-seed folder when present)."""
import json, glob, os, statistics
from collections import defaultdict

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"; os.chdir(ROOT)
LAD = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
R_MAX = LAD[-1] / 1000.0            # 16 Mb/s, Yin's mu = max ladder bitrate
MU_PRIMARY, MU_SENS = R_MAX, 4.3
# data source: the ISOLATED held-out run (authoritative) if it has data, else preview
HELD = "backend/heldout_isolated"
if len(glob.glob(f"{HELD}/*advanced_full*.json")) >= 10 and os.environ.get("USE_PREVIEW") != "1":
    ML_DIR = CL_DIR = HELD
else:
    ML_DIR = os.environ.get("ML_DIR", "backend/ml_only_all10_v2")
    CL_DIR = os.environ.get("CL_DIR", "backend/dev42_full_3round")
CLASSICS = ["ewma_throughput", "robust_mpc", "bola_enhanced"]
ALL = CLASSICS + ["advanced_full"]
ALGO_LABEL = {"ewma_throughput": "EWMA", "robust_mpc": "RobustMPC",
              "bola_enhanced": "BOLA+tel", "advanced_full": "Proposed ML"}
TIER = {"stable_wifi_easy": "easy", "office_wifi_easy": "easy",
        "fake_recovery_mobile": "medium", "home_evening_mild_congestion": "medium",
        "lte_5g_handover": "medium", "wifi_roam_congested_ap": "medium",
        "dsl_crosstalk_retrain": "hard", "stadium_congestion_collapse": "hard",
        "starlink_obstruction_cluster": "hard", "train_tunnel_fades": "hard"}
NICE = {"stable_wifi_easy": "Stable Wi-Fi", "office_wifi_easy": "Office Wi-Fi",
        "fake_recovery_mobile": "Fake-Recovery Mobile", "home_evening_mild_congestion": "Evening Congestion",
        "lte_5g_handover": "LTE/5G Handover", "wifi_roam_congested_ap": "Wi-Fi Roam (Cong. AP)",
        "dsl_crosstalk_retrain": "DSL Crosstalk", "stadium_congestion_collapse": "Stadium Collapse",
        "starlink_obstruction_cluster": "Starlink Obstruction", "train_tunnel_fades": "Train-Tunnel Fades"}
ORDER = ["stable_wifi_easy", "office_wifi_easy", "fake_recovery_mobile",
         "home_evening_mild_congestion", "lte_5g_handover", "wifi_roam_congested_ap",
         "dsl_crosstalk_retrain", "stadium_congestion_collapse",
         "starlink_obstruction_cluster", "train_tunnel_fades"]

def lin_qoe(results, stall, mu):
    q = [(s.get("target_bitrate") or s.get("bitrate") or 0) / 1000.0 for s in results]
    if not q: return 0.0
    sm = sum(abs(q[i] - q[i-1]) for i in range(1, len(q))) / len(q)
    return sum(q) / len(q) - mu * stall / len(q) - sm

FIELDS = dict(stall="stall_seconds", events="total_stalls", bitrate="mean_bitrate",
              switches="switches", buf="mean_buffer", infer="mean_inference_latency",
              cpu="avgCpu", below2="percent_time_buffer_below_2s")

def collect(folder, algo):
    acc = defaultdict(list)
    for f in glob.glob(f"{folder}/*.json"):
        try: d = json.load(open(f))
        except: continue
        m = d.get("metadata", {}); s = d.get("summary", {})
        a = m.get("algo") or m.get("algorithm"); p = m.get("profile")
        if a != algo or not p or not d.get("results"): continue
        rec = {k: (s.get(v, 0) or 0) for k, v in FIELDS.items()}
        rec["qoe16"] = lin_qoe(d["results"], rec["stall"], MU_PRIMARY)
        rec["qoe43"] = lin_qoe(d["results"], rec["stall"], MU_SENS)
        acc[p].append(rec)
    return acc

ml = collect(ML_DIR, "advanced_full")
cl = {a: collect(CL_DIR, a) for a in CLASSICS}
src = {"advanced_full": ml, **cl}
def mn(rs, k): return statistics.mean(x[k] for x in rs) if rs else 0.0

data = {"ladder": LAD, "algo_label": ALGO_LABEL, "mu_primary": MU_PRIMARY, "mu_sens": MU_SENS,
        "ml_dir": ML_DIR, "cl_dir": CL_DIR, "traces": []}
tdelta = defaultdict(list); tdelta43 = defaultdict(list)
for t in ORDER:
    row = {"key": t, "name": NICE[t], "tier": TIER[t], "algos": {}}
    for a in ALL:
        rs = src[a].get(t, [])
        row["algos"][a] = {k: round(mn(rs, k), 3) for k in list(FIELDS) + ["qoe16", "qoe43"]}
        row["algos"][a]["bitrate_mbps"] = round(mn(rs, "bitrate") / 1000.0, 2)
        row["algos"][a]["n"] = len(rs)
    if not row["algos"]["advanced_full"]["n"]:
        continue  # trace not yet evaluated
    bc = max(CLASSICS, key=lambda a: row["algos"][a]["qoe16"])
    b16 = row["algos"][bc]["qoe16"]; m16 = row["algos"]["advanced_full"]["qoe16"]
    bc43 = max(CLASSICS, key=lambda a: row["algos"][a]["qoe43"])
    b43 = row["algos"][bc43]["qoe43"]; m43 = row["algos"]["advanced_full"]["qoe43"]
    row["best_classic"] = bc
    row["delta16"] = round((m16 - b16) / abs(b16) * 100, 1) if abs(b16) > 0.05 else None  # None when classic collapses
    row["delta16_abs"] = round(m16 - b16, 2)
    row["delta43"] = round((m43 - b43) / abs(b43) * 100, 1) if abs(b43) > 0.05 else None
    row["win16"] = m16 >= b16; row["win43"] = m43 >= b43
    tdelta[TIER[t]].append(row["delta16"] if row["delta16"] is not None else 999)
    tdelta43[TIER[t]].append(row["delta43"] if row["delta43"] is not None else 999)
    data["traces"].append(row)

# grand aggregates
def grand(a):
    g = {}
    for k in list(FIELDS) + ["qoe16", "qoe43", "bitrate_mbps"]:
        g[k] = round(statistics.mean(r["algos"][a][k] for r in data["traces"]), 3)
    g["total_stall"] = round(sum(r["algos"][a]["stall"] for r in data["traces"]), 2)
    g["total_events"] = round(sum(r["algos"][a]["events"] for r in data["traces"]), 1)
    return g
data["grand"] = {a: grand(a) for a in ALL}
g = data["grand"]
clmean_stall = statistics.mean([g[a]["total_stall"] for a in CLASSICS]) or 1
clmean_ev = statistics.mean([g[a]["total_events"] for a in CLASSICS]) or 1
data["aggregate"] = {
    "n_traces": len(data["traces"]),
    "wins16": sum(1 for r in data["traces"] if r["win16"]),
    "wins43": sum(1 for r in data["traces"] if r["win43"]),
    "ml_total_stall_s": g["advanced_full"]["total_stall"],
    "classic_mean_total_stall_s": round(clmean_stall, 1),
    "stall_reduction_pct": round((1 - g["advanced_full"]["total_stall"] / clmean_stall) * 100, 1),
    "event_reduction_pct": round((1 - g["advanced_full"]["total_events"] / clmean_ev) * 100, 1),
    "tier_mean_delta16": {tr: round(statistics.mean([x for x in tdelta[tr] if x != 999]), 1)
                          if [x for x in tdelta[tr] if x != 999] else None for tr in ["easy","medium","hard"]},
}
json.dump(data, open("_work/paper_data_lin.json", "w"), indent=2)

print(f"SOURCE: ML={ML_DIR} CL={CL_DIR} | mu_primary={MU_PRIMARY} mu_sens={MU_SENS}")
print(f"{'trace':<26}{'tier':<7}{'EWMA':>7}{'MPC':>7}{'BOLA':>7}{'ML':>7}{'Δ16%':>7}{'Δ43%':>7}")
for r in data["traces"]:
    a = r["algos"]
    d16 = f"{r['delta16']:+.0f}" if r["delta16"] is not None else "cl~0"
    d43 = f"{r['delta43']:+.0f}" if r["delta43"] is not None else "cl~0"
    print(f"{r['name']:<26}{r['tier']:<7}{a['ewma_throughput']['qoe16']:>7.2f}{a['robust_mpc']['qoe16']:>7.2f}"
          f"{a['bola_enhanced']['qoe16']:>7.2f}{a['advanced_full']['qoe16']:>7.2f}{d16:>7}{d43:>7}")
ag = data["aggregate"]
print(f"\nML wins {ag['wins16']}/{ag['n_traces']} at mu=R_max | {ag['wins43']}/{ag['n_traces']} at mu=4.3 | "
      f"rebuffering -{ag['stall_reduction_pct']}% | events -{ag['event_reduction_pct']}%")
print("written _work/paper_data_lin.json")

# ---- BRIDGE: emit paper_data.json in the schema the paper/chart builders expect,
# with REAL linear-QoE values + real measured inference/CPU/efficiency. Nothing is
# hardcoded: every figure in the paper is computed here from the isolated results.
def _qpm(a):
    b = data["grand"][a]["bitrate_mbps"]
    return round(data["grand"][a]["qoe16"] / b, 3) if b > 0 else 0.0

old = {"ladder": LAD, "algo_label": ALGO_LABEL, "mu_primary": MU_PRIMARY, "mu_sens": MU_SENS,
       "traces": [], "grand": {}, "aggregate": {}, "radar": {}}
for r in data["traces"]:
    if r["delta16"] is not None:
        dp = r["delta16"]
    else:  # best classic collapsed to ~0; report bounded gap, prose notes the collapse
        gap = r["algos"]["advanced_full"]["qoe16"] - r["algos"][r["best_classic"]]["qoe16"]
        dp = round(gap / 0.1 * 100, 0)
    tr = {"key": r["key"], "name": r["name"], "tier": r["tier"], "delta_pct": dp,
          "positive": r["win16"], "best_classic": r["best_classic"], "algos": {}}
    for a in ALL:
        s = r["algos"][a]
        tr["algos"][a] = {"qoe": s["qoe16"], "qoe43": s["qoe43"], "stall": s["stall"],
                          "events": s["events"], "bitrate": s["bitrate"], "bitrate_mbps": s["bitrate_mbps"],
                          "switches": s["switches"], "buf": s["buf"], "below2": s["below2"],
                          "infer": s["infer"], "cpu": s["cpu"], "n": s["n"]}
    old["traces"].append(tr)
for a in ALL:
    G = data["grand"][a]
    old["grand"][a] = {"qoe": G["qoe16"], "qoe43": G["qoe43"], "total_stall": G["total_stall"],
                       "total_events": G["total_events"], "bitrate": G["bitrate"], "bitrate_mbps": G["bitrate_mbps"],
                       "qoe_per_mbps": _qpm(a), "switches": G["switches"], "buf": G["buf"],
                       "below2": G["below2"], "infer": G["infer"], "cpu": G["cpu"],
                       "capture": round(max(0.0, G["qoe16"]) / R_MAX * 100, 1),  # net QoE as % of 4K max
                       "instab": round(G["switches"], 1)}                         # rung switches / session
tier_qoe = {a: {} for a in ALL}
for tier in ["easy", "medium", "hard"]:
    trs = [r for r in data["traces"] if r["tier"] == tier]
    for a in ALL:
        tier_qoe[a][tier] = round(statistics.mean([r["algos"][a]["qoe16"] for r in trs]), 3) if trs else 0.0
old["aggregate"] = {
    "wins_of_10": data["aggregate"]["wins16"], "n_traces": data["aggregate"]["n_traces"],
    "wins_sens": data["aggregate"]["wins43"], "tier_mean_delta": data["aggregate"]["tier_mean_delta16"],
    "tier_qoe": tier_qoe, "stall_reduction_pct": data["aggregate"]["stall_reduction_pct"],
    "event_reduction_pct": data["aggregate"]["event_reduction_pct"],
    "ml_total_stall_s": data["aggregate"]["ml_total_stall_s"],
    "classic_mean_total_stall_s": data["aggregate"]["classic_mean_total_stall_s"]}
def _nhi(vs): m = max(vs) or 1; return [round(v / m, 3) for v in vs]
def _nlo(vs): m = max(vs) or 1; return [round(1 - v / m, 3) for v in vs]
qv = [data["grand"][a]["qoe16"] for a in ALL]; sv = [data["grand"][a]["total_stall"] for a in ALL]
bv = [data["grand"][a]["bitrate_mbps"] for a in ALL]; b2 = [data["grand"][a]["below2"] for a in ALL]
ev = [_qpm(a) for a in ALL]
crit = {"QoE": _nhi(qv), "Rebuffering avoidance": _nlo(sv), "Bitrate": _nhi(bv),
        "Buffer stability": _nlo(b2), "Efficiency": _nhi(ev)}
old["radar"] = {c: {a: crit[c][i] for i, a in enumerate(ALL)} for c in crit}
old["star"] = next((tr for tr in old["traces"] if tr["key"] == "starlink_obstruction_cluster"), old["traces"][0] if old["traces"] else None)
json.dump(old, open("_work/paper_data.json", "w"), indent=2)
G = old["grand"]["advanced_full"]
print(f"written _work/paper_data.json (bridge) | REAL: ML inference {G['infer']:.1f} ms, "
      f"CPU {G['cpu']:.1f}%, QoE/Mbps {G['qoe_per_mbps']:.2f}, wins {old['aggregate']['wins_of_10']}/{old['aggregate']['n_traces']}")
