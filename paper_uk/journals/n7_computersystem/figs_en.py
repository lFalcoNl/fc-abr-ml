"""English-label copies of the article figures (same data files in paper_uk/figures/data, same drawing code as
paper_uk/figures/scripts/{common,fig_schemes,fig_v2}.py; only the labels are translated and the decimal point is used).
Writes PNG files into ./figures_en. Usage: python3 figs_en.py"""


from __future__ import annotations

import csv
import gzip
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

FIG = Path(__file__).resolve().parent / "figures_en"
DATA = Path(__file__).resolve().parents[2] / "figures" / "data"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.titlesize": 9.5,
        "axes.labelsize": 9,
        "legend.fontsize": 8,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "svg.fonttype": "none",
        "hatch.linewidth": 0.6,
    }
)

COMPS = ["dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]
LABEL = {
    "ml": "FC-ABR",
    "r19n": "FC-ABR",
    "r15": "previous version",
    "dashjs_throughput": "ThroughputRule",
    "dashjs_bola": "BOLA",
    "robustmpc": "RobustMPC",
    "fugu": "Fugu",
}
# greyscale-safe: distinct grey levels + hatching / line styles
GREY = {
    "ml": "0.05",
    "r19n": "0.05",
    "r15": "0.45",
    "dashjs_throughput": "0.80",
    "dashjs_bola": "0.62",
    "robustmpc": "0.40",
    "fugu": "0.92",
}
HATCH = {"dashjs_throughput": "///", "dashjs_bola": "\\\\\\", "robustmpc": "xxx", "fugu": "...", "ml": "", "r19n": ""}
LSTYLE = {
    "ml": "-",
    "r19n": "-",
    "r15": (0, (1, 1)),
    "dashjs_throughput": (0, (6, 2)),
    "dashjs_bola": (0, (3, 1, 1, 1)),
    "robustmpc": (0, (1, 1.5)),
    "fugu": (0, (5, 1, 1, 1, 1, 1)),
}
LCOLOR = {
    "ml": "0.0",
    "r19n": "0.0",
    "r15": "0.35",
    "dashjs_throughput": "0.55",
    "dashjs_bola": "0.35",
    "robustmpc": "0.45",
    "fugu": "0.25",
}
MARK = {"ml": "o", "r19n": "o", "r15": "s", "dashjs_throughput": "v", "dashjs_bola": "^", "robustmpc": "D", "fugu": "x"}



def load(name: str) -> dict:
    return json.loads((DATA / name).read_text())


def browser_gate() -> dict:
    return load("gate_ml.json")["gate"]


def sim_gate() -> dict:
    return load("gate_r19n.json")


def secondary(g: dict) -> dict:
    return g["analysis"]["secondary"]["metrics"]


def pct(metrics: dict, m: str, c: str) -> tuple[float, float, float]:
    """FC-ABR advantage over comparator c as % of the comparator mean (+ = FC-ABR better), with the
    95% clustered-bootstrap CI of the advantage scaled by the same comparator mean."""
    a = metrics[m]["ml_advantage"][c]
    base = abs(metrics[m]["arms"][c]["mean"])
    return 100 * a["mean"] / base, 100 * a["ci95"][0] / base, 100 * a["ci95"][1] / base


def sim_rows() -> list[dict]:
    with gzip.open(DATA / "sim_per_window.csv.gz", "rt") as f:
        return list(csv.DictReader(f))


def save(fig, stem: str) -> None:
    for ext in ("png",):
        fig.savefig(FIG / f"{stem}.{ext}", dpi=220, bbox_inches="tight")
    plt.close(fig)
    print("wrote", stem)



from matplotlib.patches import FancyArrowPatch, FancyBboxPatch



def box(ax, x, y, w, h, text, fill="white", bold=False, fs=9, dashed=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fill, ec="0.1", lw=1.1, ls="--" if dashed else "-"))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal", linespacing=1.25)


def arrow(ax, p, q, text=None, dy=0.12, both=False, fs=7.8, rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="<|-|>" if both else "-|>", mutation_scale=12, lw=1.1, color="0.1", connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=2))
    if text:
        ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + dy, text, ha="center", va="center", fontsize=fs, color="0.15", bbox=dict(fc="white", ec="none", pad=0.6))


def canvas(w, h, figsize):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def fig1_bench():
    fig, ax = canvas(12, 6.6, (10.4, 5.72))
    ax.text(0.1, 6.35, "a) browser environment", fontsize=9.5, fontweight="bold")
    box(ax, 0.1, 4.3, 2.0, 1.5, "Puffer trace\nwindow:\nthroughput and RTT\nper second", fill="0.92")
    box(ax, 2.9, 4.3, 2.0, 1.5, "Network emulator\nmahimahi", )
    box(ax, 5.7, 3.9, 3.3, 2.3, "", fill="0.96")
    ax.text(7.35, 5.95, "Chromium browser", ha="center", fontsize=9, fontweight="bold")
    box(ax, 5.9, 4.9, 2.9, 0.75, "dash.js 4.7.4 player")
    box(ax, 5.9, 4.05, 2.9, 0.7, "ABR rule", fill="0.85", bold=True)
    box(ax, 9.9, 4.85, 2.0, 1.25, "Decision service:\nFC-ABR, RobustMPC,\nFugu", fill="0.85")
    box(ax, 9.9, 3.5, 2.0, 0.9, "Session log\n(no metrics)")
    box(ax, 2.9, 2.75, 2.0, 0.9, "HTTP server\nwith video segments")
    arrow(ax, (2.1, 5.05), (2.9, 5.05))
    arrow(ax, (4.9, 5.05), (5.7, 5.05))
    arrow(ax, (3.9, 3.65), (3.9, 4.3))
    arrow(ax, (8.8, 4.55), (9.9, 5.3), both=True)
    ax.text(9.35, 4.6, "request,\ndecision", ha="center", va="top", fontsize=7.5, color="0.15")
    arrow(ax, (8.8, 4.25), (9.9, 3.95))
    ax.plot([0.1, 11.9], [2.35, 2.35], color="0.5", lw=0.8, ls=(0, (4, 3)))
    ax.text(0.1, 2.05, "b) trace-driven simulator (same windows, same algorithms)", fontsize=9.5, fontweight="bold")
    box(ax, 0.1, 0.35, 2.0, 1.3, "Same\ntrace window", fill="0.92")
    box(ax, 2.9, 0.35, 3.0, 1.3, "Model of the network\nand the dash.js player")
    box(ax, 6.7, 0.35, 2.3, 1.3, "Same code\nof the five algorithms", fill="0.85")
    box(ax, 9.9, 0.35, 2.0, 1.3, "Single script\nfor metrics\nand statistics", fill="0.92", bold=True)
    arrow(ax, (2.1, 1.0), (2.9, 1.0))
    arrow(ax, (5.9, 1.0), (6.7, 1.0), both=True)
    arrow(ax, (9.0, 1.0), (9.9, 1.0))
    arrow(ax, (10.9, 3.5), (10.9, 1.65))
    save(fig, "fig01_architecture")


def fig_controller():
    fig, ax = canvas(12, 4.6, (10.4, 3.99))
    box(ax, 0.1, 1.7, 1.9, 1.4, "Session history:\n8 downloads,\nRTT, buffer", fill="0.92")
    box(ax, 2.6, 1.7, 2.0, 1.4, "Quantile\nthroughput\nforecast")
    box(ax, 5.2, 3.2, 1.9, 0.9, "scenario P05\nweight 0.5", fs=8.5)
    box(ax, 5.2, 1.95, 1.9, 0.9, "scenario P20\nweight 0.3", fs=8.5)
    box(ax, 5.2, 0.7, 1.9, 0.9, "scenario P50\nweight 0.2", fs=8.5)
    box(ax, 7.8, 1.3, 2.2, 2.2, "Planner:\ndash.js model\non each\nscenario,\n7 segments ahead", fill="0.85", bold=True, fs=8.8)
    box(ax, 10.5, 1.7, 1.4, 1.4, "Decision:\nrung and\nfastSwitch", fill="0.92", fs=8.8)
    box(ax, 7.8, 0.05, 2.2, 0.85, "Ramp-up rule\n(session start only)", dashed=True, fs=8.5)
    arrow(ax, (2.0, 2.4), (2.6, 2.4))
    for y in (3.65, 2.4, 1.15):
        arrow(ax, (4.6, 2.4), (5.2, y))
        arrow(ax, (7.1, y), (7.8, 2.4))
    arrow(ax, (10.0, 2.4), (10.5, 2.4))
    arrow(ax, (8.9, 0.9), (8.9, 1.3))
    ax.text(10.1, 0.48, "changes the\nscenario weights", ha="left", va="center", fontsize=8)
    ax.text(6.15, 4.4, "three throughput scenarios", ha="center", fontsize=8.5, style="italic")
    save(fig, "fig02_controller")






import json

import numpy as np

from matplotlib.ticker import FuncFormatter, ScalarFormatter



_save = save


def save(fig, name):
    """Typographic minus on numeric y axes, then save."""
    for ax in fig.axes:
        if isinstance(ax.yaxis.get_major_formatter(), ScalarFormatter):
            ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.10g}".replace("-", "−")))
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


def bars(ax, vals, lo, hi, ylabel):
    x = np.arange(len(ARMS))
    for i, a in enumerate(ARMS):
        ax.bar(x[i], vals[i], color=GREY[a], edgecolor="0.1", hatch=HATCH[a], lw=0.7, width=0.7)
    ax.errorbar(x, vals, yerr=[lo, hi], fmt="none", ecolor="0", lw=1.0, capsize=3)
    for xi, v, h in zip(x, vals, hi):
        ax.annotate( (f"{v:.0f}" if v >= 100 else f"{v:.1f}" if v >= 10 else f"{v:.2f}" if v >= 0.1 else f"{v:.3f}"), (xi, v + h), xytext=(0, 2), textcoords="offset points", ha="center", va="bottom", fontsize=8.5)
    ax.set_xticks(x)
    ax.set_xticklabels([SHORT[a] for a in ARMS], rotation=35, ha="right")
    ax.set_title(ylabel, fontsize=10)
    ax.set_ylim(ax.get_ylim()[0], max(v + h for v, h in zip(vals, hi)) * 1.12)


def fig2_advantage() -> None:
    """By how many percent FC-ABR is better than each algorithm on the three primary metrics (browser, 6000 windows),
    with the 95% confidence interval. Light hatched bars: the two cells the protocol keeps descriptive."""
    panels = [("yin_qoe_bitrate", "QoE higher by, %"), ("vmaf_mean", "VMAF higher by, %"), ("rebuffer_ratio", "Stall time lower by, %")]
    desc = {("dashjs_bola", "rebuffer_ratio"), ("fugu", "vmaf_mean")}
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 3.3))
    x = np.arange(len(COMPS))
    for ax, (m, title) in zip(axs, panels):
        for k, c in enumerate(COMPS):
            v, lo, hi = pct(BM, m, c)
            d = (c, m) in desc
            ax.bar(k, v, width=0.68, color="0.9" if d else "0.3", hatch="///" if d else "", edgecolor="0.1", lw=0.7)
            ax.errorbar(k, v, yerr=[[v - lo], [hi - v]], fmt="none", ecolor="0", lw=1.0, capsize=3)
            ax.annotate(("+" if v > 0 else "") + f"{v:.1f}", (k, hi), xytext=(0, 2), textcoords="offset points", ha="center", va="bottom", fontsize=8.5)
        ax.axhline(0, color="0", lw=0.9)
        ax.set_xticks(x)
        ax.set_xticklabels([SHORT[c] for c in COMPS], rotation=35, ha="right")
        ax.set_title(title, fontsize=10)
        ax.set_ylim(min(0, ax.get_ylim()[0]), ax.get_ylim()[1] * 1.12)
    fig.tight_layout(w_pad=1.6)
    save(fig, "fig04_advantage")




def fig10_strata() -> None:
    """All five algorithms in slow and in normal networks (registered strata, 3000 windows each)."""
    nm = load("natural_mix_arms.json")["metrics"]
    fig, axs = plt.subplots(2, 2, figsize=(6.6, 5.6))
    for r, (st, name) in enumerate((("slow", "Slow networks"), ("normal", "Normal networks"))):
        for c, (m, lab) in enumerate((("yin_qoe_bitrate", "QoE (Yin), units (higher is better)"), ("stall_count", "Stalls per session (lower is better)"))):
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



def fig6_session_shares() -> None:
    """Share of sessions with stalls and with a slow start, by algorithm (browser; data/session_shares.json)."""
    d = load("session_shares.json")["shares"]
    groups = [("Sessions with stalls, %", [("any_stall", "at least\none stall"), ("stall_over_2s", "stalls over 2 s\nin total"), ("stall_over_10s", "stalls over 10 s\nin total")]),
              ("Sessions with a slow start-up, %", [("startup_over_2s", "start-up\nover 2 s"), ("startup_over_5s", "start-up\nover 5 s")])]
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
                ax.annotate(f"{v:.0f}" if v >= 10 else f"{v:.1f}", (xx, hi), xytext=(0, 1.5), textcoords="offset points", ha="center", va="bottom", fontsize=6.8)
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
    rows = [("yin_qoe_bitrate", "QoE (Yin), units", 0, 1), ("p1203_o46", "ITU-T P.1203 score, points", 2, 1), ("vmaf_mean", "VMAF, mean, points", 1, 1),
            ("vmaf_p5", "VMAF, 5th percentile, points", 1, 1), ("stall_count", "Stalls per session", 2, 1), ("worst_stall_s", "Longest stall, s", 2, 1),
            ("switch_count", "Switches per session", 1, 1), ("redownload_bytes", "Re-downloaded, MB", 2, 1e-6), ("total_bytes", "Data volume, MB", 1, 1e-6)]
    fmt = lambda x, d: f"{x:.{d}f}"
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
                fc, hat, tc, word = "0.88", "", "0", "not worse"
            elif lo > 0:
                fc, hat, tc, word = "0.30", "", "white", f"better by {fmt(p, 1)}%"
            elif hi < 0:
                fc, hat, tc, word = "white", "////", "0", f"worse by {fmt(p, 1)}%"
            else:
                fc, hat, tc, word = "0.88", "", "0", "no significant difference"
            ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=fc, edgecolor="0.1", hatch=hat, lw=0.6))
            if word is None:
                ax.text(j + 0.5, i + 0.5, "not compared", ha="center", va="center", fontsize=8.5, color="0.3")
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
    fmt = lambda x: f"{x:.1f}"
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.6))
    for ax, (k, title, unit) in zip(axs, (("bitrate", "Mean video bitrate", "Mbit/s"), ("cum_stalls", "Stalls since session start", "per session"))):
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
        ax.set_xlabel("Time since session start, s")
        ax.grid(color="0.92", lw=0.6)
    fig.subplots_adjust(left=0.07, right=0.80, wspace=0.85, bottom=0.15, top=0.9)
    save(fig, "fig08_avg_timeline")



if __name__ == "__main__":
    FIG.mkdir(exist_ok=True)
    fig1_bench()
    fig_controller()
    fig2_advantage()
    fig10_strata()
    fig6_session_shares()
    fig7_heatmap()
    fig8_avg_timeline()
