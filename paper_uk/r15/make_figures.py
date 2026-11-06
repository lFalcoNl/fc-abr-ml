"""Figures for the Ukrainian R15 paper. Every number is copied from a committed report (see NUMBERS_SOURCES.md).

Run: python3 paper_uk/r15/make_figures.py  -> paper_uk/r15/figs/*.png
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parent / "figs"
OUT.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#52514e", "axes.labelcolor": "#0b0b0b", "xtick.color": "#52514e", "ytick.color": "#52514e",
    "axes.grid": True, "grid.color": "#e4e3df", "grid.linewidth": 0.6, "axes.axisbelow": True,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 200,
})
# validated default categorical order (dataviz palette.md), fixed per entity
C = {"ML": "#2a78d6", "Thr": "#eb6834", "BOLA": "#1baf7a", "RMPC": "#eda100", "Fugu": "#e87ba4"}
NAMES = {"ML": "R15 (ML)", "Thr": "ThroughputRule", "BOLA": "BOLA", "RMPC": "RobustMPC", "Fugu": "Fugu"}
ARMS = ["ML", "Thr", "BOLA", "RMPC", "Fugu"]
INK2 = "#52514e"

# 10 primaries + 2 excluded cells
CELLS = ["Thr:QoE", "Thr:зуп.", "Thr:VMAF", "BOLA:QoE", "BOLA:VMAF", "RMPC:QoE", "RMPC:зуп.", "RMPC:VMAF",
         "Fugu:QoE", "Fugu:зуп."]
Z_CONF = [12.19, 7.93, 14.02, 12.80, 16.83, 22.79, 14.24, 14.26, 12.47, 16.04]
Z_RF = [6.92, 0.33, 9.46, 7.33, 10.52, 16.10, 10.53, 9.00, 11.59, 11.52]


def fig_z():
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    x = range(len(CELLS))
    w = 0.38
    ax.bar([i - w / 2 - 0.01 for i in x], Z_CONF, w, color=C["ML"], label="Симулятор, CONF (N = 600)")
    ax.bar([i + w / 2 + 0.01 for i in x], Z_RF, w, color="#86b6ef", label="Браузер, reserve_fresh (N = 297)")
    ax.axhline(4, color=INK2, lw=1, ls="--", label="поріг симулятора, z = 4")
    ax.axhline(2.5, color=INK2, lw=1, ls=":", label="поріг браузера, z = 2,5")
    ax.annotate("z = 0,33", xy=(1 + w / 2, 0.33), xytext=(1.6, 6.0), fontsize=8,
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.set_xticks(list(x))
    ax.set_xticklabels(CELLS, rotation=35, ha="right", fontsize=8)
    ax.set_ylabel("z (перевага R15)")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT / "fig1_z_conf_vs_browser.png")
    plt.close(fig)


def fig_conf_means():
    # CONF arm means with 95% CI (GATE.md secondary table)
    data = {
        "Частка повторної буферизації, %": ([0.1967, 0.5496, 0.421, 2.04, 3.507],
                                           [(0.08884, 0.3546), (0.4064, 0.7285), (0.2887, 0.5914), (1.764, 2.341),
                                            (3.078, 3.972)]),
        "Середній VMAF": ([94.06, 91.57, 90.13, 92.17, 94.06],
                          [(93.6, 94.49), (90.83, 92.26), (89.32, 90.9), (91.5, 92.79), (93.56, 94.53)]),
        "QoE Yin (бітрейт), ×10³": ([4.125, 3.819, 3.749, 3.570, 3.795],
                                    [(3.980, 4.266), (3.648, 3.989), (3.574, 3.922), (3.398, 3.741), (3.616, 3.965)]),
        "Перемикань за сесію": ([4.332, 5.947, 7.428, 12.45, 12.72],
                                          [(4.04, 4.635), (5.502, 6.383), (6.832, 8.03), (11.84, 13.07),
                                           (12.01, 13.45)]),
    }
    fig, axes = plt.subplots(1, 4, figsize=(6.8, 2.6))
    for ax, (title, (m, ci)) in zip(axes, data.items()):
        lo = [mm - c[0] for mm, c in zip(m, ci)]
        hi = [c[1] - mm for mm, c in zip(m, ci)]
        ax.bar(range(5), m, 0.7, color=[C[a] for a in ARMS], yerr=[lo, hi], capsize=2,
               error_kw=dict(ecolor=INK2, lw=0.8))
        ax.set_title(title, fontsize=7.5)
        ax.set_xticks(range(5))
        ax.set_xticklabels(["R15", "Thr", "BOLA", "RMPC", "Fugu"], rotation=50, fontsize=7)
        ax.tick_params(axis="y", labelsize=7)
        if "VMAF" in title:
            ax.set_ylim(85, 96)
        if "Yin" in title:
            ax.set_ylim(3.0, 4.4)
    fig.tight_layout()
    fig.savefig(OUT / "fig2_conf_arm_means.png")
    plt.close(fig)


def fig_strata():
    # CONF per-stratum ML advantage on the 3 rebuffer primaries + 2 VMAF (GATE.md "Primary tests per stratum")
    cells = ["Thr", "RMPC", "Fugu"]
    slow = [0.006824, 0.03631, 0.06573]
    slow_ci = [(0.005262, 0.008492), (0.03228, 0.04047), (0.05998, 0.0718)]
    normal = [0.000234, 0.0005538, 0.0004737]
    normal_ci = [(2.132e-05, 0.0005941), (9.057e-05, 0.001184), (0.0001259, 0.0009328)]
    fig, ax = plt.subplots(figsize=(4.6, 2.6))
    w = 0.36
    for k, (vals, cis, col, lab) in enumerate([(slow, slow_ci, C["ML"], "повільні вікна (n = 300)"),
                                                (normal, normal_ci, "#86b6ef", "звичайні вікна (n = 300)")]):
        xs = [i + (k - 0.5) * (w + 0.02) for i in range(3)]
        v = [x * 100 for x in vals]
        lo = [(x - c[0]) * 100 for x, c in zip(vals, cis)]
        hi = [(c[1] - x) * 100 for x, c in zip(vals, cis)]
        ax.bar(xs, v, w, color=col, yerr=[lo, hi], capsize=2, error_kw=dict(ecolor=INK2, lw=0.8), label=lab)
    ax.set_xticks(range(3))
    ax.set_xticklabels(["проти ThroughputRule", "проти RobustMPC", "проти Fugu"], fontsize=8)
    ax.set_ylabel("Перевага R15, в. п. частки\nповторної буферизації")
    ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig3_conf_strata_rebuffer.png")
    plt.close(fig)


def fig_browser_slow():
    # reserve_fresh slow windows (n=147), mean rebuffer ratio per window (R15_RESULT.md:24)
    vals = [0.00797, 0.00854, 0.00646, 0.0507, 0.0893]
    # calib300 slow (n=200) browser/sim rebuffer (DECISIONS 05:50Z)
    br = [0.0086, 0.0130, 0.0097, 0.0473, 0.0719]
    sim = [0.0058, 0.0095, 0.0084, 0.0408, 0.0682]
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.7))
    ax = axes[0]
    ax.bar(range(5), [v * 100 for v in vals], 0.7, color=[C[a] for a in ARMS])
    for i, v in enumerate(vals):
        ax.text(i, v * 100 + 0.15, f"{v * 100:.2f}".replace(".", ","), ha="center", fontsize=7)
    ax.set_xticks(range(5))
    ax.set_xticklabels(["R15", "Thr", "BOLA", "RMPC", "Fugu"], fontsize=8)
    ax.set_ylabel("Частка повторної буферизації, %")
    ax.set_title("reserve_fresh, повільні вікна (n = 147)", fontsize=8)
    ax = axes[1]
    w = 0.38
    ax.bar([i - w / 2 - 0.01 for i in range(5)], [v * 100 for v in sim], w, color="#b7d3f6", label="симулятор")
    ax.bar([i + w / 2 + 0.01 for i in range(5)], [v * 100 for v in br], w, color=C["ML"], label="браузер")
    ax.set_xticks(range(5))
    ax.set_xticklabels(["R15", "Thr", "BOLA", "RMPC", "Fugu"], fontsize=8)
    ax.set_title("calib300, повільні вікна (n = 200)", fontsize=8)
    ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig4_browser_slow_rebuffer.png")
    plt.close(fig)


def fig_margin_trail():
    # z of the R15-vs-ThroughputRule rebuffer margin (positive = R15 stalls less), per look
    labels = ["SEL 2-D\n(розробка,\nN = 1200)", "CONF\n(симулятор,\nN = 600)", "calib300\n(браузер,\nповільні, 200)",
              "reserve_fresh\n(браузер,\nN = 297)", "екран R16\n(браузер,\nповільні, 416)"]
    z = [7.41, 7.93, 3.14, 0.33, 2.91]
    cols = ["#b7d3f6", C["ML"], "#b7d3f6", C["ML"], "#b7d3f6"]
    fig, ax = plt.subplots(figsize=(6.2, 2.8))
    ax.bar(range(5), z, 0.6, color=cols)
    for i, v in enumerate(z):
        ax.text(i, v + 0.2, f"{v:.2f}".replace(".", ","), ha="center", fontsize=8)
    ax.axhline(2.5, color=INK2, lw=1, ls=":")
    ax.text(4.45, 2.65, "2,5", fontsize=7.5, color=INK2, ha="right")
    ax.set_xticks(range(5))
    ax.set_xticklabels(labels, fontsize=7.5)
    ax.set_ylabel("z переваги R15 над\nThroughputRule (зупинки)")
    fig.tight_layout()
    fig.savefig(OUT / "fig5_stall_margin_trail.png")
    plt.close(fig)


def fig_r16_forest():
    names = ["C1a (запас 0,3)", "C2a (накладні 19 мс)", "C1b (запас 0,6), опис.", "C4 (правило доливу), опис."]
    est = [0.00042, 0.00005, 0.00073, -0.00062]
    ci = [(-0.00032, 0.00113), (-0.00056, 0.00074), (-0.00031, 0.00175), (-0.00149, 0.00019)]
    fig, ax = plt.subplots(figsize=(5.2, 2.2))
    ys = list(range(len(names)))[::-1]
    for y, e, c in zip(ys, est, ci):
        ax.plot([c[0] * 1000, c[1] * 1000], [y, y], color=INK2, lw=1.2)
        ax.plot(e * 1000, y, "o", ms=6, color=C["ML"], mec="white", mew=1.2)
    ax.axvline(0, color=INK2, lw=0.8, ls="--")
    ax.set_yticks(ys)
    ax.set_yticklabels(names, fontsize=8)
    ax.set_xlabel("Δ частки повторної буферизації (кандидат − R15), ×10⁻³")
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    fig.savefig(OUT / "fig6_r16_forest.png")
    plt.close(fig)


def fig_r17():
    ids = ["4704", "3153", "3864", "4563", "1826", "5105", "523", "3208", "4351", "2998"]
    d = [0.0855, 0.0107, 0.0596, -0.0740, 0.0059, 0.0081, -0.0193, -0.0300, 0.0064, 0.0464]
    fig, ax = plt.subplots(figsize=(5.6, 2.4))
    ax.bar(range(10), d, 0.65, color=[C["Thr"] if v > 0 else C["ML"] for v in d])
    ax.axhline(0, color=INK2, lw=0.8)
    ax.axhline(0.0099, color=INK2, lw=1, ls="--")
    ax.text(9.4, 0.013, "середнє +0,0099", fontsize=7.5, color=INK2, ha="right")
    ax.set_xticks(range(10))
    ax.set_xticklabels(ids, fontsize=8)
    ax.set_xlabel("Вікно (ідентифікатор rp13)")
    ax.set_ylabel("Δ частки повт. буфер.\n(R15 − Thr), середнє 5 повторів")
    fig.tight_layout()
    fig.savefig(OUT / "fig7_r17_step0.png")
    plt.close(fig)


if __name__ == "__main__":
    for f in (fig_z, fig_conf_means, fig_strata, fig_browser_slow, fig_margin_trail, fig_r16_forest, fig_r17):
        f()
    print(sorted(p.name for p in OUT.glob("*.png")))
