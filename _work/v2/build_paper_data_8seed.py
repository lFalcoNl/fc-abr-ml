#!/usr/bin/env python3
"""Paper v2 dataset (8 held-out seeds) under the STANDARD linear QoE
(Yin/Pensieve), adapted from _work/scripts/build_paper_data.py with the data
source pointed at the merged frozen evidence _work/eval_ext5_merged
(= backend/heldout_isolated seeds {8,29,47,61} + pre-registered extension
backend/heldout_isolated_ext seeds {13,37,71,91}; 10 scenarios x 8 seeds x
4 algos). Conventions preserved: per-scenario means over seeds; 'grand'
aggregates = sum/mean of per-scenario means; qoe_per_mbps on delivered
bitrate. Integrity fix vs the 4-seed script: ALL derived quantities (deltas,
grand totals, reductions, radar, capture, qoe_per_mbps) are computed at FULL
precision and rounded only for display; full-precision copies are exported
under grand[algo]["exact"] for downstream exact computations (fig_gap).
Outputs: _work/v2/paper_data_lin_8seed.json (rich) and
         _work/v2/paper_data_8seed.json (bridge schema for the chart builder).
"""
import json, glob, os, statistics
from collections import defaultdict

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"; os.chdir(ROOT)
LAD = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
R_MAX = LAD[-1] / 1000.0            # 16 Mb/s, Yin's mu = max ladder bitrate
MU_PRIMARY, MU_SENS = R_MAX, 4.3
# data source: the merged frozen 8-seed evidence (READ-ONLY)
SRC = "_work/eval_ext5_merged"
ML_DIR = CL_DIR = SRC
OUT_LIN = "_work/v2/paper_data_lin_8seed.json"
OUT_BRIDGE = "_work/v2/paper_data_8seed.json"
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
        rec["seed"] = m.get("seed")
        acc[p].append(rec)
    return acc

ml = collect(ML_DIR, "advanced_full")
cl = {a: collect(CL_DIR, a) for a in CLASSICS}
src = {"advanced_full": ml, **cl}
seeds = sorted({r["seed"] for alg in src.values() for rs in alg.values() for r in rs})
def mn(rs, k): return statistics.mean(x[k] for x in rs) if rs else 0.0

KEYS = list(FIELDS) + ["qoe16", "qoe43"]
FULL = {}                    # FULL[trace][algo][key] -> full-precision seed-mean
data = {"ladder": LAD, "algo_label": ALGO_LABEL, "mu_primary": MU_PRIMARY, "mu_sens": MU_SENS,
        "ml_dir": ML_DIR, "cl_dir": CL_DIR, "seeds": seeds, "n_seeds": len(seeds), "traces": []}
tdelta = defaultdict(list); tdelta43 = defaultdict(list)
for t in ORDER:
    fp = {}
    row = {"key": t, "name": NICE[t], "tier": TIER[t], "algos": {}}
    for a in ALL:
        rs = src[a].get(t, [])
        fp[a] = {k: mn(rs, k) for k in KEYS}
        fp[a]["bitrate_mbps"] = fp[a]["bitrate"] / 1000.0
        fp[a]["n"] = len(rs)
        row["algos"][a] = {k: round(fp[a][k], 3) for k in KEYS}
        row["algos"][a]["bitrate_mbps"] = round(fp[a]["bitrate_mbps"], 2)
        row["algos"][a]["n"] = len(rs)
    if not row["algos"]["advanced_full"]["n"]:
        continue  # trace not evaluated
    # deltas/wins from FULL precision (rounded only for display)
    bc = max(CLASSICS, key=lambda a: fp[a]["qoe16"])
    b16 = fp[bc]["qoe16"]; m16 = fp["advanced_full"]["qoe16"]
    bc43 = max(CLASSICS, key=lambda a: fp[a]["qoe43"])
    b43 = fp[bc43]["qoe43"]; m43 = fp["advanced_full"]["qoe43"]
    row["best_classic"] = bc
    row["delta16"] = round((m16 - b16) / abs(b16) * 100, 1) if abs(b16) > 0.05 else None  # None when classic collapses
    row["delta16_abs"] = round(m16 - b16, 2)
    row["delta43"] = round((m43 - b43) / abs(b43) * 100, 1) if abs(b43) > 0.05 else None
    row["win16"] = m16 >= b16; row["win43"] = m43 >= b43
    tdelta[TIER[t]].append(row["delta16"] if row["delta16"] is not None else 999)
    tdelta43[TIER[t]].append(row["delta43"] if row["delta43"] is not None else 999)
    FULL[t] = fp
    data["traces"].append(row)

# grand aggregates: full precision first, round only for the JSON display copy
GKEYS = KEYS + ["bitrate_mbps"]
def grand_full(a):
    g = {k: statistics.mean(FULL[r["key"]][a][k] for r in data["traces"]) for k in GKEYS}
    g["total_stall"] = sum(FULL[r["key"]][a]["stall"] for r in data["traces"])
    g["total_events"] = sum(FULL[r["key"]][a]["events"] for r in data["traces"])
    return g
GF = {a: grand_full(a) for a in ALL}
def grand_round(a):
    g = {k: round(GF[a][k], 3) for k in GKEYS}
    g["total_stall"] = round(GF[a]["total_stall"], 2)
    g["total_events"] = round(GF[a]["total_events"], 3)  # multiples of 1/8: exact at 3 dp
    return g
data["grand"] = {a: grand_round(a) for a in ALL}
clmean_stall = statistics.mean([GF[a]["total_stall"] for a in CLASSICS]) or 1
clmean_ev = statistics.mean([GF[a]["total_events"] for a in CLASSICS]) or 1
data["aggregate"] = {
    "n_traces": len(data["traces"]), "n_seeds": len(seeds), "seeds": seeds,
    "wins16": sum(1 for r in data["traces"] if r["win16"]),
    "wins43": sum(1 for r in data["traces"] if r["win43"]),
    "ml_total_stall_s": round(GF["advanced_full"]["total_stall"], 2),
    "classic_mean_total_stall_s": round(clmean_stall, 1),
    "stall_reduction_pct": round((1 - GF["advanced_full"]["total_stall"] / clmean_stall) * 100, 1),
    "event_reduction_pct": round((1 - GF["advanced_full"]["total_events"] / clmean_ev) * 100, 1),
    "tier_mean_delta16": {tr: round(statistics.mean([x for x in tdelta[tr] if x != 999]), 1)
                          if [x for x in tdelta[tr] if x != 999] else None for tr in ["easy","medium","hard"]},
}
json.dump(data, open(OUT_LIN, "w"), indent=2)

print(f"SOURCE: {SRC} | seeds={seeds} | mu_primary={MU_PRIMARY} mu_sens={MU_SENS}")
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
print(f"written {OUT_LIN}")

# ---- BRIDGE: emit paper_data_8seed.json in the schema the chart builder expects,
# with REAL linear-QoE values + real measured inference/CPU/efficiency. Nothing is
# hardcoded: every figure in the paper is computed here from the merged evidence.
def _qpm_full(a):
    b = GF[a]["bitrate_mbps"]
    return GF[a]["qoe16"] / b if b > 0 else 0.0

old = {"ladder": LAD, "algo_label": ALGO_LABEL, "mu_primary": MU_PRIMARY, "mu_sens": MU_SENS,
       "n_seeds": len(seeds), "seeds": seeds, "source": SRC,
       "traces": [], "grand": {}, "aggregate": {}, "radar": {}}
for r in data["traces"]:
    fp = FULL[r["key"]]
    if r["delta16"] is not None:
        dp = r["delta16"]
    else:  # best classic collapsed to ~0; report bounded gap, prose notes the collapse
        gap = fp["advanced_full"]["qoe16"] - fp[r["best_classic"]]["qoe16"]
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
                       "qoe_per_mbps": round(_qpm_full(a), 3), "switches": G["switches"], "buf": G["buf"],
                       "below2": G["below2"], "infer": G["infer"], "cpu": G["cpu"],
                       "capture": round(max(0.0, GF[a]["qoe16"]) / R_MAX * 100, 1),  # net QoE as % of 4K max
                       "instab": round(GF[a]["switches"], 1),                        # rung switches / session
                       # FULL-precision copies for downstream exact computations (fig_gap):
                       "exact": {"qoe": GF[a]["qoe16"], "qoe43": GF[a]["qoe43"],
                                 "total_stall": GF[a]["total_stall"], "total_events": GF[a]["total_events"],
                                 "bitrate_mbps": GF[a]["bitrate_mbps"], "below2": GF[a]["below2"],
                                 "qoe_per_mbps": _qpm_full(a), "infer": GF[a]["infer"], "cpu": GF[a]["cpu"]}}
tier_qoe = {a: {} for a in ALL}
for tier in ["easy", "medium", "hard"]:
    trs = [r for r in data["traces"] if r["tier"] == tier]
    for a in ALL:
        tier_qoe[a][tier] = round(statistics.mean([FULL[r["key"]][a]["qoe16"] for r in trs]), 3) if trs else 0.0
old["aggregate"] = {
    "wins_of_10": data["aggregate"]["wins16"], "n_traces": data["aggregate"]["n_traces"],
    "n_seeds": len(seeds), "seeds": seeds,
    "wins_sens": data["aggregate"]["wins43"], "tier_mean_delta": data["aggregate"]["tier_mean_delta16"],
    "tier_qoe": tier_qoe, "stall_reduction_pct": data["aggregate"]["stall_reduction_pct"],
    "event_reduction_pct": data["aggregate"]["event_reduction_pct"],
    "ml_total_stall_s": data["aggregate"]["ml_total_stall_s"],
    "classic_mean_total_stall_s": data["aggregate"]["classic_mean_total_stall_s"]}
def _nhi(vs): m = max(vs) or 1; return [round(v / m, 3) for v in vs]
def _nlo(vs): m = max(vs) or 1; return [round(1 - v / m, 3) for v in vs]
qv = [GF[a]["qoe16"] for a in ALL]; sv = [GF[a]["total_stall"] for a in ALL]
bv = [GF[a]["bitrate_mbps"] for a in ALL]; b2 = [GF[a]["below2"] for a in ALL]
ev = [_qpm_full(a) for a in ALL]
crit = {"QoE": _nhi(qv), "Rebuffering avoidance": _nlo(sv), "Bitrate": _nhi(bv),
        "Buffer stability": _nlo(b2), "Efficiency": _nhi(ev)}
old["radar"] = {c: {a: crit[c][i] for i, a in enumerate(ALL)} for c in crit}
old["star"] = next((tr for tr in old["traces"] if tr["key"] == "starlink_obstruction_cluster"), old["traces"][0] if old["traces"] else None)
json.dump(old, open(OUT_BRIDGE, "w"), indent=2)
G = old["grand"]["advanced_full"]
print(f"written {OUT_BRIDGE} (bridge) | REAL: ML inference {G['infer']:.1f} ms, "
      f"CPU {G['cpu']:.1f}%, QoE/Mbps {G['qoe_per_mbps']:.2f}, wins {old['aggregate']['wins_of_10']}/{old['aggregate']['n_traces']}")
