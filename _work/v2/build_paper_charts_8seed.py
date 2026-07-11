#!/usr/bin/env python3
"""Professional paper figures (10) for PAPER v2 from _work/v2/paper_data_8seed.json
-> _work/v2/charts_8seed/.  Copy of _work/scripts/build_paper_charts.py with:
  * input  = _work/v2/paper_data_8seed.json (8-seed merged frozen evidence)
  * output = _work/v2/charts_8seed
  * data-dependent label changes ONLY (documented inline with '# V2:'):
      - fig_qoe title states the seed count (8) from the data
      - fig_improvement title reworded: ML is NOT positive in every scenario
        at 8 seeds (9 of 10; home_evening -4%) - counts taken from the data
      - fig_aggregate suptitle states scenarios x seeds from the data
      - fig_gap percentages computed from FULL-precision grand values
        (grand[a]["exact"]), not pre-rounded display values; title kept only
        if every bar is verified positive, else neutral fallback
      - fig_frontier 'ideal corner' annotation placed from the data instead
        of hardcoded 4-seed coordinates
All chart geometry, colors, fonts and remaining wording are unchanged."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
os.chdir(ROOT)
OUT = "_work/v2/charts_8seed"
os.makedirs(OUT, exist_ok=True)
d = json.load(open("_work/v2/paper_data_8seed.json"))
g = d["grand"]; agg = d["aggregate"]
N_SEEDS = agg.get("n_seeds", len(d.get("seeds", []))) or 8   # V2: from data

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 11, "axes.titlesize": 12, "axes.labelsize": 11,
    "legend.fontsize": 9.5, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "axes.spines.top": False, "axes.spines.right": False,
    "figure.dpi": 150, "savefig.dpi": 200, "savefig.bbox": "tight",
})
ALGOS = ["ewma_throughput", "robust_mpc", "bola_enhanced", "advanced_full"]
LABEL = d["algo_label"]
COL = {"ewma_throughput": "#9aa7b4", "robust_mpc": "#5b7aa6",
       "bola_enhanced": "#7d8fa0", "advanced_full": "#c0392b"}
traces = d["traces"]
short = [t["name"].replace(" (Cong. AP)", "").replace("Obstruction", "Obstr.").replace("Congestion", "Cong.") for t in traces]
x = np.arange(len(traces)); w = 0.2

def tier_bands(ax):
    tiers = [t["tier"] for t in traces]
    cols = {"easy": "#f2f7f2", "medium": "#fbf6ee", "hard": "#f7eeee"}
    i = 0
    while i < len(tiers):
        j = i
        while j + 1 < len(tiers) and tiers[j + 1] == tiers[i]:
            j += 1
        ax.axvspan(i - 0.5, j + 0.5, color=cols[tiers[i]], zorder=0)
        ax.text((i + j) / 2, ax.get_ylim()[1] * 0.97, tiers[i].upper(), ha="center",
                va="top", fontsize=8, color="#999", style="italic")
        i = j + 1

def grouped(metric, ylabel, title, fname, scale=1.0, mbps=False):
    fig, ax = plt.subplots(figsize=(9.2, 3.9))
    for k, a in enumerate(ALGOS):
        vals = [t["algos"][a][metric] / (1000 if mbps else 1) * scale for t in traces]
        ax.bar(x + (k - 1.5) * w, vals, w, label=LABEL[a], color=COL[a], edgecolor="white", linewidth=0.4)
    ax.set_ylabel(ylabel); ax.set_title(title)
    ax.set_xticks(x); ax.set_xticklabels(short, rotation=30, ha="right")
    if metric == "qoe":
        allq = [t["algos"][a2]["qoe"] for t in traces for a2 in ALGOS]
        ax.set_ylim(min(0, min(allq)) - 1, max(allq) + 1.5)
        ax.axhline(0, color="#999", lw=0.6); tier_bands(ax)
    ax.legend(ncol=4, loc="upper center", frameon=False, bbox_to_anchor=(0.5, 1.16))
    fig.savefig(f"{OUT}/{fname}"); plt.close(fig)

# 1 QoE per scenario
# V2: seed count stated from the data (was "held-out seeds, mean")
grouped("qoe", "Session linear QoE (Mb/s)", f"Linear QoE by scenario (mean over {N_SEEDS} held-out seeds)", "fig_qoe.png")
# 2 improvement
fig, ax = plt.subplots(figsize=(9.2, 3.8))
deltas = [t["delta_pct"] for t in traces]
ax.bar(x, deltas, 0.6, color=["#c0392b" if v >= 0 else "#7f7f7f" for v in deltas], edgecolor="white")
ax.axhline(0, color="#333", lw=0.8)
for xi, v in zip(x, deltas):
    ax.text(xi, v + (8 if v >= 0 else -12), f"{v:+.0f}%", ha="center", fontsize=8, color="#333")
ax.set_ylabel("ML QoE improvement vs best classic (%)")
# V2: title reworded - at 8 seeds ML is not ahead in every scenario
# (was "Per-scenario advantage of the Proposed ML over the best classical baseline")
n_pos = sum(1 for v in deltas if v >= 0)
ax.set_title(f"Per-scenario QoE delta of the Proposed ML vs the best classical baseline "
             f"(positive in {n_pos} of {len(deltas)})")
ax.set_xticks(x); ax.set_xticklabels(short, rotation=30, ha="right")
ax.set_ylim(min(deltas) - 25, max(deltas) + 45)
fig.savefig(f"{OUT}/fig_improvement.png"); plt.close(fig)
# 3 stall, 4 bitrate
grouped("stall", "Rebuffering time (s / 120 s)", f"Stall duration by scenario — ML cuts total rebuffering {agg['stall_reduction_pct']:.0f}%", "fig_stall.png")
grouped("bitrate", "Mean delivered bitrate (Mbps)", "Delivered video quality (mean rung) by scenario", "fig_bitrate.png", mbps=True)

# 5 QoE by tier
fig, ax = plt.subplots(figsize=(6.4, 3.8))
tiers = ["easy", "medium", "hard"]; xb = np.arange(3)
for k, a in enumerate(ALGOS):
    ax.bar(xb + (k - 1.5) * w, [d["aggregate"]["tier_qoe"][a][tr] for tr in tiers], w,
           label=LABEL[a], color=COL[a], edgecolor="white", linewidth=0.4)
_tv = [d["aggregate"]["tier_qoe"][a][tr] for a in ALGOS for tr in tiers]
ax.set_ylabel("Mean session linear QoE (Mb/s)"); ax.set_title("Linear QoE by difficulty tier"); ax.set_ylim(min(0, min(_tv)) - 0.5, max(_tv) + 1)
ax.set_xticks(xb); ax.set_xticklabels([t.capitalize() for t in tiers]); ax.legend(ncol=2, frameon=False, fontsize=9)
fig.savefig(f"{OUT}/fig_qoe_tier.png"); plt.close(fig)

# 6 RADAR (multi-criterion)
crit = list(d["radar"].keys())
ang = np.linspace(0, 2 * np.pi, len(crit), endpoint=False).tolist(); ang += ang[:1]
fig, ax = plt.subplots(figsize=(6.6, 6.0), subplot_kw=dict(polar=True))
for a in ALGOS:
    vals = [d["radar"][c][a] for c in crit]; vals += vals[:1]
    lw = 2.4 if a == "advanced_full" else 1.3
    ax.plot(ang, vals, color=COL[a], linewidth=lw, label=LABEL[a])
    if a == "advanced_full":
        ax.fill(ang, vals, color=COL[a], alpha=0.12)
ax.set_xticks(ang[:-1]); ax.set_xticklabels(crit, fontsize=9)
ax.set_yticks([0.25, 0.5, 0.75, 1.0]); ax.set_yticklabels(["0.25", "0.50", "0.75", "1.0"], fontsize=7.5)
ax.set_ylim(0, 1.0)
ax.set_title("Normalized multi-criterion comparison (1.0 = best across methods)", pad=22)
ax.legend(loc="upper right", bbox_to_anchor=(1.28, 1.12), frameon=False, fontsize=9)
fig.savefig(f"{OUT}/fig_radar.png"); plt.close(fig)

# 7 quality-stability FRONTIER (bitrate vs total stall)
fig, ax = plt.subplots(figsize=(6.6, 4.4))
for a in ALGOS:
    bx = g[a]["bitrate"] / 1000; sy = g[a]["total_stall"]
    ax.scatter(bx, sy, s=180 if a == "advanced_full" else 120, color=COL[a],
               edgecolor="white", linewidth=1.2, zorder=3, marker="*" if a == "advanced_full" else "o")
    ax.annotate(LABEL[a], (bx, sy), textcoords="offset points",
                xytext=(8, 8 if a != "robust_mpc" else -14), fontsize=9.5,
                fontweight="bold" if a == "advanced_full" else "normal", color=COL[a])
ax.set_xlabel("Mean delivered bitrate (Mbps)  →  higher is better")
ax.set_ylabel("Total rebuffering (s)  →  lower is better")
ax.set_title("Quality–stability trade-off frontier (whole suite)")
ax.invert_yaxis()
# V2: 'ideal corner' placed from the data (was hardcoded 4-seed coords (4.4, 6))
_bx = [g[a]["bitrate"] / 1000 for a in ALGOS]; _sy = [g[a]["total_stall"] for a in ALGOS]
ax.annotate("ideal\ncorner", (max(_bx), min(_sy) + 0.04 * (max(_sy) - min(_sy))),
            fontsize=8, color="#2e7d32", ha="center")
ax.grid(True, alpha=0.25)
fig.savefig(f"{OUT}/fig_frontier.png"); plt.close(fig)

# 8 aggregate summary (3 panels: QoE, stall, events)
fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.4))
panels = [("qoe", "Mean QoE (↑)", 1), ("total_stall", "Total stall, s (↓)", 1),
          ("total_events", "Stall events (↓)", 1)]
for ax, (m, lab, sc) in zip(axes, panels):
    vals = [g[a][m] * sc for a in ALGOS]
    ax.bar([LABEL[a] for a in ALGOS], vals, color=[COL[a] for a in ALGOS], edgecolor="white")
    ax.set_title(lab, fontsize=10.5)
    ax.set_xticklabels([LABEL[a] for a in ALGOS], rotation=25, ha="right", fontsize=8)
    for i, v in enumerate(vals):
        ax.text(i, v, f"{v:.0f}" if v >= 10 else f"{v:.1f}", ha="center", va="bottom", fontsize=8)
# V2: suptitle states scenarios x seeds from the data (was "held-out seeds")
fig.suptitle(f"Suite-aggregate comparison ({len(traces)} scenarios × {N_SEEDS} held-out seeds)", fontsize=11.5)
fig.tight_layout(rect=[0, 0, 1, 0.94])
fig.savefig(f"{OUT}/fig_aggregate.png"); plt.close(fig)

# 9 QoE component decomposition (base quality vs penalties)
fig, ax = plt.subplots(figsize=(7.2, 3.8))
xb = np.arange(len(ALGOS))
base = [g[a]["capture"] for a in ALGOS]          # quality opportunity captured (%)
instab = [g[a]["instab"] for a in ALGOS]
ax.bar(xb - 0.2, base, 0.4, label="Net quality captured (% of 4K max)", color="#5b7aa6", edgecolor="white")
ax2 = ax.twinx()
ax2.bar(xb + 0.2, instab, 0.4, label="Rung switches / session", color="#c0392b", edgecolor="white")
ax.set_xticks(xb); ax.set_xticklabels([LABEL[a] for a in ALGOS])
ax.set_ylabel("Net quality captured (% of 4K max)"); ax2.set_ylabel("Rung switches / session")
ax.set_title("Net quality captured vs rung-switch activity")
ax.legend(loc="upper left", frameon=False, fontsize=8.5); ax2.legend(loc="upper right", frameon=False, fontsize=8.5)
fig.savefig(f"{OUT}/fig_components.png"); plt.close(fig)

# 10 efficiency / scalability (QoE-per-Mbps + inference latency)
fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.6))
axes[0].bar([LABEL[a] for a in ALGOS], [g[a]["qoe_per_mbps"] for a in ALGOS],
            color=[COL[a] for a in ALGOS], edgecolor="white")
axes[0].set_title("QoE efficiency (QoE per Mbps, ↑)", fontsize=10.5)
axes[0].set_xticklabels([LABEL[a] for a in ALGOS], rotation=25, ha="right", fontsize=8)
axes[1].bar([LABEL[a] for a in ALGOS], [g[a]["infer"] for a in ALGOS],
            color=[COL[a] for a in ALGOS], edgecolor="white")
axes[1].axhline(1000, color="#888", ls="--", lw=0.8)
axes[1].text(0.1, 700, "1 s decision budget", fontsize=8, color="#666")
axes[1].set_title("Per-decision inference latency (ms, log)", fontsize=10.5)
axes[1].set_yscale("log"); axes[1].set_xticklabels([LABEL[a] for a in ALGOS], rotation=25, ha="right", fontsize=8)
fig.suptitle("Computational efficiency and deployment scalability", fontsize=11.5)
fig.tight_layout(rect=[0, 0, 1, 0.93])
fig.savefig(f"{OUT}/fig_efficiency.png"); plt.close(fig)

# 11 PERFORMANCE-GAP summary (ML advantage vs BEST classical baseline, key metrics)
# V2: computed from FULL-precision grand values (grand[a]["exact"]) so no
# rounding-then-computing; the stall-events bar in particular uses exact
# un-pre-rounded event counts.
gx = {a: g[a].get("exact", g[a]) for a in ALGOS}
ml = gx["advanced_full"]
gaps = [
    ("Higher quality\n(mean QoE)", (ml["qoe"] / max(gx[a]["qoe"] for a in ALGOS[:3]) - 1) * 100, True),
    ("Less rebuffering\n(stall time)", (1 - ml["total_stall"] / min(gx[a]["total_stall"] for a in ALGOS[:3])) * 100, True),
    ("Fewer stall events", (1 - ml["total_events"] / min(gx[a]["total_events"] for a in ALGOS[:3])) * 100, True),
    ("Better buffer stability\n(less time < 2 s)", (1 - ml["below2"] / min(gx[a]["below2"] for a in ALGOS[:3])) * 100, True),
    ("Higher bandwidth efficiency\n(QoE per Mbps vs MPC/BOLA)", (ml["qoe_per_mbps"] / max(gx["robust_mpc"]["qoe_per_mbps"], gx["bola_enhanced"]["qoe_per_mbps"]) - 1) * 100, True),
]
fig, ax = plt.subplots(figsize=(8.4, 4.0))
labels = [x[0] for x in gaps]; vals = [x[1] for x in gaps]
yb = np.arange(len(labels))[::-1]
bars = ax.barh(yb, vals, 0.6, color="#2e7d32", edgecolor="white")
for y, v in zip(yb, vals):
    ax.text(v + 2, y, f"{v:+.0f}% better", va="center",
            ha="left", fontsize=10, fontweight="bold", color="#1b5e20")
ax.set_yticks(yb); ax.set_yticklabels(labels, fontsize=9.5)
ax.axvline(0, color="#333", lw=0.8)
ax.set_xlabel("How much better the Proposed ML is than the best classical baseline (%). Longer bar = ML is better.")
# V2: 'every key metric' kept ONLY because every bar is verified positive on the
# 8-seed data at run time; falls back to neutral wording otherwise.
if all(v > 0 for v in vals):
    ax.set_title("On every key metric, the Proposed ML outperforms the strongest classical baseline")
else:
    ax.set_title("Proposed ML vs the strongest classical baseline on key metrics")
ax.set_xlim(0, max(vals) + 28)
fig.savefig(f"{OUT}/fig_gap.png"); plt.close(fig)

# 12 comparison HEATMAP (normalized criteria x methods)
crit = list(d["radar"].keys())
M = np.array([[d["radar"][c][a] for a in ALGOS] for c in crit])
fig, ax = plt.subplots(figsize=(7.0, 4.2))
im = ax.imshow(M, cmap="RdYlGn", vmin=0, vmax=1, aspect="auto")
ax.set_xticks(range(len(ALGOS))); ax.set_xticklabels([LABEL[a] for a in ALGOS], fontsize=9.5)
ax.set_yticks(range(len(crit))); ax.set_yticklabels(crit, fontsize=9.5)
for i in range(len(crit)):
    for j in range(len(ALGOS)):
        ax.text(j, i, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=9,
                color="black" if 0.25 < M[i, j] < 0.8 else "white", fontweight="bold" if j == 3 else "normal")
ax.set_title("Normalized criterion scores (1.00 = best across methods)")
cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.03); cb.ax.tick_params(labelsize=8)
fig.tight_layout()
fig.savefig(f"{OUT}/fig_heatmap.png"); plt.close(fig)

print("charts written:", len(os.listdir(OUT)))
for f in sorted(os.listdir(OUT)):
    print("  ", f)
print("fig_gap bars (exact, %):", [f"{v:+.2f}" for v in vals])
print("fig_improvement positives:", n_pos, "of", len(deltas))
