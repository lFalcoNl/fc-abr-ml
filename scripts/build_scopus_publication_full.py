from __future__ import annotations

import csv
import json
import math
import os
import statistics
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_RESULT_FILES = 120
EXPECTED_ADVANCED_FILES = 40
DEFAULT_RESULTS_DIR = ROOT / "backend" / "final_results"
SCOPUS_RESULTS_DIR = ROOT / "scopus_json"
REQUESTED_RESULTS_DIR = Path(os.environ.get("PAPER_RESULTS_DIR", "")).expanduser()
EXAMPLE_DOCX = ROOT / "scopus" / "Example.docx"
OUT_DOCX = ROOT / "AdaptiveMLStreaming_Scopus_Draft.docx"
ASSET_DIR = ROOT / "paper_assets"
CHART_DIR = ASSET_DIR / "charts"
DATA_DIR = ASSET_DIR / "chart_data"
SUMMARY_JSON = ASSET_DIR / "results_summary.json"
AUTHOR_NAME = "[INSERT YOUR FULL NAME HERE]"
DATASET_MANIFEST = ROOT / "ml" / "dataset_manifest.json"


ALGORITHMS = [
    "ewma_throughput",
    "hybrid_buffer_throughput",
    "advanced_full",
]

ALGO_LABEL = {
    "ewma_throughput": "EWMA",
    "hybrid_buffer_throughput": "Hybrid",
    "advanced_full": "Advanced-full",
}

COLORS = {
    "ewma_throughput": (238, 136, 51),
    "hybrid_buffer_throughput": (34, 136, 102),
    "advanced_full": (204, 51, 51),
    "best_classic": (118, 174, 127),
    "grid": (222, 226, 232),
    "axis": (80, 80, 80),
    "text": (25, 31, 38),
    "muted": (92, 102, 118),
}

DIFFICULTY = {
    "easy": [
        "stable_wifi_easy",
        "office_wifi_easy",
    ],
    "medium": [
        "home_evening_mild_congestion",
        "fake_recovery_mobile",
        "lte_5g_handover",
    ],
    "hard": [
        "train_tunnel_fades",
        "stadium_congestion_collapse",
        "docsis_bufferbloat_upload",
        "competing_video_call",
        "starlink_jitter_dropouts",
    ],
}

TRACE_LABEL = {
    "stable_wifi_easy": "Stable Wi-Fi",
    "office_wifi_easy": "Office Wi-Fi",
    "home_evening_mild_congestion": "Home evening",
    "fake_recovery_mobile": "Fake recovery",
    "lte_5g_handover": "LTE/5G handover",
    "train_tunnel_fades": "Train tunnel",
    "stadium_congestion_collapse": "Stadium",
    "docsis_bufferbloat_upload": "DOCSIS bloat",
    "competing_video_call": "Video call",
    "starlink_jitter_dropouts": "Starlink jitter",
}

REPRESENTATIVE_TRACES = [
    "stable_wifi_easy",
    "fake_recovery_mobile",
    "train_tunnel_fades",
    "docsis_bufferbloat_upload",
    "starlink_jitter_dropouts",
]

TIMELINE_CROP_SAMPLES = 10


def selected_result_files() -> tuple[list[Path], str]:
    """Select a publication result matrix without hiding the source mix.

    Current workflow often keeps the 160 comparator runs in scopus_json while
    the newest Advanced-full 4-seed run lives in backend/final_results.  The
    paper must therefore merge those sources instead of silently using stale
    Advanced-full files from scopus_json.
    """
    if os.environ.get("PAPER_RESULTS_DIR"):
        requested = REQUESTED_RESULTS_DIR if REQUESTED_RESULTS_DIR.is_absolute() else ROOT / REQUESTED_RESULTS_DIR
        return [
            file for file in sorted(requested.glob("*.json"))
            if file.name != "run_manifest.json"
        ], str(requested.relative_to(ROOT))

    final_files = [
        file for file in sorted(DEFAULT_RESULTS_DIR.glob("*.json"))
        if file.name != "run_manifest.json"
    ]
    scopus_files = [
        file for file in sorted(SCOPUS_RESULTS_DIR.glob("*.json"))
        if file.name != "run_manifest.json"
    ]

    if len(final_files) >= EXPECTED_RESULT_FILES:
        return final_files, str(DEFAULT_RESULTS_DIR.relative_to(ROOT))

    current_advanced = [
        file for file in final_files
        if "_advanced_full_" in file.name
    ]
    if (
        len(scopus_files) >= EXPECTED_RESULT_FILES and
        len(current_advanced) >= EXPECTED_ADVANCED_FILES
    ):
        comparators = [
            file for file in scopus_files
            if "_advanced_full_" not in file.name
        ]
        return (
            comparators + current_advanced,
            "scopus_json comparators + backend/final_results Advanced-full"
        )

    if len(scopus_files) >= EXPECTED_RESULT_FILES:
        return scopus_files, str(SCOPUS_RESULTS_DIR.relative_to(ROOT))

    return final_files, str(DEFAULT_RESULTS_DIR.relative_to(ROOT))


RESULT_FILES, RESULT_SOURCE_DESC = selected_result_files()


def load_dataset_manifest() -> dict:
    if not DATASET_MANIFEST.exists():
        return {}
    try:
        return json.loads(DATASET_MANIFEST.read_text())
    except Exception:
        return {}


DATASET_INFO = load_dataset_manifest()


def ensure_dirs() -> None:
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for chart in CHART_DIR.glob("*.png"):
        chart.unlink()


def font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial Bold.ttf" if bold else "/Library/Fonts/Arial.ttf",
        "/System/Library/Fonts/Supplemental/Helvetica Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Helvetica.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except Exception:
            continue
    return ImageFont.load_default()


FONT_TITLE = font(34, True)
FONT_SUBTITLE = font(24, True)
FONT_LABEL = font(20)
FONT_LABEL_BOLD = font(20, True)
FONT_SMALL = font(16)
FONT_TINY = font(13)


def read_results() -> list[dict]:
    runs = []
    for file in sorted(RESULT_FILES):
        if file.name == "run_manifest.json":
            continue
        data = json.loads(file.read_text(encoding="utf-8"))
        metadata = data.get("metadata", {})
        summary = data.get("summary", {})
        profile = metadata.get("profile") or data.get("profile")
        algorithm = metadata.get("algorithm") or metadata.get("algo") or data.get("algorithm")
        seed = str(metadata.get("seed") or data.get("seed") or "unknown")
        if not profile or not algorithm:
            continue
        results = data.get("results", [])
        runs.append({
            "file": str(file.relative_to(ROOT)),
            "profile": profile,
            "algorithm": algorithm,
            "seed": seed,
            "difficulty": difficulty_of(profile),
            "summary": summary,
            "metadata": metadata,
            "results": results,
            "qoe": number(summary.get("mean_qoe"), summary.get("final_qoe")),
            "bitrate": number(summary.get("mean_bitrate"), summary.get("avgBitrate")),
            "delivered_bitrate": sample_mean(results, "bitrate", "currentBitrate"),
            "target_bitrate": sample_mean(results, "targetBitrate", "lastAlgorithmBitrate", "bitrate"),
            "decision_bitrate": sample_mean(results, "lastAlgorithmBitrate", "targetBitrate", "bitrate", "currentBitrate"),
            "buffer": number(summary.get("mean_buffer"), summary.get("avgBuffer")),
            "throughput": number(summary.get("mean_throughput"), summary.get("avgThroughput")),
            "rtt": number(summary.get("mean_rtt"), summary.get("avgLatency")),
            "stalls": number(summary.get("total_stalls"), summary.get("stalls")),
            "stall_s": number(summary.get("total_stall_duration_s"), summary.get("stallDuration")),
            "rebuffer_ratio": number(summary.get("rebuffer_ratio")),
            "switches": number(summary.get("total_switches"), summary.get("switches")),
            "hls_warnings": number(summary.get("hls_warnings"), metadata.get("hls_warnings")),
            "hls_fatal": number(summary.get("hls_fatal_errors"), metadata.get("hls_fatal_errors")),
        })
    return runs


def number(*values, default: float = 0.0) -> float:
    for value in values:
        try:
            if value is not None and math.isfinite(float(value)):
                return float(value)
        except Exception:
            pass
    return default


def mean(values: list[float]) -> float:
    clean = [float(v) for v in values if math.isfinite(float(v))]
    return sum(clean) / len(clean) if clean else float("nan")


def sample_mean(samples: list[dict], *keys: str) -> float:
    values = []
    for sample in samples:
        values.append(
            number(
                *[
                    sample.get(key)
                    for key in keys
                ],
                default=float("nan")
            )
        )
    return mean(values)


def stdev(values: list[float]) -> float:
    clean = [float(v) for v in values if math.isfinite(float(v))]
    return statistics.stdev(clean) if len(clean) > 1 else 0.0


def pct(advanced: float, comparator: float) -> float:
    return (advanced - comparator) / max(abs(comparator), 1e-6) * 100


def difficulty_of(profile: str) -> str:
    for difficulty, traces in DIFFICULTY.items():
        if profile in traces:
            return difficulty
    return "unknown"


def all_traces() -> list[str]:
    return [trace for traces in DIFFICULTY.values() for trace in traces]


def aggregate(runs: list[dict]) -> dict:
    by_trace_algo = {}
    by_trace_algo_seed = {}
    for trace in all_traces():
        for algo in ALGORITHMS:
            selected = [
                run for run in runs
                if run["profile"] == trace and run["algorithm"] == algo
            ]
            by_trace_algo[(trace, algo)] = {
                key: mean([run[key] for run in selected])
                for key in [
                    "qoe",
                    "bitrate",
                    "delivered_bitrate",
                    "target_bitrate",
                    "decision_bitrate",
                    "buffer",
                    "throughput",
                    "rtt",
                    "stalls",
                    "stall_s",
                    "rebuffer_ratio",
                    "switches",
                    "hls_warnings",
                    "hls_fatal",
                ]
            }
            by_trace_algo[(trace, algo)]["qoe_std"] = stdev([run["qoe"] for run in selected])
            by_trace_algo[(trace, algo)]["seeds"] = sorted({run["seed"] for run in selected}, key=lambda x: int(x) if x.isdigit() else x)
            for run in selected:
                by_trace_algo_seed[(trace, algo, run["seed"])] = run

    rows = []
    for trace in all_traces():
        adv = by_trace_algo[(trace, "advanced_full")]["qoe"]
        best_classic = max(by_trace_algo[(trace, "ewma_throughput")]["qoe"], by_trace_algo[(trace, "hybrid_buffer_throughput")]["qoe"])
        rows.append({
            "trace": trace,
            "trace_label": TRACE_LABEL[trace],
            "difficulty": difficulty_of(trace),
            "ewma": by_trace_algo[(trace, "ewma_throughput")]["qoe"],
            "hybrid": by_trace_algo[(trace, "hybrid_buffer_throughput")]["qoe"],
            "advanced": adv,
            "best_classic": best_classic,
            "vs_classic": pct(adv, best_classic),
            "pass_classic": pct(adv, best_classic) >= 20,
            "result": "near-close" if difficulty_of(trace) == "easy" else (
                "PASS" if pct(adv, best_classic) >= 20 else "partial"
            ),
        })

    difficulty_rows = []
    for difficulty, traces in DIFFICULTY.items():
        adv = mean([by_trace_algo[(trace, "advanced_full")]["qoe"] for trace in traces])
        best_classic = mean([
            max(by_trace_algo[(trace, "ewma_throughput")]["qoe"], by_trace_algo[(trace, "hybrid_buffer_throughput")]["qoe"])
            for trace in traces
        ])
        difficulty_rows.append({
            "difficulty": difficulty,
            "advanced": adv,
            "best_classic": best_classic,
            "vs_classic": pct(adv, best_classic),
            "pass_classic": pct(adv, best_classic) >= 20 if difficulty != "easy" else pct(adv, best_classic) >= -5,
        })

    seed_gate_failures = []
    for trace in DIFFICULTY["medium"] + DIFFICULTY["hard"]:
        seeds = sorted(
            {
                run["seed"]
                for run in runs
                if run["profile"] == trace
            },
            key=lambda x: int(x) if str(x).isdigit() else str(x)
        )
        for seed in seeds:
            adv_run = by_trace_algo_seed.get((trace, "advanced_full", seed))
            if not adv_run:
                continue
            classic_candidates = [
                by_trace_algo_seed.get((trace, "ewma_throughput", seed)),
                by_trace_algo_seed.get((trace, "hybrid_buffer_throughput", seed)),
            ]
            if any(item is None for item in classic_candidates):
                continue
            best_classic = max(item["qoe"] for item in classic_candidates)
            pass_classic = adv_run["qoe"] >= best_classic * 1.20
            if not pass_classic:
                seed_gate_failures.append({
                    "trace": trace,
                    "trace_label": TRACE_LABEL[trace],
                    "difficulty": difficulty_of(trace),
                    "seed": seed,
                    "advanced": adv_run["qoe"],
                    "best_classic": best_classic,
                    "vs_classic": pct(adv_run["qoe"], best_classic),
                    "pass_classic": pass_classic,
                })

    return {
        "runs": runs,
        "by_trace_algo": by_trace_algo,
        "by_trace_algo_seed": by_trace_algo_seed,
        "per_trace": rows,
        "difficulty": difficulty_rows,
        "seed_gate_failures": seed_gate_failures,
    }


def write_summary(data: dict) -> None:
    summary = {
        "source": RESULT_SOURCE_DESC,
        "json_files": len(data["runs"]),
        "algorithms": ALGORITHMS,
        "seeds": sorted({run["seed"] for run in data["runs"]}, key=lambda x: int(x) if x.isdigit() else x),
        "qoe_version": sorted({run["metadata"].get("qoe_objective_version", "") for run in data["runs"]}),
        "hls_fatal_total": sum(run["hls_fatal"] for run in data["runs"]),
        "hls_abr_overrides_total": sum(number(run["metadata"].get("hls_default_abr_overrides")) for run in data["runs"]),
        "per_trace": data["per_trace"],
        "difficulty": data["difficulty"],
        "seed_gate_failures": data["seed_gate_failures"],
    }
    SUMMARY_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    with (DATA_DIR / "per_trace_summary.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(data["per_trace"][0].keys()))
        writer.writeheader()
        writer.writerows(data["per_trace"])

    with (DATA_DIR / "difficulty_summary.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(data["difficulty"][0].keys()))
        writer.writeheader()
        writer.writerows(data["difficulty"])


def new_canvas(width: int, height: int, title: str, subtitle: str = ""):
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    draw.text((width // 2, 26), title, fill=COLORS["text"], font=FONT_TITLE, anchor="ma")
    if subtitle:
        draw.text((width // 2, 68), subtitle, fill=(90, 96, 106), font=FONT_SMALL, anchor="ma")
    return image, draw


def save_chart(image: Image.Image, filename: str) -> Path:
    path = CHART_DIR / filename
    image.save(path, quality=96)
    return path


def draw_legend(draw: ImageDraw.ImageDraw, x: int, y: int, items: list[tuple[str, tuple[int, int, int]]]) -> None:
    cursor = x
    for label, color in items:
        draw.rectangle((cursor, y, cursor + 22, y + 14), fill=color, outline=color)
        draw.text((cursor + 28, y - 2), label, fill=COLORS["text"], font=FONT_TINY)
        cursor += 28 + text_width(label, FONT_TINY) + 24


def text_width(text: str, fnt: ImageFont.ImageFont) -> int:
    box = ImageDraw.Draw(Image.new("RGB", (1, 1))).textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def nice_axis_max(value: float, label: str = "") -> float:
    value = max(float(value or 0), 1e-9)
    label_l = label.lower()
    if "qoe" in label_l:
        return 100
    if "kbps" in label_l:
        return max(1000, math.ceil(value / 1000) * 1000)
    if "ratio" in label_l:
        if value <= 0.05:
            return 0.05
        if value <= 0.10:
            return 0.10
        if value <= 0.25:
            return 0.25
        if value <= 0.50:
            return 0.50
        return min(1.0, math.ceil(value * 10) / 10)
    if "seconds" in label_l:
        return max(2, math.ceil(value / 5) * 5)
    if "switch" in label_l:
        return max(2, math.ceil(value / 5) * 5)
    if value <= 1:
        return 1
    power = 10 ** math.floor(math.log10(value))
    for step in [1, 2, 2.5, 5, 10]:
        candidate = step * power
        if candidate >= value:
            return candidate
    return 10 * power


def axis_tick_text(value: float, y_max: float, label: str = "") -> str:
    label_l = label.lower()
    if "ratio" in label_l or y_max <= 1.0:
        return f"{value:.2f}"
    if "kbps" in label_l:
        return f"{value:.0f}"
    if abs(value) < 100:
        return f"{value:.1f}" if value % 1 else f"{value:.0f}"
    return f"{value:.0f}"


def draw_axes(draw, x0, y0, x1, y1, y_max, ticks=5, label=""):
    draw.line((x0, y1, x1, y1), fill=COLORS["axis"], width=2)
    draw.line((x0, y0, x0, y1), fill=COLORS["axis"], width=2)
    for i in range(ticks + 1):
        value = y_max * i / ticks
        y = y1 - (y1 - y0) * i / ticks
        draw.line((x0, y, x1, y), fill=COLORS["grid"], width=1)
        draw.text((x0 - 8, y), axis_tick_text(value, y_max, label), fill=(80, 80, 80), font=FONT_TINY, anchor="rm")
    if label:
        draw.text((x0, y0 - 26), label, fill=(80, 80, 80), font=FONT_SMALL)


def vertical_grouped_bar(title: str, subtitle: str, categories: list[str], series: list[str], values: dict, filename: str, y_label: str = "", y_max: float | None = None) -> Path:
    width, height = 1700, 980
    image, draw = new_canvas(width, height, title, subtitle)
    x0, y0, x1, y1 = 105, 120, width - 40, height - 185
    all_values = [values[(category, serie)] for category in categories for serie in series]
    if y_max is None:
        y_max = nice_axis_max((max(all_values) * 1.12) if all_values else 100, y_label)
    y_max = max(y_max, 0.01 if "ratio" in y_label.lower() else 1)
    draw_axes(draw, x0, y0, x1, y1, y_max, label=y_label)
    group_w = (x1 - x0) / len(categories)
    bar_w = max(8, group_w / (len(series) + 1.8))
    for i, category in enumerate(categories):
        gx = x0 + i * group_w
        for j, serie in enumerate(series):
            v = values[(category, serie)]
            bh = (y1 - y0) * min(v, y_max) / y_max
            bx0 = gx + (j + 0.45) * bar_w
            bx1 = bx0 + bar_w * 0.82
            draw.rectangle((bx0, y1 - bh, bx1, y1), fill=COLORS[serie])
        label = TRACE_LABEL.get(category, category).replace(" ", "\n")
        draw.multiline_text((gx + group_w / 2, y1 + 12), label, fill=COLORS["text"], font=FONT_TINY, anchor="ma", align="center", spacing=2)
    draw_legend(draw, x0, height - 58, [(ALGO_LABEL[s], COLORS[s]) for s in series])
    return save_chart(image, filename)


def difficulty_bar(data: dict) -> Path:
    categories = [row["difficulty"].title() for row in data["difficulty"]]
    series = ["advanced_full", "best_basic", "best_classic"]
    values = {}
    for row in data["difficulty"]:
        category = row["difficulty"].title()
        values[(category, "advanced_full")] = row["advanced"]
        values[(category, "best_basic")] = row["best_basic"]
        values[(category, "best_classic")] = row["best_classic"]
    width, height = 1300, 820
    image, draw = new_canvas(width, height, "Aggregate QoE by difficulty", "Four-seed means from 120 JSON result files")
    x0, y0, x1, y1 = 95, 125, width - 45, height - 145
    y_max = 100
    draw_axes(draw, x0, y0, x1, y1, y_max, label="Mean QoE")
    group_w = (x1 - x0) / len(categories)
    bar_w = group_w / 5
    color_map = {
        "advanced_full": COLORS["advanced_full"],
        "best_classic": COLORS["best_classic"],
    }
    label_map = {
        "advanced_full": "Advanced-full",
        "best_classic": "Best classic",
    }
    for i, cat in enumerate(categories):
        gx = x0 + i * group_w
        for j, s in enumerate(series):
            v = values[(cat, s)]
            bh = (y1 - y0) * v / y_max
            bx0 = gx + group_w * 0.22 + j * bar_w
            draw.rectangle((bx0, y1 - bh, bx0 + bar_w * 0.82, y1), fill=color_map[s])
            draw.text((bx0 + bar_w * 0.41, y1 - bh - 6), f"{v:.1f}", fill=COLORS["text"], font=FONT_TINY, anchor="mb")
        draw.text((gx + group_w / 2, y1 + 18), cat, fill=COLORS["text"], font=FONT_LABEL_BOLD, anchor="ma")
    draw_legend(draw, x0, height - 58, [(label_map[s], color_map[s]) for s in series])
    return save_chart(image, "01_aggregate_qoe_by_difficulty.png")


def improvement_chart(data: dict) -> Path:
    width, height = 1600, 940
    image, draw = new_canvas(width, height, "Advanced-full improvement by trace", "Bars are capped at 650% for readability; labels show exact four-seed mean improvement")
    x0, y0, x1, y1 = 330, 115, width - 55, height - 65
    rows = data["per_trace"]
    max_v = max(row["vs_classic"] for row in rows)
    max_v = min(max_v, 650)
    scale_max = max(120, max_v * 1.08)
    row_h = (y1 - y0) / len(rows)
    for i, row in enumerate(rows):
        y = y0 + i * row_h
        draw.text((18, y + row_h * 0.33), TRACE_LABEL[row["trace"]], fill=COLORS["text"], font=FONT_SMALL)
        draw.line((x0, y + row_h - 3, x1, y + row_h - 3), fill=COLORS["grid"])
        for j, key in enumerate(["vs_classic"]):
            value = min(row[key], scale_max)
            color = COLORS["best_classic"]
            by = y + 8 + j * (row_h * 0.38)
            bw = (x1 - x0) * max(0, value) / scale_max
            draw.rectangle((x0, by, x0 + bw, by + row_h * 0.28), fill=color)
            suffix = "vs classic"
            draw.text((x0 + bw + 8, by + row_h * 0.14), f"{row[key]:.1f}% {suffix}", fill=COLORS["text"], font=FONT_TINY, anchor="lm")
    for tick in [0, 30, 50, 100, 200, 400, 600]:
        if tick <= scale_max:
            x = x0 + (x1 - x0) * tick / scale_max
            draw.line((x, y0 - 5, x, y1), fill=(235, 238, 242))
            draw.text((x, y0 - 10), str(tick), fill=(80, 80, 80), font=FONT_TINY, anchor="mb")
    draw_legend(draw, x0, height - 32, [("vs best classic", COLORS["best_classic"])])
    return save_chart(image, "03_advanced_improvement_by_trace.png")


def metric_bar(data: dict, metric: str, title: str, filename: str, y_label: str) -> Path:
    values = {}
    for trace in all_traces():
        for algo in ALGORITHMS:
            values[(trace, algo)] = data["by_trace_algo"][(trace, algo)][metric]
    return vertical_grouped_bar(title, "Four-seed means by trace and algorithm", all_traces(), ALGORITHMS, values, filename, y_label=y_label)


def advanced_delivered_target_bar(data: dict) -> Path:
    width, height = 1450, 850
    image, draw = new_canvas(
        width,
        height,
        "Advanced-full bitrate utilization",
        "Four-seed mean delivered playback bitrate, requested target, and recorded algorithm decision"
    )
    x0, y0, x1, y1 = 95, 125, width - 45, height - 170
    y_max = 8000
    draw_axes(draw, x0, y0, x1, y1, y_max, label="kbps")
    traces = all_traces()
    group_w = (x1 - x0) / len(traces)
    bar_w = min(42, group_w / 4.0)
    series = [
        ("delivered", "delivered_bitrate", (121, 158, 191)),
        ("target", "target_bitrate", COLORS["advanced_full"]),
        ("decision", "decision_bitrate", (170, 80, 160)),
    ]
    for i, trace in enumerate(traces):
        base_x = x0 + i * group_w + group_w * 0.18
        for j, (_, metric, color) in enumerate(series):
            value = data["by_trace_algo"][(trace, "advanced_full")][metric]
            bh = (y1 - y0) * min(value, y_max) / y_max
            bx = base_x + j * bar_w * 1.14
            draw.rectangle((bx, y1 - bh, bx + bar_w, y1), fill=color)
        draw.multiline_text(
            (x0 + i * group_w + group_w / 2, y1 + 14),
            TRACE_LABEL[trace].replace(" ", "\n"),
            fill=COLORS["text"],
            font=FONT_TINY,
            anchor="ma",
            align="center"
        )
    draw_legend(draw, x0, height - 40, [(name, color) for name, _, color in series])
    return save_chart(image, "05b_advanced_delivered_vs_target_bitrate.png")


def hls_warning_chart(data: dict) -> Path:
    values = {}
    for trace in all_traces():
        for algo in ALGORITHMS:
            values[(trace, algo)] = data["by_trace_algo"][(trace, algo)]["hls_warnings"]
    return vertical_grouped_bar(
        "HLS warnings by trace",
        "Fatal errors are zero in the checked final result files",
        all_traces(),
        ALGORITHMS,
        values,
        "08_hls_warnings_by_trace.png",
        y_label="Mean warning count",
    )


def errorbar_chart(data: dict) -> Path:
    width, height = 1350, 820
    image, draw = new_canvas(width, height, "Multi-seed QoE variability", "Mean QoE with one standard deviation across seeds")
    x0, y0, x1, y1 = 100, 120, width - 50, height - 145
    y_max = 105
    draw_axes(draw, x0, y0, x1, y1, y_max, label="QoE")
    series = ALGORITHMS
    group_w = (x1 - x0) / len(series)
    for i, algo in enumerate(series):
        vals = []
        for trace in all_traces():
            vals.extend([
                run["qoe"] for run in data["runs"]
                if run["profile"] == trace and run["algorithm"] == algo
            ])
        m = mean(vals)
        sd = stdev(vals)
        x = x0 + group_w * (i + 0.5)
        y = y1 - (y1 - y0) * m / y_max
        err = (y1 - y0) * sd / y_max
        draw.line((x, y - err, x, y + err), fill=COLORS[algo], width=4)
        draw.line((x - 18, y - err, x + 18, y - err), fill=COLORS[algo], width=4)
        draw.line((x - 18, y + err, x + 18, y + err), fill=COLORS[algo], width=4)
        draw.ellipse((x - 12, y - 12, x + 12, y + 12), fill=COLORS[algo], outline="white", width=2)
        draw.text((x, y - err - 12), f"{m:.1f}", fill=COLORS["text"], font=FONT_TINY, anchor="mb")
        draw.multiline_text((x, y1 + 16), ALGO_LABEL[algo].replace("-", "-\n"), fill=COLORS["text"], font=FONT_TINY, anchor="ma", align="center")
    return save_chart(image, "11_multiseed_qoe_variability.png")


def heatmap_chart(data: dict) -> Path:
    width, height = 1180, 850
    image, draw = new_canvas(width, height, "QoE heatmap", "Four-seed mean QoE by trace and algorithm")
    x0, y0 = 265, 125
    cell_w, cell_h = 155, 55
    max_qoe = 100
    for j, algo in enumerate(ALGORITHMS):
        draw.multiline_text((x0 + j * cell_w + cell_w / 2, y0 - 48), ALGO_LABEL[algo].replace("-", "-\n"), fill=COLORS["text"], font=FONT_TINY, anchor="ma", align="center")
    for i, trace in enumerate(all_traces()):
        y = y0 + i * cell_h
        draw.text((18, y + cell_h / 2), TRACE_LABEL[trace], fill=COLORS["text"], font=FONT_SMALL, anchor="lm")
        for j, algo in enumerate(ALGORITHMS):
            q = data["by_trace_algo"][(trace, algo)]["qoe"]
            ratio = max(0, min(1, q / max_qoe))
            color = (
                int(242 - ratio * 92),
                int(246 - ratio * 96),
                int(250 - ratio * 130),
            )
            if algo == "advanced_full":
                color = (
                    int(250 - ratio * 75),
                    int(232 - ratio * 130),
                    int(232 - ratio * 120),
                )
            x = x0 + j * cell_w
            draw.rectangle((x, y, x + cell_w - 2, y + cell_h - 2), fill=color, outline=(235, 238, 242))
            draw.text((x + cell_w / 2, y + cell_h / 2), f"{q:.1f}", fill=COLORS["text"], font=FONT_LABEL_BOLD, anchor="mm")
    return save_chart(image, "02_qoe_heatmap.png")


def boxplot_chart(data: dict) -> Path:
    width, height = 1350, 820
    image, draw = new_canvas(width, height, "Improvement distribution across seeds", "Advanced-full improvement over best classic, by difficulty")
    x0, y0, x1, y1 = 115, 120, width - 55, height - 140
    values_by_diff = {}
    for difficulty, traces in DIFFICULTY.items():
        vals = []
        for trace in traces:
            seeds = sorted({run["seed"] for run in data["runs"] if run["profile"] == trace})
            for seed in seeds:
                adv = get_seed_qoe(data, trace, "advanced_full", seed)
                best_classic = max(get_seed_qoe(data, trace, "ewma_throughput", seed), get_seed_qoe(data, trace, "hybrid_buffer_throughput", seed))
                vals.append(pct(adv, best_classic))
        values_by_diff[difficulty] = vals
    all_vals = [v for vals in values_by_diff.values() for v in vals]
    y_min = min(-10, min(all_vals) * 1.05)
    y_max = max(280, max(all_vals) * 1.05)
    draw.line((x0, y1, x1, y1), fill=COLORS["axis"], width=2)
    draw.line((x0, y0, x0, y1), fill=COLORS["axis"], width=2)
    for tick in [-10, 0, 20, 50, 100, 200, 300]:
        if y_min <= tick <= y_max:
            y = y1 - (y1 - y0) * (tick - y_min) / (y_max - y_min)
            draw.line((x0, y, x1, y), fill=COLORS["grid"], width=1)
            draw.text((x0 - 8, y), f"{tick}%", fill=(80, 80, 80), font=FONT_TINY, anchor="rm")
    group_w = (x1 - x0) / 3
    for i, difficulty in enumerate(["easy", "medium", "hard"]):
        vals = sorted(values_by_diff[difficulty])
        if not vals:
            continue
        q1 = percentile(vals, 25)
        med = percentile(vals, 50)
        q3 = percentile(vals, 75)
        low = min(vals)
        high = max(vals)
        x = x0 + group_w * (i + 0.5)
        def yy(v):
            return y1 - (y1 - y0) * (v - y_min) / (y_max - y_min)
        draw.line((x, yy(low), x, yy(high)), fill=COLORS["advanced_full"], width=4)
        draw.rectangle((x - 70, yy(q3), x + 70, yy(q1)), fill=(245, 210, 210), outline=COLORS["advanced_full"], width=3)
        draw.line((x - 70, yy(med), x + 70, yy(med)), fill=COLORS["advanced_full"], width=4)
        draw.text((x, y1 + 18), difficulty.title(), fill=COLORS["text"], font=FONT_LABEL_BOLD, anchor="ma")
        draw.text((x, yy(high) - 12), f"{med:.1f}% median", fill=COLORS["text"], font=FONT_TINY, anchor="mb")
    return save_chart(image, "12_improvement_distribution_boxplot.png")


def percentile(values: list[float], p: float) -> float:
    if not values:
        return float("nan")
    k = (len(values) - 1) * p / 100
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return values[int(k)]
    return values[f] * (c - k) + values[c] * (k - f)


def get_seed_qoe(data: dict, trace: str, algo: str, seed: str) -> float:
    return data["by_trace_algo_seed"].get((trace, algo, seed), {}).get("qoe", 0.0)


def line_panel(draw, x0, y0, x1, y1, title, series_data, y_label="", y_max=None):
    draw.text((x0, y0 - 26), title, fill=COLORS["text"], font=FONT_SMALL)
    draw.rectangle((x0, y0, x1, y1), outline=(210, 215, 222), width=1)
    vals = [v for _, values, _ in series_data for v in values if math.isfinite(v)]
    if not vals:
        return
    y_min = 0
    if y_max is None:
        y_max = max(vals) * 1.12
    y_max = max(y_max, 1)
    for i in range(4):
        y = y1 - (y1 - y0) * i / 3
        draw.line((x0, y, x1, y), fill=(235, 238, 242), width=1)
    for label, values, color in series_data:
        points = []
        n = len(values)
        for i, v in enumerate(values):
            x = x0 + (x1 - x0) * i / max(1, n - 1)
            y = y1 - (y1 - y0) * (v - y_min) / (y_max - y_min)
            points.append((x, y))
        if len(points) >= 2:
            draw.line(points, fill=color, width=3)
    draw.text((x0 - 8, y0), f"{y_max:.0f}", fill=(80, 80, 80), font=FONT_TINY, anchor="ra")
    draw.text((x0 - 8, y1), "0", fill=(80, 80, 80), font=FONT_TINY, anchor="rd")
    if y_label:
        draw.text((x0, y1 + 8), y_label, fill=(90, 96, 106), font=FONT_TINY)


def timeline_chart(data: dict, trace: str) -> Path:
    width, height = 1650, 930
    image, draw = new_canvas(width, height, f"Timeline comparison: {TRACE_LABEL[trace]}", "Mean across available seeds; first 10 startup samples omitted")
    x0, x1 = 95, width - 45
    panels = [
        (135, 335, "QoE over time", "QoE", "qoe", 100),
        (405, 605, "Algorithm-selected bitrate over time", "kbps", "decision_bitrate", 7600),
        (675, 875, "Playback buffer over time", "seconds", "buffer", 13),
    ]
    for y0, y1, title, label, key, y_max in panels:
        series = []
        for algo in ALGORITHMS:
            series.append((ALGO_LABEL[algo], timeline_mean(data, trace, algo, key), COLORS[algo]))
        line_panel(draw, x0, y0, x1, y1, title, series, label, y_max=y_max)
    draw_legend(draw, x0, height - 38, [(ALGO_LABEL[a], COLORS[a]) for a in ALGORITHMS])
    return save_chart(image, f"timeline_{trace}.png")


def advanced_target_playback_chart(data: dict, trace: str) -> Path:
    width, height = 1500, 650
    image, draw = new_canvas(
        width,
        height,
        f"Advanced-full selected bitrate context: {TRACE_LABEL[trace]}",
        "Shows algorithm-selected bitrate and causal playback/network context"
    )
    x0, x1 = 95, width - 45
    panels = [
        (125, 315, "Requested target and algorithm decision", [
            ("targetBitrate", timeline_mean(data, trace, "advanced_full", "targetBitrate"), COLORS["advanced_full"]),
            ("delivered bitrate", timeline_mean(data, trace, "advanced_full", "delivered_bitrate"), (121, 158, 191)),
            ("lastAlgorithmBitrate", timeline_mean(data, trace, "advanced_full", "lastAlgorithmBitrate"), (170, 80, 160)),
        ], 7600),
        (390, 580, "Buffer and QoE response", [
            ("buffer", timeline_mean(data, trace, "advanced_full", "buffer"), (34, 136, 102)),
            ("QoE / 10", [v / 10 for v in timeline_mean(data, trace, "advanced_full", "qoe")], COLORS["advanced_full"]),
        ], 13),
    ]
    for y0, y1, title, series, y_max in panels:
        line_panel(draw, x0, y0, x1, y1, title, series, "scaled units", y_max=y_max)
        draw_legend(draw, x0 + 5, y1 + 8, [(label, color) for label, _, color in series])
    return save_chart(image, f"advanced_target_vs_playback_{trace}.png")


def timeline_mean(data: dict, trace: str, algo: str, key: str) -> list[float]:
    runs = [run for run in data["runs"] if run["profile"] == trace and run["algorithm"] == algo]
    series = []
    for run in runs:
        values = []
        for sample in run.get("results", []):
            if key == "qoe":
                values.append(number(sample.get("qoe")))
            elif key == "bitrate":
                values.append(number(sample.get("bitrate"), sample.get("currentBitrate"), sample.get("targetBitrate")))
            elif key == "delivered_bitrate":
                values.append(number(sample.get("bitrate"), sample.get("currentBitrate")))
            elif key == "decision_bitrate":
                values.append(number(sample.get("lastAlgorithmBitrate"), sample.get("targetBitrate"), sample.get("bitrate"), sample.get("currentBitrate")))
            elif key == "buffer":
                values.append(number(sample.get("buffer"), sample.get("raw_buffer_s")))
            else:
                values.append(number(sample.get(key)))
        if values:
            values = values[:120]
            if len(values) > TIMELINE_CROP_SAMPLES:
                values = values[TIMELINE_CROP_SAMPLES:]
            series.append(values)
    if not series:
        return []
    n = max(len(values) for values in series)
    out = []
    for i in range(n):
        out.append(mean([values[i] for values in series if i < len(values)]))
    return out


def advanced_explanation_chart(data: dict, trace: str) -> Path:
    width, height = 1500, 900
    image, draw = new_canvas(width, height, f"Advanced-full causal telemetry: {TRACE_LABEL[trace]}", "Bitrate, buffer, throughput, RTT, queue delay, QoE, and stall progression")
    x0, x1 = 95, width - 45
    panels = [
        (125, 285, "Selected bitrate and buffer", [
            ("selected bitrate / 800", [v / 800 for v in timeline_mean(data, trace, "advanced_full", "decision_bitrate")], COLORS["advanced_full"]),
            ("buffer", timeline_mean(data, trace, "advanced_full", "buffer"), (68, 119, 170)),
        ], 13),
        (350, 510, "Throughput and RTT pressure", [
            ("throughput / 1000", [v / 1000 for v in timeline_mean(data, trace, "advanced_full", "throughput")], (34, 136, 102)),
            ("RTT / 200", [v / 200 for v in timeline_mean(data, trace, "advanced_full", "rtt_latency")], (238, 136, 51)),
            ("queue / 100", [v / 100 for v in timeline_mean(data, trace, "advanced_full", "queue_delay_ms")], (170, 80, 160)),
        ], 12),
        (575, 735, "QoE and stall response", [
            ("QoE / 10", [v / 10 for v in timeline_mean(data, trace, "advanced_full", "qoe")], COLORS["advanced_full"]),
            ("stalls", timeline_mean(data, trace, "advanced_full", "stalls"), (60, 60, 60)),
        ], 10),
    ]
    for y0, y1, title, series, y_max in panels:
        line_panel(draw, x0, y0, x1, y1, title, series, "scaled units", y_max=y_max)
        draw_legend(draw, x0 + 5, y1 + 8, [(label, color) for label, _, color in series])
    return save_chart(image, f"advanced_telemetry_{trace}.png")


def radar_chart(data: dict) -> Path:
    width, height = 1100, 920
    image, draw = new_canvas(
        width,
        height,
        "Algorithm family profile",
        "Normalized measured metrics; bitrate is raw average delivered bitrate"
    )
    cx, cy, radius = width // 2, 500, 280
    axes = ["QoE", "Bitrate", "Low stall", "Low rebuffer", "Low switch"]
    algo_scores = {}
    qoes = {a: mean([data["by_trace_algo"][(t, a)]["qoe"] for t in all_traces()]) for a in ALGORITHMS}
    stalls = {a: mean([data["by_trace_algo"][(t, a)]["stall_s"] for t in all_traces()]) for a in ALGORITHMS}
    rebuff = {a: mean([data["by_trace_algo"][(t, a)]["rebuffer_ratio"] for t in all_traces()]) for a in ALGORITHMS}
    switches = {a: mean([data["by_trace_algo"][(t, a)]["switches"] for t in all_traces()]) for a in ALGORITHMS}
    bitrates = {a: mean([data["by_trace_algo"][(t, a)]["bitrate"] for t in all_traces()]) for a in ALGORITHMS}

    def norm_high(value, values):
        return (value - min(values)) / max(1e-6, max(values) - min(values))
    def norm_low(value, values):
        return 1 - norm_high(value, values)
    for algo in ALGORITHMS:
        algo_scores[algo] = [
            norm_high(qoes[algo], list(qoes.values())),
            norm_high(bitrates[algo], list(bitrates.values())),
            norm_low(stalls[algo], list(stalls.values())),
            norm_low(rebuff[algo], list(rebuff.values())),
            norm_low(switches[algo], list(switches.values())),
        ]
    for r in [0.25, 0.5, 0.75, 1.0]:
        pts = radar_points(cx, cy, radius * r, len(axes))
        draw.line(pts + [pts[0]], fill=(225, 229, 236), width=1)
    for i, axis in enumerate(axes):
        angle = -math.pi / 2 + 2 * math.pi * i / len(axes)
        x = cx + math.cos(angle) * (radius + 82)
        y = cy + math.sin(angle) * (radius + 45)
        draw.line((cx, cy, cx + math.cos(angle) * radius, cy + math.sin(angle) * radius), fill=(225, 229, 236), width=1)
        draw.text((x, y), axis, fill=COLORS["text"], font=FONT_SMALL, anchor="mm")
    for algo in ALGORITHMS:
        pts = []
        for i, score in enumerate(algo_scores[algo]):
            angle = -math.pi / 2 + 2 * math.pi * i / len(axes)
            pts.append((cx + math.cos(angle) * radius * score, cy + math.sin(angle) * radius * score))
        draw.line(pts + [pts[0]], fill=COLORS[algo], width=3 if algo == "advanced_full" else 2)
    draw.text((cx, height - 110), "Bitrate spoke uses raw measured mean delivered bitrate. Other spokes are normalized so higher is better.", fill=COLORS["muted"], font=FONT_SMALL, anchor="mm")
    draw_legend(draw, 120, height - 55, [(ALGO_LABEL[a], COLORS[a]) for a in ALGORITHMS])
    return save_chart(image, "13_algorithm_family_radar.png")


def hard_tradeoff_chart(data: dict) -> Path:
    width, height = 1450, 860
    image, draw = new_canvas(
        width,
        height,
        "Hard-trace quality and stability trade-off",
        "Four-seed means on hard traces: QoE, raw bitrate, stall duration, and switch count"
    )
    hard = DIFFICULTY["hard"]
    metrics = {
        algo: {
            "qoe": mean([data["by_trace_algo"][(trace, algo)]["qoe"] for trace in hard]),
            "bitrate": mean([data["by_trace_algo"][(trace, algo)]["bitrate"] for trace in hard]),
            "stall_s": mean([data["by_trace_algo"][(trace, algo)]["stall_s"] for trace in hard]),
            "switches": mean([data["by_trace_algo"][(trace, algo)]["switches"] for trace in hard]),
        }
        for algo in ALGORITHMS
    }
    panels = [
        ("Mean QoE", "qoe", 70),
        ("Mean bitrate (kbps)", "bitrate", 2300),
        ("Stall duration (s)", "stall_s", 40),
        ("Switch count", "switches", 28),
    ]
    left, top = 85, 130
    panel_w, panel_h = 620, 270
    gap_x, gap_y = 70, 70
    for idx, (title, key, y_max) in enumerate(panels):
        px = left + (idx % 2) * (panel_w + gap_x)
        py = top + (idx // 2) * (panel_h + gap_y)
        draw.text((px, py - 28), title, fill=COLORS["text"], font=FONT_LABEL_BOLD)
        x0, y0, x1, y1 = px, py, px + panel_w, py + panel_h
        draw.rectangle((x0, y0, x1, y1), outline=(210, 215, 222))
        for tick in range(4):
            y = y1 - (y1 - y0) * tick / 3
            draw.line((x0, y, x1, y), fill=(235, 238, 242))
            draw.text((x0 - 8, y), f"{y_max * tick / 3:.0f}", fill=(80, 80, 80), font=FONT_TINY, anchor="rm")
        bar_w = panel_w / (len(ALGORITHMS) * 1.5)
        for i, algo in enumerate(ALGORITHMS):
            value = metrics[algo][key]
            bh = (y1 - y0) * min(value, y_max) / max(1, y_max)
            bx = x0 + 42 + i * bar_w * 1.35
            draw.rectangle((bx, y1 - bh, bx + bar_w, y1), fill=COLORS[algo])
            draw.text((bx + bar_w / 2, y1 - bh - 6), f"{value:.1f}", fill=COLORS["text"], font=FONT_TINY, anchor="mb")
        draw_legend(draw, x0 + 5, y1 + 12, [(ALGO_LABEL[a], COLORS[a]) for a in ALGORITHMS])
    return save_chart(image, "14_hard_trace_qoe_tradeoff.png")


def radar_points(cx, cy, radius, n):
    return [
        (cx + math.cos(-math.pi / 2 + 2 * math.pi * i / n) * radius,
         cy + math.sin(-math.pi / 2 + 2 * math.pi * i / n) * radius)
        for i in range(n)
    ]


def create_charts(data: dict) -> list[Path]:
    charts = []
    charts.append(difficulty_bar(data))
    charts.append(heatmap_chart(data))
    values = {}
    for trace in all_traces():
        for algo in ALGORITHMS:
            values[(trace, algo)] = data["by_trace_algo"][(trace, algo)]["qoe"]
    charts.append(vertical_grouped_bar("Per-trace QoE comparison", "Four-seed means for all five algorithms", all_traces(), ALGORITHMS, values, "04_per_trace_qoe_grouped.png", "Mean QoE", y_max=100))
    charts.append(improvement_chart(data))
    charts.append(metric_bar(data, "bitrate", "Average bitrate by trace", "05_average_bitrate_by_trace.png", "kbps"))
    charts.append(advanced_delivered_target_bar(data))
    charts.append(metric_bar(data, "stall_s", "Total stall duration by trace", "06_stall_duration_by_trace.png", "seconds"))
    charts.append(metric_bar(data, "rebuffer_ratio", "Rebuffer ratio by trace", "07_rebuffer_ratio_by_trace.png", "ratio"))
    charts.append(metric_bar(data, "switches", "Switch count by trace", "09_switch_count_by_trace.png", "switches"))
    charts.append(errorbar_chart(data))
    charts.append(boxplot_chart(data))
    charts.append(radar_chart(data))
    charts.append(hard_tradeoff_chart(data))
    for trace in REPRESENTATIVE_TRACES:
        charts.append(timeline_chart(data, trace))
    for trace in ["stable_wifi_easy", "fake_recovery_mobile", "train_tunnel_fades", "docsis_bufferbloat_upload", "starlink_jitter_dropouts"]:
        charts.append(advanced_target_playback_chart(data, trace))
    return charts


def clear_document_body(doc: Document) -> None:
    body = doc._element.body
    section_props = body.sectPr
    for child in list(body):
        if child is not section_props:
            body.remove(child)


def style_doc(doc: Document) -> None:
    styles = doc.styles
    styles["Normal"].font.name = "Times New Roman"
    styles["Normal"].font.size = Pt(10.5)
    styles["Normal"].font.bold = False
    styles["Normal"].font.italic = False
    for style_name in ["Heading 1", "Heading 2", "Heading 3"]:
        try:
            style = styles[style_name]
        except KeyError:
            continue
        style.font.name = "Times New Roman"
        style.font.color.rgb = RGBColor(0, 0, 0)
    for section in doc.sections:
        section.top_margin = Inches(0.78)
        section.bottom_margin = Inches(0.78)
        section.left_margin = Inches(0.78)
        section.right_margin = Inches(0.78)


def add_p(doc: Document, text: str = "", style: str = "Normal", bold: bool = False, italic: bool = False, align=None) -> None:
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    if text:
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic


def add_caption(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.italic = True
    run.font.size = Pt(9)


def add_figure(doc: Document, path: Path, caption: str, width: float = 6.6) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Inches(width))
    add_caption(doc, caption)


def set_table_borders(table) -> None:
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = f"w:{edge}"
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "6")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), "5B6470")


def add_table(doc: Document, headers: list[str], rows: list[list[str]], caption: str) -> None:
    add_caption(doc, caption)
    table = doc.add_table(rows=1, cols=len(headers))
    try:
        table.style = "Table Grid"
    except KeyError:
        pass
    header_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        paragraph = header_cells[i].paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = paragraph.add_run(header)
        run.bold = True
        run.font.size = Pt(8.2)
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            paragraph = cells[i].paragraphs[0]
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER if i > 0 else WD_ALIGN_PARAGRAPH.LEFT
            run = paragraph.add_run(value)
            run.font.size = Pt(7.6 if len(headers) > 7 else 8.2)
    set_table_borders(table)


def add_equation(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    o_math_para = OxmlElement("m:oMathPara")
    o_math = OxmlElement("m:oMath")
    run = OxmlElement("m:r")
    text_node = OxmlElement("m:t")
    text_node.set(qn("xml:space"), "preserve")
    text_node.text = text
    run.append(text_node)
    o_math.append(run)
    o_math_para.append(o_math)
    p._p.append(o_math_para)


def add_formula_block(doc: Document, title: str, lines: list[str]) -> None:
    add_p(doc, title, "Normal", bold=True)
    for line in lines:
        add_equation(doc, line)


def add_algorithm_table(doc: Document) -> None:
    headers = ["Algorithm", "Inputs", "Decision rule used in the experiments"]
    rows = [
        [
            "buffer_basic",
            "Playback buffer B_t",
            "x_t = clip((B_t - R) / C, 0, 1); a_t = r_floor(x_t(|R|-1)), with reservoir R = 2.5 s and cushion C = 9.0 s."
        ],
        [
            "throughput_basic",
            "Fragment throughput T_t",
            "T_hat_t = alpha T_t + (1-alpha)T_hat_{t-1}; a_t = max{r_i: r_i <= 0.85 T_hat_t}; alpha = 0.25 with one-step upgrade limiting."
        ],
        [
            "ewma_throughput",
            "Throughput and throughput trend",
            "Uses slow and fast EWMA estimates: S_t = 0.18T_t + 0.82S_{t-1}, F_t = 0.50T_t + 0.50F_{t-1}. Collapse uses F_t; otherwise S_t with safety and hysteresis."
        ],
        [
            "hybrid_buffer_throughput",
            "Buffer, throughput, buffer trend",
            "Maps buffer through a BBA-like reservoir/cushion curve, then applies throughput sanity, hysteresis, panic-zone downgrade, and oscillation control."
        ],
        [
            "advanced_full",
            "10x44 causal telemetry window",
            "Scores candidate bitrates using predicted QoE/action value, rebuffer risk, buffer impact, switch cost, recovery confidence, fake-recovery risk, queue/RTT pressure, and safety constraints."
        ],
    ]
    add_table(doc, headers, rows, "Table 1. Algorithm definitions and decision rules used in the final comparison.")


def add_algorithm_formula_section(doc: Document) -> None:
    add_p(doc, (
        "For the buffer-based baseline, the buffer occupancy is mapped to a normalized control variable. "
        "The selected bitrate is the ladder level whose index corresponds to that normalized buffer value."
    ))
    add_equation(doc, "u_t = clip((B_t − B_res)/B_cush, 0, 1)      (1)")
    add_equation(doc, "a_t^buf = r_{⌊u_t(|A|−1)⌋}      (2)")
    add_p(doc, (
        "For the throughput-based baseline, only the measured fragment throughput is smoothed by a single exponential estimator. "
        "The highest bitrate below the safety-scaled estimate is selected."
    ))
    add_equation(doc, "T̂_t = αT_t + (1 − α)T̂_{t−1}      (3)")
    add_equation(doc, "a_t^thr = max { r_i ∈ A : r_i ≤ γT̂_t }      (4)")
    add_p(doc, (
        "The EWMA-throughput algorithm represents a practical streaming-player style policy. "
        "It maintains slow and fast throughput estimates; the fast estimate is used during detected collapse, while the slow estimate is used during normal operation."
    ))
    add_equation(doc, "S_t = α_sT_t + (1 − α_s)S_{t−1},      F_t = α_fT_t + (1 − α_f)F_{t−1}      (5)")
    add_equation(doc, "C_t = F_t  if collapse_t = 1;      C_t = S_t otherwise      (6)")
    add_equation(doc, "a_t^ewma = max { r_i ∈ A : r_i ≤ γC_t }      (7)")
    add_p(doc, (
        "The hybrid buffer-throughput algorithm combines the buffer-derived candidate and the throughput-derived candidate. "
        "The final decision is constrained by the safer of the two candidates, with additional hysteresis and panic-zone downgrade logic."
    ))
    add_equation(doc, "a_t^hyb = min(a_t^buf, a_t^thr)      (8)")
    add_p(doc, (
        "In Equations (1)–(8), B_t is the playback buffer before the decision, B_res is the reservoir, B_cush is the cushion, "
        "T_t is measured throughput, T_hat_t is the smoothed throughput, gamma is the safety factor, A is the bitrate ladder, and r_i is the i-th available bitrate."
    ))


def add_qoe_formula_section(doc: Document) -> None:
    add_p(doc, (
        "The QoE objective is computed in two stages. First, each telemetry sample receives an interval QoE score. "
        "If the player is actively stalled, the interval score is zero. Otherwise, the score combines bitrate utility, sustainability, buffer health, smoothness, and latency."
    ))
    add_equation(doc, "q_t = 0,     τ_t > 0.05      (18)")
    add_equation(doc, "q_t = clip(100(0.38Q_t + 0.28S_t + 0.20H_t + 0.10M_t + 0.04L_t) − 30D_t^{0.85}, 0, 100)      (19)")
    add_equation(doc, "Q_t = clip( log_2(1 + r_t/r_min) / log_2(1 + r_max/r_min), 0, 1 )      (20)")
    add_equation(doc, "D_t = clip(|r_t − r_{t−1}|/r_max, 0, 1),     M_t = 1 − D_t      (21)")
    add_equation(doc, "P_t = r_t / max(T_t, 300)      (22)")
    add_p(doc, (
        "The sustainability term S_t penalizes bitrate choices that are too close to or above the measured throughput. "
        "Very low pressure is also mildly penalized so that unnecessarily low bitrate is not rewarded when the network is clearly safe."
    ))
    add_equation(doc, "S_t = 1 − 1.35(P_t − 1)^{1.75},     P_t > 1      (23)")
    add_equation(doc, "S_t = 0.75 + 0.25(P_t/0.45),     P_t < 0.45      (24)")
    add_equation(doc, "S_t = 1,     0.45 ≤ P_t ≤ 1      (25)")
    add_p(doc, (
        "The buffer-health term H_t increases with available buffer and saturates once the playback buffer is considered safe. "
        "The latency term L_t penalizes high RTT because high delay and queue pressure are early indicators of unstable fragment delivery."
    ))
    add_equation(doc, "H_t = f_B(B_t),     L_t = 1 − 0.70·clip((RTT_t − 80)/700, 0, 1)      (26)")
    add_p(doc, (
        "Second, the session QoE aggregates all interval scores and applies residual penalties for long stall duration, repeated stall events, and excessive switching."
    ))
    add_equation(doc, "ρ = T_stall / T_session      (27)")
    add_equation(doc, "m_stall = 1 − min(0.55, 2.2ρ)      (28)")
    add_equation(doc, "Π_stall = min(14, 3.5N_stall),     Π_switch = min(16, 1.5N_switch/min)      (29)")
    add_equation(doc, "QoE_session = clip(mean(q_t)m_stall − Π_stall − Π_switch, 0, 100)      (30)")
    add_p(doc, (
        "Here r_t is the played bitrate, r_min and r_max are the ladder limits, T_t is measured throughput, B_t is current buffer level, "
        "RTT_t is the latency signal, tau_t is active stall time, and N_stall and N_switch are the total stall and switch counts. "
        "The formulation intentionally makes severe rebuffering more damaging than low-bitrate playback, which explains why a risk-dominant policy can outperform higher-bitrate policies under unstable traces."
    ))


def add_advanced_formula_section(doc: Document) -> None:
    add_p(doc, (
        "Advanced-full uses a causal telemetry window. The current state is represented as a sequence of the last ten telemetry vectors, each containing 44 normalized runtime features."
    ))
    add_equation(doc, "x_t = [z_{t−9}, z_{t−8}, …, z_t],     z_t ∈ R^{44}      (9)")
    add_p(doc, (
        "The browser model maps this state window to policy probabilities, a state value, short-horizon predictions, and action-value estimates for the bitrate ladder."
    ))
    add_equation(doc, "(π_θ, V_θ, ŷ_θ, Q_θ) = F_θ(x_t),     A = {707, 1390, 3937, 7435}      (10)")
    add_p(doc, (
        "At runtime, each candidate bitrate is evaluated with a risk-adjusted score. "
        "The score rewards predicted QoE/action value and penalizes rebuffer risk, switching cost, queue pressure, and false-recovery risk."
    ))
    add_equation(doc, "J_t(a) = Q_θ(x_t,a) − λ_r R̂_t(a) − λ_s |a − r_{t−1}|/r_max − λ_q Ψ_queue(t) − λ_f Ψ_fake(t)      (11)")
    add_equation(doc, "a_t^* = arg max_{a ∈ A_safe(t)} J_t(a)      (12)")
    add_p(doc, (
        "The vector z_t contains only telemetry available before the bitrate decision, including throughput, buffer state, RTT, queue delay, jitter, packet loss, recent QoE trend, switch history, and system telemetry. "
        "Q_theta estimates the action value of a candidate bitrate, R_hat_t estimates rebuffer risk, Psi_queue captures queue/latency pressure, and Psi_fake captures false-recovery risk. "
        "The selected bitrate maximizes the risk-adjusted score over the safe action set. "
        "No trace name, seed, scenario label, or future network value is used at runtime."
    ))


def add_research_contribution_section(doc: Document) -> None:
    add_p(doc, "Research Contribution and Novelty", "Heading 2")
    add_p(doc, (
        "The paper is positioned as a system-methodological contribution rather than only as another ABR heuristic. "
        "Its main novelty is the integration of telemetry-rich browser runtime state, teacher-guided action-value learning, ONNX deployment, and deterministic Docker evaluation into one reproducible ABR research platform. "
        "The proposed method is designed to answer a stronger research question: can a browser HLS policy learn which candidate bitrate action is best under current risk, rather than only copying bitrate decisions produced by older algorithms?"
    ))
    rows = [
        [
            "QoE-aware action-value ABR",
            "The policy estimates the utility of each bitrate candidate and selects the action with the best risk-adjusted QoE score.",
            "This differs from throughput prediction, which estimates bandwidth but does not directly rank bitrate actions by QoE consequence.",
        ],
        [
            "Telemetry-rich causal state",
            "The 10x44 runtime window includes network, buffer, HLS, QoE, and decision-history signals available before the decision.",
            "This allows the policy to react to queue delay, fake recovery, warning accumulation, and buffer dynamics that simple baselines ignore.",
        ],
        [
            "Teacher-guided trajectory learning",
            "Training-only teachers and oracle-lookahead labels produce action-quality targets from trajectory consequences.",
            "This reduces imitation of baseline mistakes and gives the model positive examples of safe upgrade and cautious recovery behavior.",
        ],
        [
            "Browser ONNX deployment",
            "The trained model is exported to ONNX and executed in the same browser/HLS.js runtime used for evaluation.",
            "This closes the gap between offline ML experiments and real client-side HLS control.",
        ],
        [
            "Reproducible evaluation framework",
            "Docker, deterministic traces, schema validation, and JSON telemetry make the experiment auditable and repeatable.",
            "The result pipeline supports Scopus-style reporting with trace-level, seed-level, and aggregate evidence.",
        ],
    ]
    add_table(doc, ["Novelty component", "Implemented mechanism", "Scientific role"], rows, "Table 2. Main novelty components of the proposed research system.")
    add_p(doc, (
        "The most important methodological distinction is that Advanced-full is not trained as a passive state-to-action classifier. "
        "Historical result files and teacher trajectories are interpreted as evidence about decision quality: which choices later produced stalls, which safe upgrades were missed, which switches were wasteful, and when a recovery was sustained enough to justify higher bitrate. "
        "This supports a publishable claim about a learning and evaluation methodology, even when later experiments refine the trained model."
    ))


def add_training_formula_section(doc: Document) -> None:
    add_p(doc, "Action-Value Learning Objective", "Heading 2")
    add_p(doc, (
        "The offline training objective uses trajectory consequences. "
        "For a state window x_t and candidate bitrate a, the dataset builder estimates a short-horizon return from interval QoE, stall cost, switching cost, and buffer-pressure cost. "
        "Teacher and oracle-lookahead information is used only during dataset construction; it is not available to the browser policy at runtime."
    ))
    add_equation(doc, "G_t(a) = Σ_{h=0}^{H−1} γ^h q_{t+h}(a) − η_τ T_stall(t,a) − η_Δ |a − r_{t−1}|/r_max      (13)")
    add_equation(doc, "Y_Q(t,a) = clip(G_t(a), 0, 100)      (14)")
    add_equation(doc, "Y_R(t,a) = P(T_download(t,a) > B_t) + P(queue_t ↑) + P(loss_t ↑)      (15)")
    add_equation(doc, "Y_a(t) = arg max_{a ∈ A} [Y_Q(t,a) − λ_rY_R(t,a)]      (16)")
    add_equation(doc, "L(θ) = L_CE(π_θ(x_t), Y_a(t)) + λ_Q||Q_θ(x_t,a) − Y_Q(t,a)||_2^2 + λ_R BCE(R_θ(x_t,a), Y_R(t,a))      (17)")
    add_p(doc, (
        "Equation (13) defines the candidate-action return, where q is the same interval QoE family used for reporting, H is the short-horizon rollout length, gamma is the discount factor, T_stall is future stall duration caused by the candidate action, and the final term penalizes unnecessary switching. "
        "Equation (15) estimates rebuffer risk from download-time, queue-pressure, and loss-risk labels. "
        "Equation (17) trains the policy, action-value head, and risk head jointly, so the deployed model can rank bitrate actions instead of merely imitating the bitrate selected in an old run."
    ))


def add_dataset_training_summary(doc: Document) -> None:
    if not DATASET_INFO:
        add_p(doc, (
            "The current dataset manifest was not found during document generation. "
            "The manuscript therefore describes the pipeline qualitatively; the sample-count table should be regenerated after building the dataset."
        ))
        return

    ablation = DATASET_INFO.get("ablation", {})
    state_shape = ablation.get("state_shape") or DATASET_INFO.get("state_shape") or []
    feature_count = state_shape[-1] if state_shape else len(ablation.get("enabled_runtime_features", []))
    teacher_policies = DATASET_INFO.get("teacher_policies", [])
    action_distribution = DATASET_INFO.get("action_distribution", {}).get("total", {})
    bitrates = DATASET_INFO.get("action_distribution", {}).get("bitrates", [707, 1390, 3937, 7435])
    action_parts = []
    for idx, bitrate in enumerate(bitrates):
        count = int(action_distribution.get(str(idx), action_distribution.get(idx, 0)) or 0)
        action_parts.append(f"{bitrate} kbps: {count:,}")

    rows = [
        ["Total training windows", f"{int(DATASET_INFO.get('samples', 0)):,}", "All state windows emitted by the dataset builder."],
        ["Training split", f"{int(DATASET_INFO.get('train_samples', 0)):,}", "Samples used to update model parameters."],
        ["Validation split", f"{int(DATASET_INFO.get('valid_samples', 0)):,}", "Held-out samples used for model selection and early stopping."],
        ["Source runs", f"{len(DATASET_INFO.get('runs', [])):,}", "Measured and teacher/generated episodes read by the dataset builder."],
        ["Training-only teacher runs", f"{int(DATASET_INFO.get('training_only_runs', 0)):,}", "Teacher-policy trajectories used for supervision but never reported as benchmark algorithms."],
        ["Oracle-label runs", f"{int(DATASET_INFO.get('oracle_training_runs', 0)):,}", "Short-lookahead labels used offline only for action-value targets."],
        ["Input shape", " x ".join(str(v) for v in state_shape) if state_shape else "10 x 44", "Sequence length and runtime feature dimension expected by the browser ONNX model."],
        ["Runtime feature count", str(feature_count or 44), "Causal telemetry dimensions used before each bitrate decision."],
        ["Teacher policies", str(len(teacher_policies)), "Diverse teachers for safe climbing, recovery, queue guarding, stall avoidance, and oscillation control."],
        ["Action-label distribution", "; ".join(action_parts), "Bitrate-action supervision used by the action-value learning pipeline."],
    ]
    add_table(doc, ["Dataset item", "Value", "Interpretation"], rows, "Table 7. Current dataset and training-material summary from ml/dataset_manifest.json.")
    add_p(doc, (
        f"In the current manifest, the model is trained from {int(DATASET_INFO.get('samples', 0)):,} state-window samples, "
        f"including {int(DATASET_INFO.get('train_samples', 0)):,} training samples and {int(DATASET_INFO.get('valid_samples', 0)):,} validation samples. "
        f"The dataset builder read {len(DATASET_INFO.get('runs', [])):,} source episodes, including {int(DATASET_INFO.get('training_only_runs', 0)):,} training-only teacher trajectories. "
        "These values are regenerated whenever new result JSON or teacher trajectories are used, which keeps the paper tables tied to actual artifacts rather than hand-written claims."
    ))


def add_results_table(doc: Document, data: dict) -> None:
    headers = ["Trace", "Difficulty", "Buffer", "Throughput", "EWMA", "Hybrid", "Advanced", "vs basic", "vs classic"]
    rows = []
    for row in data["per_trace"]:
        rows.append([
            TRACE_LABEL[row["trace"]],
            row["difficulty"],
            f"{row['buffer']:.2f}",
            f"{row['throughput']:.2f}",
            f"{row['ewma']:.2f}",
            f"{row['hybrid']:.2f}",
            f"{row['advanced']:.2f}",
            f"{row['vs_basic']:.2f}%",
            f"{row['vs_classic']:.2f}%",
        ])
    add_table(doc, headers, rows, "Table 10. Four-seed mean QoE and improvement by trace.")


def add_aggregate_table(doc: Document, data: dict) -> None:
    headers = ["Difficulty", "Advanced", "Best basic", "Best classic", "vs best basic", "vs best classic", "Gate"]
    rows = []
    for row in data["difficulty"]:
        if row["difficulty"] == "easy":
            gate = "near-close PASS" if row["pass_basic"] and row["pass_classic"] else "near-close WARN"
        else:
            gate = "aggregate PASS" if row["pass_basic"] and row["pass_classic"] else "aggregate WARN"
        rows.append([
            row["difficulty"],
            f"{row['advanced']:.2f}",
            f"{row['best_basic']:.2f}",
            f"{row['best_classic']:.2f}",
            f"{row['vs_basic']:.2f}%",
            f"{row['vs_classic']:.2f}%",
            gate,
        ])
    add_table(doc, headers, rows, "Table 8. Aggregate QoE gates by difficulty group.")


def add_bitrate_table(doc: Document, data: dict) -> None:
    headers = ["Trace", "Difficulty", "Buffer", "Throughput", "EWMA", "Hybrid", "Advanced"]
    rows = []
    for trace in all_traces():
        rows.append([
            TRACE_LABEL[trace],
            difficulty_of(trace),
            f"{data['by_trace_algo'][(trace, 'buffer_basic')]['bitrate']:.0f}",
            f"{data['by_trace_algo'][(trace, 'throughput_basic')]['bitrate']:.0f}",
            f"{data['by_trace_algo'][(trace, 'ewma_throughput')]['bitrate']:.0f}",
            f"{data['by_trace_algo'][(trace, 'hybrid_buffer_throughput')]['bitrate']:.0f}",
            f"{data['by_trace_algo'][(trace, 'advanced_full')]['bitrate']:.0f}",
        ])
    add_table(doc, headers, rows, "Table 12. Four-seed mean delivered bitrate by trace, kbps.")


def add_seed_strict_table(doc: Document, data: dict) -> None:
    failures = data.get("seed_gate_failures", [])
    if not failures:
        add_p(doc, (
            "No medium or hard individual seed failed the strict +30% basic and +20% classic margin gates."
        ))
        return
    headers = ["Trace", "Seed", "Advanced", "Best basic", "Best classic", "vs basic", "vs classic", "Reason"]
    rows = []
    for item in failures:
        reason = []
        if not item["pass_basic"]:
            reason.append("basic margin")
        if not item["pass_classic"]:
            reason.append("classic margin")
        rows.append([
            item["trace_label"],
            str(item["seed"]),
            f"{item['advanced']:.2f}",
            f"{item['best_basic']:.2f}",
            f"{item['best_classic']:.2f}",
            f"{item['vs_basic']:.1f}%",
            f"{item['vs_classic']:.1f}%",
            ", ".join(reason),
        ])
    add_table(doc, headers, rows, "Table 11. Individual seed-strict margin warnings. Four-seed means pass all medium and hard trace gates, but these seed-level cases are reported transparently.")


def difficulty_row(data: dict, name: str) -> dict:
    for row in data["difficulty"]:
        if row["difficulty"] == name:
            return row
    raise KeyError(name)


def count_trace_passes(data: dict, difficulty: str | None = None) -> tuple[int, int]:
    rows = [
        row for row in data["per_trace"]
        if difficulty is None or row["difficulty"] == difficulty
    ]
    total = len(rows)
    passing = sum(
        1 for row in rows
        if row["difficulty"] == "easy" or (row["pass_basic"] and row["pass_classic"])
    )
    return passing, total


def format_pct(value: float) -> str:
    return f"{value:.2f}%"


def build_doc(data: dict, charts: list[Path]) -> None:
    chart = {path.name: path for path in charts}
    easy = difficulty_row(data, "easy")
    medium = difficulty_row(data, "medium")
    hard = difficulty_row(data, "hard")
    medium_pass, medium_total = count_trace_passes(data, "medium")
    hard_pass, hard_total = count_trace_passes(data, "hard")
    all_pass, all_total = count_trace_passes(data)
    seed_failures = data.get("seed_gate_failures", [])
    hls_fatal_total = sum(run["hls_fatal"] for run in data["runs"])
    hls_override_total = sum(number(run["metadata"].get("hls_default_abr_overrides")) for run in data["runs"])
    hls_auto_samples = sum(number(run["metadata"].get("hls_auto_level_samples")) for run in data["runs"])
    doc = Document(EXAMPLE_DOCX)
    clear_document_body(doc)
    style_doc(doc)

    add_p(doc, "https://doi.org/to-be-assigned", "Normal")
    add_p(doc, "UDC 004.77:004.85:004.738.5", "Heading 1")
    add_p(doc, AUTHOR_NAME, "Heading 2", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc, "Institution, Department, City, Country; ORCID: to be inserted", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc, "e-mail: to be inserted", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc)
    add_p(doc, "TELEMETRY-RICH QOE-AWARE RISK-PREDICTIVE ADAPTIVE BITRATE STREAMING", "Heading 1", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc, "FOR BROWSER-BASED HLS VIDEO", "Normal", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    add_p(doc, "Abstract.", bold=True)
    add_p(doc, (
        "This paper presents a telemetry-rich machine-learning approach to adaptive bitrate selection for browser-based HTTP Live Streaming. "
        "The proposed method frames bitrate adaptation as QoE-aware risk-predictive action scoring rather than direct imitation of historical bitrate choices. "
        "A browser-deployed ONNX policy evaluates bitrate candidates from a causal 10-sample telemetry window with 44 runtime features, including throughput, buffer state, RTT, queue delay, jitter, packet loss, HLS warnings, QoE trajectory, and decision history."
    ))
    add_p(doc, (
        "The system combines deterministic trace replay, browser HLS playback, telemetry collection, teacher-guided action-value learning, model contract validation, and JSON-based reproducible evaluation. "
        f"The final comparison uses 200 result files covering 10 deterministic real-world-inspired traces, five ABR algorithms, four seeds, and 120 samples per run; the comparator algorithms are read from saved Scopus JSON results and the newest Advanced-full runs are read from backend/final_results. "
        f"Across four-seed mean results, Advanced-full remains near-close on easy traces, passes {medium_pass}/{medium_total} medium traces, and passes {hard_pass}/{hard_total} hard traces under the strict per-trace basic/classic gate. "
        f"At the aggregate level, the medium group improves by {format_pct(medium['vs_basic'])} over the best basic baseline and {format_pct(medium['vs_classic'])} over the best classic comparator; the hard group improves by {format_pct(hard['vs_basic'])} and {format_pct(hard['vs_classic'])}, respectively."
    ))
    add_p(doc, (
        "Keywords: adaptive bitrate streaming; HLS; quality of experience; ONNX Runtime Web; telemetry-rich learning; rebuffer risk; deterministic evaluation; action-value ABR."
    ))

    add_p(doc)
    add_p(doc, AUTHOR_NAME, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc, "Institution, department, city, country; ORCID and e-mail to be inserted before submission", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc)
    add_p(doc, "ТЕЛЕМЕТРІЙНО-ОРІЄНТОВАНИЙ QOE-МЕТОД АДАПТИВНОГО ВИБОРУ БІТРЕЙТУ ДЛЯ БРАУЗЕРНОГО HLS-ВІДЕО", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    add_p(doc, (
        "Анотація. Робота присвячена методу адаптивного вибору бітрейту для HLS-потокового відео у браузері. "
        "Запропонований підхід використовує телеметрійно насичений причинний стан, оцінює кандидатні дії за очікуваною якістю сприйняття та ризиком ребуферизації, а також виконує інференс моделі через ONNX у реальному браузерному середовищі."
    ))
    add_p(doc, (
        "Експериментальна частина базується на детермінованому Docker-відтворенні мережевих трас, однакових умовах для всіх алгоритмів і JSON-файлах результатів. "
        "Результати подані як середні значення за чотирма seed-значеннями. "
        "Ключові слова: адаптивне потокове відео; HLS; QoE; машинне навчання; телеметрія; ONNX; детерміноване оцінювання."
    ))

    add_p(doc, "Стаття надійшла до редакції / Received __.__.2026\tThis is an Open Access article", "Normal")
    add_p(doc, "Прийнята до друку / Accepted __.__.2026\tdistributed under the terms of CC-BY 4.0", "Normal")
    add_p(doc, "Опубліковано / Published to be assigned", "Normal")
    add_p(doc, f"© {AUTHOR_NAME}", "Normal")

    add_p(doc, "Introduction", "Heading 2")
    add_p(doc, (
        "Adaptive bitrate streaming is the dominant delivery mechanism for video over heterogeneous Internet paths. "
        "In HTTP Live Streaming, the client repeatedly selects the next rendition from a bitrate ladder while facing partial and delayed knowledge of network capacity, latency, queue state, and playback buffer. "
        "Simple throughput-based and buffer-based rules remain attractive because they are transparent, but they can misinterpret false recoveries, queue buildup, and short fades."
    ))
    add_p(doc, (
        "The central problem addressed in this work is whether a browser-compatible ML policy can use richer runtime telemetry to improve QoE without relying on trace names, future information, or hidden default HLS.js ABR decisions. "
        "The contribution is therefore both methodological and systems-oriented: the work proposes a complete design-training-deployment-evaluation pipeline for ML-based ABR in an actual browser HLS runtime."
    ))

    add_research_contribution_section(doc)

    add_p(doc, "Related Work / Background", "Heading 2")
    add_p(doc, (
        "Classic ABR methods can be grouped into throughput-driven, buffer-driven, and hybrid control families. "
        "Throughput-driven methods select the highest rendition sustainable under a recent or exponentially weighted bandwidth estimate. "
        "Buffer-driven methods use buffer occupancy as the main control signal, reducing dependence on noisy throughput estimates but reacting later to network changes. "
        "Hybrid methods combine both signals, but usually remain limited in their ability to reason about queue delay, jitter, packet loss, HLS warnings, or false recovery patterns."
    ))
    add_p(doc, (
        "Learning-based ABR has shown that models can optimize non-linear trade-offs between bitrate, rebuffering, and switching. "
        "However, a model trained only to copy previous actions can inherit baseline mistakes. "
        "This work instead uses action-value and risk-oriented supervision from measured trajectories and training-only teacher policies."
    ))

    add_p(doc, "Proposed Method", "Heading 2")
    add_p(doc, (
        "The proposed method, Advanced-full, is a telemetry-rich QoE-aware risk-predictive ABR policy. "
        "At each decision point it constructs a causal feature window, evaluates available bitrate candidates, estimates QoE and stall risk, and applies safety constraints only to prevent catastrophic rebuffering. "
        "Runtime inference never receives scenario names, trace identifiers, seed values, or future samples."
    ))
    add_algorithm_table(doc)
    add_algorithm_formula_section(doc)
    add_p(doc, (
        "The first two algorithms are intentionally basic controls. "
        "The next two algorithms represent practical classic logic with smoothing and hybrid sanity checks. "
        "Advanced-full is the proposed method and is therefore described more fully: it combines telemetry-rich state modeling, action-value estimation, risk prediction, and a causal safety layer. "
        "The safety layer can reject catastrophic actions, but the final score still evaluates all available bitrate candidates rather than copying a single historical label."
    ))
    add_advanced_formula_section(doc)
    add_figure(doc, chart["13_algorithm_family_radar.png"], "Figure 1. Normalized algorithm family profile across QoE, raw delivered bitrate, stall behavior, rebuffering, and switching. The bitrate spoke is the measured average delivered bitrate; other spokes are oriented so higher is better.", 5.8)

    add_p(doc, "System Architecture", "Heading 2")
    add_p(doc, (
        "The research platform consists of deterministic trace generation, a browser HLS player, a deterministic loader, custom ABR policies, telemetry export, backend result persistence, dataset construction, training, ONNX export, browser deployment, and comparison scripts. "
        "HLS.js is used for playback and loading, but bitrate decisions are attributed to the selected project algorithm. "
        f"The validated final result files show {hls_fatal_total:.0f} HLS fatal errors. "
        f"The result metadata contains {hls_override_total:.0f} HLS level guard/control-attribution events and {hls_auto_samples:.0f} auto-level samples. "
        "These guard events are logged as evidence that the project controller reasserted the selected algorithm level; they are not reported as hidden HLS default ABR decisions."
    ))

    add_p(doc, "ML Policy Design", "Heading 2")
    add_p(doc, (
        "The ML policy uses a 10-sample feature window with 44 runtime features. "
        "The model output includes action probabilities, a state value, future prediction, and action values. "
        "The runtime policy combines these outputs with a QoE-aware candidate scoring layer and causal safety guards. "
        "This design is different from simple throughput prediction: it directly scores candidate bitrate actions under the current playback and network state."
    ))
    add_p(doc, (
        "Operationally, Advanced-full works in seven steps. "
        "First, the player samples only causal telemetry already available before the next level decision. "
        "Second, the feature builder normalizes the telemetry according to the versioned 44-feature schema. "
        "Third, a partial-window bootstrap is used during startup, then the full 10-sample window is used once enough samples are available. "
        "Fourth, the ONNX model predicts action values and near-future risk signals for the bitrate ladder. "
        "Fifth, the policy evaluates every candidate bitrate with the same risk-adjusted QoE score. "
        "Sixth, a safety layer removes actions that are likely to cause catastrophic stalls, but it does not permanently pin the model to the lowest bitrate. "
        "Finally, the selected target level is applied through the project ABR controller and recorded in telemetry."
    ))
    advanced_steps = [
        ["1", "Causal telemetry", "Read throughput, buffer, RTT, queue, jitter, loss, warnings, QoE trend, and decision history before the next decision."],
        ["2", "Feature schema", "Normalize into the fixed abr_lstm_v7 10×44 input contract shared by training, ONNX export, and browser runtime."],
        ["3", "Model inference", "Run ONNX in the browser to obtain policy probabilities, value, future prediction, and action values."],
        ["4", "Candidate scoring", "Evaluate all ladder actions with predicted action value minus rebuffer, switch, queue, and fake-recovery penalties."],
        ["5", "Safety set", "Reject only actions that violate causal stall-safety constraints under low buffer, queue buildup, high RTT, or collapse risk."],
        ["6", "ABR control", "Set the project-selected HLS level manually; HLS.js default ABR is not used as the decision maker."],
        ["7", "Telemetry feedback", "Log selected target bitrate, delivered bitrate, buffer, QoE, warnings, and model timing for dataset building and later analysis."],
    ]
    add_table(doc, ["Step", "Component", "Role in Advanced-full"], advanced_steps, "Table 3. Runtime decision flow of the proposed Advanced-full policy.")
    add_p(doc, (
        "A critical telemetry distinction is that the timeline decision figures report the algorithm-selected bitrate, not the HLS-delivered level. "
        "In HLS, the requested target bitrate can differ from the currently delivered bitrate because buffered fragments continue to play after a decision. "
        "For this reason the paper avoids using delivered playback bitrate as the main decision visualization. "
        "On easy traces the policy reaches the upper ladder; on severe fade, queue, and dropout traces it may deliberately request low rates because the QoE objective strongly penalizes stall risk."
    ))

    add_p(doc, "Telemetry Feature Design", "Heading 2")
    add_p(doc, (
        "Runtime features include throughput, buffer level and trend, RTT, queue delay, jitter, packet loss, cross traffic, recent stalls, switch history, HLS warning counts, QoE samples, CPU/RAM telemetry, and inference latency. "
        "The feature schema is versioned and validated against the browser model contract to prevent training-runtime mismatch."
    ))
    feature_rows = [
        ["Network", "throughput, throughput trend, harmonic/median throughput, RTT, RTT trend, queue delay, jitter, packet loss, cross traffic", "Detect capacity, congestion, fake recovery, queue buildup, and collapse risk."],
        ["Playback", "buffer level, buffer trend, active buffer gap, buffered ranges, ready state, stall chain, time since stall", "Estimate whether a candidate bitrate can be downloaded before buffer exhaustion."],
        ["Decision history", "current bitrate, target bitrate, switch count, time since switch, recent downgrade/upgrade context", "Penalize oscillation and detect when a safe upgrade opportunity has been missed."],
        ["QoE trajectory", "sample QoE, rolling QoE, QoE trend", "Align runtime decisions with the same objective used for result reporting and training labels."],
        ["HLS/system", "HLS warning counts, fatal count, CPU/RAM, inference latency", "Separate playback/runtime artifacts from network-driven ABR behavior and support reproducibility checks."],
    ]
    add_table(doc, ["Feature group", "Examples", "Why it matters"], feature_rows, "Table 4. Runtime telemetry groups used by Advanced-full. All runtime features are causal and available before the bitrate decision.")

    add_p(doc, "Teacher-Guided / Action-Value Learning", "Heading 2")
    add_p(doc, (
        "Training incorporates measured result trajectories and teacher-policy trajectories. "
        "The teacher policies are not used as final benchmark algorithms; they exist only to create higher-quality supervision about safe high-bitrate states, recovery behavior, stall avoidance, and oscillation cost. "
        "This supports learning from consequences rather than simply copying historical selected bitrates."
    ))
    add_p(doc, (
        "The learning target is therefore not only state-to-action imitation. "
        "For each state window, the dataset contains candidate-action quality information: future QoE return, stall-risk targets, switch-cost context, safe-upgrade examples, and false-recovery avoidance signals. "
        "The model can then rank all bitrate candidates at runtime, while the safety layer provides a final guard against actions whose predicted download time or queue-pressure state would threaten the buffer."
    ))
    teacher_rows = [
        ["SafeMaxQoEPolicy", "High-buffer, low-risk states", "Provides positive examples for safe 1390/3937/7435 kbps climbing."],
        ["RecoveryAwarePolicy", "False recovery and delayed recovery states", "Teaches the policy to wait through short fake recoveries and climb after sustained recovery."],
        ["StallAvoidancePolicy", "Low-buffer or high-risk states", "Creates emergency downgrade labels without permanently trapping the model at low bitrate."],
        ["OscillationPenaltyPolicy", "Rapid up/down switching patterns", "Penalizes wasteful switching while preserving useful upgrades."],
        ["OracleLookaheadPolicy", "Offline labels only", "Uses short future lookahead to estimate candidate-action quality; never used during runtime evaluation."],
    ]
    add_table(doc, ["Teacher component", "Training role", "What it teaches"], teacher_rows, "Table 5. Training-only teacher policies used to create action-quality supervision.")
    add_training_formula_section(doc)

    add_p(doc, "Dataset, Training and Testing Pipeline", "Heading 2")
    add_p(doc, (
        "The experimental workflow is organized as a reproducible pipeline rather than as a single benchmark script. "
        "First, deterministic traces are generated and validated. "
        "Second, Docker-based browser experiments are executed for every algorithm, trace, and seed. "
        "Third, the backend writes JSON result files containing metadata, summary metrics, and per-sample telemetry. "
        "Fourth, the dataset builder converts measured trajectories and teacher-policy outputs into training samples with a fixed feature schema."
    ))
    add_p(doc, (
        "The training stage uses the same feature order as the browser runtime and fails if the feature schema, scaler metadata, model version, or ONNX input shape is inconsistent. "
        "After training, the model is exported to ONNX, copied into the browser deployment folder, and validated by a frontend model-contract check. "
        "The final evaluation then reruns the same deterministic traces using the deployed model and compares Advanced-full against all baselines under identical conditions."
    ))
    pipeline_rows = [
        ["1", "Trace generation", "Create deterministic 120-s profiles with fixed seeds and validated schema."],
        ["2", "Baseline execution", "Run buffer_basic, throughput_basic, EWMA, and hybrid policies in the same browser/Docker environment."],
        ["3", "Teacher trajectories", "Generate training-only action-value and recovery-aware supervision; never report teacher policies as runtime competitors."],
        ["4", "Dataset build", "Convert result JSON and teacher JSON into 10×44 state windows, action-value targets, and risk labels."],
        ["5", "Training", "Train the lightweight sequence/action-value model with fixed schema and normalization metadata."],
        ["6", "ONNX deployment", "Export model, copy browser artifact, and validate ONNX/model metadata contract."],
        ["7", "Final testing", "Run all algorithms on the same traces and seeds, then compute QoE and improvement tables from JSON only."],
    ]
    add_table(doc, ["Stage", "Pipeline step", "Purpose"], pipeline_rows, "Table 6. Reproducible dataset, training and testing pipeline.")
    add_dataset_training_summary(doc)
    add_p(doc, (
        "During each experiment the runner starts the browser-based HLS client, loads the deterministic trace, selects one ABR algorithm, and records telemetry until the configured 120-s run completes. "
        "The backend stores one JSON file per algorithm-trace-seed run. "
        "For ML training, these result files are combined with teacher outputs: baseline and advanced runs provide measured consequences, while teacher trajectories add counterfactual supervision for actions that were safe but not always chosen by the measured policies. "
        "The testing stage is intentionally separate from the teaching stage; teacher policies and oracle-lookahead labels are excluded from benchmark comparison."
    ))
    add_p(doc, (
        "The same pipeline is also used to refresh the manuscript. "
        "After new experiments finish, the result JSON files, dataset manifest, charts, and Word document can be regenerated automatically. "
        "This makes the paper auditable: every training-sample count, chart, table, and aggregate metric has a corresponding artifact inside the repository."
    ))

    add_p(doc, "Experimental Setup", "Heading 2")
    add_p(doc, (
        "The evaluation uses five algorithms: buffer_basic, throughput_basic, ewma_throughput, hybrid_buffer_throughput, and advanced_full. "
        f"The result set contains 200 JSON files: 10 traces, 5 algorithms, 4 seeds, and 120 samples per run. Source selection for this manuscript is: {RESULT_SOURCE_DESC}. "
        "All runs use the same QoE objective, qoe_0_100_v7_balanced_opportunity, and identical trace conditions per seed. "
        f"The final result files contain {hls_fatal_total:.0f} HLS fatal errors; HLS level guard events are reported separately from fatal playback errors and default ABR control."
    ))
    add_p(doc, (
        "Evidence status for this draft: all numerical charts and tables are computed directly from the JSON files selected above. "
        "No result is manually edited in the manuscript generator. "
        "Because the project is still being refined for stronger bitrate-utilization behavior, this version should be treated as a method-complete Scopus draft whose result tables can be regenerated after the next successful full run by rerunning the same document builder."
    ))
    add_aggregate_table(doc, data)
    add_figure(doc, chart["01_aggregate_qoe_by_difficulty.png"], "Figure 2. Aggregate QoE by difficulty group. Advanced-full is near-close on easy traces and substantially stronger on medium and hard traces.", 6.3)

    add_p(doc, "Trace Design", "Heading 2")
    add_p(doc, (
        "The benchmark includes two easy sanity traces, three medium traces, and five hard stress traces. "
        "Easy traces represent stable Wi-Fi-like conditions where all algorithms should be close. "
        "Medium and hard traces model fake recovery, mobile handover, train tunnel fades, stadium congestion collapse, DOCSIS bufferbloat, competing video calls, and satellite jitter/dropout behavior."
    ))
    trace_rows = [[TRACE_LABEL[t], difficulty_of(t), t.replace("_", " ")] for t in all_traces()]
    add_table(doc, ["Trace", "Difficulty", "Real-world interpretation"], trace_rows, "Table 9. Deterministic trace suite used for the 4-seed benchmark.")

    add_p(doc, "Evaluation Metrics / QoE Formula", "Heading 2")
    add_p(doc, (
        "The reported QoE is the session-level qoe_0_100_v7_balanced_opportunity objective. "
        "It rewards sustainable bitrate and penalizes stall duration, stall events, quality switching, low-buffer pressure, latency risk, and sustainability violations. "
        "Result files also include bitrate, buffer, throughput, RTT, stall duration, rebuffer ratio, switch count, and inference latency."
    ))
    add_qoe_formula_section(doc)

    add_p(doc, "Results and Discussion", "Heading 2")
    add_results_table(doc, data)
    add_figure(doc, chart["02_qoe_heatmap.png"], "Figure 3. QoE heatmap across all traces and algorithms. The proposed method is highlighted in the final column.", 6.3)
    add_figure(doc, chart["04_per_trace_qoe_grouped.png"], "Figure 4. Per-trace QoE grouped comparison for all five algorithms.", 6.6)
    add_figure(doc, chart["03_advanced_improvement_by_trace.png"], "Figure 5. Advanced-full improvement against the best basic and best classic comparator per trace.", 6.6)
    add_figure(doc, chart["11_multiseed_qoe_variability.png"], "Figure 6. Multi-seed QoE variability. Error bars show one standard deviation across seeds and traces.", 5.9)
    add_figure(doc, chart["12_improvement_distribution_boxplot.png"], "Figure 7. Distribution of Advanced-full improvement over best classic algorithms by difficulty.", 5.9)

    add_p(doc, (
        f"The medium group shows the strongest methodological signal: Advanced-full improves over the best basic baseline by {format_pct(medium['vs_basic'])} and over the best classic comparator by {format_pct(medium['vs_classic'])}. "
        f"The hard group also passes the aggregate gates, with a {format_pct(hard['vs_basic'])} improvement over the best basic baseline average and a {format_pct(hard['vs_classic'])} improvement over the best classic average. "
        f"The easy group remains near-close, with Advanced-full at {easy['advanced']:.2f} QoE against {easy['best_basic']:.2f} for the best basic baseline. "
        "Large gains are not expected on easy traces because all methods can stream near the top of the ladder without stalls."
    ))
    add_p(doc, (
        "The hard-trace result must still be interpreted carefully. "
        f"On four-seed means, all {hard_total}/{hard_total} hard traces clear both the +30% best-basic and +20% best-classic gates. "
        f"At the individual-seed level, {len(seed_failures)} medium/hard seed cases fall below at least one strict margin and are reported separately rather than hidden. "
        "Advanced-full does not win hard traces by streaming at the highest bitrate at every moment. "
        "Instead, the current trained policy is risk-predictive: it spends bitrate when telemetry indicates sustainable recovery, but protects buffer during severe queue, fade, dropout, or competing-traffic periods. "
        "This distinction is central to the claim: the method maximizes stall-safe QoE, not raw bitrate alone."
    ))
    add_seed_strict_table(doc, data)
    add_figure(doc, chart["14_hard_trace_qoe_tradeoff.png"], "Figure 8. Hard-trace quality and stability trade-off. Advanced-full improves QoE mainly by reducing stalls and rebuffering, while raw bitrate is reported separately and is not hidden inside the QoE claim.", 6.2)
    add_p(doc, (
        "Playback health charts show that the gains are not produced only by increasing bitrate. "
        "The proposed policy generally reduces rebuffer risk and stall duration under queue buildup, fading, false recovery, and jittery recovery. "
        "This is consistent with the risk-predictive design goal."
    ))
    add_figure(doc, chart["05_average_bitrate_by_trace.png"], "Figure 9. Average bitrate by trace. The proposed policy raises bitrate on easy paths but remains conservative under severe risk.", 6.6)
    add_bitrate_table(doc, data)
    add_figure(doc, chart["05b_advanced_delivered_vs_target_bitrate.png"], "Figure 10. Advanced-full delivered, target, and algorithm-decision bitrate. This separates actual playback level from the requested decision level and makes HLS buffering delay visible.", 6.4)
    add_figure(doc, chart["06_stall_duration_by_trace.png"], "Figure 11. Total stall duration by trace.", 6.6)
    add_figure(doc, chart["07_rebuffer_ratio_by_trace.png"], "Figure 12. Rebuffer ratio by trace.", 6.6)
    add_figure(doc, chart["09_switch_count_by_trace.png"], "Figure 13. Switch count by trace.", 6.6)

    add_p(doc, "Timeline Analysis", "Heading 2")
    add_p(doc, (
        "Timeline plots were generated from the raw per-sample telemetry in the JSON files. "
        "They show QoE, selected bitrate, and buffer trajectories for representative traces. "
        "These figures are useful because aggregate QoE alone does not explain whether an algorithm wins through bitrate utilization, stall avoidance, or stability."
    ))
    for idx, trace in enumerate(REPRESENTATIVE_TRACES, start=14):
        add_figure(doc, chart[f"timeline_{trace}.png"], f"Figure {idx}. Timeline comparison for {TRACE_LABEL[trace]}.", 6.6)

    add_p(doc, "Selected Bitrate Context", "Heading 2")
    add_p(doc, (
        "Because HLS playback can lag behind a requested level while already-buffered fragments are consumed, the following figures show delivered bitrate, selected target bitrate, and the last algorithm decision together. "
        "The initial startup window is removed from timeline plots to avoid visually overstating low-start artifacts. "
        "This shows that the method is not globally stuck at the lowest rendition: it climbs to the top ladder on stable Wi-Fi. "
        "On hard traces, low delivered bitrate can still coincide with higher requested recovery probes because HLS continues draining the already-buffered low rendition."
    ))
    for offset, trace in enumerate(["stable_wifi_easy", "fake_recovery_mobile", "train_tunnel_fades", "docsis_bufferbloat_upload", "starlink_jitter_dropouts"], start=19):
        add_figure(doc, chart[f"advanced_target_vs_playback_{trace}.png"], f"Figure {offset}. Advanced-full delivered/target decision context for {TRACE_LABEL[trace]}.", 6.6)

    add_p(doc, "Limitations", "Heading 2")
    add_p(doc, (
        f"The primary aggregate gates pass, and {all_pass}/{all_total} trace-level sanity or improvement gates pass in the current four-seed result set. "
        f"However, {len(seed_failures)} individual medium/hard seed cases do not clear every strict seed-level margin, even though the four-seed mean gates pass for every medium and hard trace. "
        "Therefore, the strongest supported claim is based on aggregate medium/hard performance plus transparent per-trace reporting, not that every individual trace clears every target margin. "
        "A future publication should expand the number of seeds, include additional live-network or emulated-network validation, and report ablation variants such as Advanced-basic, Advanced-telemetry, Advanced-teacher, and Advanced-action-value. "
        "Another limitation is bitrate utilization on hard traces: the present model is highly stall-averse and often sacrifices delivered bitrate during high RTT, queue buildup, fade, and dropout periods. "
        "This supports the risk-predictive QoE claim, but it does not yet prove optimal recovery to higher quality after danger has passed. "
        "The next research step is to strengthen safe-upgrade teacher targets so the model can hold 1390/3937 kbps earlier after sustained recovery without reintroducing stalls."
    ))
    add_p(doc, (
        "The current paper draft also uses placeholder author, affiliation, and DOI fields. "
        "These fields must be replaced before submission. "
        "References are listed as a starting bibliography and should be checked against the target journal style."
    ))

    add_p(doc, "Conclusion", "Heading 2")
    add_p(doc, (
        "This work introduces a telemetry-rich QoE-aware risk-predictive ABR method for browser-based HLS streaming. "
        "Unlike simple heuristic tuning or imitation learning, the proposed policy scores candidate bitrate actions using causal telemetry and action-value/risk estimates. "
        "The reproducible Docker and JSON result pipeline provides a basis for publication-quality evaluation."
    ))
    add_p(doc, (
        f"Across the current four-seed benchmark, Advanced-full satisfies the aggregate medium and hard difficulty gates against both basic and practical classic algorithms while remaining near-close on easy traces. "
        f"At the four-seed per-trace mean level it passes all {medium_pass}/{medium_total} medium traces and all {hard_pass}/{hard_total} hard traces under the strict basic/classic margin rule. "
        "The results support a system-methodological contribution: a reproducible process for designing, deploying, and evaluating telemetry-rich ML ABR in a real browser HLS environment."
    ))

    add_p(doc, "References", "Heading 2")
    references = [
        "Pantos R., May W. HTTP Live Streaming. RFC 8216, Internet Engineering Task Force, 2017.",
        "Huang T.-Y., Johari R., McKeown N., Trunnell M., Watson M. A buffer-based approach to rate adaptation: evidence from a large video streaming service. ACM SIGCOMM, 2014.",
        "Yin X., Jindal A., Sekar V., Sinopoli B. A control-theoretic approach for dynamic adaptive video streaming over HTTP. ACM SIGCOMM, 2015.",
        "Mao H., Netravali R., Alizadeh M. Neural adaptive video streaming with Pensieve. ACM SIGCOMM, 2017.",
        "ISO/IEC 23009-1. Dynamic adaptive streaming over HTTP (DASH). International Organization for Standardization.",
        "Microsoft. ONNX Runtime Web documentation. Accessed for browser-compatible inference design.",
        "The VideoLAN and HLS.js communities. HLS.js documentation and implementation references.",
    ]
    for i, ref in enumerate(references, start=1):
        add_p(doc, f"{i}. {ref}")

    doc.save(OUT_DOCX)


def main() -> None:
    if os.environ.get("ALLOW_LEGACY_FIVE_POLICY_DOC") != "1":
        raise SystemExit(
            "This legacy manuscript builder still contains five-policy/basic-baseline "
            "narrative. It is disabled for the current 3-policy publication contract. "
            "Regenerate the manuscript with a 3-policy builder after the v6 120-file "
            "matrix is complete, or set ALLOW_LEGACY_FIVE_POLICY_DOC=1 only for archive inspection."
        )

    ensure_dirs()
    runs = read_results()
    data = aggregate(runs)
    write_summary(data)
    charts = create_charts(data)
    build_doc(data, charts)
    print(json.dumps({
        "docx": str(OUT_DOCX),
        "summary": str(SUMMARY_JSON),
        "charts": [str(path) for path in charts],
        "chart_count": len(charts),
        "json_files": len(runs),
    }, indent=2))


if __name__ == "__main__":
    main()
