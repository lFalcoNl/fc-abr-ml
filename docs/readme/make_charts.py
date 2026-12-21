"""Draw the README charts from chart_data.json (see extract_data.py for the sources).

Usage: python3 docs/readme/make_charts.py
"""

import json
from collections.abc import Callable
from pathlib import Path
from typing import NamedTuple

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.axes import Axes  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402

HERE = Path(__file__).parent
BLUE, GRAY, RED, INK, INK2, GRID = "#257de0", "#a9a9a9", "#ec4647", "#191919", "#666666", "#e6e6e6"
NAMES = {"ml": "FC-ABR", "dashjs_throughput": "ThroughputRule", "dashjs_bola": "BOLA", "robustmpc": "RobustMPC",
         "fugu": "Fugu"}
BASELINES = [a for a in NAMES if a != "ml"]
METRICS = {"yin_qoe_bitrate": "QoE", "rebuffer_ratio": "stall ratio", "vmaf_mean": "VMAF"}
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
    "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 200,
    "savefig.facecolor": "white",
})
Interval = dict[str, float]


class Rows(NamedTuple):
    """One horizontal bar per entry: its label, its value with the 95% interval, its colour."""

    labels: list[str]
    cells: list[Interval]
    colors: list[str]


def label(fmt: str, value: float) -> str:
    """Format a value, rounding halves away from zero as in the paper's tables."""
    return fmt.format(value + (1e-9 if value >= 0 else -1e-9))


def bars(ax: Axes, data: Rows, fmt: str, limits: tuple[float, float]) -> None:
    """Horizontal bars with 95% intervals and one value label each, placed clear of the interval."""
    labels, cells, colors = data
    rows, pad = range(len(cells)), (limits[1] - limits[0]) * 0.02
    values = [c["value"] for c in cells]
    ax.barh(rows, values, color=colors, height=0.58, zorder=2)
    for y, c in zip(rows, cells, strict=True):
        low, high = c.get("low", c["value"]), c.get("high", c["value"])
        ax.plot([low, high], [y, y], color=INK, lw=1, zorder=3)
        right = c["value"] >= 0
        ax.text(max(high, 0) + pad if right else min(low, 0) - pad, y, label(fmt, c["value"]), va="center",
                ha="left" if right else "right", color=INK, fontsize=9)
    ax.axvline(0, color=INK2, lw=0.8, zorder=1)
    ax.set_yticks(rows, labels)
    ax.set_ylim(len(cells) - 0.45, -0.55)
    ax.set_xlim(*limits)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)


def panels(n: int, height: float, width: float = 9.6) -> tuple[Figure, list[Axes]]:
    fig, axes = plt.subplots(1, n, figsize=(width, height), sharey=True, squeeze=False)
    return fig, list(axes[0])


def finish(fig: Figure, name: str, title: str) -> None:
    fig.suptitle(title, x=0.01, ha="left", fontsize=10.5, color=INK)
    fig.tight_layout()
    fig.savefig(HERE / f"{name}.png")
    plt.close(fig)


def head(ax: Axes, text: str) -> None:
    ax.set_title(text, loc="left", fontsize=9.5, color=INK)


def by_baseline(cells: dict[str, Interval]) -> Rows:
    return Rows([NAMES[b] for b in BASELINES], [cells[b] for b in BASELINES], [BLUE] * len(BASELINES))


def by_arm(cells: dict[str, Interval]) -> Rows:
    return Rows(list(NAMES.values()), [cells[a] for a in NAMES], [BLUE] + [GRAY] * len(BASELINES))


def qoe_gain(d: dict) -> None:
    fig, [ax] = panels(1, 2.6, 6.8)
    bars(ax, by_baseline(d["qoe_gain_percent"]["all"]), "+{:.1f}%", (0, 21))
    ax.set_xlabel("QoE of FC-ABR above the baseline, % (95% CI)")
    finish(fig, "chart_qoe_gain", "Browser, 30 000 sessions: QoE gain of FC-ABR over each baseline")


def qoe_by_network(d: dict) -> None:
    titles = {"slow": "Low-throughput networks", "normal": "Other networks", "natural": "Natural network mix"}
    fig, axes = panels(len(titles), 2.7)
    for ax, (key, title) in zip(axes, titles.items(), strict=True):
        bars(ax, by_baseline(d["qoe_gain_percent"][key]), "+{:.1f}%", (0, 82))
        head(ax, title)
    finish(fig, "chart_qoe_by_network", "Browser: QoE gain of FC-ABR by network type, % of the baseline (95% CI)")


def vmaf_gain(d: dict) -> None:
    titles = {"vmaf_mean": ("Mean VMAF", (0, 5.4)), "vmaf_p5": ("Worst-5% VMAF", (0, 14.5))}
    fig, axes = panels(len(titles), 2.6, 9.0)
    for ax, (key, (title, limits)) in zip(axes, titles.items(), strict=True):
        bars(ax, by_baseline(d["vmaf_gain_points"][key]), "+{:.2f}", limits)
        head(ax, title)
    finish(fig, "chart_vmaf_gain", "Browser: picture quality of FC-ABR above each baseline, VMAF points (95% CI)")


def sessions(d: dict) -> None:
    titles = {"stall_count": ("Stalls per session", 4.6), "switch_count": ("Quality switches per session", 18)}
    fig, axes = panels(len(titles), 2.8, 9.0)
    for ax, (key, (title, top)) in zip(axes, titles.items(), strict=True):
        bars(ax, by_arm(d["session_means"][key]), "{:.2f}", (0, top))
        ax.locator_params(axis="x", nbins=5)
        head(ax, title)
    finish(fig, "chart_sessions", "Browser session metrics, lower is better (95% CI)")


def stall_exposure(d: dict) -> None:
    titles = {"any_stall": "At least one stall", "stall_over_2s": "Stalled for more than 2 s",
              "stall_over_10s": "Stalled for more than 10 s"}
    fig, axes = panels(len(titles), 2.8)
    for ax, (key, title) in zip(axes, titles.items(), strict=True):
        bars(ax, by_arm(d["session_share_percent"][key]), "{:.1f}%", (0, 60))
        head(ax, title)
    finish(fig, "chart_stall_exposure", "Browser: share of sessions by total stall time, lower is better (95% CI)")


def qoe_terms(d: dict) -> None:
    labels = {"bitrate": "Bitrate", "switching": "Switches", "stalls": "Stalls", "startup": "Startup"}
    names = d["qoe_terms"]["terms"]
    fig, axes = panels(len(BASELINES), 2.6)
    for ax, b in zip(axes, BASELINES, strict=True):
        row = dict(zip(names, d["qoe_terms"]["advantage"][b], strict=True))
        cells = [{"value": row[t]} for t in labels]
        colors = [BLUE if c["value"] >= 0 else RED for c in cells]
        bars(ax, Rows(list(labels.values()), cells, colors), "{:+.0f}", (-110, 320))
        head(ax, f"vs {NAMES[b]}")
    finish(fig, "chart_qoe_terms", "Where the QoE advantage comes from, QoE units (blue: FC-ABR better, red: worse)")


def primary_z(d: dict) -> None:
    settings = {"browser": ("Browser", 2.81), "simulator": ("Simulator", 4.0)}
    fig, axes = panels(len(settings), 3.7, 9.0)
    keys = list(d["primary_z"]["browser"])
    labels = [f"{METRICS[m]} vs {NAMES[a]}" for a, m in (k.split(":") for k in keys)]
    for ax, (key, (title, threshold)) in zip(axes, settings.items(), strict=True):
        cells = [{"value": d["primary_z"][key][k]} for k in keys]
        bars(ax, Rows(labels, cells, [BLUE] * len(keys)), "{:.1f}", (0, 88))
        ax.axvline(threshold, color=INK2, lw=1.5, ls=(0, (4, 2.7)), zorder=4)
        head(ax, f"{title} (dashed line: threshold {threshold:g})")
    finish(fig, "chart_primary_z", "All ten primary hypotheses: z-statistic against the threshold fixed in advance")


def r20_pilot(d: dict) -> None:
    rows = {"slow": "Low-throughput", "normal": "Other"}
    parts = {"qoe_percent": ("QoE, % of R19 (higher is better)", "{:+.1f}%", (0, 16)),
             "stall_points": ("Sessions with a stall, points (lower is better)", "{:+.1f}", (-7, 13))}
    better: dict[str, Callable[[float], bool]] = {"qoe_percent": lambda v: v > 0, "stall_points": lambda v: v <= 0}
    fig, axes = panels(len(parts), 1.9, 9.0)
    for ax, (key, (title, fmt, limits)) in zip(axes, parts.items(), strict=True):
        cells = [d["r20_pilot3"][r][key] for r in rows]
        colors = [BLUE if better[key](c["value"]) else RED for c in cells]
        bars(ax, Rows(list(rows.values()), cells, colors), fmt, limits)
        head(ax, title)
    finish(fig, "chart_r20_pilot", "R20 candidate minus R19 in browser pilot 3, 260 trace segments (95% CI)")


def history(d: dict) -> None:
    del d  # numbers from FINAL_RESULT.md, not from the R19 files
    algorithms = ["RC-ABR 5", "TTP-MPC (Fugu approx.)", "MPC", "Pensieve (Puffer)", "BOLA*"]
    qoe, stalls = [12.956, 12.798, 12.724, 12.601, 12.265], [3.3, 6.3, 10.8, 8.0, 2.0]
    colors = [BLUE] + [GRAY] * 4
    fig, (left, right) = panels(2, 2.7, 9.0)
    bars(right, Rows(algorithms, [{"value": v} for v in stalls], colors), "{:.1f}", (0, 12.5))
    head(right, "Sessions with a stall, %")
    left.hlines(range(5), 12, qoe, color=GRID, lw=1)
    left.scatter(qoe, range(5), s=60, color=colors, zorder=3)
    for y, v in enumerate(qoe):
        left.text(v + 0.03, y, f"{v:.3f}", va="center", color=INK, fontsize=9)
    left.set_xlim(12.0, 13.15)
    left.grid(axis="x", color=GRID, lw=0.8)
    head(left, "Linear QoE (mu = 16), mean (axis from 12)")
    finish(fig, "chart_history_prereg4", "History: PREREG4 sealed simulator test, 3000 Puffer windows (*BOLA: secondary)")


CHARTS = (qoe_gain, qoe_by_network, vmaf_gain, sessions, stall_exposure, qoe_terms, primary_z, r20_pilot, history)

if __name__ == "__main__":
    data = json.loads((HERE / "chart_data.json").read_text())
    for draw in CHARTS:
        draw(data)
