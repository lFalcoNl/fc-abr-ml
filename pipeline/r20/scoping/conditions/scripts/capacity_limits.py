"""Share of R19 windows that would be capacity-limited at a given top-rung bitrate.
Input: draw19_windows.npz (cap kbit/s per second, 240 s). Session = first 160 s (76 x 2-s segments = 152 s of media + start).
Usage: python3 -I capacity_limits.py NPZ WINDOWS_JSON OUT_JSON"""
import sys, json, numpy as np
z = np.load(sys.argv[1], allow_pickle=True)
W = json.load(open(sys.argv[2]))
strat = np.array([w["stratum"] for w in W]); ids = np.arange(len(W))
cap = z["cap"][:, :160] / 1000.0  # Mbit/s
def mov(a, n):
    c = np.cumsum(np.concatenate([np.zeros((a.shape[0], 1)), a], 1), 1)
    return (c[:, n:] - c[:, :-n]) / n
m4, m10 = mov(cap, 4), mov(cap, 10)
med, mean, p10, p25 = np.median(cap, 1), cap.mean(1), np.quantile(m4, 0.10, 1), np.quantile(m4, 0.25, 1)
tops = [6, 8, 10, 12, 16, 20, 25, 35, 50]
out = {"tops_mbps": tops, "defs": {
    "median_below": "window median capacity < top",
    "some10": "4-s mean capacity < top for >= 10% of the session (p10 of the 4-s moving mean < top)",
    "some25": "same for >= 25% of the session",
    "any10s": "some 10-s stretch with mean capacity < top",
    "need1.25_some10": "p10 of 4-s mean < 1.25 x top (a controller needs headroom to hold the rung)",
    "mean_frac_time": "mean share of seconds with 4-s mean capacity < top"}, "strata": {}}
for s in ("normal", "slow"):
    for half, sel in (("all", strat == s), ("A", (strat == s) & (ids % 2 == 0)), ("B", (strat == s) & (ids % 2 == 1))):
        r = {"n": int(sel.sum()), "capacity_mbps_quantiles_of_window_median": {q: round(float(np.quantile(med[sel], q / 100)), 2) for q in (1, 5, 10, 20, 25, 30, 40, 50, 60, 75, 90)},
             "p10_4s_quantiles": {q: round(float(np.quantile(p10[sel], q / 100)), 2) for q in (5, 10, 20, 30, 40, 50, 75)}}
        for t in tops:
            r[str(t)] = {"median_below": round(float((med[sel] < t).mean()) * 100, 1), "some10": round(float((p10[sel] < t).mean()) * 100, 1),
                         "some25": round(float((p25[sel] < t).mean()) * 100, 1), "any10s": round(float((m10[sel].min(1) < t).mean()) * 100, 1),
                         "need1.25_some10": round(float((p10[sel] < 1.25 * t).mean()) * 100, 1),
                         "mean_frac_time": round(float((m4[sel] < t).mean()) * 100, 1)}
        out["strata"][f"{s}_{half}"] = r
json.dump(out, open(sys.argv[3], "w"), indent=1)
for k, r in out["strata"].items():
    print(k, "n", r["n"], "median-cap quantiles", r["capacity_mbps_quantiles_of_window_median"])
    print("   top  med<  some10 some25 any10s 1.25x  time%")
    for t in tops:
        x = r[str(t)]; print(f"   {t:3d} {x['median_below']:5.1f} {x['some10']:6.1f} {x['some25']:6.1f} {x['any10s']:6.1f} {x['need1.25_some10']:6.1f} {x['mean_frac_time']:6.1f}")
