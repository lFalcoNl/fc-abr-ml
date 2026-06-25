#!/usr/bin/env python3
"""Architecture diagram of the proposed controller (supervisor comment 10):
telemetry -> 44x10 features -> normalise -> 2-layer LSTM + attention -> 5 heads
-> causal safety-and-capture layer -> rung on the 4K ladder. Saved to the paper's
chart directory as fig_model_architecture.png."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/scopus/final_versions/charts_v2"
os.makedirs(OUT, exist_ok=True)

BLUE, GREY, RED, GREEN, INK = "#2c5f8a", "#5b6b7a", "#b3402f", "#2e7d52", "#1a1a1a"
fig, ax = plt.subplots(figsize=(8.6, 8.4)); ax.set_xlim(0, 10); ax.set_ylim(0, 12.6); ax.axis("off")


def box(x, y, w, h, text, fc="#eef3f8", ec=BLUE, fs=9.5, bold=False, tc=INK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.10",
                                linewidth=1.3, edgecolor=ec, facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            color=tc, fontweight="bold" if bold else "normal", wrap=True)


def arrow(x1, y1, x2, y2, color=GREY, lw=1.6):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=15,
                                 linewidth=lw, color=color, shrinkA=2, shrinkB=2))


# vertical flow
box(2.3, 11.4, 5.4, 0.85, "Per-second telemetry  (HLS player + network layer)", fc="#f3f0ea", ec=GREY, fs=9.5)
box(2.3, 10.1, 5.4, 0.9, "44 causal features  ×  10-step sliding window\n(throughput, buffer, RTT, queue, jitter, loss, cross-traffic, …)", fs=9)
box(0.25, 10.15, 1.7, 0.8, "Congestion\nprecursor  (Eq. 6)", fc="#fbeeec", ec=RED, fs=8.5, tc=RED)
box(2.3, 8.95, 5.4, 0.75, "Per-feature scale & clamp  (Eq. 4)", fs=9.5)
box(2.0, 7.5, 6.0, 1.0, "2-layer LSTM  (hidden 128)  +  additive attention over 10 steps  (Eq. 5)",
    fc="#e3edf6", ec=BLUE, fs=9.5, bold=True)

# five heads
heads = ["Actor\n(policy π)", "Critic\n(state value)", "Action-\nvalue Q(a)",
         "Throughput /\nRTT predictor", "Stall-risk\nhead  P(stall)"]
hw, gap, x0, hy = 1.55, 0.18, 0.95, 5.9
for i, h in enumerate(heads):
    hx = x0 + i * (hw + gap)
    fc = "#fbeeec" if i == 4 else "#eef3f8"
    ec = RED if i == 4 else BLUE
    box(hx, hy, hw, 1.0, h, fc=fc, ec=ec, fs=8.3, bold=(i == 4))
    arrow(5.0, 7.5, hx + hw / 2, hy + 1.0)

box(1.4, 4.2, 7.2, 1.05,
    "Causal safety-and-capture layer\nstall-risk veto (Eq. 10)  ·  volatility over-commit cap (Eq. 11)  ·  measured-capacity capture (Eq. 12)",
    fc="#eaf4ee", ec=GREEN, fs=9, bold=True, tc=INK)
for i in range(5):
    arrow(x0 + i * (hw + gap) + hw / 2, hy, 5.0, 5.25, color=GREY, lw=1.2)

box(2.3, 2.85, 5.4, 0.85, "Selected rung  r_t  (action)", fc="#e3edf6", ec=BLUE, fs=9.5, bold=True)
box(1.7, 1.4, 6.6, 0.95, "8-rung 4K ladder:  0.2 / 0.4 / 0.8 / 1.5 / 3 / 6 / 10 / 16 Mb/s\n(144p · 240p · 360p · 480p · 720p · 1080p · 1440p · 2160p UHD)",
    fc="#f3f0ea", ec=GREY, fs=8.6)

# main arrows down
for y1, y2 in [(11.4, 11.0), (10.1, 9.7), (8.95, 8.5), (4.2, 3.7), (2.85, 2.35)]:
    arrow(5.0, y1, 5.0, y2)
arrow(1.95, 10.55, 2.3, 10.55, color=RED, lw=1.3)        # precursor into features
arrow(5.0, 4.2, 5.0, 3.7)                                 # safety layer -> rung

ax.text(5.0, 0.55, "All heads share one causal trunk; the safety layer can only lower the rung "
        "within the measured capacity envelope, never above it.",
        ha="center", va="center", fontsize=8.2, style="italic", color=GREY)
fig.savefig(f"{OUT}/fig_model_architecture.png", dpi=200, bbox_inches="tight", facecolor="white")
plt.close(fig)
print(f"wrote {OUT}/fig_model_architecture.png")
