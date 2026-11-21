#!/usr/bin/env python3
"""Render the simplified black-and-white diagrams to PNG (300 dpi) and EPS.

Geometry comes from _work/scopus/diagrams/diagrams_bw.py, the same declaration the
PowerPoint builder consumes, so the embedded figure and the editable deck cannot
diverge. Strictly black on white: no fills, gradients, shadows, 3D or icons; one
upright label font; every arrow axis-aligned.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "_work/scopus/diagrams"))
import diagrams_bw as D                                        # noqa: E402

OUT = os.path.join(ROOT, "_work/scopus/figures")
CM = 1 / 2.54
plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
                     "font.style": "normal"})


def save(fig, name):
    """Indirection so the collision auditor can intercept the figure before it closes."""
    for ext in ("png", "eps"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"),
                    dpi=300 if ext == "png" else None, facecolor="white")
    plt.close(fig)
    print("wrote", name)


def render(d):
    h = d.get("canvas_h", D.CANVAS_H)
    fig, ax = plt.subplots(figsize=(D.CANVAS_W * CM, h * CM))
    ax.set_xlim(0, D.CANVAS_W)
    ax.set_ylim(h, 0)                     # y grows downwards, as declared
    ax.axis("off")

    for e in d["edges"]:
        pts = e["pts"]
        style = (0, (4, 2)) if e.get("dashed") else "-"
        for a, b in zip(pts[:-1], pts[1:-1]):      # plain segments
            ax.plot([a[0], b[0]], [a[1], b[1]], color="black",
                    linewidth=D.BLOCK_LW_PT, linestyle=style, solid_capstyle="butt")
        a, b = pts[-2], pts[-1]                    # final segment carries the head
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=7,
                                     linewidth=D.BLOCK_LW_PT, color="black",
                                     linestyle=style, shrinkA=0, shrinkB=0))
        if e["label"]:
            # label the edge's own horizontal run when it has one: two branches out of the
            # same decision share their first vertical segment, so labelling that would
            # stack "yes" on top of "no". Fall back to the vertical for straight edges.
            seg = None
            for a2, b2 in zip(pts[:-1], pts[1:]):
                if abs(a2[1] - b2[1]) < 0.01 and abs(a2[0] - b2[0]) > 0.4:
                    seg = (a2, b2, True)
                    break
            if seg is None:
                a2, b2 = pts[0], pts[1]
                seg = (a2, b2, False)
            (ax0, ay0), (ax1, ay1), horizontal = seg
            mx, my = (ax0 + ax1) / 2, (ay0 + ay1) / 2
            ax.text(mx, my, e["label"], fontsize=D.FS_EDGE,
                    ha="center" if horizontal else "left", va="center", color="black",
                    zorder=5, bbox=dict(facecolor="white", edgecolor="none", pad=1.8))

    for b in d["blocks"]:
        ax.add_patch(Rectangle((b["cx"] - b["w"] / 2, b["cy"] - b["h"] / 2), b["w"], b["h"],
                               facecolor="white", edgecolor="black", linewidth=D.BLOCK_LW_PT,
                               zorder=3))
        ax.text(b["cx"], b["cy"], b["text"], ha="center", va="center",
                fontsize=D.FS_BLOCK, color="black", zorder=4)

    for lb in d.get("labels", []):
        ax.text(lb["x"], lb["y"], lb["text"], ha=lb.get("align", "left"), va="center",
                fontsize=lb["size"], fontweight="bold" if lb.get("bold") else "normal",
                color="black", rotation=lb.get("rotate", 0),
                bbox=dict(facecolor="white", edgecolor="none", pad=1.0))

    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    save(fig, d["name"])


if __name__ == "__main__":
    for diagram in D.DIAGRAMS:
        render(diagram)
