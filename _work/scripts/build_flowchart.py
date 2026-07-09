#!/usr/bin/env python3
"""Flowchart of the per-second decision algorithm (supervisor comment 13:
detailed Visio-style block diagram). Process boxes + decision diamonds + the
closed per-tick loop, matching Algorithm 1 and the deployed policy."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

OUT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/scopus/final_versions/charts_v2"
os.makedirs(OUT, exist_ok=True)
BLUE, GREEN, RED, AMBER, INK, GREY = "#2c5f8a", "#2e7d52", "#b3402f", "#b07b00", "#1a1a1a", "#5b6b7a"
fig, ax = plt.subplots(figsize=(7.6, 11.0)); ax.set_xlim(0, 10); ax.set_ylim(0, 22.4); ax.axis("off")


def box(y, text, fc="#eef3f8", ec=BLUE, h=1.0, w=6.2, x=1.9, fs=9.3, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.10",
                                linewidth=1.3, edgecolor=ec, facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            color=INK, fontweight="bold" if bold else "normal")


def term(y, text, fc="#f0ece4"):
    box(y, text, fc=fc, ec=GREY, h=0.85, w=4.0, x=3.0, fs=9.5, bold=True)


def diamond(cy, text, fs=8.5):
    cx, w, h = 5.0, 4.6, 1.9
    ax.add_patch(Polygon([(cx, cy + h / 2), (cx + w / 2, cy), (cx, cy - h / 2), (cx - w / 2, cy)],
                         closed=True, linewidth=1.3, edgecolor=AMBER, facecolor="#fbf3e0"))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, color=INK)


def arr(y1, y2, x1=5.0, x2=5.0, color=GREY, lw=1.6, text=None, tx=None, ty=None):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=14,
                                 linewidth=lw, color=color, shrinkA=1, shrinkB=1))
    if text:
        ax.text(tx, ty, text, ha="center", va="center", fontsize=8, color=color, fontweight="bold")


term(21.3, "Each 1-second tick")
box(19.9, "Form 44 × 10 causal window  W", fc="#f3f0ea", ec=GREY)
box(18.5, "Normalise:  x = clip(W / scale, -c, +c)        (Eq. 4)")
box(17.1, "LSTM + attention  →  heads π, V, Q, predictor, stall-risk        (Eq. 5)",
    fc="#e3edf6", bold=True)
box(15.7, "Congestion precursor  P  from queue/RTT/loss/cross-traffic        (Eq. 6)",
    fc="#fbeeec", ec=RED)
box(14.3, "Blend learned target:  â = argmax_a [0.80 π(a) + 0.20 Q(a)]        (Eq. 9)")
box(12.9, "Stall-risk veto:  a* = max{ r ≤ â : P_stall(r) < τ(b, P) }        (Eq. 10)",
    fc="#eaf4ee", ec=GREEN)

diamond(11.0, "Swinging link  ∧  b < 10\n∧  P_stall(a*) high  ∧  a* > mid ?")
box(9.2, "Cap to sustainable middle rung:  a* ← r_mid        (Eq. 11)", fc="#fbeeec", ec=RED, h=0.9)

diamond(7.0, "Model asks low  ∧  capacity ≥ 2·held\n∧  buffer deep  ∧  congestion flat ?")
box(5.2, "Capture one rung:  a* ← a* + 1        (Eq. 12)", fc="#eaf4ee", ec=GREEN, h=0.9)

box(3.7, "Clamp to capacity envelope:  a* ← clip(a*, floor, capCap)", fc="#e3edf6")
term(2.3, "Fetch segment at rung  a*", fc="#e8eef5")

# vertical arrows
for y1, y2 in [(21.3, 20.9), (19.9, 19.5), (18.5, 18.1), (17.1, 16.7), (15.7, 15.3),
               (14.3, 13.9), (12.9, 12.5)]:
    arr(y1, y2)
arr(12.9 - 0.0, 11.95, x1=5.0, x2=5.0)               # veto -> diamond1
arr(10.05, 9.2 + 0.9, text="yes", tx=5.4, ty=9.9)    # diamond1 yes -> cap
arr(9.2, 8.4, x1=5.0, x2=5.0)                          # cap -> next
arr(11.0, 8.0, x1=7.3, x2=7.3, color=GREY, text="no", tx=7.7, ty=9.5)  # diamond1 no bypass
ax.add_patch(FancyArrowPatch((7.3, 11.0), (7.3, 8.0), arrowstyle="-", linewidth=1.4, color=GREY))
ax.add_patch(FancyArrowPatch((7.3, 8.0), (5.0, 8.0), arrowstyle="-|>", mutation_scale=14, linewidth=1.4, color=GREY))
arr(8.0, 7.95, x1=5.0, x2=5.0)                         # into diamond2
arr(6.05, 5.2 + 0.9, text="yes", tx=5.4, ty=5.9)      # diamond2 yes -> capture
arr(5.2, 4.7, x1=5.0, x2=5.0)
ax.add_patch(FancyArrowPatch((7.3, 7.0), (7.3, 4.2), arrowstyle="-", linewidth=1.4, color=GREY))
ax.add_patch(FancyArrowPatch((7.3, 4.2), (5.0, 4.2), arrowstyle="-|>", mutation_scale=14, linewidth=1.4, color=GREY))
ax.text(7.7, 5.6, "no", ha="center", fontsize=8, color=GREY, fontweight="bold")
arr(3.7, 3.15, x1=5.0, x2=5.0)

# feedback loop back to top
ax.add_patch(FancyArrowPatch((3.0, 2.7), (0.7, 2.7), arrowstyle="-", linewidth=1.5, color=BLUE))
ax.add_patch(FancyArrowPatch((0.7, 2.7), (0.7, 21.7), arrowstyle="-", linewidth=1.5, color=BLUE))
ax.add_patch(FancyArrowPatch((0.7, 21.7), (3.0, 21.7), arrowstyle="-|>", mutation_scale=14, linewidth=1.5, color=BLUE))
ax.text(0.45, 12.0, "next tick: buffer, throughput and telemetry update", rotation=90,
        ha="center", va="center", fontsize=8.2, color=BLUE, style="italic")

fig.savefig(f"{OUT}/fig_flowchart.png", dpi=200, bbox_inches="tight", facecolor="white")
plt.close(fig)
print(f"wrote {OUT}/fig_flowchart.png")
