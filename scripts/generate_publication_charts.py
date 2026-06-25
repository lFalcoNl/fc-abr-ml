from __future__ import annotations

import csv
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = ROOT / "backend" / "final_results"
OUT_DIR = ROOT / "scopus" / "charts"
SUMMARY_JSON = OUT_DIR / "latest_comparison_summary.json"
SUMMARY_CSV = OUT_DIR / "latest_comparison_table.csv"

ALGORITHMS = [
    "ewma_throughput",
    "hybrid_buffer_throughput",
    "advanced_full",
]
COMPARATOR_ALGORITHMS = [
    "ewma_throughput",
    "hybrid_buffer_throughput",
]
COLORS = {
    "ewma_throughput": "#8064A2",
    "hybrid_buffer_throughput": "#F4B183",
    "advanced_full": "#C00000",
    "best": "#1F1F1F",
    "positive": "#2E7D32",
    "negative": "#B71C1C",
    "neutral": "#777777",
}
ALGORITHM_LABELS = {
    "ewma_throughput": "EWMA-throughput",
    "hybrid_buffer_throughput": "Hybrid buffer-throughput",
    "advanced_full": "Advanced-full",
}
DIFFICULTY = {
    "stable_wifi_easy": "easy",
    "office_wifi_easy": "easy",
    "home_evening_mild_congestion": "medium",
    "fake_recovery_mobile": "medium",
    "lte_5g_handover": "medium",
    "train_tunnel_fades": "hard",
    "stadium_congestion_collapse": "hard",
    "docsis_bufferbloat_upload": "hard",
    "competing_video_call": "hard",
    "starlink_jitter_dropouts": "hard",
}
TRACE_ORDER = [
    "stable_wifi_easy",
    "office_wifi_easy",
    "home_evening_mild_congestion",
    "fake_recovery_mobile",
    "lte_5g_handover",
    "train_tunnel_fades",
    "stadium_congestion_collapse",
    "docsis_bufferbloat_upload",
    "competing_video_call",
    "starlink_jitter_dropouts",
]
TRACE_LABELS = {
    "stable_wifi_easy": "stable wifi",
    "office_wifi_easy": "office wifi",
    "home_evening_mild_congestion": "home evening",
    "fake_recovery_mobile": "fake recovery",
    "lte_5g_handover": "LTE/5G",
    "train_tunnel_fades": "train tunnel",
    "stadium_congestion_collapse": "stadium",
    "docsis_bufferbloat_upload": "DOCSIS bloat",
    "competing_video_call": "video call",
    "starlink_jitter_dropouts": "starlink",
}


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def font(size: int, bold: bool = False):
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial Bold.ttf" if bold else "/Library/Fonts/Arial.ttf",
    ]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except Exception:
            continue
    return ImageFont.load_default()


FONT_TITLE = font(30, True)
FONT_SUBTITLE = font(18)
FONT_LABEL = font(16)
FONT_SMALL = font(13)
FONT_TINY = font(11)


def text_size(draw: ImageDraw.ImageDraw, text: str, fnt) -> tuple[int, int]:
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def draw_center(draw, xy, text, fnt, fill="#111111"):
    x, y = xy
    w, h = text_size(draw, text, fnt)
    draw.text((x - w / 2, y - h / 2), text, font=fnt, fill=hex_to_rgb(fill))


def wrap_label(label: str, max_chars: int = 12) -> str:
    label = label.replace("_", " ")
    words = label.split()
    lines = []
    current = ""
    for word in words:
        if len(current) + len(word) + 1 <= max_chars:
            current = (current + " " + word).strip()
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return "\n".join(lines[:3])


def read_results() -> dict:
    data = {}
    for path in sorted(RESULTS_DIR.glob("*.json")):
        item = json.loads(path.read_text(encoding="utf-8"))
        meta = item.get("metadata", {})
        summary = item.get("summary", {})
        name = path.stem
        parts = name.split("_")
        algorithm = None
        for candidate in ALGORITHMS:
            marker = f"_{candidate}_"
            if marker in name:
                algorithm = candidate
                break
        if not algorithm:
            continue
        profile = meta.get("profile")
        seed = meta.get("seed")
        if not profile:
            profile = name.split(f"_{algorithm}_", 1)[1].rsplit("_seed", 1)[0]
        if seed is None:
            try:
                seed = int(name.rsplit("_seed", 1)[1])
            except Exception:
                seed = None
        rows = item.get("results", [])
        data[(profile, algorithm)] = {
            "file": str(path.relative_to(ROOT)),
            "profile": profile,
            "algorithm": algorithm,
            "seed": seed,
            "difficulty": DIFFICULTY.get(profile, "unknown"),
            "samples": summary.get("samples", len(rows)),
            "qoe": summary.get("mean_qoe", summary.get("avgQoe", 0)),
            "interval_qoe": summary.get("mean_interval_qoe", 0),
            "bitrate": summary.get("mean_bitrate", summary.get("avgBitrate", 0)),
            "buffer": summary.get("mean_buffer", summary.get("avgBuffer", 0)),
            "throughput": summary.get("mean_throughput", summary.get("avgThroughput", 0)),
            "rtt": summary.get("mean_rtt", summary.get("avgLatency", 0)),
            "inference": summary.get("mean_inference_latency", summary.get("avgInference", 0)),
            "stalls": summary.get("total_stalls", summary.get("stalls", 0)),
            "stall_s": summary.get("total_stall_duration_s", summary.get("stallDuration", 0)),
            "rebuffer_ratio": summary.get("rebuffer_ratio", 0),
            "switches": summary.get("total_switches", summary.get("switches", 0)),
            "hls_warnings": max([r.get("hls_warning_count", r.get("hlsWarningCount", 0)) for r in rows] or [0]),
            "hls_fatal": max([r.get("hls_fatal_count", r.get("hlsFatalCount", 0)) for r in rows] or [0]),
            "hls_overrides": max([r.get("hlsDefaultAbrOverrideCount", 0) for r in rows] or [0]),
            "series": rows,
        }
    return data


def build_summary(data: dict) -> tuple[list[dict], dict]:
    rows = []
    diff = defaultdict(lambda: {"traces": 0, "wins": 0, "plus30": 0, "target": 0, "improvements": []})
    for profile in TRACE_ORDER:
        if (profile, "advanced_full") not in data:
            continue
        records = {alg: data[(profile, alg)] for alg in ALGORITHMS if (profile, alg) in data}
        if "advanced_full" not in records or not any(
            alg in records for alg in COMPARATOR_ALGORITHMS
        ):
            continue
        advanced = records["advanced_full"]
        classics = [
            records[alg]
            for alg in COMPARATOR_ALGORITHMS
            if alg in records
        ]
        best_classic = max(classics, key=lambda row: row["qoe"])
        improvement = ((advanced["qoe"] - best_classic["qoe"]) / max(best_classic["qoe"], 1e-9)) * 100
        difficulty = DIFFICULTY.get(profile, "unknown")
        target = 0
        if difficulty == "medium":
            target = 30
        elif difficulty == "hard":
            target = 50
        elif difficulty == "easy":
            target = -2
        row = {
            "profile": profile,
            "label": TRACE_LABELS.get(profile, profile),
            "difficulty": difficulty,
            "advanced_qoe": advanced["qoe"],
            "ewma_throughput_qoe": records.get("ewma_throughput", {}).get("qoe"),
            "hybrid_buffer_throughput_qoe": records.get("hybrid_buffer_throughput", {}).get("qoe"),
            "best_classic_algorithm": best_classic["algorithm"],
            "best_classic_qoe": best_classic["qoe"],
            "advanced_vs_best_pct": improvement,
            "target_pct": target,
            "target_pass": improvement >= target,
            "advanced_stall_s": advanced["stall_s"],
            "best_classic_stall_s": best_classic["stall_s"],
            "advanced_switches": advanced["switches"],
            "best_classic_switches": best_classic["switches"],
            "advanced_bitrate": advanced["bitrate"],
            "best_classic_bitrate": best_classic["bitrate"],
            "advanced_hls_warnings": advanced["hls_warnings"],
            "advanced_hls_fatal": advanced["hls_fatal"],
        }
        rows.append(row)
        diff[difficulty]["traces"] += 1
        diff[difficulty]["wins"] += int(advanced["qoe"] >= best_classic["qoe"])
        diff[difficulty]["plus30"] += int(improvement >= target)
        diff[difficulty]["target"] += int(row["target_pass"])
        diff[difficulty]["improvements"].append(improvement)
    summary = {
        "source_dir": str(RESULTS_DIR.relative_to(ROOT)),
        "profiles": len(rows),
        "algorithms": ALGORITHMS,
        "seed_values": sorted({row["seed"] for row in data.values() if row["seed"] is not None}),
        "difficulty": {
            key: {
                "traces": value["traces"],
                "win_rate": value["wins"] / value["traces"] if value["traces"] else None,
                "plus30_rate": value["plus30"] / value["traces"] if value["traces"] else None,
                "target_pass_rate": value["target"] / value["traces"] if value["traces"] else None,
                "mean_improvement_pct": statistics.mean(value["improvements"]) if value["improvements"] else None,
            }
            for key, value in diff.items()
        },
        "publication_check": {
            "advanced_not_worse_count": sum(1 for row in rows if row["advanced_vs_best_pct"] >= 0),
            "advanced_plus30_count": sum(1 for row in rows if row["advanced_vs_best_pct"] >= 30),
            "hard_plus50_count": sum(1 for row in rows if row["difficulty"] == "hard" and row["advanced_vs_best_pct"] >= 50),
            "easy_close_count": sum(1 for row in rows if row["difficulty"] == "easy" and row["advanced_vs_best_pct"] >= -5),
        },
        "comparisons": rows,
    }
    return rows, summary


def save_tables(rows: list[dict], summary: dict) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SUMMARY_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    with SUMMARY_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def canvas(title: str, subtitle: str = "", size=(1800, 1050)):
    image = Image.new("RGB", size, "white")
    draw = ImageDraw.Draw(image)
    draw.text((70, 38), title, font=FONT_TITLE, fill=hex_to_rgb("#0B2545"))
    if subtitle:
        draw.text((70, 82), subtitle, font=FONT_SUBTITLE, fill=hex_to_rgb("#555555"))
    draw.line((70, 122, size[0] - 70, 122), fill=hex_to_rgb("#DADCE0"), width=2)
    return image, draw


def legend(draw, items, x, y):
    cx = x
    for label, color in items:
        draw.rectangle((cx, y, cx + 22, y + 14), fill=hex_to_rgb(color))
        draw.text((cx + 30, y - 2), label, font=FONT_SMALL, fill=hex_to_rgb("#222222"))
        cx += 155


def grouped_bar_chart(path: Path, title: str, subtitle: str, rows: list[dict], metrics: dict[str, str], y_label: str, value_key_suffix=""):
    image, draw = canvas(title, subtitle)
    left, top, right, bottom = 125, 170, 1730, 825
    traces = [row["profile"] for row in rows]
    values = []
    for trace in traces:
        for alg in ALGORITHMS:
            if (trace, alg) in metrics:
                values.append(metrics[(trace, alg)])
    max_val = max(values) if values else 1
    max_val = max(1, max_val * 1.12)
    draw.line((left, top, left, bottom), fill="#333333", width=2)
    draw.line((left, bottom, right, bottom), fill="#333333", width=2)
    for i in range(6):
        y = bottom - (bottom - top) * i / 5
        val = max_val * i / 5
        draw.line((left, y, right, y), fill="#EEF1F4", width=1)
        draw.text((55, y - 8), f"{val:.0f}", font=FONT_TINY, fill="#555555")
    group_w = (right - left) / len(traces)
    bar_w = group_w * 0.14
    for idx, trace in enumerate(traces):
        gx = left + idx * group_w + group_w * 0.17
        for j, alg in enumerate(ALGORITHMS):
            if (trace, alg) not in metrics:
                continue
            val = metrics[(trace, alg)]
            bh = (bottom - top) * val / max_val
            x0 = gx + j * bar_w
            x1 = x0 + bar_w * 0.82
            draw.rectangle((x0, bottom - bh, x1, bottom), fill=hex_to_rgb(COLORS[alg]))
            if len(traces) <= 10:
                draw.text((x0, bottom - bh - 18), f"{val:.0f}", font=FONT_TINY, fill="#333333")
        label = wrap_label(TRACE_LABELS.get(trace, trace), 11)
        draw.multiline_text((left + idx * group_w + group_w / 2, bottom + 18), label, font=FONT_TINY, fill="#333333", anchor="ma", align="center", spacing=2)
    draw.text((80, 138), y_label, font=FONT_SMALL, fill="#333333")
    legend(draw, [(a, COLORS[a]) for a in ALGORITHMS], 900, 137)
    image.save(path)


def diverging_improvement(path: Path, rows: list[dict]):
    image, draw = canvas(
        "Advanced vs best baseline improvement by scenario",
        "Positive values mean advanced beats the strongest non-ML comparator; red values are losses.",
    )
    left, mid, right = 320, 900, 1670
    top, row_h = 175, 70
    min_val = min(row["advanced_vs_best_pct"] for row in rows)
    max_val = max(row["advanced_vs_best_pct"] for row in rows)
    span = max(abs(min_val), abs(max_val), 50)
    draw.line((mid, top - 20, mid, top + row_h * len(rows)), fill="#444444", width=2)
    for tick in [-100, -50, 0, 50, 100, 150]:
        if abs(tick) <= span:
            x = mid + tick / span * (right - mid)
            draw.line((x, top - 35, x, top + row_h * len(rows)), fill="#EEF1F4", width=1)
            draw.text((x - 18, top - 58), f"{tick}%", font=FONT_TINY, fill="#666666")
    for idx, row in enumerate(rows):
        y = top + idx * row_h
        draw.text((60, y + 10), TRACE_LABELS.get(row["profile"], row["profile"]), font=FONT_SMALL, fill="#111111")
        draw.text((230, y + 10), row["difficulty"], font=FONT_TINY, fill="#666666")
        val = row["advanced_vs_best_pct"]
        x = mid + val / span * (right - mid)
        color = COLORS["positive"] if val >= 0 else COLORS["negative"]
        if val >= 0:
            draw.rectangle((mid, y + 8, x, y + 38), fill=hex_to_rgb(color))
            tx = x + 8
        else:
            draw.rectangle((x, y + 8, mid, y + 38), fill=hex_to_rgb(color))
            tx = x - 70
        draw.text((tx, y + 12), f"{val:.1f}%", font=FONT_SMALL, fill=hex_to_rgb(color))
    image.save(path)


def heatmap(path: Path, data: dict, rows: list[dict]):
    image, draw = canvas("QoE heatmap", "Darker cells indicate higher session QoE from measured JSON summaries.")
    left, top = 290, 180
    cell_w, cell_h = 145, 58
    for j, alg in enumerate(ALGORITHMS):
        draw.text((left + j * cell_w + 25, top - 35), alg, font=FONT_SMALL, fill="#111111")
    max_qoe = 100
    for i, row in enumerate(rows):
        profile = row["profile"]
        draw.text((55, top + i * cell_h + 18), TRACE_LABELS.get(profile, profile), font=FONT_SMALL, fill="#111111")
        for j, alg in enumerate(ALGORITHMS):
            if (profile, alg) not in data:
                continue
            val = data[(profile, alg)]["qoe"]
            intensity = int(245 - 145 * min(max(val, 0), max_qoe) / max_qoe)
            color = (intensity, intensity + 8 if intensity < 247 else 247, 255)
            x0, y0 = left + j * cell_w, top + i * cell_h
            draw.rectangle((x0, y0, x0 + cell_w - 4, y0 + cell_h - 4), fill=color, outline="#FFFFFF")
            draw_center(draw, (x0 + cell_w / 2, y0 + cell_h / 2), f"{val:.1f}", FONT_SMALL)
    image.save(path)


def difficulty_summary_chart(path: Path, summary: dict):
    image, draw = canvas("Difficulty-level target checks", "Easy: near-close. Medium/hard: +30% vs basic and +20% vs classic in gate script.")
    left, top, bottom = 220, 220, 760
    groups = ["easy", "medium", "hard"]
    metrics = ["win_rate", "plus30_rate", "target_pass_rate"]
    labels = ["not worse", "+30%", "target pass"]
    colors = ["#2E74B5", "#70AD47", "#C00000"]
    for i in range(6):
        y = bottom - (bottom - top) * i / 5
        draw.line((left, y, 1620, y), fill="#EEF1F4")
        draw.text((150, y - 8), f"{i*20}%", font=FONT_TINY, fill="#555555")
    group_w = 400
    bar_w = 78
    for gi, group in enumerate(groups):
        x = left + gi * group_w + 80
        vals = summary["difficulty"].get(group, {})
        for mi, metric in enumerate(metrics):
            val = vals.get(metric)
            pct = 0 if val is None else val * 100
            h = (bottom - top) * pct / 100
            x0 = x + mi * (bar_w + 14)
            draw.rectangle((x0, bottom - h, x0 + bar_w, bottom), fill=hex_to_rgb(colors[mi]))
            draw.text((x0 + 12, bottom - h - 20), f"{pct:.0f}%", font=FONT_TINY, fill="#333333")
        draw.text((x + 50, bottom + 30), group, font=FONT_LABEL, fill="#111111")
    legend(draw, list(zip(labels, colors)), 950, 145)
    image.save(path)


def scatter_bitrate_stall(path: Path, data: dict, rows: list[dict]):
    image, draw = canvas("Bitrate vs stall duration", "Each point is one algorithm on one scenario. The desirable region is upper-left only if stalls remain low.")
    left, top, right, bottom = 150, 175, 1650, 840
    max_b = max(v["bitrate"] for v in data.values()) * 1.08
    max_s = max(v["stall_s"] for v in data.values()) * 1.08
    draw.line((left, bottom, right, bottom), fill="#333", width=2)
    draw.line((left, top, left, bottom), fill="#333", width=2)
    for i in range(6):
        x = left + (right - left) * i / 5
        y = bottom - (bottom - top) * i / 5
        draw.line((x, top, x, bottom), fill="#EEF1F4")
        draw.line((left, y, right, y), fill="#EEF1F4")
        draw.text((x - 20, bottom + 12), f"{max_b*i/5:.0f}", font=FONT_TINY, fill="#555")
        draw.text((70, y - 8), f"{max_s*i/5:.0f}", font=FONT_TINY, fill="#555")
    draw.text((left, bottom + 45), "Average bitrate (kbps)", font=FONT_SMALL, fill="#333")
    draw.text((35, top - 35), "Stall duration (s)", font=FONT_SMALL, fill="#333")
    for (profile, alg), record in data.items():
        if profile not in TRACE_ORDER:
            continue
        x = left + (right - left) * record["bitrate"] / max_b
        y = bottom - (bottom - top) * record["stall_s"] / max_s
        color = hex_to_rgb(COLORS.get(alg, COLORS["neutral"]))
        r = 9 if alg == "advanced_full" else 7
        draw.ellipse((x - r, y - r, x + r, y + r), fill=color, outline="#111")
    legend(draw, [(a, COLORS[a]) for a in ALGORITHMS], 900, 140)
    image.save(path)


def winner_map(path: Path, rows: list[dict], data: dict):
    image, draw = canvas("Per-scenario winner map", "Winner is the algorithm with highest measured session QoE.")
    left, top, row_h = 80, 175, 70
    col_x = [330, 500, 670, 840, 1010, 1180]
    headers = ["difficulty", *[ALGORITHM_LABELS[a] for a in ALGORITHMS]]
    for x, h in zip(col_x, headers):
        draw.text((x, top - 40), h, font=FONT_SMALL, fill="#111")
    for i, row in enumerate(rows):
        profile = row["profile"]
        y = top + i * row_h
        draw.text((left, y + 18), TRACE_LABELS.get(profile, profile), font=FONT_SMALL, fill="#111")
        draw.text((col_x[0], y + 18), row["difficulty"], font=FONT_TINY, fill="#555")
        vals = {
            alg: data[(profile, alg)]["qoe"]
            for alg in ALGORITHMS
            if (profile, alg) in data
        }
        if not vals:
            continue
        winner = max(vals, key=vals.get)
        for j, alg in enumerate(ALGORITHMS, start=1):
            if alg not in vals:
                continue
            x = col_x[j]
            fill = COLORS[alg] if alg == winner else "#E9EEF4"
            text_color = "#FFFFFF" if alg == winner else "#333333"
            draw.rounded_rectangle((x, y + 8, x + 160, y + 45), radius=12, fill=hex_to_rgb(fill), outline="#D0D7DE")
            draw_center(draw, (x + 80, y + 27), f"{vals[alg]:.1f}", FONT_SMALL, text_color)
    image.save(path)


def timeseries_chart(path: Path, profile: str, data: dict):
    image, draw = canvas(
        f"Time-series comparison: {TRACE_LABELS.get(profile, profile)}",
        "QoE, buffer, bitrate, and trace RTT/bandwidth from measured per-second records.",
        size=(1800, 1220),
    )
    series = {alg: data[(profile, alg)]["series"] for alg in ALGORITHMS if (profile, alg) in data}
    panels = [
        ("QoE", "qoe", 100),
        ("Buffer (s)", "buffer", max(max(r.get("buffer", 0) for rows in series.values() for r in rows), 10)),
        ("Bitrate (kbps)", "bitrate", 8000),
        ("Trace bandwidth / RTT", "traceBw", max(max(r.get("traceBw", 0) for rows in series.values() for r in rows), 1)),
    ]
    left, right = 120, 1660
    panel_h, gap, top0 = 200, 42, 170
    for pi, (title, key, ymax) in enumerate(panels):
        top = top0 + pi * (panel_h + gap)
        bottom = top + panel_h
        draw.text((70, top - 8), title, font=FONT_SMALL, fill="#111")
        draw.line((left, bottom, right, bottom), fill="#333")
        draw.line((left, top, left, bottom), fill="#333")
        for i in range(5):
            y = bottom - panel_h * i / 4
            draw.line((left, y, right, y), fill="#EEF1F4")
            draw.text((55, y - 8), f"{ymax*i/4:.0f}", font=FONT_TINY, fill="#555")
        if key == "traceBw":
            rows = next(iter(series.values()))
            n = max(1, len(rows) - 1)
            pts = []
            for i, row in enumerate(rows):
                x = left + (right - left) * i / n
                y = bottom - panel_h * row.get("traceBw", 0) / ymax
                pts.append((x, y))
            draw.line(pts, fill=hex_to_rgb("#555555"), width=3)
            rtt_max = max(max(r.get("traceLatency", r.get("latency", 0)) for rows2 in series.values() for r in rows2), 1)
            pts = []
            for i, row in enumerate(rows):
                x = left + (right - left) * i / n
                y = bottom - panel_h * row.get("traceLatency", row.get("latency", 0)) / rtt_max
                pts.append((x, y))
            draw.line(pts, fill=hex_to_rgb("#B71C1C"), width=2)
            draw.text((right - 260, top + 8), "gray: bandwidth, red: RTT", font=FONT_TINY, fill="#555")
        else:
            for alg, rows in series.items():
                n = max(1, len(rows) - 1)
                pts = []
                for i, row in enumerate(rows):
                    x = left + (right - left) * i / n
                    y = bottom - panel_h * min(row.get(key, 0), ymax) / ymax
                    pts.append((x, y))
                draw.line(pts, fill=hex_to_rgb(COLORS[alg]), width=3)
    legend(draw, [(a, COLORS[a]) for a in ALGORITHMS], 1050, 140)
    image.save(path)


def advanced_vs_best_delta_chart(path: Path, rows: list[dict]):
    image, draw = canvas("Advanced deltas vs best classic", "QoE gain, stall-duration reduction, and switch-count delta.")
    left, top, row_h = 360, 175, 72
    headers = ["QoE delta", "stall s delta", "switch delta"]
    xcols = [650, 940, 1230]
    for x, h in zip(xcols, headers):
        draw.text((x, top - 42), h, font=FONT_SMALL, fill="#111")
    for idx, row in enumerate(rows):
        y = top + idx * row_h
        draw.text((60, y + 18), TRACE_LABELS.get(row["profile"], row["profile"]), font=FONT_SMALL, fill="#111")
        qoe_delta = row["advanced_qoe"] - row["best_classic_qoe"]
        stall_delta = row["advanced_stall_s"] - row["best_classic_stall_s"]
        switch_delta = row["advanced_switches"] - row["best_classic_switches"]
        vals = [qoe_delta, stall_delta, switch_delta]
        for x, val, good_when_positive in zip(xcols, vals, [True, False, False]):
            good = val >= 0 if good_when_positive else val <= 0
            color = COLORS["positive"] if good else COLORS["negative"]
            text = f"{val:+.1f}"
            draw.rounded_rectangle((x, y + 8, x + 160, y + 45), radius=12, fill=hex_to_rgb(color), outline="#FFFFFF")
            draw_center(draw, (x + 80, y + 27), text, FONT_SMALL, "#FFFFFF")
    image.save(path)


def generate() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    data = read_results()
    rows, summary = build_summary(data)
    save_tables(rows, summary)
    metrics = {
        "qoe": {(p, a): data[(p, a)]["qoe"] for p in TRACE_ORDER for a in ALGORITHMS if (p, a) in data},
        "bitrate": {(p, a): data[(p, a)]["bitrate"] for p in TRACE_ORDER for a in ALGORITHMS if (p, a) in data},
        "stall": {(p, a): data[(p, a)]["stall_s"] for p in TRACE_ORDER for a in ALGORITHMS if (p, a) in data},
        "switches": {(p, a): data[(p, a)]["switches"] for p in TRACE_ORDER for a in ALGORITHMS if (p, a) in data},
        "rebuffer": {(p, a): data[(p, a)]["rebuffer_ratio"] * 100 for p in TRACE_ORDER for a in ALGORITHMS if (p, a) in data},
    }
    grouped_bar_chart(OUT_DIR / "01_qoe_by_trace.png", "Session QoE by trace and algorithm", "Measured from backend/final_results, qoe_0_100_v7_balanced_opportunity.", rows, metrics["qoe"], "QoE")
    diverging_improvement(OUT_DIR / "02_advanced_vs_best_improvement.png", rows)
    difficulty_summary_chart(OUT_DIR / "03_difficulty_target_rates.png", summary)
    heatmap(OUT_DIR / "04_qoe_heatmap.png", data, rows)
    grouped_bar_chart(OUT_DIR / "05_stall_duration_by_trace.png", "Stall duration by trace and algorithm", "Lower bars are better. Advanced reduces stalls on most unstable traces.", rows, metrics["stall"], "seconds")
    grouped_bar_chart(OUT_DIR / "06_average_bitrate_by_trace.png", "Average bitrate by trace and algorithm", "Higher bitrate is useful only when sustainable under the QoE objective.", rows, metrics["bitrate"], "kbps")
    grouped_bar_chart(OUT_DIR / "07_switch_count_by_trace.png", "Switch count by trace and algorithm", "Lower switch counts indicate smoother adaptation.", rows, metrics["switches"], "switches")
    grouped_bar_chart(OUT_DIR / "09_rebuffer_ratio_by_trace.png", "Rebuffer ratio by trace and algorithm", "Computed from session stall duration divided by playback duration.", rows, metrics["rebuffer"], "percent")
    scatter_bitrate_stall(OUT_DIR / "10_bitrate_vs_stall_scatter.png", data, rows)
    winner_map(OUT_DIR / "11_winner_map.png", rows, data)
    advanced_vs_best_delta_chart(OUT_DIR / "12_advanced_deltas_vs_best.png", rows)
    for profile in ["stable_wifi_easy", "home_evening_mild_congestion", "train_tunnel_fades", "docsis_bufferbloat_upload", "starlink_jitter_dropouts"]:
        if all((profile, alg) in data for alg in ALGORITHMS):
            timeseries_chart(OUT_DIR / f"timeseries_{profile}.png", profile, data)
    print(f"wrote {OUT_DIR}")
    print(f"wrote {SUMMARY_JSON}")
    print(f"wrote {SUMMARY_CSV}")


if __name__ == "__main__":
    generate()
