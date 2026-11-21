#!/usr/bin/env python3
"""Generate measured Advanced-full comparison reports and chart assets.

The script intentionally uses only persisted JSON files:
- current Advanced-full runs from backend/final_results
- saved comparator runs from scopus_json

It does not modify metrics. It only summarizes and visualizes them.
"""

from __future__ import annotations

import json
import math
import statistics
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
FINAL_RESULTS = ROOT / "backend" / "final_results"
SCOPUS_JSON = ROOT / "scopus_json"
RESULTS_DIR = ROOT / "results"
CHART_DIR = ROOT / "paper_assets" / "charts"

TRACES = [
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

CLASSIC = ["ewma_throughput", "hybrid_buffer_throughput"]
COMPARATORS = CLASSIC
LEVELS = [707, 1390, 3937, 7435]


def load_json(path: Path) -> dict | None:
    if not path.exists():
        return None
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def samples(doc: dict | None) -> list[dict]:
    if not doc:
        return []
    return doc.get("results") or doc.get("samples") or doc.get("timeline") or []


def summary(doc: dict | None) -> dict:
    return (doc or {}).get("summary") or {}


def metric(doc: dict | None, *names: str, default: float = 0.0) -> float:
    s = summary(doc)
    for name in names:
        value = s.get(name)
        if isinstance(value, (int, float)) and math.isfinite(value):
            return float(value)
    return default


def qoe(doc: dict | None) -> float:
    return metric(doc, "final_qoe", "session_qoe", "mean_qoe", "avgQoe")


def avg_field(rows: list[dict], field: str) -> float:
    values = [
        float(row.get(field, 0))
        for row in rows
        if isinstance(row.get(field, 0), (int, float))
    ]
    values = [value for value in values if math.isfinite(value) and value > 0]
    return statistics.fmean(values) if values else 0.0


def nearest_level(value: float) -> int:
    return min(LEVELS, key=lambda level: abs(level - value))


def bitrate_shares(rows: list[dict], field: str) -> dict[str, float]:
    counts = {level: 0 for level in LEVELS}
    total = 0
    for row in rows:
        value = row.get(field)
        if not isinstance(value, (int, float)) or value <= 0:
            continue
        counts[nearest_level(float(value))] += 1
        total += 1
    return {
        str(level): (counts[level] / total * 100.0 if total else 0.0)
        for level in LEVELS
    }


def result_path(algorithm: str, trace: str, seed: int = 7) -> Path:
    if algorithm == "advanced_full":
        return FINAL_RESULTS / f"R1_advanced_full_{trace}_seed{seed}.json"
    return SCOPUS_JSON / f"R1_{algorithm}_{trace}_seed{seed}.json"


def load_result(algorithm: str, trace: str, seed: int = 7) -> dict | None:
    return load_json(result_path(algorithm, trace, seed))


def pct(advanced: float, comparator: float) -> float:
    return (advanced - comparator) / max(abs(comparator), 1e-9) * 100.0


def text_font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size=size)
        except Exception:
            continue
    return ImageFont.load_default()


def draw_axes(draw: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int) -> None:
    draw.line((x0, y1, x1, y1), fill=(45, 45, 45), width=2)
    draw.line((x0, y0, x0, y1), fill=(45, 45, 45), width=2)


def save_bar_chart(path: Path, title: str, labels: list[str], series: dict[str, list[float]], ylabel: str) -> None:
    width, height = 1500, 850
    margin_l, margin_r, margin_t, margin_b = 110, 40, 90, 170
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    font = text_font(24)
    small = text_font(18)
    title_font = text_font(34, True)
    colors = {
        "ewma_throughput": (138, 197, 125),
        "hybrid_buffer_throughput": (190, 144, 208),
        "advanced_full": (211, 76, 76),
        "avg_target": (72, 128, 190),
    }
    draw.text((margin_l, 25), title, fill=(20, 20, 20), font=title_font)
    draw.text((25, margin_t + 20), ylabel, fill=(40, 40, 40), font=small)
    x0, y0 = margin_l, margin_t
    x1, y1 = width - margin_r, height - margin_b
    draw_axes(draw, x0, y0, x1, y1)
    max_value = max([1.0] + [max(values) for values in series.values() if values])
    max_value *= 1.12
    for tick in range(0, 6):
        value = max_value * tick / 5
        y = y1 - (y1 - y0) * tick / 5
        draw.line((x0 - 6, y, x1, y), fill=(230, 230, 230), width=1)
        draw.text((20, y - 12), f"{value:.0f}", fill=(70, 70, 70), font=small)
    group_w = (x1 - x0) / max(len(labels), 1)
    names = list(series.keys())
    bar_w = group_w * 0.72 / max(len(names), 1)
    for i, label in enumerate(labels):
        for j, name in enumerate(names):
            value = series[name][i]
            h = (y1 - y0) * value / max_value
            bx0 = x0 + i * group_w + group_w * 0.14 + j * bar_w
            bx1 = bx0 + bar_w * 0.86
            by0 = y1 - h
            draw.rectangle((bx0, by0, bx1, y1), fill=colors.get(name, (120, 120, 120)))
        short = label.replace("_", " ")
        draw.text((x0 + i * group_w + 5, y1 + 12), short[:18], fill=(40, 40, 40), font=small)
    lx = x0
    ly = height - 75
    for name in names:
        draw.rectangle((lx, ly, lx + 26, ly + 16), fill=colors.get(name, (120, 120, 120)))
        draw.text((lx + 34, ly - 4), name, fill=(40, 40, 40), font=small)
        lx += 260
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path)


def save_timeline_chart(path: Path, title: str, rows: list[dict]) -> None:
    width, height = 1500, 780
    margin_l, margin_r, margin_t, margin_b = 100, 40, 85, 90
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    font = text_font(20)
    title_font = text_font(32, True)
    draw.text((margin_l, 25), title, fill=(20, 20, 20), font=title_font)
    x0, y0 = margin_l, margin_t
    x1, y1 = width - margin_r, height - margin_b
    draw_axes(draw, x0, y0, x1, y1)
    max_y = 7600
    for value in LEVELS:
        y = y1 - (y1 - y0) * value / max_y
        draw.line((x0, y, x1, y), fill=(232, 232, 232), width=1)
        draw.text((25, y - 10), str(value), fill=(70, 70, 70), font=font)
    if not rows:
        img.save(path)
        return
    start_t = min(int(row.get("expTime", i)) for i, row in enumerate(rows))
    end_t = max(int(row.get("expTime", i)) for i, row in enumerate(rows))
    def point(row: dict, field: str) -> tuple[float, float]:
        t = float(row.get("expTime", 0))
        value = float(row.get(field, 0) or 0)
        x = x0 + (x1 - x0) * (t - start_t) / max(end_t - start_t, 1)
        y = y1 - (y1 - y0) * min(value, max_y) / max_y
        return x, y
    for field, color, label in [
        ("bitrate", (211, 76, 76), "delivered"),
        ("targetBitrate", (72, 128, 190), "target"),
    ]:
        pts = [point(row, field) for row in rows if isinstance(row.get(field), (int, float))]
        if len(pts) > 1:
            draw.line(pts, fill=color, width=4)
        lx = x0 + (0 if field == "bitrate" else 170)
        draw.line((lx, height - 50, lx + 50, height - 50), fill=color, width=5)
        draw.text((lx + 60, height - 62), label, fill=(45, 45, 45), font=font)
    draw.text((x0, height - 30), "time (s)", fill=(45, 45, 45), font=font)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path)


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    generated_at = datetime.now(timezone.utc).isoformat()
    per_trace = []
    for trace in TRACES:
        adv = load_result("advanced_full", trace)
        adv_rows = samples(adv)
        comps = {alg: load_result(alg, trace) for alg in COMPARATORS}
        best_classic_alg = max(CLASSIC, key=lambda alg: qoe(comps[alg]) if comps[alg] else -1e9)
        adv_qoe = qoe(adv)
        best_classic_qoe = qoe(comps[best_classic_alg])
        row = {
            "trace": trace,
            "seed": 7,
            "difficulty": DIFFICULTY[trace],
            "advanced_qoe": adv_qoe,
            "best_classic_algorithm": best_classic_alg,
            "best_classic_qoe": best_classic_qoe,
            "advanced_vs_best_classic_percent": pct(adv_qoe, best_classic_qoe),
            "advanced_avg_delivered_bitrate": avg_field(adv_rows, "bitrate"),
            "advanced_avg_target_bitrate": avg_field(adv_rows, "targetBitrate"),
            "advanced_delivered_bitrate_share_percent": bitrate_shares(adv_rows, "bitrate"),
            "advanced_target_bitrate_share_percent": bitrate_shares(adv_rows, "targetBitrate"),
            "advanced_stalls": metric(adv, "stalls", "total_stalls"),
            "advanced_stall_duration_s": metric(adv, "stallDuration", "total_stall_duration_s"),
            "advanced_switches": metric(adv, "switches", "total_switches"),
            "advanced_hls_fatal_count": max((row.get("hlsFatalCount", 0) or 0) for row in adv_rows) if adv_rows else 0,
            "gates": {
                "easy_near_or_better": adv_qoe >= best_classic_qoe * 0.995 if DIFFICULTY[trace] == "easy" else None,
                "medium_hard_classic_20": adv_qoe >= best_classic_qoe * 1.20 if DIFFICULTY[trace] != "easy" else None,
            },
        }
        per_trace.append(row)

    by_diff = {}
    for difficulty in ["easy", "medium", "hard"]:
        rows = [row for row in per_trace if row["difficulty"] == difficulty]
        by_diff[difficulty] = {
            "trace_count": len(rows),
            "advanced_avg_qoe": statistics.fmean(row["advanced_qoe"] for row in rows),
            "best_classic_avg_qoe": statistics.fmean(row["best_classic_qoe"] for row in rows),
            "advanced_avg_delivered_bitrate": statistics.fmean(row["advanced_avg_delivered_bitrate"] for row in rows),
            "advanced_avg_target_bitrate": statistics.fmean(row["advanced_avg_target_bitrate"] for row in rows),
        }
        by_diff[difficulty]["advanced_vs_best_classic_percent"] = pct(
            by_diff[difficulty]["advanced_avg_qoe"],
            by_diff[difficulty]["best_classic_avg_qoe"],
        )

    report = {
        "generated_at": generated_at,
        "estimated": True,
        "scope": "seed-7 current Advanced-full JSON compared with saved scopus_json seed-7 classic baselines",
        "fairness": "Metrics are read from result JSON only; no result numbers are edited.",
        "notes": [
            "Easy traces are treated as sanity checks.",
            "Medium and hard traces are the evidence for decision advantage under classic baselines.",
            "Full publication claims still require rerunning Advanced on all 4 seeds after these code changes.",
        ],
        "per_trace": per_trace,
        "aggregate_by_difficulty": by_diff,
    }

    (RESULTS_DIR / "ml_improvement_report.json").write_text(
        json.dumps(report, indent=2),
        encoding="utf-8",
    )
    (RESULTS_DIR / "advanced_bitrate_utilization.json").write_text(
        json.dumps(
            {
                "generated_at": generated_at,
                "estimated": True,
                "per_trace": [
                    {
                        "trace": row["trace"],
                        "difficulty": row["difficulty"],
                        "avg_delivered_bitrate": row["advanced_avg_delivered_bitrate"],
                        "avg_target_bitrate": row["advanced_avg_target_bitrate"],
                        "delivered_share_percent": row["advanced_delivered_bitrate_share_percent"],
                        "target_share_percent": row["advanced_target_bitrate_share_percent"],
                        "stalls": row["advanced_stalls"],
                        "stall_duration_s": row["advanced_stall_duration_s"],
                    }
                    for row in per_trace
                ],
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (RESULTS_DIR / "seed7_short_test_comparison.json").write_text(
        json.dumps(report, indent=2),
        encoding="utf-8",
    )

    labels = [row["trace"] for row in per_trace]
    qoe_series = {
        "ewma_throughput": [qoe(load_result("ewma_throughput", row["trace"])) for row in per_trace],
        "hybrid_buffer_throughput": [qoe(load_result("hybrid_buffer_throughput", row["trace"])) for row in per_trace],
        "advanced_full": [row["advanced_qoe"] for row in per_trace],
    }
    save_bar_chart(
        CHART_DIR / "qoe_vs_bitrate_tradeoff.png",
        "QoE comparison, seed 7",
        labels,
        qoe_series,
        "QoE",
    )

    save_bar_chart(
        CHART_DIR / "advanced_action_distribution.png",
        "Advanced-full delivered bitrate share by trace",
        labels,
        {
            "707": [row["advanced_delivered_bitrate_share_percent"]["707"] for row in per_trace],
            "1390": [row["advanced_delivered_bitrate_share_percent"]["1390"] for row in per_trace],
            "3937": [row["advanced_delivered_bitrate_share_percent"]["3937"] for row in per_trace],
            "7435": [row["advanced_delivered_bitrate_share_percent"]["7435"] for row in per_trace],
        },
        "Share (%)",
    )

    for trace in [
        "stable_wifi_easy",
        "office_wifi_easy",
        "docsis_bufferbloat_upload",
        "competing_video_call",
        "starlink_jitter_dropouts",
    ]:
        rows = samples(load_result("advanced_full", trace))
        save_timeline_chart(
            CHART_DIR / f"advanced_target_vs_delivered_{trace}.png",
            f"Advanced-full target vs delivered bitrate: {trace}",
            rows,
        )

    print(json.dumps({
        "reports": [
            str(RESULTS_DIR / "ml_improvement_report.json"),
            str(RESULTS_DIR / "advanced_bitrate_utilization.json"),
            str(RESULTS_DIR / "seed7_short_test_comparison.json"),
        ],
        "charts": sorted(str(path) for path in CHART_DIR.glob("*.png")),
    }, indent=2))


if __name__ == "__main__":
    main()
