#!/usr/bin/env python3
"""Figure set v3 of the base article (paper_uk/stattia_fcabr_uk_final.md), adapted from
journals/tit/figs/make_figs.py. Every figure is drawn at its FINAL printed size (width in cm = the {width=..cm} used in
src/article_src.md, 16 cm; the screenshot is inserted at 10.5 cm), so every label is at least 8 pt on the page.
Plain engineering style: Liberation Sans, black lines, square boxes, greyscale fills with hatching, line series told
apart by dash pattern AND marker. Charts are stored as 256-colour PNG, 300 dpi.

Data: read-only from ../data (the committed result files of the confirmatory experiment; nothing is recomputed or
changed). The screenshot of the bench is the raw capture journals/tit/figs/screenshot/bench_raw.png (made by
run_shot.sh there: a control session on a constant 3 Mbit/s link, not from the evaluation data).
The older figure files in paper_uk/figures (fig01_architecture ... fig08_session_shares) are not touched, because the
journal versions still use them.
Usage: cd paper_uk/figures/scripts && python3 make_figs_v3.py   -> ../figNN_*_v3.png
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import FancyArrowPatch, Patch, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
OUT = HERE.parent  # paper_uk/figures
SHOT = HERE.parents[1] / "journals" / "tit" / "figs" / "screenshot" / "bench_raw.png"
CM = 1 / 2.54
FS = 8.5          # body font of all figures, pt at final size (minimum used anywhere: 8 pt)
plt.rcParams.update({
    "font.family": "Liberation Sans", "font.size": FS, "axes.titlesize": FS + 0.5, "axes.labelsize": FS,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8, "axes.spines.top": False,
    "axes.spines.right": False, "hatch.linewidth": 0.6, "axes.linewidth": 0.7, "lines.linewidth": 1.2,
    "xtick.major.width": 0.7, "ytick.major.width": 0.7,
})

ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]
COMPS = ARMS[1:]
NAME = {"ml": "FC-ABR", "dashjs_throughput": "ThroughputRule", "dashjs_bola": "BOLA", "robustmpc": "RobustMPC", "fugu": "Fugu"}
FILL = {"ml": "0.15", "dashjs_throughput": "0.85", "dashjs_bola": "0.65", "robustmpc": "0.45", "fugu": "1.0"}
HATCH = {"ml": "", "dashjs_throughput": "////", "dashjs_bola": "\\\\\\\\", "robustmpc": "xxx", "fugu": "...."}
LINE = {"ml": ("-", "o", 2.2, "0.0"), "dashjs_throughput": ((0, (6, 2)), "v", 1.2, "0.25"),
        "dashjs_bola": ((0, (5, 1.5, 1, 1.5)), "^", 1.2, "0.25"), "robustmpc": ((0, (1, 1.2)), "s", 1.4, "0.25"),
        "fugu": ((0, (3, 1, 1, 1, 1, 1)), "D", 1.2, "0.45")}


def load(n):
    return json.loads((DATA / n).read_text())


BM = load("gate_ml.json")["gate"]["analysis"]["secondary"]["metrics"]
NM = load("natural_mix_arms.json")["metrics"]
uk = lambda x, d=1: f"{x:.{d}f}".replace(".", ",").replace("-", "−")


def comma_axis(ax):
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.10g}".replace(".", ",").replace("-", "−")))


def save(fig, name):
    p = OUT / f"{name}.png"
    fig.savefig(p, dpi=300)          # no bbox_inches: the PNG is exactly the figure size, i.e. the printed size
    plt.close(fig)
    im = Image.open(p).convert("RGB")  # greyscale drawings: 256 colours lose nothing visible and keep the file small
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(p, dpi=(300, 300), optimize=True)
    print("wrote", p.name, im.size, p.stat().st_size)


# ------------------------------------------------------------------------------------------------ block diagrams
def box(ax, x, y, w, h, text, dashed=False, fill="white", bold=False):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor="0", lw=0.9, ls=(0, (4, 2)) if dashed else "-"))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=FS, fontweight="bold" if bold else "normal",
            linespacing=1.25)


def arrow(ax, p, q, both=False, text=None, toff=(0, 0.15)):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="<|-|>" if both else "-|>", mutation_scale=9, lw=0.9, color="0",
                                 shrinkA=0, shrinkB=0))
    if text:
        ax.text((p[0] + q[0]) / 2 + toff[0], (p[1] + q[1]) / 2 + toff[1], text, ha="center", va="bottom", fontsize=8)


def canvas(w_cm, h_cm):
    fig = plt.figure(figsize=(w_cm * CM, h_cm * CM))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, w_cm); ax.set_ylim(0, h_cm); ax.axis("off")
    return fig, ax


def fig_controller():
    """Fig. 1: structure of the FC-ABR controller (one decision after each downloaded segment)."""
    fig, ax = canvas(16, 5.15)
    box(ax, 0.1, 2.0, 2.6, 1.6, "Вимірювання:\n8 останніх\nзавантажень,\nRTT, буфер")
    box(ax, 3.3, 1.85, 3.0, 1.9, "Імовірнісний\nпрогноз\n(перцептрон,\n15 квантилів,\n12 горизонтів)")
    for i, (q, w) in enumerate((("P05", "0,5"), ("P20", "0,3"), ("P50", "0,2"))):
        y = 3.75 - i * 1.3
        box(ax, 7.0, y, 2.2, 1.0, f"сценарій {q}\nвага {w}")
        arrow(ax, (6.3, 2.8), (7.0, y + 0.5))
        arrow(ax, (9.2, y + 0.5), (9.9, 2.8))
    box(ax, 9.9, 1.85, 3.3, 1.9, "Планувальник:\nмодель програвача\ndash.js 4.7.4,\nгоризонт 7 сегментів,\nформули (2), (3)")
    box(ax, 13.8, 2.0, 2.1, 1.6, "Рішення:\nщабель\nі режим\nfastSwitch")
    arrow(ax, (2.7, 2.8), (3.3, 2.8))
    arrow(ax, (13.2, 2.8), (13.8, 2.8))
    box(ax, 9.9, 0.1, 3.3, 1.05, "Правило розгону (4):\nлише на початку сеансу", dashed=True)
    arrow(ax, (11.55, 1.15), (11.55, 1.85))
    ax.text(13.35, 0.62, "змінює ваги\nсценаріїв", ha="left", va="center", fontsize=8)
    ax.text(8.1, 4.97, "три сценарії пропускної здатності", ha="center", va="center", fontsize=8, style="italic")
    save(fig, "fig01_controller_v3")


def fig_bench():
    """Fig. 2: the test bench: (a) browser environment, (b) trace-driven simulator on the same windows."""
    fig, ax = canvas(16, 7.4)
    ax.text(0.1, 7.15, "а) браузерне середовище", ha="left", va="center", fontsize=FS, fontweight="bold")
    box(ax, 0.1, 4.6, 2.7, 1.7, "Фрагмент траси\nPuffer: швидкість\nі RTT щосекунди")
    box(ax, 3.4, 4.6, 2.9, 1.7, "Емулятор мережі\nmahimahi\n(mm-delay, mm-link)")
    box(ax, 3.4, 2.75, 2.9, 1.15, "HTTP-сервер\nсегментів відео")
    arrow(ax, (2.8, 5.45), (3.4, 5.45))
    arrow(ax, (4.85, 3.9), (4.85, 4.6))
    ax.add_patch(Rectangle((6.9, 3.95), 4.3, 2.9, facecolor="0.94", edgecolor="0", lw=0.9))
    ax.text(9.05, 6.55, "Chrome for Testing 141", ha="center", va="center", fontsize=FS)
    box(ax, 7.15, 5.25, 3.8, 0.95, "програвач dash.js 4.7.4")
    box(ax, 7.15, 4.15, 3.8, 0.85, "правило ABR")
    arrow(ax, (6.3, 5.45), (6.9, 5.45))
    box(ax, 12.3, 5.0, 3.6, 1.5, "Сервіс рішень:\nFC-ABR, RobustMPC,\nFugu")
    arrow(ax, (10.95, 4.6), (12.3, 5.5), both=True)
    ax.text(12.3, 6.72, "запит / рішення", ha="left", va="center", fontsize=8)
    box(ax, 12.3, 2.75, 3.6, 1.15, "Журнал сеансу\n(без показників)")
    arrow(ax, (9.05, 3.95), (12.3, 3.3))
    ax.plot([0.1, 15.9], [2.35, 2.35], color="0.4", lw=0.7, ls=(0, (4, 3)))
    ax.text(0.1, 2.05, "б) трасовий симулятор (ті самі фрагменти трас, ті самі алгоритми)", ha="left", va="center",
            fontsize=FS, fontweight="bold")
    box(ax, 0.1, 0.1, 2.7, 1.5, "Той самий\nфрагмент траси")
    box(ax, 3.4, 0.1, 3.6, 1.5, "Модель мережі\nі програвача dash.js")
    box(ax, 7.6, 0.1, 3.6, 1.5, "Ті самі\nп'ять алгоритмів")
    box(ax, 12.3, 0.1, 3.6, 1.5, "Спільний розрахунок\nпоказників\nі статистики")
    arrow(ax, (2.8, 0.85), (3.4, 0.85))
    arrow(ax, (7.0, 0.85), (7.6, 0.85), both=True)
    arrow(ax, (11.2, 0.85), (12.3, 0.85))
    arrow(ax, (14.1, 2.75), (14.1, 1.6))
    save(fig, "fig02_bench_v3")


def fig_screenshot():
    """Fig. 3: the real screenshot (journals/tit/figs/screenshot/bench_raw.png, made by run_shot.sh) with a thin frame only."""
    im = Image.open(SHOT).convert("RGB")
    framed = Image.new("RGB", (im.width + 6, im.height + 6), (90, 90, 90))
    framed.paste(im, (3, 3))
    framed.save(OUT / "fig03_screenshot_v3.png", dpi=(300, 300), optimize=True)
    print("wrote fig03_screenshot_v3.png", framed.size)


# ------------------------------------------------------------------------------------------------ result charts
def pct(m, c):
    a = BM[m]["ml_advantage"][c]
    base = abs(BM[m]["arms"][c]["mean"])
    return 100 * a["mean"] / base, 100 * a["ci95"][0] / base, 100 * a["ci95"][1] / base


def fig_advantage():
    panels = [("yin_qoe_bitrate", "QoE вища на, %"), ("vmaf_mean", "VMAF вищий на, %"),
              ("rebuffer_ratio", "Час зупинок менший на, %")]
    desc = {("dashjs_bola", "rebuffer_ratio"), ("fugu", "vmaf_mean")}
    fig, axs = plt.subplots(1, 3, figsize=(16 * CM, 5.7 * CM))
    for ax, (m, title) in zip(axs, panels):
        for k, c in enumerate(COMPS):
            v, lo, hi = pct(m, c)
            d = (c, m) in desc
            ax.bar(k, v, width=0.66, color="0.92" if d else "0.35", hatch="////" if d else "", edgecolor="0", lw=0.7)
            ax.errorbar(k, v, yerr=[[v - lo], [hi - v]], fmt="none", ecolor="0", lw=0.9, capsize=2.5)
            ax.annotate(("+" if v > 0 else "") + uk(v), (k, hi), xytext=(0, 2), textcoords="offset points",
                        ha="center", va="bottom", fontsize=8)
        ax.axhline(0, color="0", lw=0.7)
        ax.set_xticks(range(4)); ax.set_xticklabels([NAME[c] for c in COMPS], rotation=35, ha="right")
        ax.set_title(title)
        ax.set_ylim(min(0, ax.get_ylim()[0]), ax.get_ylim()[1] * 1.14)
        comma_axis(ax)
    fig.legend([Patch(facecolor="0.35", edgecolor="0"), Patch(facecolor="0.92", edgecolor="0", hatch="////")],
               ["первинна гіпотеза", "описове порівняння"], loc="lower center", ncol=2, frameon=False,
               bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.08, 1, 1), w_pad=1.2)
    save(fig, "fig04_advantage_v3")


def bars(ax, vals, lo, hi, digits):
    x = np.arange(len(ARMS))
    for i, a in enumerate(ARMS):
        ax.bar(x[i], vals[i], color=FILL[a], hatch=HATCH[a], edgecolor="0", lw=0.7, width=0.72)
    ax.errorbar(x, vals, yerr=[lo, hi], fmt="none", ecolor="0", lw=0.9, capsize=2)
    for xi, v, h in zip(x, vals, hi):
        # label starts just above the upper confidence limit (anchor rotation: the text never crosses the error bar)
        ax.annotate(uk(v, digits), (xi, v + h), xytext=(0, 2.5), textcoords="offset points", ha="left",
                    va="center", rotation_mode="anchor", fontsize=8, rotation=90)
    ax.set_xticks(x); ax.set_xticklabels([NAME[a] for a in ARMS], rotation=45, ha="right")
    comma_axis(ax)


def fig_strata():
    fig, axs = plt.subplots(1, 4, figsize=(16 * CM, 5.9 * CM))
    spec = [("slow", "yin_qoe_bitrate", "QoE, ум. од.", 0), ("slow", "stall_count", "Зупинок на сеанс", 2),
            ("normal", "yin_qoe_bitrate", "QoE, ум. од.", 0), ("normal", "stall_count", "Зупинок на сеанс", 3)]
    for ax, (st, m, lab, dg) in zip(axs, spec):
        v = [NM[m][a][st + "_mean"] for a in ARMS]
        lo = [NM[m][a][st + "_mean"] - NM[m][a][st + "_ci95"][0] for a in ARMS]
        hi = [NM[m][a][st + "_ci95"][1] - NM[m][a][st + "_mean"] for a in ARMS]
        bars(ax, v, lo, hi, dg)
        ax.set_title(lab)
        top = max(a + b for a, b in zip(v, hi))
        if m == "yin_qoe_bitrate":
            base = 1000 if st == "slow" else 5000
            ax.set_ylim(base, base + (top - base) * 1.42)
        else:
            ax.set_ylim(0, top * 1.42)
    fig.text(0.29, 0.97, "Повільні мережі", ha="center", va="top", fontweight="bold")
    fig.text(0.77, 0.97, "Нормальні мережі", ha="center", va="top", fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.92), w_pad=0.8)
    save(fig, "fig05_strata_v3")


def fig_timeline():
    d = load("avg_timelines.json")
    t = np.array(d["t_s"])
    S = d["strata"]["slow"]
    fig, axs = plt.subplots(1, 2, figsize=(16 * CM, 6.2 * CM))
    summ = {}
    for ax, (k, title, unit) in zip(axs, (("bitrate", "Середня бітова швидкість відео", "Мбіт/с"),
                                         ("cum_stalls", "Зупинок від початку сеансу", "шт. на сеанс"))):
        ends = []
        for a in ARMS:
            y = np.array(S[a][k])
            if k == "bitrate":
                y = np.convolve(np.pad(y, 4, mode="edge"), np.ones(9) / 9, mode="valid")
            ls, mk, lw, col = LINE[a]
            ax.plot(t, y, ls=ls, lw=lw, color=col, marker=mk, markevery=(5, 10), ms=4, mfc="white" if a != "ml" else "0",
                    mec=col, mew=0.8)
            val = float(np.mean(S[a][k][20:])) if k == "bitrate" else float(S[a][k][-1])
            ends.append([val, a, val])
        ax.set_ylim((1.5, 3.3) if k == "bitrate" else (0, None))
        summ.setdefault(k, {}).update({e[1]: e[2] for e in ends})
        ax.set_xlim(0, 100)
        ax.set_title(title); ax.set_ylabel(unit); ax.set_xlabel("Час від початку сеансу, с")
        ax.grid(color="0.9", lw=0.5)
        comma_axis(ax)
    handles = [Line2D([], [], ls=LINE[a][0], marker=LINE[a][1], lw=LINE[a][2], color=LINE[a][3], ms=4,
                      mfc="white" if a != "ml" else "0", mec=LINE[a][3]) for a in ARMS]
    labels = [f"{NAME[a]}: {uk(summ['bitrate'][a])}; {uk(summ['cum_stalls'][a])}" for a in ARMS]
    fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False, handlelength=3.4,
               bbox_to_anchor=(0.5, 1.0), columnspacing=1.2)
    fig.subplots_adjust(left=0.075, right=0.97, wspace=0.3, bottom=0.18, top=0.71)
    save(fig, "fig06_timeline_v3")


def fig_shares():
    d = load("session_shares.json")["shares"]
    groups = [("any_stall", "хоча б одна\nзупинка"), ("stall_over_2s", "зупинки разом\nпонад 2 с"),
              ("stall_over_10s", "зупинки разом\nпонад 10 с"), ("startup_over_2s", "запуск\nпонад 2 с"),
              ("startup_over_5s", "запуск\nпонад 5 с")]
    fig, ax = plt.subplots(figsize=(16 * CM, 5.7 * CM))
    w = 0.16
    for g, (k, _) in enumerate(groups):
        for j, a in enumerate(ARMS):
            v = 100 * d[k][a]["share"]
            lo, hi = (100 * q for q in d[k][a]["ci95"])
            xx = g + (j - 2) * w
            ax.bar(xx, v, width=w, color=FILL[a], hatch=HATCH[a], edgecolor="0", lw=0.6)
            ax.errorbar(xx, v, yerr=[[v - lo], [hi - v]], fmt="none", ecolor="0", lw=0.7, capsize=1.2)
            ax.annotate(uk(v, 0 if v >= 10 else 1), (xx, hi), xytext=(0, 2.5), textcoords="offset points",
                        ha="left", va="center", rotation_mode="anchor", fontsize=8, rotation=90)
    ax.axvline(2.5, color="0.5", lw=0.7, ls=(0, (4, 3)))
    ax.set_xticks(range(len(groups))); ax.set_xticklabels([lab for _, lab in groups])
    ax.set_ylabel("Частка сеансів, %")
    ax.set_ylim(0, 60)
    ax.text(1.0, 57, "зупинки", ha="center", va="top"); ax.text(3.5, 57, "запуск", ha="center", va="top")
    fig.legend([Patch(facecolor=FILL[a], hatch=HATCH[a], edgecolor="0") for a in ARMS], [NAME[a] for a in ARMS],
               loc="upper center", ncol=5, frameon=False, bbox_to_anchor=(0.5, 1.0), handlelength=2.2, handleheight=1.1)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.19, top=0.85)
    save(fig, "fig07_shares_v3")


def fig_heatmap():
    rows = [("yin_qoe_bitrate", "QoE (Інь), ум. од.", 0, 1), ("p1203_o46", "ITU-T P.1203, бали", 2, 1),
            ("vmaf_mean", "VMAF, середнє", 1, 1), ("vmaf_p5", "VMAF у найгірші\nмоменти (5-й перц.)", 1, 1),
            ("stall_count", "Зупинок на сеанс", 2, 1), ("worst_stall_s", "Найдовша зупинка, с", 2, 1),
            ("switch_count", "Перемикань на сеанс", 1, 1), ("redownload_bytes", "Повторно\nзавантажено, МБ", 2, 1e-6),
            ("total_bytes", "Обсяг даних, МБ", 1, 1e-6)]
    W, L, RH, HH = 16.0, 3.3, 0.86, 0.6
    cw = (W - 0.05 - L) / 5
    H = HH + RH * len(rows)
    fig, ax = canvas(W, H + 0.05)
    ax.set_ylim(H + 0.05, 0)
    for j, a in enumerate(ARMS):
        ax.text(L + cw * (j + 0.5), HH / 2, NAME[a], ha="center", va="center", fontweight="bold")
    for i, (m, name, dg, k) in enumerate(rows):
        y = HH + i * RH
        ax.text(0.05, y + RH / 2, name, ha="left", va="center", linespacing=1.15)
        A = BM[m]["arms"]
        ax.add_patch(Rectangle((L, y), cw, RH, facecolor="white", edgecolor="0", lw=0.6))
        ax.text(L + cw / 2, y + RH / 2, uk(A["ml"]["mean"] * k, dg), ha="center", va="center", fontsize=9.5,
                fontweight="bold")
        for j, c in enumerate(COMPS, 1):
            a = BM[m]["ml_advantage"][c]
            p = abs(100 * a["mean"] / A[c]["mean"])
            lo, hi = a["ci95"]
            if (m, c) in (("stall_count", "dashjs_bola"), ("vmaf_p5", "fugu")):
                fc, hat, tc, word = "0.88", "", "0", "не гірше"
            elif lo > 0:
                fc, hat, tc, word = "0.3", "", "white", f"краще на {uk(p)} %"
            elif hi < 0:
                fc, hat, tc, word = "white", "////", "0", f"гірше на {uk(p)} %"
            else:
                fc, hat, tc, word = "0.88", "", "0", "незначуща різниця"
            x = L + cw * j
            ax.add_patch(Rectangle((x, y), cw, RH, facecolor=fc, edgecolor="0", hatch=hat, lw=0.6))
            bb = dict(facecolor="white", edgecolor="none", pad=1.0) if hat else None
            ax.text(x + cw / 2, y + RH * 0.33, uk(A[c]["mean"] * k, dg), ha="center", va="center", fontsize=9,
                    color=tc, bbox=bb)
            ax.text(x + cw / 2, y + RH * 0.72, word, ha="center", va="center", fontsize=8, color=tc, bbox=bb)
    save(fig, "fig08_heatmap_v3")


if __name__ == "__main__":
    fig_controller(); fig_bench(); fig_screenshot()
    fig_advantage(); fig_strata(); fig_timeline(); fig_shares(); fig_heatmap()
