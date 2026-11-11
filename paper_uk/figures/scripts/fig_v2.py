"""Result figures 3-8 of the revised article (greyscale, 300 dpi). Every number is read from the committed
R19 result files in ../data; nothing is typed in by hand except the registered bar constants, which are read
from the verdict files where they are recorded."""

from __future__ import annotations

import numpy as np

from common import COMPS, GREY, HATCH, LABEL, MARK, METRIC_UA, browser_gate, load, plt, save, secondary, sim_gate

ARMS = ["ml"] + COMPS
BG = browser_gate()
BA = BG["analysis"]
BM = secondary(BG)
SG = sim_gate()
SM = SG["analysis"]["secondary"]["metrics"]
VER = load("r19_verdict.json")
SIM = load("CONF19_SIM.json")
ML = VER["arms"]["ml"]
SML = SIM["arms"]["r19n"]
ZBAR_B = VER["verdict"]["zbar"]
ZBAR_S = SML["bar"]["primaries"]["zbar"]

PRIM_UA = {"yin_qoe_bitrate": "QoE", "rebuffer_ratio": "частка зупинок", "vmaf_mean": "VMAF"}
NI_UA = {"startup_time_s": "запуск", "stall_count": "зупинки", "vmaf_p5": "VMAF p5"}


def fig3_forest() -> None:
    """Primaries (z) and non-inferiority cells (lower bound / margin) in both settings."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.8), gridspec_kw={"width_ratios": [1.05, 1]})
    keys = list(ML["primary_z"].keys())
    y = np.arange(len(keys))[::-1]
    zb = [ML["primary_z"][k] for k in keys]
    zs = [SML["z"][k] for k in keys]
    a.scatter(zb, y + 0.14, marker="o", color="0.05", s=22, label="браузер", zorder=3)
    a.scatter(zs, y - 0.14, marker="s", facecolor="white", edgecolor="0.05", s=22, label="симулятор", zorder=3)
    a.axvline(ZBAR_B, color="0.3", ls="--", lw=0.8)
    a.axvline(ZBAR_S, color="0.3", ls=":", lw=0.8)
    a.set_xlim(0, 80)
    a.set_yticks(y)
    a.set_yticklabels([f"{LABEL[k.split(':')[0]]}: {PRIM_UA[k.split(':')[1]]}" for k in keys])
    a.set_xlabel("z")
    a.set_title("а) первинні гіпотези (пороги: штрих, пунктир)", fontsize=8)
    a.legend(loc="upper right", frameon=False)
    a.grid(axis="x", color="0.9", lw=0.5)

    cb = {(c["comparator"], c["metric"]): c for c in ML["ni"]["cells"]}
    cs = {(c["comparator"], c["metric"]): c for c in SML["ni"]["cells"]}
    ck = list(cb.keys())
    y = np.arange(len(ck))[::-1]
    for cells, dy, kw in ((cb, 0.14, dict(marker="o", color="0.05")), (cs, -0.14, dict(marker="s", mfc="white", mec="0.05", color="0.05"))):
        adv = np.array([cells[k]["advantage"] / cells[k]["margin"] for k in ck])
        low = np.array([cells[k]["lower95_onesided"] / cells[k]["margin"] for k in ck])
        b.errorbar(np.clip(adv, -1.5, 4), y + dy, xerr=[np.clip(adv, -1.5, 4) - np.clip(low, -1.5, 4), 0 * adv], fmt="none", ecolor="0.3", lw=0.9, capsize=2)
        b.plot(np.clip(adv, -1.5, 4), y + dy, ls="none", ms=4.5, **kw)
    b.axvline(-1, color="0.2", ls="--", lw=0.9)
    b.axvline(0, color="0.6", lw=0.6)
    b.set_xlim(-1.5, 4.15)
    b.set_yticks(y)
    b.set_yticklabels([f"{LABEL[c]}: {NI_UA[m]}" for c, m in ck])
    b.set_xlabel("перевага R19n у частках межі (> 4 обрізано)")
    b.set_title("б) неменшовартісність (штрих — межа)", fontsize=8)
    b.grid(axis="x", color="0.9", lw=0.5)
    fig.tight_layout()
    save(fig, "fig03_forest")


def fig4_arm_means() -> None:
    """Per-arm means with 95% CI, browser, pooled 50/50 sample, common axis per metric."""
    mets = [
        ("yin_qoe_bitrate", "QoE (Інь), ум. од."),
        ("vmaf_mean", "VMAF, середнє"),
        ("stall_count", "кількість зупинок на сеанс"),
        ("rebuffer_ratio", "частка часу зупинок"),
        ("switch_count", "перемикань на сеанс"),
        ("startup_time_s", "час запуску, с"),
    ]
    fig, axs = plt.subplots(2, 3, figsize=(7.2, 4.4))
    for ax, (m, lab) in zip(axs.ravel(), mets):
        mean = [BM[m]["arms"][a]["mean"] for a in ARMS]
        lo = [BM[m]["arms"][a]["mean"] - BM[m]["arms"][a]["ci95"][0] for a in ARMS]
        hi = [BM[m]["arms"][a]["ci95"][1] - BM[m]["arms"][a]["mean"] for a in ARMS]
        x = np.arange(len(ARMS))
        for i, a in enumerate(ARMS):
            ax.bar(x[i], mean[i], color=GREY[a], edgecolor="0.1", hatch=HATCH[a], lw=0.6, width=0.72)
        ax.errorbar(x, mean, yerr=[lo, hi], fmt="none", ecolor="0.0", lw=0.9, capsize=2.5)
        ax.set_xticks(x)
        ax.set_xticklabels([LABEL[a].replace("ThroughputRule", "Thr.Rule") for a in ARMS], rotation=30, ha="right")
        ax.set_title(lab + (" (↓ краще)" if BM[m]["lower_better"] else " (↑ краще)"), fontsize=8)
        if m in ("yin_qoe_bitrate", "vmaf_mean"):
            ax.set_ylim(min(mean) * 0.9, max(mean) * 1.02)
    fig.tight_layout()
    save(fig, "fig04_arm_means")


def fig5_natural_mix() -> None:
    """Advantage in the enriched 50/50 sample vs re-weighted to the natural mix (descriptive)."""
    mets = [("yin_qoe_bitrate", "QoE (Інь), ум. од."), ("stall_count", "кількість зупинок"), ("vmaf_mean", "VMAF, середнє"), ("vmaf_p5", "VMAF, 5-й перцентиль")]
    nm = BA["natural_mix"]["metrics"]
    share = BA["natural_mix"]["natural_shares"]["slow"]
    fig, axs = plt.subplots(1, 4, figsize=(7.2, 2.7))
    x = np.arange(len(COMPS))
    for ax, (m, lab) in zip(axs, mets):
        for j, (src, col, hat, name) in enumerate(((BM[m]["ml_advantage"], "0.25", "", "вибірка 50/50"), (nm[m], "0.85", "///", f"природна суміш ({100 * share:.1f} % повільних)"))):
            mean = np.array([src[c]["mean"] for c in COMPS])
            lo = mean - np.array([src[c]["ci95"][0] for c in COMPS])
            hi = np.array([src[c]["ci95"][1] for c in COMPS]) - mean
            ax.bar(x + (j - 0.5) * 0.38, mean, width=0.38, color=col, hatch=hat, edgecolor="0.1", lw=0.5, label=name)
            ax.errorbar(x + (j - 0.5) * 0.38, mean, yerr=[lo, hi], fmt="none", ecolor="0", lw=0.8, capsize=2)
        ax.axhline(0, color="0", lw=0.6)
        ax.set_xticks(x)
        ax.set_xticklabels(["Thr.Rule", "BOLA", "R.MPC", "Fugu"], rotation=30, ha="right")
        ax.set_title(lab, fontsize=8)
    axs[0].set_ylabel("перевага R19n (+ краще)")
    h, l = axs[0].get_legend_handles_labels()
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.legend(h, l, frameon=False, fontsize=7.5, loc="lower center", ncol=2)
    save(fig, "fig05_natural_mix")


def fig6_strata_months() -> None:
    """QoE and rebuffer advantage by stratum and by month (browser; mean +- 1.96 cluster SE)."""
    ps, pm = ML["per_stratum"], ML["per_month"]
    months = sorted(next(iter(pm.values())).keys())
    fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.9), gridspec_kw={"width_ratios": [0.8, 1.3, 1.3]})
    a = axs[0]
    x = np.arange(len(COMPS))
    for j, (st, col, hat, name) in enumerate((("slow", "0.25", "", "повільні"), ("normal", "0.85", "///", "нормальні"))):
        v = [ps[f"{c}:yin_qoe_bitrate"][st]["mean_advantage"] for c in COMPS]
        e = [1.96 * ps[f"{c}:yin_qoe_bitrate"][st]["se_cluster"] for c in COMPS]
        a.bar(x + (j - 0.5) * 0.38, v, width=0.38, color=col, hatch=hat, edgecolor="0.1", lw=0.5, label=name)
        a.errorbar(x + (j - 0.5) * 0.38, v, yerr=e, fmt="none", ecolor="0", lw=0.8, capsize=2)
    a.set_xticks(x)
    a.set_xticklabels(["Thr.Rule", "BOLA", "R.MPC", "Fugu"], rotation=30, ha="right")
    a.set_title("а) перевага за QoE за стратами", fontsize=8)
    a.legend(frameon=False, fontsize=7, loc="upper left")
    a.set_ylim(0, 1150)
    for ax, (met, comps, title) in zip(axs[1:], (("yin_qoe_bitrate", COMPS, "б) перевага за QoE за місяцями"), ("rebuffer_ratio", ["dashjs_throughput", "robustmpc", "fugu"], "в) перевага за часткою зупинок за місяцями"))):
        xm = np.arange(len(months))
        for c in comps:
            d = pm[f"{c}:{met}"]
            v = np.array([d[mo]["mean_advantage"] for mo in months])
            e = np.array([1.96 * d[mo]["se_cluster"] for mo in months])
            ax.errorbar(xm, v, yerr=e, marker=MARK[c], ms=3.5, lw=0.9, color="0.15", mfc=GREY[c], capsize=1.5, label=LABEL[c], ls={"dashjs_throughput": "--", "dashjs_bola": "-.", "robustmpc": ":", "fugu": "-"}[c])
        ax.axhline(0, color="0", lw=0.6)
        ax.set_xticks(xm)
        ax.set_xticklabels([mo[2:] for mo in months], rotation=60, ha="right", fontsize=6.5)
        ax.set_title(title, fontsize=8)
        ax.legend(frameon=False, fontsize=6.5, ncol=2)
    fig.tight_layout()
    save(fig, "fig06_strata_months")


def fig7_tails() -> None:
    """Tails per arm, browser: start-up time and total stall duration, p90 and p99 with 95% CI."""
    t = BA["secondary"]["tails"]
    panels = [("startup_time_s_p90", "запуск, 90-й перцентиль, с"), ("startup_time_s_p99", "запуск, 99-й перцентиль, с"), ("stall_duration_s_p90", "тривалість зупинок, 90-й перц., с"), ("stall_duration_s_p99", "тривалість зупинок, 99-й перц., с")]
    fig, axs = plt.subplots(1, 4, figsize=(7.2, 2.6))
    x = np.arange(len(ARMS))
    for ax, (k, lab) in zip(axs, panels):
        v = [t[k]["arms"][a]["value"] for a in ARMS]
        lo = [t[k]["arms"][a]["value"] - t[k]["arms"][a]["ci95"][0] for a in ARMS]
        hi = [t[k]["arms"][a]["ci95"][1] - t[k]["arms"][a]["value"] for a in ARMS]
        for i, a in enumerate(ARMS):
            ax.bar(x[i], v[i], color=GREY[a], edgecolor="0.1", hatch=HATCH[a], lw=0.6, width=0.72)
        ax.errorbar(x, v, yerr=[lo, hi], fmt="none", ecolor="0", lw=0.9, capsize=2.5)
        ax.set_xticks(x)
        ax.set_xticklabels(["R19n", "Thr.Rule", "BOLA", "R.MPC", "Fugu"], rotation=40, ha="right", fontsize=7)
        ax.set_title(lab, fontsize=7.5)
    fig.tight_layout()
    save(fig, "fig07_tails")


def fig8_heatmap() -> None:
    """All 23 metrics x 4 comparators, browser and simulator: relative advantage, significance by the 95% CI."""
    mets = list(BM.keys())
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 5.6), sharey=True)
    for ax, (M, title) in zip(axs, ((BM, "а) браузер"), (SM, "б) симулятор"))):
        for i, m in enumerate(mets):
            for j, c in enumerate(COMPS):
                a = M[m]["ml_advantage"][c]
                base = abs(M[m]["arms"][c]["mean"]) or 1.0
                p = 100 * a["mean"] / base
                lo, hi = a["ci95"]
                if lo > 0:
                    fc, hat, tc = "0.35", "", "white"
                elif hi < 0:
                    fc, hat, tc = "white", "////", "0"
                else:
                    fc, hat, tc = "0.88", "", "0"
                ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=fc, edgecolor="0.1", hatch=hat, lw=0.4))
                ax.text(j + 0.5, i + 0.5, f"{p:+.1f}".replace(".", ","), ha="center", va="center", fontsize=6, color=tc, bbox=dict(facecolor="white", edgecolor="none", pad=0.4) if hat else None)
        ax.set_xlim(0, 4)
        ax.set_ylim(len(mets), 0)
        ax.set_xticks(np.arange(4) + 0.5)
        ax.set_xticklabels(["Thr.Rule", "BOLA", "R.MPC", "Fugu"], fontsize=7)
        ax.set_yticks(np.arange(len(mets)) + 0.5)
        ax.set_yticklabels([METRIC_UA[m] for m in mets], fontsize=6.8)
        ax.set_title(title, fontsize=8.5)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.tick_params(length=0)
    fig.tight_layout()
    save(fig, "fig08_heatmap")


if __name__ == "__main__":
    fig3_forest()
    fig4_arm_means()
    fig5_natural_mix()
    fig6_strata_months()
    fig7_tails()
    fig8_heatmap()
