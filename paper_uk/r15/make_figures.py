"""Figures for the Ukrainian FC-ABR v15 paper (black and white, default matplotlib).

Every number is copied from a committed report (see NUMBERS_SOURCES.md).
Run: python3 paper_uk/r15/make_figures.py  -> paper_uk/r15/figs/*.png
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parent / "figs"
OUT.mkdir(exist_ok=True)

ARMS = ["FC-ABR", "Thr", "BOLA", "RMPC", "Fugu"]
BAR = dict(color="white", edgecolor="black")
BAR2 = dict(color="white", edgecolor="black", hatch="///")
ERR = dict(ecolor="black", capsize=3)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=200)
    plt.close(fig)


def two_bars(ax, a, b, label_a, label_b):
    x = range(len(a))
    w = 0.4
    ax.bar([i - w / 2 for i in x], a, w, label=label_a, **BAR)
    ax.bar([i + w / 2 for i in x], b, w, label=label_b, **BAR2)


def fig_z():
    cells = ["Thr:QoE", "Thr:зуп.", "Thr:VMAF", "BOLA:QoE", "BOLA:VMAF", "RMPC:QoE", "RMPC:зуп.", "RMPC:VMAF",
             "Fugu:QoE", "Fugu:зуп."]
    z_conf = [12.19, 7.93, 14.02, 12.80, 16.83, 22.79, 14.24, 14.26, 12.47, 16.04]
    z_rf = [6.92, 0.33, 9.46, 7.33, 10.52, 16.10, 10.53, 9.00, 11.59, 11.52]
    fig, ax = plt.subplots(figsize=(7, 3.2))
    two_bars(ax, z_conf, z_rf, "Симулятор, підтверджувальна вибірка (N = 600)",
             "Браузер, незалежна вибірка (N = 297)")
    ax.axhline(4, color="black", linestyle="--", linewidth=1, label="поріг симулятора, z = 4")
    ax.axhline(2.5, color="black", linestyle=":", linewidth=1, label="поріг браузера, z = 2,5")
    ax.set_xticks(range(len(cells)))
    ax.set_xticklabels(cells, rotation=35, ha="right")
    ax.set_ylabel("z (перевага FC-ABR)")
    ax.legend(fontsize=8)
    save(fig, "fig1_z_conf_vs_browser.png")


def fig_conf_means():
    panels = [
        ("Частка повт. буферизації, %", [0.1967, 0.5496, 0.421, 2.04, 3.507],
         [(0.08884, 0.3546), (0.4064, 0.7285), (0.2887, 0.5914), (1.764, 2.341), (3.078, 3.972)], None),
        ("Середній VMAF", [94.06, 91.57, 90.13, 92.17, 94.06],
         [(93.6, 94.49), (90.83, 92.26), (89.32, 90.9), (91.5, 92.79), (93.56, 94.53)], (85, 96)),
        ("QoE Yin, ×10³", [4.125, 3.819, 3.749, 3.570, 3.795],
         [(3.980, 4.266), (3.648, 3.989), (3.574, 3.922), (3.398, 3.741), (3.616, 3.965)], (3.0, 4.4)),
        ("Перемикань за сесію", [4.332, 5.947, 7.428, 12.45, 12.72],
         [(4.04, 4.635), (5.502, 6.383), (6.832, 8.03), (11.84, 13.07), (12.01, 13.45)], None),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(7, 2.6))
    for ax, (title, m, ci, ylim) in zip(axes, panels):
        yerr = [[v - c[0] for v, c in zip(m, ci)], [c[1] - v for v, c in zip(m, ci)]]
        ax.bar(range(5), m, 0.7, yerr=yerr, error_kw=ERR, **BAR)
        ax.set_title(title, fontsize=8)
        ax.set_xticks(range(5))
        ax.set_xticklabels(ARMS, rotation=60, fontsize=7)
        ax.tick_params(axis="y", labelsize=7)
        if ylim:
            ax.set_ylim(*ylim)
    save(fig, "fig2_conf_arm_means.png")


def fig_strata():
    slow = [0.006824, 0.03631, 0.06573]
    slow_ci = [(0.005262, 0.008492), (0.03228, 0.04047), (0.05998, 0.0718)]
    normal = [0.000234, 0.0005538, 0.0004737]
    normal_ci = [(2.132e-05, 0.0005941), (9.057e-05, 0.001184), (0.0001259, 0.0009328)]

    def err(v, c):
        return [[(a - b[0]) * 100 for a, b in zip(v, c)], [(b[1] - a) * 100 for a, b in zip(v, c)]]

    fig, ax = plt.subplots(figsize=(5, 2.8))
    w = 0.4
    ax.bar([i - w / 2 for i in range(3)], [v * 100 for v in slow], w, yerr=err(slow, slow_ci), error_kw=ERR,
           label="повільні вікна (n = 300)", **BAR)
    ax.bar([i + w / 2 for i in range(3)], [v * 100 for v in normal], w, yerr=err(normal, normal_ci), error_kw=ERR,
           label="звичайні вікна (n = 300)", **BAR2)
    ax.set_xticks(range(3))
    ax.set_xticklabels(["проти ThroughputRule", "проти RobustMPC", "проти Fugu"], fontsize=8)
    ax.set_ylabel("Перевага FC-ABR, в. п.")
    ax.legend(fontsize=8)
    save(fig, "fig3_conf_strata_rebuffer.png")


def fig_browser_slow():
    rf = [0.00797, 0.00854, 0.00646, 0.0507, 0.0893]
    br = [0.0086, 0.0130, 0.0097, 0.0473, 0.0719]
    sim = [0.0058, 0.0095, 0.0084, 0.0408, 0.0682]
    fig, axes = plt.subplots(1, 2, figsize=(7, 2.8))
    axes[0].bar(range(5), [v * 100 for v in rf], 0.6, **BAR)
    axes[0].set_title("а) незалежна вибірка, повільні вікна (n = 147)", fontsize=8)
    axes[0].set_ylabel("Частка повторної буферизації, %")
    two_bars(axes[1], [v * 100 for v in sim], [v * 100 for v in br], "симулятор", "браузер")
    axes[1].set_title("б) калібрувальна вибірка, повільні вікна (n = 200)", fontsize=8)
    axes[1].legend(fontsize=8)
    for ax in axes:
        ax.set_xticks(range(5))
        ax.set_xticklabels(ARMS, fontsize=8)
    save(fig, "fig4_browser_slow_rebuffer.png")


def fig_margin_trail():
    labels = ["розробка\n(симулятор,\n1200)", "підтвердження\n(симулятор,\n600)",
              "калібрування\n(браузер,\nповільні 200)", "незалежна\n(браузер,\n297)",
              "екран v16\n(браузер,\nповільні 416)"]
    z = [7.41, 7.93, 3.14, 0.33, 2.91]
    fig, ax = plt.subplots(figsize=(6.5, 2.9))
    ax.bar(range(5), z, 0.6, **BAR)
    for i, v in enumerate(z):
        ax.text(i, v + 0.15, f"{v:.2f}".replace(".", ","), ha="center", fontsize=8)
    ax.axhline(2.5, color="black", linestyle=":", linewidth=1)
    ax.set_xticks(range(5))
    ax.set_xticklabels(labels, fontsize=7.5)
    ax.set_ylabel("z переваги FC-ABR над\nThroughputRule (зупинки)")
    save(fig, "fig5_stall_margin_trail.png")


def fig_r16_forest():
    names = ["C1a (запас 0,3)", "C2a (накладні 19 мс)", "C1b (запас 0,6), опис.", "C4 (правило доливу), опис."]
    est = [0.00042, 0.00005, 0.00073, -0.00062]
    ci = [(-0.00032, 0.00113), (-0.00056, 0.00074), (-0.00031, 0.00175), (-0.00149, 0.00019)]
    fig, ax = plt.subplots(figsize=(5.5, 2.3))
    ys = [3, 2, 1, 0]
    xerr = [[(e - c[0]) * 1000 for e, c in zip(est, ci)], [(c[1] - e) * 1000 for e, c in zip(est, ci)]]
    ax.errorbar([e * 1000 for e in est], ys, xerr=xerr, fmt="o", color="black", capsize=3)
    ax.axvline(0, color="black", linestyle="--", linewidth=0.8)
    ax.set_yticks(ys)
    ax.set_yticklabels(names, fontsize=8)
    ax.set_xlabel("Δ частки повторної буферизації (кандидат − v15), ×10⁻³")
    save(fig, "fig6_r16_forest.png")


def fig_r17():
    ids = ["4704", "3153", "3864", "4563", "1826", "5105", "523", "3208", "4351", "2998"]
    d = [0.0855, 0.0107, 0.0596, -0.0740, 0.0059, 0.0081, -0.0193, -0.0300, 0.0064, 0.0464]
    fig, ax = plt.subplots(figsize=(6, 2.6))
    ax.bar(range(10), d, 0.6, **BAR)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axhline(0.0099, color="black", linestyle="--", linewidth=1, label="середнє +0,0099")
    ax.set_xticks(range(10))
    ax.set_xticklabels(ids, fontsize=8)
    ax.set_xlabel("Вікно (ідентифікатор rp13)")
    ax.set_ylabel("Δ (v15 − Thr)")
    ax.legend(fontsize=8)
    save(fig, "fig7_r17_step0.png")


def fig_r18_z():
    cells = ["Thr:QoE", "Thr:зуп.", "Thr:VMAF", "BOLA:QoE", "BOLA:VMAF", "RMPC:QoE", "RMPC:зуп.", "RMPC:VMAF",
             "Fugu:QoE", "Fugu:зуп."]
    z_conf = [12.19, 7.93, 14.02, 12.80, 16.83, 22.79, 14.24, 14.26, 12.47, 16.04]
    z_look1 = [6.92, 0.33, 9.46, 7.33, 10.52, 16.10, 10.53, 9.00, 11.59, 11.52]
    z_r18 = [23.46, 6.22, 33.88, 26.11, 37.28, 53.90, 33.73, 32.68, 37.08, 41.55]
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    x = range(10)
    ax.plot(x, z_conf, "o", color="black", markerfacecolor="white", label="симулятор, підтверджувальна")
    ax.plot(x, z_look1, "s", color="black", label="браузер, перша перевірка")
    ax.plot(x, z_r18, "^", color="black", markerfacecolor="white", label="браузер, повторна перевірка")
    ax.axhline(2.81, color="black", linestyle="--", linewidth=0.8)
    ax.set_yscale("log")
    ax.set_xticks(list(x))
    ax.set_xticklabels(cells, fontsize=7, rotation=35, ha="right")
    ax.set_ylabel("z")
    ax.legend(fontsize=7)
    save(fig, "fig8_r18_z_compare.png")


if __name__ == "__main__":
    for f in (fig_z, fig_conf_means, fig_strata, fig_browser_slow, fig_margin_trail, fig_r16_forest, fig_r17, fig_r18_z):
        f()
    print(sorted(p.name for p in OUT.glob("*.png")))
