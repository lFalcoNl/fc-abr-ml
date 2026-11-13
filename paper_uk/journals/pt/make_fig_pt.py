#!/usr/bin/env python3
"""Fig. 2 of the PT version, re-rendered at this journal's final size (16 x 4.4 cm) from the same committed result
files as the base figure fig04_advantage_v3.png (paper_uk/figures/scripts/make_figs_v3.py; nothing is recomputed).
Compared with the base figure only the layout differs: horizontal two-line tick labels and no legend (the caption says
which bars are descriptive), so the figure is lower and the 12-page limit holds. Every label is >= 8 pt at final size.
Usage: python3 make_fig_pt.py   -> fig_advantage_pt.png (next to this script)"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "figures" / "scripts"))
import make_figs_v3 as F  # noqa: E402

plt = F.plt
SHORT = {"dashjs_throughput": "Through-\nputRule", "dashjs_bola": "BOLA", "robustmpc": "Robust-\nMPC", "fugu": "Fugu"}


def main():
    panels = [("yin_qoe_bitrate", "QoE вища на, %"), ("vmaf_mean", "VMAF вищий на, %"),
              ("rebuffer_ratio", "Час зупинок менший на, %")]
    desc = {("dashjs_bola", "rebuffer_ratio"), ("fugu", "vmaf_mean")}
    fig, axs = plt.subplots(1, 3, figsize=(16 * F.CM, 4.4 * F.CM))
    for ax, (m, title) in zip(axs, panels):
        for k, c in enumerate(F.COMPS):
            v, lo, hi = F.pct(m, c)
            d = (c, m) in desc
            ax.bar(k, v, width=0.66, color="0.92" if d else "0.35", hatch="////" if d else "", edgecolor="0", lw=0.7)
            ax.errorbar(k, v, yerr=[[v - lo], [hi - v]], fmt="none", ecolor="0", lw=0.9, capsize=2.5)
            ax.annotate(("+" if v > 0 else "") + F.uk(v), (k, hi), xytext=(0, 2), textcoords="offset points",
                        ha="center", va="bottom", fontsize=8)
        ax.axhline(0, color="0", lw=0.7)
        ax.set_xticks(range(4)); ax.set_xticklabels([SHORT[c] for c in F.COMPS], fontsize=8, linespacing=0.95)
        ax.set_title(title)
        ax.set_ylim(min(0, ax.get_ylim()[0]), ax.get_ylim()[1] * 1.16)
        F.comma_axis(ax)
    fig.tight_layout(pad=0.3, w_pad=1.2)
    F.OUT = HERE
    F.save(fig, "fig_advantage_pt")


if __name__ == "__main__":
    main()
