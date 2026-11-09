#!/usr/bin/env python3
"""Result figures 5-12 from the committed R19 result files (copies in ../data, see extract_data.py).
Only the tested arms appear: R19n, ThroughputRule, BOLA, RobustMPC, Fugu (+ R15 in the simulator, descriptive)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from common import (
    COMPS,
    GREY,
    HATCH,
    LABEL,
    LCOLOR,
    LSTYLE,
    MARK,
    METRIC_UA,
    browser_gate,
    load,
    pct,
    save,
    secondary,
    sim_gate,
    sim_rows,
)

B = browser_gate()
S = sim_gate()
BM = secondary(B)
SM = secondary(S)
V = load("r19_verdict.json")["arms"]["ml"]
C = load("CONF19_SIM.json")
R15G = load("gate_r15.json")

PRIM = [
    ("dashjs_throughput", "yin_qoe_bitrate"),
    ("dashjs_throughput", "rebuffer_ratio"),
    ("dashjs_throughput", "vmaf_mean"),
    ("dashjs_bola", "yin_qoe_bitrate"),
    ("dashjs_bola", "vmaf_mean"),
    ("robustmpc", "yin_qoe_bitrate"),
    ("robustmpc", "rebuffer_ratio"),
    ("robustmpc", "vmaf_mean"),
    ("fugu", "yin_qoe_bitrate"),
    ("fugu", "rebuffer_ratio"),
]
SHORT = {"yin_qoe_bitrate": "QoE", "rebuffer_ratio": "частка зупинок", "vmaf_mean": "VMAF"}


def z_of(metrics, m, c):
    """Normal-approximation z of the R19n advantage from its 95% CI (used only to mark p < 0.001)."""
    a = metrics[m]["ml_advantage"][c]
    sd = (a["ci95"][1] - a["ci95"][0]) / 3.92
    return a["mean"] / sd if sd > 0 else math.inf


def fig5():
    mets = ["yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean", "vmaf_p5", "p1203_o46", "stall_count", "switch_count"]
    fig, ax = plt.subplots(figsize=(7.4, 3.8))
    w = 0.2
    x = np.arange(len(mets))
    for j, c in enumerate(COMPS):
        vals = [pct(BM, m, c) for m in mets]
        mid = [v[0] for v in vals]
        err = np.array([[v[0] - v[1] for v in vals], [v[2] - v[0] for v in vals]])
        xs = x + (j - 1.5) * w
        ax.bar(xs, mid, w, color=GREY[c], hatch=HATCH[c], edgecolor="0.1", lw=0.6, label=LABEL[c])
        ax.errorbar(xs, mid, yerr=err, fmt="none", ecolor="0.0", elinewidth=0.7, capsize=1.5)
        for xi, m, v in zip(xs, mets, mid):
            if abs(z_of(BM, m, c)) > 3.29:
                ax.text(xi, v + (3 if v >= 0 else -3), "*", ha="center", va="bottom" if v >= 0 else "top", fontsize=7)
    ax.axhline(0, color="0.0", lw=0.7)
    short5 = ["QoE\n(Yin)", "Частка\nзупинок", "VMAF\nсереднє", "VMAF\np5", "ITU-T\nP.1203", "Кількість\nзупинок", "Кількість\nперемикань"]
    ax.set_xticks(x, short5, fontsize=7.5)
    ax.set_ylabel("Перевага R19n, % від середнього\nалгоритму порівняння (+ = краще)")
    ax.legend(ncol=4, frameon=False, loc="upper left", fontsize=7.5)
    ax.set_ylim(-5, 100)
    save(fig, "fig05_improvement_browser")


def fig6():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.4), sharey=True)
    labels = [f"{LABEL[c]}: {SHORT[m]}" for c, m in PRIM]
    yy = np.arange(len(PRIM))[::-1]
    for ax, (zs, bar, title) in zip(
        axes,
        [
            (V["primary_z"], 2.81, "а) браузер (поріг z ≥ 2,81)"),
            (C["arms"]["r19n"]["z"], 4.0, "б) симулятор (поріг z ≥ 4)"),
        ],
    ):
        z = [zs[f"{c}:{m}"] for c, m in PRIM]
        ax.hlines(yy, 0, z, color="0.6", lw=0.8)
        ax.plot(z, yy, "o", color="0.0", ms=4.5)
        ax.axvline(bar, color="0.0", ls="--", lw=0.9)
        for zi, yi in zip(z, yy):
            ax.text(zi + 1.2, yi, f"{zi:.2f}".replace(".", ","), va="center", fontsize=6.5)
        ax.set_title(title)
        ax.set_xlim(0, 88)
        ax.set_xlabel("z = перевага / бутстреп-SD")
    axes[0].set_yticks(yy, labels, fontsize=7)
    save(fig, "fig06_primary_forest")


def fig7():
    ni_b = {(c["comparator"], c["metric"]): c for c in V["ni"]["cells"]}
    ni_s = {(c["comparator"], c["metric"]): c for c in C["arms"]["r19n"]["ni"]["cells"]}
    short = {"startup_time_s": "запуск (0,25 с)", "stall_count": "зупинки (0,05)", "vmaf_p5": "VMAF p5 (1,0)"}
    cells = [(c, m) for m in ("startup_time_s", "stall_count", "vmaf_p5") for c in COMPS]
    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    yy = np.arange(len(cells))[::-1]
    for ni, mk, fc, off in [(ni_b, "o", "0.0", 0.15), (ni_s, "s", "white", -0.15)]:
        for (c, m), yi in zip(cells, yy):
            cell = ni[(c, m)]
            lo, adv, mg = cell["lower95_onesided"] / cell["margin"], cell["advantage"] / cell["margin"], cell["margin"]
            ax.plot([lo, adv], [yi + off] * 2, color="0.4", lw=1.0)
            ax.plot(adv, yi + off, mk, mfc=fc, mec="0.0", ms=4.5)
            ax.plot(lo, yi + off, "|", color="0.0", ms=7)
    ax.axvline(-1, color="0.0", ls="--", lw=0.9)
    ax.axvline(0, color="0.6", lw=0.6)
    ax.set_xscale("symlog", linthresh=1)
    ax.set_xticks([-1, 0, 1, 3, 10, 30, 60], ["−1", "0", "1", "3", "10", "30", "60"])
    ax.set_yticks(yy, [f"{LABEL[c]}: {short[m]}" for c, m in cells], fontsize=7)
    ax.set_xlabel("Перевага R19n у частках межі (+ = краще); | — нижня одностороння 95% межа;\nпунктир (−1) — межа неменшовартісності")
    ax.legend(handles=[Line2D([], [], marker="o", ls="", mfc="0.0", mec="0.0", label="браузер"),
                       Line2D([], [], marker="s", ls="", mfc="white", mec="0.0", label="симулятор")],
              frameon=False, loc="lower right", fontsize=7)
    save(fig, "fig07_ni_forest")


def fig8():
    rows = sim_rows()
    arms = ["r19n", *COMPS]
    specs = [("yin_qoe_bitrate", "а) QoE (Yin, бітрейт)", False), ("stall_duration_s", "б) Тривалість зупинок, с", True),
             ("vmaf_p5", "в) VMAF, 5-й перцентиль", False)]
    fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.7))
    for ax, (m, title, ccdf) in zip(axes, specs):
        for a in arms:
            v = np.sort(np.array([float(r[m]) for r in rows if r["arm"] == a]))
            n = len(v)
            if ccdf:
                xs = np.logspace(-2, 2.5, 200)
                ys = [(v > x).mean() for x in xs]
                ax.plot(xs, ys, color=LCOLOR[a], ls=LSTYLE[a], lw=1.6 if a == "r19n" else 1.0, label=LABEL[a])
            else:
                ax.plot(v, np.arange(1, n + 1) / n, color=LCOLOR[a], ls=LSTYLE[a], lw=1.6 if a == "r19n" else 1.0,
                        label=LABEL[a])
        ax.set_title(title, fontsize=8)
        if ccdf:
            ax.set_xscale("log")
            ax.set_ylabel("P(тривалість > x)")
        else:
            ax.set_ylabel("Емпірична ФР")
    axes[0].set_xlim(-2000, 6500)
    axes[2].set_xlim(0, 100)
    axes[0].legend(frameon=False, fontsize=6.5, loc="upper left")
    fig.tight_layout()
    save(fig, "fig08_cdf_sim")


def fig9():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.3), gridspec_kw={"width_ratios": [1.15, 1]})
    labels = [f"{LABEL[c]}: {SHORT[m]}" for c, m in PRIM]
    yy = np.arange(len(PRIM))[::-1]
    for st, mk, fc, off in [("slow", "o", "0.0", 0.15), ("normal", "s", "white", -0.15)]:
        z = [V["per_stratum"][f"{c}:{m}"][st]["mean_advantage"] / V["per_stratum"][f"{c}:{m}"][st]["se_cluster"]
             for c, m in PRIM]
        axes[0].plot(z, yy + off, mk, mfc=fc, mec="0.0", ms=4.5, ls="")
    axes[0].axvline(2.81, color="0.0", ls="--", lw=0.8)
    axes[0].set_xscale("log")
    axes[0].set_xticks([3, 10, 30, 100], ["3", "10", "30", "100"])
    axes[0].minorticks_off()
    axes[0].set_yticks(yy, labels, fontsize=6.8)
    axes[0].set_xlabel("z у страті (перевага / кластерна SE)")
    axes[0].set_title("а) первинні гіпотези за стратами", fontsize=8)
    ni = V["ni_by_stratum_descriptive"]
    cells = [(c, m) for c in COMPS for m in ("startup_time_s", "stall_count", "vmaf_p5")]
    margin = {"startup_time_s": 0.25, "stall_count": 0.05, "vmaf_p5": 1.0}
    y2 = np.arange(len(cells))[::-1]
    for st, mk, fc, off in [("slow", "o", "0.0", 0.15), ("normal", "s", "white", -0.15)]:
        h = [(ni[st]["lower95"][f"{c}:{m}"] + margin[m]) / margin[m] for c, m in cells]
        axes[1].plot(h, y2 + off, mk, mfc=fc, mec="0.0", ms=4.5, ls="")
    axes[1].axvline(0, color="0.0", ls="--", lw=0.8)
    axes[1].set_xscale("symlog", linthresh=1)
    axes[1].set_xticks([0, 1, 3, 10, 30, 100], ["0", "1", "3", "10", "30", "100"])
    short = {"startup_time_s": "запуск", "stall_count": "зупинки", "vmaf_p5": "VMAF p5"}
    axes[1].set_yticks(y2, [f"{LABEL[c]}: {short[m]}" for c, m in cells], fontsize=6.5)
    axes[1].set_xlabel("Запас (нижня межа + межа) / межа; > 0 — виконано")
    axes[1].set_title("б) неменшовартісність за стратами", fontsize=8)
    axes[1].legend(handles=[Line2D([], [], marker="o", ls="", mfc="0.0", mec="0.0", label="повільні (3000)"),
                            Line2D([], [], marker="s", ls="", mfc="white", mec="0.0", label="нормальні (3000)")],
                   frameon=False, fontsize=6.5, loc="lower right")
    fig.tight_layout()
    save(fig, "fig09_strata")


def scatter_cells():
    out = []
    for m in BM:
        for c in COMPS:
            if BM[m]["arms"][c]["mean"] == 0 or SM[m]["arms"][c]["mean"] == 0:
                continue
            out.append((m, c, pct(BM, m, c)[0], pct(SM, m, c)[0]))
    return out


def fig10():
    cells = scatter_cells()
    fig, ax = plt.subplots(figsize=(4.6, 4.2))
    for c in COMPS:
        b = [x[2] for x in cells if x[1] == c]
        s = [x[3] for x in cells if x[1] == c]
        ax.plot(s, b, MARK[c], mfc="white" if c in ("dashjs_bola", "fugu") else "0.3", mec="0.0", ms=4.5, ls="",
                label=LABEL[c])
    lim = (-30, 100)
    ax.plot(lim, lim, color="0.5", lw=0.7, ls="--")
    ax.axhline(0, color="0.7", lw=0.5)
    ax.axvline(0, color="0.7", lw=0.5)
    ax.set_xlim(*lim)
    ax.set_ylim(*lim)
    bx = np.array([x[2] for x in cells])
    sx = np.array([x[3] for x in cells])
    r = np.corrcoef(bx, sx)[0, 1]
    agree = int(((bx > 0) == (sx > 0)).sum())
    ax.text(-27, 92, f"r Пірсона = {r:.2f}".replace(".", ",") + f"\nзбіг знака: {agree}/{len(cells)}", fontsize=7,
            va="top")
    ax.set_xlabel("Перевага R19n у симуляторі, %")
    ax.set_ylabel("Перевага R19n у браузері, %")
    ax.legend(frameon=False, fontsize=7, loc="lower right")
    save(fig, "fig10_sim_vs_browser")
    return r, agree, len(cells)


R15_METS = ["yin_qoe_bitrate", "vmaf_mean", "vmaf_p5", "p1203_o46", "delivered_bitrate_kbps", "switch_count",
            "stall_count", "rebuffer_ratio", "startup_time_s", "worst_switch_step_rungs", "redownload_bytes",
            "total_bytes"]


def r15_rel():
    base = secondary(R15G)
    pm = C["paired"]["pooled"]["metrics"]
    out = []
    for m in R15_METS:
        d = pm[m]
        sgn = -1 if d["lower_better"] else 1
        mean_r15 = abs(base[m]["arms"]["ml"]["mean"])
        lo, hi = sorted([sgn * d["ci95"][0], sgn * d["ci95"][1]])
        out.append((m, 100 * sgn * d["mean_diff"] / mean_r15, 100 * lo / mean_r15, 100 * hi / mean_r15))
    return out


def fig11():
    rel = r15_rel()
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    yy = np.arange(len(rel))[::-1]
    for (m, v, lo, hi), yi in zip(rel, yy):
        fc = "0.2" if lo > 0 else ("white" if hi < 0 else "0.75")
        ax.barh(yi, v, color=fc, edgecolor="0.0", lw=0.6, hatch="xxx" if hi < 0 else None)
        ax.plot([lo, hi], [yi, yi], color="0.0", lw=0.8)
    ax.axvline(0, color="0.0", lw=0.7)
    ax.set_yticks(yy, [METRIC_UA[m] for m in R15_METS], fontsize=7)
    ax.set_xlabel("R19n − R15 у симуляторі, % від середнього R15 (+ = R19n краще)")
    ax.legend(handles=[Patch(fc="0.2", ec="0.0", label="R19n краще (95% ДІ > 0)"),
                       Patch(fc="0.75", ec="0.0", label="різниця в межах шуму"),
                       Patch(fc="white", ec="0.0", hatch="xxx", label="R19n гірше (95% ДІ < 0)")],
              frameon=False, fontsize=6.8, loc="upper center", bbox_to_anchor=(0.4, -0.16), ncol=3)
    save(fig, "fig11_r19n_vs_r15")


def category(metrics, m, c):
    lo, hi = metrics[m]["ml_advantage"][c]["ci95"]
    return 1 if lo > 0 else (-1 if hi < 0 else 0)


def fig12():
    mets = list(BM.keys())
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 6.2), sharey=True)
    for ax, (M, title) in zip(axes, [(BM, "а) браузер"), (SM, "б) симулятор")]):
        for i, m in enumerate(mets):
            for j, c in enumerate(COMPS):
                k = category(M, m, c)
                fc = {1: "0.35", 0: "0.92", -1: "white"}[k]
                ax.add_patch(plt.Rectangle((j, len(mets) - 1 - i), 1, 1, fc=fc, ec="white" if k != -1 else "0.0",
                                           hatch="xxx" if k == -1 else None, lw=0.6))
                base = M[m]["arms"][c]["mean"]
                txt = "—" if base == 0 else f"{pct(M, m, c)[0]:+.1f}".replace(".", ",")
                ax.text(j + 0.5, len(mets) - 0.5 - i, txt, ha="center", va="center", fontsize=5.6,
                        color="white" if k == 1 else "0.0")
        ax.set_xlim(0, 4)
        ax.set_ylim(0, len(mets))
        ax.set_xticks(np.arange(4) + 0.5, [LABEL[c] for c in COMPS], fontsize=6.6, rotation=20)
        ax.set_title(title, fontsize=8.5)
        ax.tick_params(length=0)
        for s in ("left", "bottom"):
            ax.spines[s].set_visible(False)
    axes[0].set_yticks(np.arange(len(mets))[::-1] + 0.5, [METRIC_UA[m] for m in mets], fontsize=6.6)
    fig.legend(handles=[Patch(fc="0.35", label="R19n значуще краще"), Patch(fc="0.92", label="без значущої різниці"),
                        Patch(fc="white", ec="0.0", hatch="xxx", label="R19n значуще гірше")],
               loc="lower center", ncol=3, frameon=False, fontsize=7, bbox_to_anchor=(0.55, -0.01))
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    save(fig, "fig12_heatmap")


if __name__ == "__main__":
    fig5()
    fig6()
    fig7()
    fig8()
    fig9()
    print("fig10 r, agree, n:", fig10())
    fig11()
    fig12()
    for row in r15_rel():
        print("R15", row)
