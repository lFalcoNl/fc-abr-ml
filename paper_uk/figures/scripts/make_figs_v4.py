#!/usr/bin/env python3
"""Result charts v4 of the base article (paper_uk/src/article_src.md).

Plain engineering style as in a hand-made spreadsheet chart: Liberation Serif (metrics of Times New Roman, the font of
the article), horizontal axis labels, light grid, FC-ABR in dark grey and the other algorithms in light grey, panel
letters under the panels. The charts show measured values of every algorithm (means over sessions with 95 % confidence
intervals), not derived advantages.

Data: read-only from ../data (committed result files of the confirmatory experiment; nothing is recomputed).
Every chart is drawn at its printed size (16 cm wide), 300 dpi.
Usage: cd paper_uk/figures/scripts && python3 make_figs_v4.py   -> ../fig03_screenshot_v3.png, ../fig05_values_v4.png, ../fig06_timeline_v4.png
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
OUT = HERE.parent
CM = 1 / 2.54
plt.rcParams.update({
    "font.family": "Liberation Serif", "font.size": 9, "axes.labelsize": 9, "xtick.labelsize": 9,
    "ytick.labelsize": 9, "legend.fontsize": 9, "axes.linewidth": 0.6, "xtick.major.width": 0.6,
    "ytick.major.width": 0.6, "xtick.major.size": 3, "ytick.major.size": 3, "lines.linewidth": 1.0,
    "axes.spines.top": True, "axes.spines.right": True,
})

ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]
NAME = {"ml": "FC-ABR", "dashjs_throughput": "ThroughputRule", "dashjs_bola": "BOLA", "robustmpc": "RobustMPC",
        "fugu": "Fugu"}
DARK, LIGHT = "0.3", "0.82"
# line charts: series told apart by line type and marker, FC-ABR solid and thicker
LINE = {"ml": ("-", "o", 1.8, "0"), "dashjs_throughput": ((0, (6, 2.5)), "v", 1.0, "0"),
        "dashjs_bola": ((0, (6, 2, 1.2, 2)), "^", 1.0, "0"), "robustmpc": ((0, (1.2, 1.5)), "s", 1.1, "0"),
        "fugu": ((0, (3, 1.5, 1.2, 1.5, 1.2, 1.5)), "D", 1.0, "0")}


def load(n):
    return json.loads((DATA / n).read_text())


def uk(x, d=1):
    return f"{x:.{d}f}".replace(".", ",").replace("-", "−")


def comma(ax, axis="x"):
    f = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.10g}".replace(".", ",").replace("-", "−"))
    (ax.xaxis if axis == "x" else ax.yaxis).set_major_formatter(f)


def save(fig, name):
    p = OUT / f"{name}.png"
    fig.savefig(p, dpi=300)
    plt.close(fig)
    im = Image.open(p).convert("RGB")
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(p, dpi=(300, 300), optimize=True)
    print("wrote", p.name, im.size)


def fig_values():
    """Fig. 5: mean QoE, mean VMAF and stalls per session of the five algorithms, slow and normal networks."""
    NM = load("natural_mix_arms.json")["metrics"]
    cols = [("yin_qoe_bitrate", "QoE, ум. од.", 0), ("vmaf_mean", "Середній VMAF, бали", 1),
            ("stall_count", "Кількість зупинок на сеанс", 2)]
    rows = [("slow", "а"), ("normal", "б")]
    fig, axs = plt.subplots(2, 3, figsize=(16 * CM, 8.6 * CM), sharey=True)
    y = np.arange(len(ARMS))[::-1]
    for r, (st, letter) in enumerate(rows):
        for c, (m, label, dg) in enumerate(cols):
            ax = axs[r, c]
            v = np.array([NM[m][a][st + "_mean"] for a in ARMS])
            lo = np.array([NM[m][a][st + "_ci95"][0] for a in ARMS])
            hi = np.array([NM[m][a][st + "_ci95"][1] for a in ARMS])
            ax.barh(y, v, height=0.62, color=[DARK if a == "ml" else LIGHT for a in ARMS], edgecolor="0", lw=0.6,
                    zorder=2)
            ax.errorbar(v, y, xerr=[v - lo, hi - v], fmt="none", ecolor="0", lw=0.7, capsize=1.8, zorder=3)
            dgt = 3 if (m == "stall_count" and st == "normal") else dg
            right = max(hi) / 0.76  # the bars end left of a fixed column of values: no label touches a bar
            for yi, vi in zip(y, v):
                ax.text(right * 0.975, yi, uk(vi, dgt), va="center", ha="right", fontsize=8.5)
            ax.set_xlim(0, right)
            if m == "vmaf_mean":
                ax.set_xticks([0, 25, 50, 75, 100])
            else:
                ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(4))
            ax.grid(axis="x", color="0.88", lw=0.5, zorder=0)
            ax.tick_params(axis="y", length=0)
            comma(ax)
            if r == 0:
                ax.set_title(label, fontsize=9)
        axs[r, 0].set_yticks(y)
        axs[r, 0].set_yticklabels([NAME[a] for a in ARMS])
    fig.subplots_adjust(left=0.155, right=0.985, top=0.93, bottom=0.13, wspace=0.12, hspace=0.45)
    for r, (st, letter) in enumerate(rows):
        word = "повільні мережі (3000 фрагментів трас)" if st == "slow" else "нормальні мережі (3000 фрагментів трас)"
        bb = axs[r, 1].get_position()
        fig.text(0.57, bb.y0 - 0.075, f"{letter}) {word}", ha="center", va="top", fontsize=9)
    save(fig, "fig05_values_v4")


def fig_timeline():
    """Fig. 6: mean course of a session in slow networks: video bitrate, buffer level, stalls since the start."""
    d = load("avg_timelines.json")
    t = np.array(d["t_s"])
    S = d["strata"]["slow"]
    panels = [("bitrate", "Бітова швидкість, Мбіт/с", "а"), ("buffer", "Рівень буфера, с", "б"),
              ("cum_stalls", "Кількість зупинок", "в")]
    fig, axs = plt.subplots(1, 3, figsize=(16 * CM, 6.4 * CM))
    for ax, (k, ylab, letter) in zip(axs, panels):
        for a in ARMS:
            ls, mk, lw, col = LINE[a]
            i = ARMS.index(a)  # markers of different series at different times, so they never sit on each other
            ax.plot(t, np.array(S[a][k]), ls=ls, lw=lw, color=col, marker=mk, markevery=(6 + 4 * i, 20), ms=3.6,
                    mfc="0" if a == "ml" else "white", mec=col, mew=0.7)
        ax.set_xlim(0, 100)
        ax.set_xticks([0, 20, 40, 60, 80, 100])
        ax.set_ylim(0, None)
        ax.set_ylabel(ylab)
        ax.set_xlabel(f"Час, с\n{letter})")
        ax.grid(color="0.88", lw=0.5)
        comma(ax, "y")
    handles = [Line2D([], [], ls=LINE[a][0], marker=LINE[a][1], lw=LINE[a][2], color=LINE[a][3], ms=3.6,
                      mfc="0" if a == "ml" else "white", mec=LINE[a][3], mew=0.7) for a in ARMS]
    fig.legend(handles, [NAME[a] for a in ARMS], loc="upper center", ncol=5, frameon=True, fancybox=False,
               edgecolor="0", framealpha=1, handlelength=3.2, columnspacing=1.3, bbox_to_anchor=(0.5, 0.995))
    fig.subplots_adjust(left=0.065, right=0.975, top=0.86, bottom=0.25, wspace=0.34)
    save(fig, "fig06_timeline_v4")


def fig_screenshot():
    """Fig. 3: the real screenshot of the bench page (journals/tit/figs/screenshot/bench_raw.png, made by run_shot.sh)
    with a thin frame. The read-only panel on the right was added to the page by shot.js for the screenshot; its second
    line is re-set here in the same font and size with the term of the article («рівень якості»), the values
    (5/8, 1965 кбіт/с, 960×400) are unchanged. The white page background is extended to the right so that the longer
    line fits."""
    from PIL import ImageDraw, ImageFont
    raw = Image.open(HERE.parents[1] / "journals" / "tit" / "figs" / "screenshot" / "bench_raw.png").convert("RGB")
    a = np.asarray(raw)
    dark = (a[:, 520:, :].sum(axis=2) < 380)
    rows = np.where(dark.any(axis=1))[0]
    # text lines of the panel: runs of rows with ink, split at gaps
    runs, start = [], rows[0]
    for r0, r1 in zip(rows[:-1], rows[1:]):
        if r1 - r0 > 3:
            runs.append((start, r0)); start = r1
    runs.append((start, rows[-1]))
    assert len(runs) == 5, runs
    x0 = 520 + int(np.where(dark.any(axis=0))[0][0])
    step = (runs[4][0] - runs[0][0]) / 4  # line pitch, px
    im = Image.new("RGB", (raw.width + 190, raw.height), (255, 255, 255))
    im.paste(raw, (0, 0))
    d = ImageDraw.Draw(im)
    top = int(round(runs[0][0] + step - 12))
    d.rectangle([x0 - 4, top, im.width, int(round(top + step - 1))], fill=(255, 255, 255))
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 42)
    # baseline of the line above: bottom of its ink without descenders ("dash.js 4.7.4, ThroughputRule" has j, g, p)
    ref = "буфер 4,1 с"  # line 3 as captured: used to find the vertical offset of the font
    bb = d.textbbox((0, 0), ref, font=font)
    y = runs[2][0] - bb[1] - step
    d.text((x0 - d.textbbox((0, 0), "р", font=font)[0], round(y)), "рівень якості 5/8: 1965 кбіт/с, 960×400",
           font=font, fill=(0, 0, 0))
    framed = Image.new("RGB", (im.width + 6, im.height + 6), (90, 90, 90))
    framed.paste(im, (3, 3))
    framed.save(OUT / "fig03_screenshot_v3.png", dpi=(300, 300), optimize=True)
    print("wrote fig03_screenshot_v3.png", framed.size)


if __name__ == "__main__":
    fig_screenshot()
    fig_values()
    fig_timeline()
