"""Result figures 2-8 of the revised article: simple greyscale charts, one message each, 300 dpi.
Every number is read from the committed R19 result files in ../data."""

from __future__ import annotations

import json

import numpy as np

from matplotlib.ticker import FuncFormatter, ScalarFormatter

from common import COMPS, DATA, GREY, HATCH, LABEL, METRIC_UA, browser_gate, load, plt, secondary
from common import save as _save


def save(fig, name):
    """Decimal comma on numeric y axes (Ukrainian typography), then save."""
    for ax in fig.axes:
        if isinstance(ax.yaxis.get_major_formatter(), ScalarFormatter):
            ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.10g}".replace(".", ",").replace("-", "−")))
    _save(fig, name)

plt.rcParams.update({"font.size": 10, "axes.labelsize": 10, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5, "legend.fontsize": 9.5})
ARMS = ["ml"] + COMPS
SHORT = {"ml": "FC-ABR", "dashjs_throughput": "ThroughputRule", "dashjs_bola": "BOLA", "robustmpc": "RobustMPC", "fugu": "Fugu"}
BG = browser_gate()
BA = BG["analysis"]
BM = secondary(BG)
VER = load("r19_verdict.json")
ML = VER["arms"]["ml"]
SML = load("CONF19_SIM.json")["arms"]["r19n"]
PRIM_UA = {"yin_qoe_bitrate": "QoE", "rebuffer_ratio": "частка зупинок", "vmaf_mean": "VMAF"}


def bars(ax, vals, lo, hi, ylabel):
    x = np.arange(len(ARMS))
    for i, a in enumerate(ARMS):
        ax.bar(x[i], vals[i], color=GREY[a], edgecolor="0.1", hatch=HATCH[a], lw=0.7, width=0.7)
    ax.errorbar(x, vals, yerr=[lo, hi], fmt="none", ecolor="0", lw=1.0, capsize=3)
    for xi, v, h in zip(x, vals, hi):
        ax.annotate( (f"{v:.0f}" if v >= 100 else f"{v:.1f}" if v >= 10 else f"{v:.2f}" if v >= 0.1 else f"{v:.3f}").replace(".", ","), (xi, v + h), xytext=(0, 2), textcoords="offset points", ha="center", va="bottom", fontsize=8.5)
    ax.set_xticks(x)
    ax.set_xticklabels([SHORT[a] for a in ARMS], rotation=35, ha="right")
    ax.set_title(ylabel, fontsize=10)
    ax.set_ylim(ax.get_ylim()[0], max(v + h for v, h in zip(vals, hi)) * 1.12)


def fig2_advantage() -> None:
    """By how many percent FC-ABR is better than each algorithm on the three primary metrics (browser, 6000 windows),
    with the 95% confidence interval. Light hatched bars: the two cells the protocol keeps descriptive."""
    from common import pct
    panels = [("yin_qoe_bitrate", "QoE вища на, %"), ("vmaf_mean", "VMAF вищий на, %"), ("rebuffer_ratio", "Час зупинок менший на, %")]
    desc = {("dashjs_bola", "rebuffer_ratio"), ("fugu", "vmaf_mean")}
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 3.3))
    x = np.arange(len(COMPS))
    for ax, (m, title) in zip(axs, panels):
        for k, c in enumerate(COMPS):
            v, lo, hi = pct(BM, m, c)
            d = (c, m) in desc
            ax.bar(k, v, width=0.68, color="0.9" if d else "0.3", hatch="///" if d else "", edgecolor="0.1", lw=0.7)
            ax.errorbar(k, v, yerr=[[v - lo], [hi - v]], fmt="none", ecolor="0", lw=1.0, capsize=3)
            ax.annotate(("+" if v > 0 else "") + f"{v:.1f}".replace(".", ","), (k, hi), xytext=(0, 2), textcoords="offset points", ha="center", va="bottom", fontsize=8.5)
        ax.axhline(0, color="0", lw=0.9)
        ax.set_xticks(x)
        ax.set_xticklabels([SHORT[c] for c in COMPS], rotation=35, ha="right")
        ax.set_title(title, fontsize=10)
        ax.set_ylim(min(0, ax.get_ylim()[0]), ax.get_ylim()[1] * 1.12)
    fig.tight_layout(w_pad=1.6)
    save(fig, "fig04_advantage")


def fig3_arm_means() -> None:
    mets = [("yin_qoe_bitrate", "QoE (Інь), ум. од. (більше = краще)"), ("vmaf_mean", "VMAF, бали (більше = краще)"), ("stall_count", "Зупинок на сеанс (менше = краще)"), ("switch_count", "Перемикань на сеанс (менше = краще)")]
    fig, axs = plt.subplots(2, 2, figsize=(6.6, 5.4))
    for ax, (m, lab) in zip(axs.ravel(), mets):
        A = BM[m]["arms"]
        v = [A[a]["mean"] for a in ARMS]
        bars(ax, v, [A[a]["mean"] - A[a]["ci95"][0] for a in ARMS], [A[a]["ci95"][1] - A[a]["mean"] for a in ARMS], lab)
        if m == "yin_qoe_bitrate":
            ax.set_ylim(3000, 4200)
        if m == "vmaf_mean":
            ax.set_ylim(86, 94.5)
    fig.tight_layout(h_pad=1.6, w_pad=1.6)
    save(fig, "fig03_arm_means")


def fig4_natural_mix() -> None:
    """All five algorithms at the natural network mix (4 % slow): per-arm means from data/natural_mix_arms.json."""
    nm = load("natural_mix_arms.json")["metrics"]
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.3))
    for ax, (m, lab, ylim) in zip(axs, (("yin_qoe_bitrate", "QoE (Інь), ум. од. (більше = краще)", 5000), ("stall_count", "Зупинок на сеанс (менше = краще)", 0))):
        v = [nm[m][a]["natural_mean"] for a in ARMS]
        bars(ax, v, [nm[m][a]["natural_mean"] - nm[m][a]["natural_ci95"][0] for a in ARMS], [nm[m][a]["natural_ci95"][1] - nm[m][a]["natural_mean"] for a in ARMS], lab)
        ax.set_ylim(ylim, 5650 if ylim else ax.get_ylim()[1])
    fig.tight_layout(w_pad=2.0)
    save(fig, "fig04_natural_mix")


def fig10_strata() -> None:
    """All five algorithms in slow and in normal networks (registered strata, 3000 windows each)."""
    nm = load("natural_mix_arms.json")["metrics"]
    fig, axs = plt.subplots(2, 2, figsize=(6.6, 5.6))
    for r, (st, name) in enumerate((("slow", "Повільні мережі"), ("normal", "Нормальні мережі"))):
        for c, (m, lab) in enumerate((("yin_qoe_bitrate", "QoE (Інь), ум. од. (більше = краще)"), ("stall_count", "Зупинок на сеанс (менше = краще)"))):
            ax = axs[r, c]
            v = [nm[m][a][st + "_mean"] for a in ARMS]
            bars(ax, v, [nm[m][a][st + "_mean"] - nm[m][a][st + "_ci95"][0] for a in ARMS], [nm[m][a][st + "_ci95"][1] - nm[m][a][st + "_mean"] for a in ARMS], lab if r == 0 else "")
            if c == 0:
                ax.set_ylabel(name, fontsize=11, fontweight="bold")
            if m == "yin_qoe_bitrate":
                lo = min(v) * 0.93
                ax.set_ylim(lo, lo + (max(v) - lo) * 1.25)
    fig.tight_layout(h_pad=1.6, w_pad=1.6)
    save(fig, "fig05_strata")


def fig5_months() -> None:
    pm = ML["per_month"]
    months = sorted(next(iter(pm.values())).keys())
    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    xm = np.arange(len(months))
    sty = {"dashjs_throughput": ("--", "v"), "dashjs_bola": ("-.", "^"), "robustmpc": (":", "D"), "fugu": ("-", "o")}
    for c in COMPS:
        d = pm[f"{c}:yin_qoe_bitrate"]
        v = np.array([d[mo]["mean_advantage"] for mo in months])
        e = np.array([1.96 * d[mo]["se_cluster"] for mo in months])
        ax.errorbar(xm, v, yerr=e, ls=sty[c][0], marker=sty[c][1], ms=5, lw=1.2, color="0.1", mfc=GREY[c], capsize=2, label="проти " + LABEL[c])
    ax.axhline(0, color="0", lw=0.8)
    ax.set_ylim(0, 800)
    ax.set_xticks(xm)
    ax.set_xticklabels([f"{mo[5:]}.{mo[:4]}" for mo in months], rotation=45, ha="right")
    ax.set_ylabel("Перевага FC-ABR за QoE, ум. од.")
    ax.legend(frameon=False, ncol=2, loc="upper right")
    fig.tight_layout()
    save(fig, "fig05_months")


def fig6_session_shares() -> None:
    """Share of sessions with stalls and with a slow start, by algorithm (browser; data/session_shares.json)."""
    d = load("session_shares.json")["shares"]
    groups = [("Сеанси із зупинками, %", [("any_stall", "хоча б одна\nзупинка"), ("stall_over_2s", "зупинки разом\nпонад 2 с"), ("stall_over_10s", "зупинки разом\nпонад 10 с")]),
              ("Сеанси з повільним запуском, %", [("startup_over_2s", "запуск\nпонад 2 с"), ("startup_over_5s", "запуск\nпонад 5 с")])]
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 3.6), gridspec_kw={"width_ratios": [3, 2]})
    w = 0.16
    for ax, (title, keys) in zip(axs, groups):
        for g, (k, lab) in enumerate(keys):
            for j, a in enumerate(ARMS):
                v = 100 * d[k][a]["share"]
                lo, hi = (100 * q for q in d[k][a]["ci95"])
                xx = g + (j - 2) * w
                ax.bar(xx, v, width=w, color=GREY[a], hatch=HATCH[a], edgecolor="0.1", lw=0.6, label=LABEL[a] if g == 0 else None)
                ax.errorbar(xx, v, yerr=[[v - lo], [hi - v]], fmt="none", ecolor="0", lw=0.8, capsize=1.5)
                ax.annotate(f"{v:.0f}" if v >= 10 else f"{v:.1f}".replace(".", ","), (xx, hi), xytext=(0, 1.5), textcoords="offset points", ha="center", va="bottom", fontsize=6.8)
        ax.set_xticks(range(len(keys)))
        ax.set_xticklabels([lab for _, lab in keys], fontsize=9)
        ax.set_title(title, fontsize=10)
        ax.set_ylim(0, ax.get_ylim()[1] * 1.08)
    h, l = axs[0].get_legend_handles_labels()
    fig.tight_layout(rect=(0, 0, 1, 0.9), w_pad=1.5)
    fig.legend(h, l, frameon=False, loc="upper center", ncol=5, fontsize=9)
    save(fig, "fig08_session_shares")


def fig7_heatmap() -> None:
    """Six main metrics: the value of each algorithm and by how many percent FC-ABR is better or worse."""
    rows = [("yin_qoe_bitrate", "QoE (Інь), ум. од.", 0, 1), ("p1203_o46", "Оцінка ITU-T P.1203, бали", 2, 1), ("vmaf_mean", "VMAF, середнє, бали", 1, 1),
            ("vmaf_p5", "VMAF у найгірші моменти, бали", 1, 1), ("stall_count", "Зупинок на сеанс", 2, 1), ("worst_stall_s", "Найдовша зупинка, с", 2, 1),
            ("switch_count", "Перемикань на сеанс", 1, 1), ("redownload_bytes", "Повторно завантажено, МБ", 2, 1e-6), ("total_bytes", "Обсяг даних, МБ", 1, 1e-6)]
    fmt = lambda x, d: f"{x:.{d}f}".replace(".", ",")
    fig, ax = plt.subplots(figsize=(8.6, 6.2))
    for i, (m, name, d, k) in enumerate(rows):
        A = BM[m]["arms"]
        ax.add_patch(plt.Rectangle((0, i), 1, 1, facecolor="white", edgecolor="0.1", lw=0.6))
        ax.text(0.5, i + 0.5, fmt(A["ml"]["mean"] * k, d), ha="center", va="center", fontsize=12, fontweight="bold")
        for j, c in enumerate(COMPS, 1):
            a = BM[m]["ml_advantage"][c]
            p = abs(100 * a["mean"] / A[c]["mean"])
            lo, hi = a["ci95"]
            if m == "startup_time_s" and c in ("robustmpc", "fugu"):
                fc, hat, tc, word = "white", "", "0", None
            elif (m, c) in (("stall_count", "dashjs_bola"), ("vmaf_p5", "fugu")):  # non-inferiority only: no "better" mark
                fc, hat, tc, word = "0.88", "", "0", "не гірше"
            elif lo > 0:
                fc, hat, tc, word = "0.30", "", "white", f"краще на {fmt(p, 1)} %"
            elif hi < 0:
                fc, hat, tc, word = "white", "////", "0", f"гірше на {fmt(p, 1)} %"
            else:
                fc, hat, tc, word = "0.88", "", "0", "різниця незначуща"
            ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=fc, edgecolor="0.1", hatch=hat, lw=0.6))
            if word is None:
                ax.text(j + 0.5, i + 0.5, "не порівнюється", ha="center", va="center", fontsize=8.5, color="0.3")
                continue
            box = dict(facecolor="white", edgecolor="none", pad=1.5) if hat else None
            ax.text(j + 0.5, i + 0.34, fmt(A[c]["mean"] * k, d), ha="center", va="center", fontsize=11, color=tc, bbox=box)
            ax.text(j + 0.5, i + 0.70, word, ha="center", va="center", fontsize=9, color=tc, bbox=box)
    ax.set_xlim(0, 5)
    ax.set_ylim(len(rows), 0)
    ax.set_xticks(np.arange(5) + 0.5)
    ax.set_xticklabels(["FC-ABR"] + [LABEL[c] for c in COMPS], fontsize=10.5)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(len(rows)) + 0.5)
    ax.set_yticklabels([r[1] for r in rows], fontsize=10.5)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(length=0)
    fig.tight_layout()
    save(fig, "fig07_heatmap")


def fig8_avg_timeline() -> None:
    """Slow networks only (3000 windows, browser): average video bitrate over the session and the number of stalls
    accumulated since the start. One line per algorithm, labelled at its end; FC-ABR is the thick black line."""
    d = load("avg_timelines.json")
    t = np.array(d["t_s"])
    S = d["strata"]["slow"]
    sty = {"ml": ("-", 3.0, "0.0"), "dashjs_throughput": ("--", 1.5, "0.35"), "dashjs_bola": ("-.", 1.5, "0.35"), "robustmpc": (":", 1.8, "0.35"), "fugu": ((0, (6, 2)), 1.5, "0.6")}
    fmt = lambda x: f"{x:.1f}".replace(".", ",")
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.6))
    for ax, (k, title, unit) in zip(axs, (("bitrate", "Середній бітрейт відео", "Мбіт/с"), ("cum_stalls", "Зупинок від початку сеансу", "шт. на сеанс"))):
        ends = []
        for a in ARMS:
            y = np.array(S[a][k])
            if k == "bitrate":
                y = np.convolve(np.pad(y, 4, mode="edge"), np.ones(9) / 9, mode="valid")
            ls, lw, col = sty[a]
            ax.plot(t, y, ls=ls, lw=lw, color=col)
            val = float(np.mean(S[a][k][20:])) if k == "bitrate" else float(S[a][k][-1])
            ends.append([val, a, val])
        ends.sort()
        ax.set_ylim(1.5 if k == "bitrate" else 0, 3.3 if k == "bitrate" else None)
        gap = (ax.get_ylim()[1] - ax.get_ylim()[0]) * 0.075
        for n in range(1, len(ends)):
            ends[n][0] = max(ends[n][0], ends[n - 1][0] + gap)
        for (ypos, a, val) in ends:
            ax.text(102, ypos, f"{LABEL[a]}: {fmt(val)}", va="center", fontsize=8.5, fontweight="bold" if a == "ml" else "normal")
        ax.set_xlim(0, 100)
        ax.set_title(title, fontsize=10.5)
        ax.set_ylabel(unit)
        ax.set_xlabel("Час від початку сеансу, с")
        ax.grid(color="0.92", lw=0.6)
    fig.subplots_adjust(left=0.07, right=0.80, wspace=0.85, bottom=0.15, top=0.9)
    save(fig, "fig08_avg_timeline")


if __name__ == "__main__":
    fig2_advantage()
    fig3_arm_means()
    fig4_natural_mix()
    fig10_strata()
    fig6_session_shares()
    fig7_heatmap()
    fig8_avg_timeline()
