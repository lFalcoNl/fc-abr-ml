#!/usr/bin/env python3
"""Improved closed-loop evaluation-testbed diagram (supervisor comment 14:
the old figure lacked the feedback control loop, component roles and sequence).
Shows the per-segment control loop explicitly, each block's role, and the
numbered action sequence."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/scopus/final_versions/charts_v2"
os.makedirs(OUT, exist_ok=True)
BLUE, GREEN, RED, GREY, INK, AMBER = "#2c5f8a", "#2e7d52", "#b3402f", "#5b6b7a", "#1a1a1a", "#b07b00"
fig, ax = plt.subplots(figsize=(9.4, 6.2)); ax.set_xlim(0, 14); ax.set_ylim(0, 9.4); ax.axis("off")


def box(x, y, w, h, title, role, fc, ec, fs=9.4):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.12",
                                linewidth=1.4, edgecolor=ec, facecolor=fc))
    ax.text(x + w / 2, y + h * 0.66, title, ha="center", va="center", fontsize=fs, fontweight="bold", color=INK)
    ax.text(x + w / 2, y + h * 0.28, role, ha="center", va="center", fontsize=7.8, color=GREY, style="italic")


def arr(x1, y1, x2, y2, color=GREY, lw=1.8, text=None, tx=None, ty=None, fs=8.2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=15,
                                 linewidth=lw, color=color, shrinkA=3, shrinkB=3))
    if text:
        ax.text(tx, ty, text, ha="center", va="center", fontsize=fs, color=color, fontweight="bold")


# blocks
box(0.4, 6.6, 3.0, 1.7, "Trace generator", "deterministic per-second\nbandwidth + latency, fixed seed", "#fdf4e3", AMBER)
box(0.4, 0.5, 3.0, 1.7, "HLS origin", "4K segment ladder\n0.2 … 16 Mb/s (2160p)", "#f0ece4", GREY)
box(5.2, 3.5, 3.6, 2.4, "Headless browser\nHLS.js player", "real player + transport\n(TCP, scheduler, cache);\nplays under wall-clock lock",
    "#e3edf6", BLUE, fs=9.8)
box(10.2, 6.2, 3.4, 2.1, "ABR controller", "EWMA · RobustMPC ·\nBOLA+tel · Proposed ML\n(in-browser ONNX)", "#eaf4ee", GREEN)
box(10.2, 0.6, 3.4, 1.9, "QoE / metrics", "linear QoE, rebuffering,\nbitrate, switches (held-out seeds)", "#f3e9f3", "#7d4f8a")

# the CONTROL LOOP (highlighted)
arr(8.8, 5.3, 10.2, 7.0, color=BLUE, lw=2.1, text="1  telemetry\n(buffer, tput, RTT,\nqueue, jitter, loss)", tx=9.9, ty=5.6, fs=7.6)
arr(11.9, 6.2, 8.8, 4.9, color=RED, lw=2.1, text="2  rung decision\n(once per segment)", tx=11.3, ty=4.5, fs=7.8)
ax.text(9.5, 8.7, "per-segment closed control loop", ha="center", fontsize=9.2, color=RED, fontweight="bold")

# supply paths
arr(3.4, 7.2, 5.2, 5.2, color=AMBER, lw=1.7, text="channel\ncapacity", tx=4.3, ty=6.6, fs=7.8)
arr(3.4, 1.5, 5.2, 4.0, color=GREY, lw=1.7, text="3  fetch\nsegment", tx=4.3, ty=2.5, fs=7.8)
arr(7.0, 3.5, 11.2, 2.5, color="#7d4f8a", lw=1.7, text="playback log", tx=9.2, ty=2.6, fs=7.8)

ax.text(7.0, 0.05, "The controller is the only independent variable; every block else is identical across the four methods.",
        ha="center", fontsize=8.4, style="italic", color=GREY)
fig.savefig(f"{OUT}/fig_testbed.png", dpi=200, bbox_inches="tight", facecolor="white")
plt.close(fig)
print(f"wrote {OUT}/fig_testbed.png")
