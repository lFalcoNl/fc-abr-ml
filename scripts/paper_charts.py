#!/usr/bin/env python3
"""Publication-grade matplotlib charts for the Scopus ABR paper.

Every chart is computed from the measured per-run JSON archive. QoE is read from the
STORED qoe_0_100_v9_survival field (computed at run time by backend/experiments/qoe.js —
since 2026-06-11 the v10-ladder-calibrated curve (BR/16000)^0.30 with a no-zero floor),
identical for all algorithms. Other per-trace quantities (stalls, bitrate, buffer,
switching, latency) are read from the validated `summary` block of each run.

Usage:
  python scripts/paper_charts.py <results_dir> <out_dir> [chart_id ...]
If no chart ids are given, every registered chart is produced.
"""
import json, glob, os, re, sys, math
import statistics as st
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# ----------------------------------------------------------------------------- config
ALGOS  = ["ewma_throughput", "robust_mpc", "bola_enhanced", "advanced_full"]
BLIND  = ["ewma_throughput", "robust_mpc"]
LBL    = {"ewma_throughput": "EWMA", "robust_mpc": "RobustMPC",
          "bola_enhanced": "BOLA+tel", "advanced_full": "Proposed ML"}
COLOR  = {"ewma_throughput": "#9aa0a6", "robust_mpc": "#e8862e",
          "bola_enhanced": "#2e9e5b", "advanced_full": "#1f6fb4"}
LEGACY_DIFF = {"stable_wifi_easy": "easy", "office_wifi_easy": "easy",
        "home_evening_mild_congestion": "medium", "fake_recovery_mobile": "medium",
        "lte_5g_handover": "medium", "fcc_broadband_variable": "medium",
        "train_tunnel_fades": "hard", "stadium_congestion_collapse": "hard",
        "docsis_bufferbloat_upload": "hard", "competing_video_call": "hard",
        "starlink_jitter_dropouts": "hard", "cell_edge_handover_gap": "hard"}


def difficulty_of(trace):
    if trace in LEGACY_DIFF:
        return LEGACY_DIFF[trace]
    for tier in ("easy", "medium", "hard"):
        if trace.endswith("_" + tier):
            return tier
    return "unknown"


# DIFF/ORDER/SHORT are populated dynamically in load() from the traces actually present.
DIFF = {}
ORDER = []
SHORT = {}
PAT   = re.compile(r"R\d+_(" + "|".join(ALGOS) + r")_(.+)_seed(\d+)\.json$")

plt.rcParams.update({
    "font.family": "DejaVu Serif", "font.size": 10, "axes.titlesize": 12,
    "axes.titleweight": "bold", "axes.grid": True, "grid.alpha": 0.25,
    "grid.linestyle": "--", "figure.dpi": 150, "savefig.bbox": "tight",
})
FIGSIZE = (8.0, 4.8)  # -> embeds ~6.0x3.6in in the docx

# ----------------------------------------------------------------------------- loading
V9 = "qoe_0_100_v9_survival"  # the stored, single canonical metric (qoe.js); NOT a re-score


def load(results_dir):
    """Return nested dict: data[trace][algo][seed] = summary with stored v9 QoE + v9 factors."""
    data = defaultdict(lambda: defaultdict(dict))
    seeds = set()
    for f in glob.glob(os.path.join(results_dir, "R*_*.json")):
        if "browser-log" in f:
            continue
        m = PAT.search(os.path.basename(f))
        if not m:
            continue
        algo, trace, seed = m.group(1), m.group(2), int(m.group(3))
        try:
            j = json.load(open(f))
        except Exception:
            continue
        summ = dict(j.get("summary", {}) or {})
        summ["_qoe"] = summ.get(V9)  # stored v9-survival score
        # v9 two-factor decomposition: QoE ~= base_quality * stall_survival - penalties
        summ["_qoe_components"] = {
            "quality": (summ.get("publication_base_quality") or 0) / 100.0,
            "stall_survival": summ.get("publication_stall_survival_factor"),
        }
        data[trace][algo][seed] = summ
        seeds.add(seed)
    # dynamic suite discovery (works for both the legacy synthetic and the real v4 suite)
    DIFF.clear(); SHORT.clear(); ORDER.clear()
    for t in data:
        DIFF[t] = difficulty_of(t)
        SHORT[t] = t.replace("norway_hsdpa_", "").replace("belgium_lte_", "").replace("_", " ")[:20]
    ORDER.extend(sorted(DIFF, key=lambda t: (["easy", "medium", "hard", "unknown"].index(DIFF[t]), t)))
    return data, sorted(seeds)


def _field(summ, *keys, default=0.0):
    for k in keys:
        if k in summ and summ[k] is not None:
            return summ[k]
    return default


def agg(data, trace, algo, getter):
    """Mean of getter(summary) over available seeds for (trace, algo)."""
    vals = [getter(s) for s in data[trace][algo].values()]
    vals = [v for v in vals if v is not None]
    return sum(vals) / len(vals) if vals else float("nan")


def qoe_mean(data, trace, algo):
    return agg(data, trace, algo, lambda s: s.get("_qoe"))


def best_blind_qoe(data, trace):
    cands = [(a, qoe_mean(data, trace, a)) for a in BLIND if data[trace].get(a)]
    cands = [(a, v) for a, v in cands if not math.isnan(v)]
    if not cands:
        return None, float("nan")
    return max(cands, key=lambda x: x[1])

# ----------------------------------------------------------------------------- helpers
def _finish(fig, out_path):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path)
    plt.close(fig)
    return out_path


def _grouped_bar(ax, traces, series, ylabel, title):
    x = np.arange(len(traces))
    n = len(series)
    w = 0.8 / n
    for i, (algo, vals) in enumerate(series):
        ax.bar(x + (i - (n - 1) / 2) * w, vals, w, label=LBL[algo], color=COLOR[algo])
    ax.set_xticks(x)
    ax.set_xticklabels([SHORT[t] for t in traces], rotation=40, ha="right", fontsize=7)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.legend(fontsize=7, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.32))

# ----------------------------------------------------------------------------- charts
def fig_qoe_by_difficulty(data, out):
    tiers = ["easy", "medium", "hard"]
    fig, ax = plt.subplots(figsize=FIGSIZE)
    x = np.arange(len(tiers)); w = 0.8 / len(ALGOS)
    for i, a in enumerate(ALGOS):
        means = []
        for tier in tiers:
            vs = [qoe_mean(data, t, a) for t in ORDER if DIFF[t] == tier and data[t].get(a)]
            vs = [v for v in vs if not math.isnan(v)]
            means.append(sum(vs) / len(vs) if vs else 0)
        ax.bar(x + (i - (len(ALGOS) - 1) / 2) * w, means, w, label=LBL[a], color=COLOR[a])
        for xi, v in zip(x + (i - (len(ALGOS) - 1) / 2) * w, means):
            ax.text(xi, v + 0.6, f"{v:.0f}", ha="center", fontsize=6.5)
    ax.set_xticks(x); ax.set_xticklabels([t.capitalize() for t in tiers])
    ax.set_ylabel("Mean QoE (0-100)"); ax.set_ylim(0, 100)
    ax.set_title("Mean QoE by network-difficulty tier")
    ax.legend(fontsize=8, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.14))
    return _finish(fig, out)


def fig_improvement_vs_best_classic(data, out):
    traces, deltas, cols = [], [], []
    for t in ORDER:
        if not data[t].get("advanced_full"):
            continue
        ml = qoe_mean(data, t, "advanced_full")
        _, bb = best_blind_qoe(data, t)
        if math.isnan(ml) or math.isnan(bb) or bb <= 0:
            continue
        d = (ml - bb) / bb * 100
        traces.append(t); deltas.append(d)
        cols.append(COLOR["advanced_full"] if d >= 0 else "#c0392b")
    fig, ax = plt.subplots(figsize=FIGSIZE)
    y = np.arange(len(traces))
    ax.barh(y, deltas, color=cols)
    ax.axvline(0, color="#333", lw=1)
    ax.set_yticks(y); ax.set_yticklabels([SHORT[t] for t in traces], fontsize=7)
    ax.invert_yaxis()
    for yi, d in zip(y, deltas):
        ax.text(d + (2 if d >= 0 else -2), yi, f"{d:+.0f}%",
                va="center", ha="left" if d >= 0 else "right", fontsize=6.5)
    ax.set_xlabel("QoE improvement of Proposed ML vs best telemetry-blind classic (%)")
    ax.set_title("Per-trace QoE improvement over best classic baseline")
    return _finish(fig, out)


def fig_per_trace_qoe(data, out):
    traces = [t for t in ORDER if data[t].get("advanced_full")]
    series = [(a, [qoe_mean(data, t, a) for t in traces]) for a in ALGOS]
    fig, ax = plt.subplots(figsize=(9.0, 4.8))
    _grouped_bar(ax, traces, series, "Mean QoE (0-100)", "Per-trace QoE: all algorithms (seed means)")
    ax.set_ylim(0, 100)
    return _finish(fig, out)


def _metric_chart(data, out, getter, ylabel, title, top4=True):
    traces = [t for t in ORDER if data[t].get("advanced_full")]
    algos = ALGOS if top4 else ["advanced_full"]
    series = [(a, [agg(data, t, a, getter) for t in traces]) for a in algos]
    fig, ax = plt.subplots(figsize=(9.0, 4.8))
    _grouped_bar(ax, traces, series, ylabel, title)
    return _finish(fig, out)


def fig_avg_bitrate(data, out):
    return _metric_chart(data, out,
        lambda s: _field(s, "mean_delivered_bitrate", "mean_bitrate", "avgBitrate") / 1000.0,
        "Mean delivered bitrate (Mbps)", "Mean delivered bitrate by trace")


def fig_stall_duration(data, out):
    return _metric_chart(data, out,
        lambda s: _field(s, "total_stall_duration_s", "stall_seconds", "stallDuration"),
        "Total rebuffering (s)", "Rebuffering duration by trace (lower is better)")


def fig_stall_events(data, out):
    return _metric_chart(data, out,
        lambda s: _field(s, "total_stalls", "rebuffer_events", "stalls"),
        "Rebuffering events", "Rebuffering events by trace (lower is better)")


def fig_buffer_stability(data, out):
    return _metric_chart(data, out,
        lambda s: _field(s, "percent_time_buffer_below_2s"),
        "Time with buffer < 2 s (%)", "Buffer-starvation exposure by trace (lower is better)")


def fig_switching(data, out):
    return _metric_chart(data, out,
        lambda s: _field(s, "total_switches", "bitrate_switch_count", "switches"),
        "Bitrate switches", "Bitrate-switch count by trace")


def fig_radar(data, out):
    """5-axis radar of normalised, higher-is-better scores aggregated over all traces."""
    axes_def = [
        ("Quality",   lambda s: _field(s, "mean_delivered_bitrate", "mean_bitrate") / 7435.0),
        ("Stall-free", lambda s: 1.0 / (1.0 + _field(s, "total_stall_duration_s", "stall_seconds"))),
        ("Smoothness", lambda s: 1.0 / (1.0 + _field(s, "total_switches", "bitrate_switch_count"))),
        ("Buffer-safe", lambda s: 1.0 - min(1.0, _field(s, "percent_time_buffer_below_2s") / 100.0)),
        ("QoE",        lambda s: s.get("_qoe", 0) / 100.0),
    ]
    traces = [t for t in ORDER if data[t].get("advanced_full")]
    fig, ax = plt.subplots(figsize=(6.4, 6.0), subplot_kw=dict(polar=True))
    ang = np.linspace(0, 2 * np.pi, len(axes_def), endpoint=False).tolist()
    ang += ang[:1]
    for a in ALGOS:
        vals = []
        for _, g in axes_def:
            per = [agg(data, t, a, g) for t in traces]
            per = [v for v in per if not (v is None or math.isnan(v))]
            vals.append(sum(per) / len(per) if per else 0)
        vals += vals[:1]
        ax.plot(ang, vals, color=COLOR[a], lw=2, label=LBL[a])
        ax.fill(ang, vals, color=COLOR[a], alpha=0.08)
    ax.set_xticks(ang[:-1]); ax.set_xticklabels([d[0] for d in axes_def], fontsize=9)
    ax.set_yticklabels([]); ax.set_title("Balanced ABR profile (normalised, larger is better)", pad=18)
    ax.legend(fontsize=8, loc="upper right", bbox_to_anchor=(1.25, 1.10))
    return _finish(fig, out)


def fig_qoe_components(data, out):
    """v9 decomposition: QoE = clamp(100 * mean-quality * stall-survival - penalties).
    Shows the two factors (mean-quality 0-1, stall-survival 0-1) per algorithm, averaged over traces."""
    keys = [("quality", "Mean-quality factor"), ("stall_survival", "Stall-survival factor")]
    traces = [t for t in ORDER if data[t].get("advanced_full")]

    def comp_mean(algo, ck):
        vs = []
        for t in traces:
            for s in data[t].get(algo, {}).values():
                c = s.get("_qoe_components") or {}
                if c.get(ck) is not None:
                    vs.append(c[ck])
        return sum(vs) / len(vs) if vs else float("nan")

    fig, ax = plt.subplots(figsize=(8.0, 4.8))
    x = np.arange(len(keys)); w = 0.8 / len(ALGOS)
    for i, a in enumerate(ALGOS):
        vals = [comp_mean(a, k) for k, _ in keys]
        bars = ax.bar(x + (i - (len(ALGOS) - 1) / 2) * w, vals, w, label=LBL[a], color=COLOR[a])
        for xi, v in zip(x + (i - (len(ALGOS) - 1) / 2) * w, vals):
            if not math.isnan(v):
                ax.text(xi, v + 0.015, f"{v:.2f}", ha="center", fontsize=6.5)
    ax.set_xticks(x); ax.set_xticklabels([lab for _, lab in keys], fontsize=9)
    ax.set_ylabel("Mean factor value (0-1)"); ax.set_ylim(0, 1.08)
    ax.set_title("v9 QoE decomposition: mean-quality vs stall-survival factor")
    ax.legend(fontsize=7.5, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.12))
    return _finish(fig, out)

# --------------------------------------------------- schematic diagrams (data-independent)
def _box(ax, x, y, w, h, text, fc="#eaf1f8", ec="#1f6fb4"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.03",
                                fc=fc, ec=ec, lw=1.4))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8.5, wrap=True)


def _arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=12, color="#444", lw=1.2))


def fig_architecture(data, out):
    fig, ax = plt.subplots(figsize=(9.0, 4.4)); ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis("off")
    ax.set_title("System architecture", fontsize=12, fontweight="bold")
    _box(ax, 0.3, 4.2, 2.4, 1.2, "Deterministic\ntrace generator\n(12 scenarios, seeds)", "#fdf0e3", "#e8862e")
    _box(ax, 0.3, 1.0, 2.4, 1.2, "HLS origin\n(segments; ladder\n0.7/1.4/3.9/7.4 Mbps)")
    _box(ax, 3.3, 2.6, 2.4, 1.4, "Headless browser\nHLS.js player\n(real-time playback)")
    _box(ax, 6.3, 4.2, 2.4, 1.2, "Telemetry probe\nbuffer · throughput · RTT\nqueue · jitter · loss")
    _box(ax, 6.3, 1.0, 2.4, 1.2, "ABR policy\nEWMA / RobustMPC /\nBOLA+tel / Proposed ML", "#eafaf0", "#2e9e5b")
    _box(ax, 9.3, 2.6, 2.4, 1.4, "ONNX LSTM\ninference +\nsafety layer", "#eaf1f8", "#1f6fb4")
    _box(ax, 3.3, 0.1, 5.4, 0.8, "QoE / metrics aggregation (0-100, per-trace, multi-seed)", "#f3eafc", "#7d4fb0")
    _arrow(ax, 1.5, 4.2, 1.5, 2.2); _arrow(ax, 2.7, 1.6, 3.3, 2.9)
    _arrow(ax, 2.7, 4.8, 3.3, 3.6); _arrow(ax, 5.7, 3.3, 6.3, 4.8)
    _arrow(ax, 7.5, 4.2, 7.5, 2.2); _arrow(ax, 8.7, 1.6, 9.3, 2.9)
    _arrow(ax, 9.3, 3.0, 8.7, 1.8); _arrow(ax, 5.7, 2.9, 6.3, 1.6)
    _arrow(ax, 6.0, 2.6, 6.0, 0.9)
    return _finish(fig, out)


def fig_pipeline(data, out):
    fig, ax = plt.subplots(figsize=(9.6, 3.0)); ax.set_xlim(0, 16); ax.set_ylim(0, 3); ax.axis("off")
    ax.set_title("Proposed QoE-aware ML ABR decision pipeline", fontsize=12, fontweight="bold")
    steps = ["Segment\nrequest", "Telemetry\nwindow\n(buffer/tp/\nRTT/x-layer)", "Feature\nencoding\n(parity w/\ntraining)",
             "5-head LSTM\ninference", "Stall-risk\n+ safety\nlayer", "Rung\nselection", "HLS.js\nfetch +\nplayback"]
    w = 1.95; gap = 0.30; x = 0.2
    for i, s in enumerate(steps):
        fc = "#eaf1f8" if i in (3, 4) else "#f7f7f7"
        ec = "#1f6fb4" if i in (3, 4) else "#888"
        _box(ax, x, 0.9, w, 1.3, s, fc, ec)
        if i < len(steps) - 1:
            _arrow(ax, x + w, 1.55, x + w + gap, 1.55)
        x += w + gap
    _arrow(ax, x - gap - w / 2, 0.9, 1.2, 0.4)
    ax.text(8, 0.18, "feedback: realised buffer/throughput re-enter the next telemetry window",
            ha="center", fontsize=7.5, style="italic", color="#555")
    return _finish(fig, out)

# ----------------------------------------------------------------------------- registry
CHARTS = {
    "fig_qoe_by_difficulty": fig_qoe_by_difficulty,
    "fig_improvement_vs_best_classic": fig_improvement_vs_best_classic,
    "fig_per_trace_qoe": fig_per_trace_qoe,
    "fig_avg_bitrate": fig_avg_bitrate,
    "fig_stall_duration": fig_stall_duration,
    "fig_stall_events": fig_stall_events,
    "fig_buffer_stability": fig_buffer_stability,
    "fig_switching": fig_switching,
    "fig_radar": fig_radar,
    "fig_qoe_components": fig_qoe_components,
    "fig_architecture": fig_architecture,
    "fig_pipeline": fig_pipeline,
}

if __name__ == "__main__":
    results_dir = sys.argv[1] if len(sys.argv) > 1 else "backend/results_final_4algo"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "scopus/final_versions/charts"
    wanted = sys.argv[3:] or list(CHARTS)
    data, seeds = load(results_dir)
    print(f"loaded {len(data)} traces, seeds={seeds} from {results_dir}")
    for cid in wanted:
        fn = CHARTS.get(cid)
        if not fn:
            print(f"  ?? unknown chart {cid}"); continue
        p = fn(data, os.path.join(out_dir, cid + ".png"))
        print(f"  wrote {p}")
