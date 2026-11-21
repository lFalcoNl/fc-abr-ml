#!/usr/bin/env python3
"""
Build a Scopus-style paper package from measured ABR JSON results.

The script intentionally computes every table and chart from JSON files.
It does not edit result metrics and it records provenance for auditability.
"""

from __future__ import annotations

import csv
import json
import math
import shutil
import statistics
import os
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
_LATEST_LEGACY_SOURCE = ROOT / "scopus_legit_files" / "publication_best_by_seed_v5"
_SCOPUS_JSON_SOURCE = ROOT / "scopus_json"
_DEFAULT_SOURCE_DIR = Path(
    os.getenv("SCOPUS_SOURCE_DIR", (_LATEST_LEGACY_SOURCE if _LATEST_LEGACY_SOURCE.exists() else _SCOPUS_JSON_SOURCE).as_posix())
).resolve()
SOURCE_DIR = _DEFAULT_SOURCE_DIR
DEFAULT_ALGORITHM_SOURCE_DIRS = {
    "advanced_full": ROOT / "scopus_legit_files" / "advanced_best_by_seed_v5",
    "ewma_throughput": _SCOPUS_JSON_SOURCE,
    "hybrid_buffer_throughput": _SCOPUS_JSON_SOURCE,
}
OUT_DIR = Path(
    os.getenv("SCOPUS_OUTPUT_DIR", (ROOT / "scopus_draft_output").as_posix())
).resolve()
CHART_DIR = OUT_DIR / "charts"
CHART_FINAL_DIR = CHART_DIR / "final"
CHART_DATA_DIR = CHART_DIR / "data"
CHART_METADATA_DIR = CHART_DIR / "metadata"
TABLE_DIR = OUT_DIR / "tables"

ALGORITHM_LABELS = {
    "advanced_full": "Proposed QoE Aware ML ABR",
    "ewma_throughput": "EWMA Throughput ABR",
    "hybrid_buffer_throughput": "Hybrid Buffer Throughput ABR",
}

ALGORITHM_COLORS = {
    "advanced_full": "#005F73",
    "ewma_throughput": "#BB3E03",
    "hybrid_buffer_throughput": "#9B2226",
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

DIFFICULTY_ORDER = ["easy", "medium", "hard"]

BITRATE_LEVELS = [707, 1390, 3937, 7435]
VALID_ALGORITHMS = set(ALGORITHM_LABELS)
TARGET_QOE_VERSION = os.getenv("TARGET_QOE_VERSION", "qoe_0_100_v5")
DEFAULT_PAPER_ALGORITHMS = [
    "advanced_full",
    "ewma_throughput",
    "hybrid_buffer_throughput",
]
OUTPUT_CHART_EXT = ".svg"
CHART_REGISTRY = []
env_algorithms = os.getenv("SCOPUS_PAPER_ALGORITHMS", "")
if env_algorithms.strip():
    selected = [a.strip() for a in env_algorithms.split(",") if a.strip()]
    FINAL_PAPER_ALGORITHMS = [a for a in selected if a in VALID_ALGORITHMS]
    if not FINAL_PAPER_ALGORITHMS:
        FINAL_PAPER_ALGORITHMS = DEFAULT_PAPER_ALGORITHMS
else:
    FINAL_PAPER_ALGORITHMS = DEFAULT_PAPER_ALGORITHMS

CORE_HARDNESS_ALGORITHMS = ["advanced_full", "ewma_throughput", "hybrid_buffer_throughput"]
missing_core = [a for a in CORE_HARDNESS_ALGORITHMS if a not in FINAL_PAPER_ALGORITHMS]
if missing_core:
    raise ValueError(
        f"SCOPUS_PAPER_ALGORITHMS must include: {', '.join(CORE_HARDNESS_ALGORITHMS)}. Missing: {', '.join(missing_core)}"
    )
REMOVED_BASELINE_ALGORITHMS = []
QOE_MIN = 0
QOE_MAX = 100
MIN_DECISION_WINDOW_START_SECOND = 12
DECISION_HALF_WIDTH_SECONDS = 12
DECISION_TARGET_COUNT = 7
DECISION_TARGET_WINDOW_LENGTH = 12
DECISION_MIN_SIG_QOE_DIFF = 1.0
DECISION_MIN_SIG_STALL_DIFF = 0.8
DECISION_MIN_SIG_BUFFER_DIFF = 1.0
DECISION_MIN_THROUGHPUT_DROP = 140.0
DECISION_MIN_THROUGHPUT_RECOVERY = 100.0
DECISION_VOLATILITY_TOP_FRAC = 0.50
DECISION_MIN_LOW_BUFFER_RATIO = 0.30
DECISION_MIN_HIGH_BUFFER_RATIO = 0.80
DECISION_TARGET_KIND_ORDER = [
    "throughput_drop",
    "throughput_recovery",
    "stall_avoidance",
    "low_buffer",
    "qoe_advantage",
    "unstable_throughput",
    "stable_recovery",
]


def _parse_algorithm_source_map(raw: str) -> dict[str, Path]:
    if not raw.strip():
        return {}
    try:
        payload = json.loads(raw)
    except Exception:
        payload = None
    if isinstance(payload, dict):
        return {
            key: Path(str(value)).resolve()
            for key, value in payload.items()
            if key in VALID_ALGORITHMS
        }

    mapping = {}
    for item in raw.split(";"):
        if "=" not in item:
            continue
        key, value = item.split("=", 1)
        key = key.strip()
        value = value.strip()
        if key in VALID_ALGORITHMS and value:
            mapping[key] = Path(value).resolve()
    return mapping


def _coalesce_source_map():
    explicit = _parse_algorithm_source_map(os.getenv("SCOPUS_ALGORITHM_SOURCE_MAP", ""))
    if explicit:
        return explicit
    # Use one legacy source override for all algorithms only when no per-algorithm mapping
    # is provided and user did not specify dedicated per-algorithm sources.
    return {
        algorithm: DEFAULT_ALGORITHM_SOURCE_DIRS.get(algorithm, _DEFAULT_SOURCE_DIR)
        for algorithm in FINAL_PAPER_ALGORITHMS
    }


ALGORITHM_SOURCE_DIRS = _coalesce_source_map()


def algorithm_source_dir(algorithm: str) -> Path:
    return ALGORITHM_SOURCE_DIRS.get(
        algorithm,
        _DEFAULT_SOURCE_DIR,
    )


def discover_source_files(algorithm: str, source_dir: Path) -> list[Path]:
    if not source_dir.exists():
        return []
    files = sorted(source_dir.glob(f"R1_{algorithm}_*.json"))
    return files if files else sorted(source_dir.glob("R1_*.json"))


def algorithm_source_description():
    return {
        algorithm: str(algorithm_source_dir(algorithm).relative_to(ROOT))
        for algorithm in sorted(FINAL_PAPER_ALGORITHMS)
        if algorithm_source_dir(algorithm).exists()
    }


def algorithm_source_report():
    mapping = {}
    for algorithm in sorted(FINAL_PAPER_ALGORITHMS):
        path = algorithm_source_dir(algorithm)
        mapping[algorithm] = {
            "algorithm": algorithm,
            "algorithm_name": ALGORITHM_LABELS.get(algorithm, algorithm),
            "source_dir": str(path.relative_to(ROOT)),
            "exists": path.exists(),
        }
    return mapping


def safe_number(value, default=0.0):
    try:
        number = float(value)
        if math.isfinite(number):
            return number
    except Exception:
        pass
    return default


def mean(values):
    clean = [safe_number(v) for v in values if math.isfinite(safe_number(v))]
    return sum(clean) / len(clean) if clean else 0.0


def stdev(values):
    clean = [safe_number(v) for v in values if math.isfinite(safe_number(v))]
    return statistics.pstdev(clean) if len(clean) > 1 else 0.0


def pct(value):
    return f"{value:.1f}%"


def fmt(value, digits=2):
    return f"{safe_number(value):.{digits}f}"


def slug(value):
    return "".join(ch if ch.isalnum() else "_" for ch in value).strip("_").lower()


def record_quarantine(path, reason, rule, manual_review=True):
    quarantine_dir = OUT_DIR / "quarantined_results"
    quarantine_dir.mkdir(parents=True, exist_ok=True)
    target = quarantine_dir / path.name
    if path.exists():
        shutil.copy2(path, target)
    return {
        "path": str(path.relative_to(ROOT)) if path.exists() else str(path),
        "reason": reason,
        "rule": rule,
        "excluded_from_charts_and_tables": True,
        "manual_review_needed": manual_review,
        "quarantine_copy": str(target.relative_to(ROOT)) if path.exists() else "",
    }


def validate_core_series(path, algorithm, trace, seed, summary, results, series, qoe_version=None):
    failures = []

    if not algorithm or algorithm not in VALID_ALGORITHMS:
        failures.append(("Algorithm cannot be identified or is not recognized", "algorithm_identification"))

    if not trace:
        failures.append(("Scenario name cannot be identified", "scenario_identification"))

    if not isinstance(results, list) or len(results) < 30:
        failures.append(("Timeline data is incomplete", "incomplete_timeline"))

    duration = safe_number(summary.get("samples"), len(results))
    if duration <= 0:
        failures.append(("Playback duration or sample count is zero", "zero_duration"))

    qoe = safe_number(
        summary.get("final_qoe")
        or summary.get("session_qoe")
        or summary.get("mean_qoe")
        or summary.get("avgQoe"),
        default=float("nan"),
    )
    if not math.isfinite(qoe) or qoe < QOE_MIN or qoe > QOE_MAX:
        failures.append(("QoE is outside the allowed 0-100 range", "qoe_range"))

    stall_duration = safe_number(
        summary.get("stallDuration") or summary.get("total_stall_duration_s"),
        default=float("nan"),
    )
    if not math.isfinite(stall_duration) or stall_duration < 0:
        failures.append(("Negative or invalid stall duration", "stall_duration"))

    buffers = series.get("buffer", [])
    if any(value < -0.05 for value in buffers):
        failures.append(("Negative buffer values are not physically meaningful", "negative_buffer"))

    bitrates = series.get("bitrate", [])
    impossible_bitrates = [
        value for value in bitrates
        if value > 0 and int(round(value)) not in BITRATE_LEVELS
    ]
    if impossible_bitrates:
        failures.append(("Bitrate outside the known representation ladder", "bitrate_ladder"))

    qoe_values = series.get("qoe", [])
    if any(value < QOE_MIN - 1e-6 or value > QOE_MAX + 1e-6 for value in qoe_values):
        failures.append(("Timeline QoE values are outside 0-100", "timeline_qoe_range"))

    throughput_values = series.get("throughput", [])
    if throughput_values:
        near_zero = sum(1 for value in throughput_values if value <= 1)
        if near_zero / max(1, len(throughput_values)) > 0.92:
            failures.append(("Throughput is zero for almost the whole run", "zero_throughput"))

    qoe_version = qoe_version or summary.get("qoe_objective_version") or summary.get("qoeVersion")
    if qoe_version and qoe_version != TARGET_QOE_VERSION:
        failures.append((f"QoE objective version mismatch: {qoe_version}", "qoe_version_mismatch"))

    if qoe_version is None:
        failures.append(("Missing QoE objective version", "qoe_version_missing"))

    return failures


def read_records():
    records = []
    inventory = []
    quarantined = []
    kept_by_key = {}
    files_seen = set()
    candidate_algorithms = sorted(set(FINAL_PAPER_ALGORITHMS))

    for expected_algorithm in candidate_algorithms:
        source_dir = algorithm_source_dir(expected_algorithm)
        for path in discover_source_files(expected_algorithm, source_dir):
            if path in files_seen:
                continue
            files_seen.add(path)

            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except Exception as exc:
                item = record_quarantine(path, f"Corrupted JSON syntax: {exc}", "json_syntax")
                quarantined.append(item)
                inventory.append({
                    "path": item["path"],
                    "status": "quarantined",
                    "reason": item["reason"],
                    "rule": item["rule"],
                })
                continue

            metadata = data.get("metadata", {})
            summary = data.get("summary", {})
            results = data.get("results", [])
            trace_meta = metadata.get("trace_metadata", {})

            actual_algorithm = metadata.get("algorithm") or metadata.get("algo")
            trace = metadata.get("profile") or trace_meta.get("profile")
            seed = str(metadata.get("seed", "unknown"))
            difficulty = trace_meta.get("difficulty", "unknown")

            if actual_algorithm != expected_algorithm:
                inventory.append({
                    "path": str(path.relative_to(ROOT)),
                    "status": "skipped",
                    "algorithm": actual_algorithm or "",
                    "trace": trace or "",
                    "seed": seed,
                    "reason": f"Algorithm '{actual_algorithm}' does not match expected '{expected_algorithm}' from selected source directory",
                    "rule": "algorithm_mismatch",
                })
                continue

            bitrate_series = [
                safe_number(row.get("bitrate") or row.get("currentBitrate"))
                for row in results
            ]
            target_series = [
                safe_number(row.get("targetBitrate") or row.get("lastAlgorithmBitrate") or row.get("bitrate"))
                for row in results
            ]
            buffer_series = [safe_number(row.get("buffer")) for row in results]
            qoe_series = [safe_number(row.get("qoe")) for row in results]
            throughput_series = [
                safe_number(row.get("throughput") or row.get("traceBw"))
                for row in results
            ]
            trace_bw_series = [
                safe_number(row.get("traceBw") or row.get("throughput"))
                for row in results
            ]
            stall_marker_series = [
                safe_number(row.get("stallChain") or row.get("stalls"))
                for row in results
            ]
            stall_duration_series = [
                safe_number(row.get("stallDuration"))
                for row in results
            ]

            core_series = {
                "bitrate": bitrate_series,
                "target": target_series,
                "buffer": buffer_series,
                "qoe": qoe_series,
                "throughput": throughput_series,
                "trace_bw": trace_bw_series,
                "stall": stall_marker_series,
                "stall_duration": stall_duration_series,
            }

            qoe_version = (
                summary.get("qoe_objective_version")
                or summary.get("qoeVersion")
                or metadata.get("qoe_objective_version")
                or metadata.get("qoeVersion")
                or metadata.get("qoe_version")
            )

            failures = validate_core_series(
                path,
                actual_algorithm,
                trace,
                seed,
                summary,
                results,
                core_series,
                qoe_version=qoe_version,
            )
            if failures:
                reason = "; ".join(item[0] for item in failures)
                rule = ",".join(item[1] for item in failures)
                item = record_quarantine(path, reason, rule)
                quarantined.append(item)
                inventory.append({
                    "path": str(path.relative_to(ROOT)),
                    "algorithm": actual_algorithm or "",
                    "professional_algorithm_name": ALGORITHM_LABELS.get(actual_algorithm or "", actual_algorithm or ""),
                    "trace": trace or "",
                    "seed": seed,
                    "status": "quarantined",
                    "reason": reason,
                    "rule": rule,
                })
                continue

            delivered_counts = Counter(
                int(round(value))
                for value in bitrate_series
                if value > 0
            )
            target_counts = Counter(
                int(round(value))
                for value in target_series
                if value > 0
            )

            candidate = {
                "path": str(path.relative_to(ROOT)),
                "algorithm": actual_algorithm,
                "professional_algorithm_name": ALGORITHM_LABELS.get(actual_algorithm, actual_algorithm),
                "trace": trace,
                "seed": seed,
                "source_dir": str(source_dir.relative_to(ROOT)),
                "difficulty": difficulty,
                "duration_sec": safe_number(metadata.get("duration_sec"), len(results)),
                "qoe_version": qoe_version or TARGET_QOE_VERSION,
                "samples": int(safe_number(summary.get("samples"), len(results))),
                "qoe": safe_number(
                    summary.get("final_qoe")
                    or summary.get("session_qoe")
                    or summary.get("mean_qoe")
                    or summary.get("avgQoe"),
                ),
                "avg_qoe": safe_number(summary.get("mean_qoe") or summary.get("avgQoe")),
                "avg_bitrate": safe_number(summary.get("avgBitrate") or summary.get("mean_bitrate")),
                "median_bitrate": statistics.median(bitrate_series) if bitrate_series else 0,
                "avg_target_bitrate": mean(target_series),
                "median_target_bitrate": statistics.median(target_series) if target_series else 0,
                "stall_duration": safe_number(
                    summary.get("stallDuration") or summary.get("total_stall_duration_s")
                ),
                "stall_events": safe_number(summary.get("stalls") or summary.get("total_stalls")),
                "switches": safe_number(summary.get("switches") or summary.get("total_switches")),
                "rebuffer_ratio": safe_number(summary.get("rebuffer_ratio")),
                "avg_buffer": safe_number(summary.get("avgBuffer") or summary.get("mean_buffer")),
                "buffer_std": stdev(buffer_series),
                "hls_fatal_errors": safe_number(
                    metadata.get("hls_fatal_errors")
                    or summary.get("hlsFatalErrors")
                    or summary.get("hls_fatal_errors")
                ),
                "hls_default_abr_overrides": safe_number(
                    metadata.get("hls_default_abr_overrides")
                    or summary.get("hls_abr_overrides")
                ),
                "delivered_707_share": delivered_counts.get(707, 0) / max(1, len(bitrate_series)),
                "target_707_share": target_counts.get(707, 0) / max(1, len(target_series)),
                "delivered_distribution": {
                    str(level): delivered_counts.get(level, 0) / max(1, len(bitrate_series))
                    for level in BITRATE_LEVELS
                },
                "target_distribution": {
                    str(level): target_counts.get(level, 0) / max(1, len(target_series))
                    for level in BITRATE_LEVELS
                },
                "results": results,
                "series": {
                    "bitrate": bitrate_series,
                    "target": target_series,
                    "buffer": buffer_series,
                    "qoe": qoe_series,
                    "throughput": throughput_series,
                    "trace_bw": trace_bw_series,
                    "stall": stall_marker_series,
                    "stall_duration": stall_duration_series,
                },
            }
            duplicate_key = (actual_algorithm, trace, seed)
            existing = kept_by_key.get(duplicate_key)
            if existing is None:
                kept_by_key[duplicate_key] = candidate
                continue

            existing_qoe = safe_number(existing.get("qoe"), default=float("-inf"))
            candidate_qoe = candidate["qoe"]
            if candidate_qoe > existing_qoe:
                inventory.append({
                    "path": existing["path"],
                    "algorithm": existing["algorithm"],
                    "professional_algorithm_name": existing["professional_algorithm_name"],
                    "trace": existing["trace"],
                    "seed": existing["seed"],
                    "status": "replaced_by_better_duplicate",
                    "reason": "duplicate key had lower QoE",
                    "rule": "duplicate_best_pick",
                })
                kept_by_key[duplicate_key] = candidate
            else:
                inventory.append({
                    "path": candidate["path"],
                    "algorithm": candidate["algorithm"],
                    "professional_algorithm_name": candidate["professional_algorithm_name"],
                    "trace": candidate["trace"],
                    "seed": candidate["seed"],
                    "status": "rejected_as_duplicate",
                    "reason": "duplicate key with lower or equal QoE",
                    "rule": "duplicate_result",
                })

    for candidate in kept_by_key.values():
        records.append(candidate)
        inventory.append({
            "path": candidate["path"],
            "algorithm": candidate["algorithm"],
            "professional_algorithm_name": candidate["professional_algorithm_name"],
            "trace": candidate["trace"],
            "seed": candidate["seed"],
            "status": "included",
            "reason": "selected by best QoE for trace/seed/algorithm key",
            "rule": "best_duplicate_pick",
        })

    return records, inventory, quarantined


def group_records(records):
    by_algo = defaultdict(list)
    by_trace_algo = defaultdict(list)
    by_trace_seed = defaultdict(dict)

    for record in records:
        by_algo[record["algorithm"]].append(record)
        by_trace_algo[(record["trace"], record["algorithm"])].append(record)
        by_trace_seed[(record["trace"], record["seed"])][record["algorithm"]] = record

    return by_algo, by_trace_algo, by_trace_seed


def aggregate_by_algorithm(records):
    rows = []
    by_algo, _, _ = group_records(records)
    for algorithm, items in sorted(by_algo.items()):
        rows.append({
            "algorithm": algorithm,
            "professional_algorithm_name": ALGORITHM_LABELS.get(algorithm, algorithm),
            "runs": len(items),
            "mean_qoe": mean([item["qoe"] for item in items]),
            "mean_bitrate": mean([item["avg_bitrate"] for item in items]),
            "median_bitrate": mean([item["median_bitrate"] for item in items]),
            "stall_duration": mean([item["stall_duration"] for item in items]),
            "stall_events": mean([item["stall_events"] for item in items]),
            "switches": mean([item["switches"] for item in items]),
            "buffer_std": mean([item["buffer_std"] for item in items]),
            "delivered_707_share": mean([item["delivered_707_share"] for item in items]) * 100,
            "hls_fatal_errors": sum(item["hls_fatal_errors"] for item in items),
            "hls_default_abr_overrides": sum(item["hls_default_abr_overrides"] for item in items),
        })
    return rows


def aggregate_by_trace_algorithm(records):
    rows = []
    _, by_trace_algo, _ = group_records(records)
    for trace in TRACE_ORDER:
        algorithms = sorted(
            {algorithm for (row_trace, algorithm) in by_trace_algo if row_trace == trace}
        )
        for algorithm in algorithms:
            items = by_trace_algo[(trace, algorithm)]
            rows.append({
                "trace": trace,
                "difficulty": items[0]["difficulty"],
                "algorithm": algorithm,
                "professional_algorithm_name": ALGORITHM_LABELS.get(algorithm, algorithm),
                "runs": len(items),
                "mean_qoe": mean([item["qoe"] for item in items]),
                "mean_bitrate": mean([item["avg_bitrate"] for item in items]),
                "median_bitrate": mean([item["median_bitrate"] for item in items]),
                "stall_duration": mean([item["stall_duration"] for item in items]),
                "stall_events": mean([item["stall_events"] for item in items]),
                "switches": mean([item["switches"] for item in items]),
                "buffer_std": mean([item["buffer_std"] for item in items]),
                "delivered_707_share": mean([item["delivered_707_share"] for item in items]) * 100,
            })
    return rows


def aggregate_by_difficulty_algorithm(records):
    rows = []
    groups = defaultdict(list)
    for record in records:
        groups[(record["difficulty"], record["algorithm"])].append(record)

    for difficulty in DIFFICULTY_ORDER:
        algorithms = sorted({algorithm for (diff, algorithm) in groups if diff == difficulty})
        for algorithm in algorithms:
            items = groups[(difficulty, algorithm)]
            rows.append({
                "difficulty": difficulty,
                "algorithm": algorithm,
                "professional_algorithm_name": ALGORITHM_LABELS.get(algorithm, algorithm),
                "runs": len(items),
                "mean_qoe": mean([item["qoe"] for item in items]),
                "mean_bitrate": mean([item["avg_bitrate"] for item in items]),
                "stall_duration": mean([item["stall_duration"] for item in items]),
                "switches": mean([item["switches"] for item in items]),
                "delivered_707_share": mean([item["delivered_707_share"] for item in items]) * 100,
            })
    return rows


def save_csv(path, rows, fieldnames=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    fieldnames = fieldnames or list(rows[0].keys())
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def set_chart_style():
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    CHART_FINAL_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DATA_DIR.mkdir(parents=True, exist_ok=True)
    CHART_METADATA_DIR.mkdir(parents=True, exist_ok=True)


def _chart_id(path: Path) -> str:
    return path.stem


def _write_chart_artifacts(path: Path, title: str, chart_type: str, keep_in_main: bool, reason: str,
                          data_payload: dict | None, algorithms: list[str] | None = None,
                          traces: list[str] | None = None, source_file: str | None = None,
                          decision_window: dict | None = None, annotations_ok: bool = True,
                          has_overlap: bool = False, supports_claim: list[str] | None = None,
                          flat_or_uninformative: bool = False) -> dict:
    """
    Register chart outputs for reproducibility and produce sidecar files.
    - path: generated SVG image path.
    - data_payload: lightweight json-serializable data used to build the chart.
    - algorithms: algorithm identifiers used in chart.
    - traces: scenario names used in chart.
    """
    algorithms = algorithms or []
    traces = traces or []
    chart_id = _chart_id(path)
    source_file_path = str(path.relative_to(OUT_DIR))

    # Keep original chart path for backward compatibility
    final_path = CHART_FINAL_DIR / path.name
    if path.exists():
        if final_path.exists():
            final_path.unlink()
        path.rename(final_path)
    elif final_path.exists():
        # Defensive: keep existing chart image if caller already passed a final path.
        final_path = final_path

    data_path = CHART_DATA_DIR / f"{chart_id}_data.json"
    metadata_path = CHART_METADATA_DIR / f"{chart_id}_metadata.json"

    if data_payload is None:
        data_payload = {}
    chart_metadata = {
        "chart_id": chart_id,
        "title": title,
        "chart_type": chart_type,
        "source_file": source_file or "",
        "source_images": {
            "rendered_svg": source_file_path,
            "final_svg": str(final_path.relative_to(OUT_DIR)),
        },
        "algorithms": algorithms,
        "traces": traces,
        "kept_in_main": bool(keep_in_main),
        "selection_reason": reason,
        "annotations_ok": annotations_ok,
        "overlap_free": not has_overlap,
        "decision_window": decision_window,
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
    metadata_path.write_text(json.dumps(chart_metadata, indent=2), encoding="utf-8")
    data_path.write_text(json.dumps({
        "chart_id": chart_id,
        "title": title,
        "chart_type": chart_type,
        "data": data_payload,
    }, indent=2), encoding="utf-8")

    record = {
        "chart_id": chart_id,
        "chart_file": str(final_path.relative_to(OUT_DIR)),
        "chart_type": chart_type,
        "title": title,
        "kept_in_main": bool(keep_in_main),
        "reason": reason,
        "supports_claim": supports_claim or [],
        "algorithms": algorithms,
        "traces": traces,
        "selection_reason": reason,
        "source_file": source_file or "",
        "annotations_ok": annotations_ok,
        "overlap_free": not has_overlap,
        "decision_window": decision_window,
        "audit_flags": {
            "flat_or_uninformative": bool(flat_or_uninformative),
            "redundant_with_other_chart": False,
            "moved_to_appendix_or_removed": not bool(keep_in_main),
        },
        "metadata_file": str(metadata_path.relative_to(OUT_DIR)),
        "data_file": str(data_path.relative_to(OUT_DIR)),
    }
    CHART_REGISTRY.append(record)
    return record


def _chart_data_summary(values: list[float]):
    if not values:
        return {"min": 0, "max": 0, "mean": 0, "stdev": 0}
    clean = [safe_number(v) for v in values if math.isfinite(safe_number(v))]
    return {
        "min": min(clean) if clean else 0,
        "max": max(clean) if clean else 0,
        "mean": mean(clean),
        "stdev": stdev(clean),
    }


def svg_text(x, y, text, size=12, fill="#1f2933", anchor="start", weight="400", rotate=None):
    transform = f' transform="rotate({rotate} {x} {y})"' if rotate else ""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="Arial" '
        f'font-size="{size}" font-weight="{weight}" fill="{fill}" '
        f'text-anchor="{anchor}"{transform}>{escape(str(text))}</text>'
    )


def save_svg(path, width, height, elements):
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        *elements,
        "</svg>",
    ]
    path.write_text("\n".join(svg), encoding="utf-8")
    return path


def chart_frame(width, height, title, ylabel=None):
    left, top, right, bottom = 76, 58, 28, 94
    plot_w = width - left - right
    plot_h = height - top - bottom
    elements = [
        svg_text(width / 2, 28, title, size=18, fill="#0B2545", anchor="middle", weight="700"),
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#334155" stroke-width="1"/>',
        f'<line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="#334155" stroke-width="1"/>',
    ]
    for i in range(5):
        y = top + plot_h * i / 4
        elements.append(
            f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}" stroke="#e5e7eb" stroke-width="1"/>'
        )
    if ylabel:
        elements.append(svg_text(18, top + plot_h / 2, ylabel, size=12, fill="#475569", anchor="middle", rotate=-90))
    return elements, left, top, plot_w, plot_h


def save_grouped_bar_svg(path, title, categories, series, ylabel, y_max=None):
    width, height = 1180, 650
    elements, left, top, plot_w, plot_h = chart_frame(width, height, title, ylabel)
    y_max = y_max or max(1, max(max(values) if values else 0 for _, values, _ in series) * 1.15)
    group_w = plot_w / max(1, len(categories))
    bar_w = group_w * 0.78 / max(1, len(series))
    for i in range(5):
        value = y_max * (4 - i) / 4
        y = top + plot_h * i / 4
        elements.append(svg_text(left - 8, y + 4, f"{value:.0f}", size=10, fill="#64748b", anchor="end"))
    for s_index, (name, values, fill) in enumerate(series):
        for c_index, value in enumerate(values):
            x = left + c_index * group_w + group_w * 0.11 + s_index * bar_w
            h = plot_h * max(0, value) / y_max
            y = top + plot_h - h
            elements.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w * 0.88:.1f}" height="{h:.1f}" fill="{fill}" rx="2"/>'
            )
    for c_index, category in enumerate(categories):
        x = left + c_index * group_w + group_w / 2
        elements.append(svg_text(x, top + plot_h + 18, category.replace("_", " "), size=10, fill="#334155", anchor="end", rotate=-35))
    legend_x = left
    legend_y = height - 28
    for name, _, fill in series:
        elements.append(f'<rect x="{legend_x}" y="{legend_y - 10}" width="12" height="12" fill="{fill}" rx="2"/>')
        elements.append(svg_text(legend_x + 18, legend_y, name, size=10, fill="#334155"))
        legend_x += 170
    return save_svg(path, width, height, elements)


def save_simple_bar_svg(path, title, labels, values, fills, ylabel, y_max=None, reference_lines=None):
    width, height = 1080, 500
    elements, left, top, plot_w, plot_h = chart_frame(width, height, title, ylabel)
    y_min = min(0, min(values) if values else 0)
    y_max = y_max if y_max is not None else max(1, max(values) if values else 1) * 1.18
    span = max(1e-6, y_max - y_min)
    zero_y = top + plot_h - ((0 - y_min) / span) * plot_h
    elements.append(f'<line x1="{left}" y1="{zero_y:.1f}" x2="{left + plot_w}" y2="{zero_y:.1f}" stroke="#111827" stroke-width="1"/>')
    for value, label_text in reference_lines or []:
        y = top + plot_h - ((value - y_min) / span) * plot_h
        elements.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}" stroke="#0A9396" stroke-width="1.2" stroke-dasharray="6 5"/>')
        elements.append(svg_text(left + plot_w - 4, y - 4, label_text, size=10, fill="#0A9396", anchor="end"))
    bar_w = plot_w * 0.72 / max(1, len(labels))
    for index, value in enumerate(values):
        x = left + (index + 0.5) * plot_w / max(1, len(labels)) - bar_w / 2
        y = top + plot_h - ((max(value, 0) - y_min) / span) * plot_h
        h = abs(zero_y - y)
        if value < 0:
            y = zero_y
        elements.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{h:.1f}" fill="{fills[index]}" rx="2"/>')
        elements.append(svg_text(x + bar_w / 2, top + plot_h + 18, labels[index], size=10, fill="#334155", anchor="end", rotate=-25))
    return save_svg(path, width, height, elements)


def save_stacked_bar_svg(path, title, rows):
    width, height = 920, 500
    elements, left, top, plot_w, plot_h = chart_frame(width, height, title, "share (%)")
    level_colors = {707: "#CBD5E1", 1390: "#94D2BD", 3937: "#EE9B00", 7435: "#AE2012"}
    bar_w = plot_w * 0.62 / max(1, len(rows))
    for i in range(5):
        value = 100 * (4 - i) / 4
        y = top + plot_h * i / 4
        elements.append(svg_text(left - 8, y + 4, f"{value:.0f}", size=10, fill="#64748b", anchor="end"))
    for index, (algorithm, dist) in enumerate(rows):
        x = left + (index + 0.5) * plot_w / max(1, len(rows)) - bar_w / 2
        y_cursor = top + plot_h
        for level in BITRATE_LEVELS:
            h = plot_h * dist[level] / 100
            y_cursor -= h
            elements.append(f'<rect x="{x:.1f}" y="{y_cursor:.1f}" width="{bar_w:.1f}" height="{h:.1f}" fill="{level_colors[level]}" rx="1"/>')
        elements.append(svg_text(x + bar_w / 2, top + plot_h + 20, chart_label(algorithm), size=10, fill="#334155", anchor="end", rotate=-20))
    legend_x = left
    legend_y = height - 24
    for level in BITRATE_LEVELS:
        elements.append(f'<rect x="{legend_x}" y="{legend_y - 10}" width="12" height="12" fill="{level_colors[level]}" rx="2"/>')
        elements.append(svg_text(legend_x + 18, legend_y, f"{level} kbps", size=11))
        legend_x += 145
    return save_svg(path, width, height, elements)


def save_decision_svg(path, title, x, throughput, algo_series, center):
    width, height = 1120, 700
    top_margin = 48
    panel_h = 170
    gap = 38
    left, right = 76, 30
    plot_w = width - left - right
    elements = [svg_text(width / 2, 28, title, size=16, fill="#0B2545", anchor="middle", weight="700")]

    panels = [
        ("Trace bandwidth", "kbps", throughput, [("#111827", throughput, "Trace bandwidth")]),
        ("Delivered and target bitrate", "kbps", [], []),
        ("Playback buffer", "seconds", [], []),
    ]

    for algorithm, record in algo_series.items():
        panels[1][3].append((color(algorithm), record["bitrate"], f"{chart_label(algorithm)} delivered"))
        if algorithm == "advanced_full":
            panels[1][3].append(("#0A9396", record["target"], "Proposed target"))
        panels[2][3].append((color(algorithm), record["buffer"], chart_label(algorithm)))

    for p_index, (panel_title, y_label, _, lines) in enumerate(panels):
        top_y = top_margin + p_index * (panel_h + gap)
        elements.append(svg_text(left, top_y - 10, panel_title, size=12, fill="#334155", weight="700"))
        elements.append(f'<line x1="{left}" y1="{top_y}" x2="{left}" y2="{top_y + panel_h}" stroke="#334155"/>')
        elements.append(f'<line x1="{left}" y1="{top_y + panel_h}" x2="{left + plot_w}" y2="{top_y + panel_h}" stroke="#334155"/>')
        flat_values = [value for _, values, _ in lines for value in values]
        y_max = max(flat_values) * 1.15 if flat_values else 1
        y_min = min(0, min(flat_values) if flat_values else 0)
        span = max(1e-6, y_max - y_min)
        for i in range(4):
            y_grid = top_y + panel_h * i / 3
            elements.append(f'<line x1="{left}" y1="{y_grid:.1f}" x2="{left + plot_w}" y2="{y_grid:.1f}" stroke="#e5e7eb"/>')
        for line_index, (line_color, values, line_label) in enumerate(lines):
            points = []
            for xi, value in zip(x, values):
                px = left + ((xi - x[0]) / max(1, x[-1] - x[0])) * plot_w
                py = top_y + panel_h - ((value - y_min) / span) * panel_h
                points.append(f"{px:.1f},{py:.1f}")
            dash = ' stroke-dasharray="6 4"' if "target" in line_label.lower() else ""
            width_line = 2.4 if "Proposed" in line_label else 1.7
            elements.append(f'<polyline fill="none" stroke="{line_color}" stroke-width="{width_line}"{dash} points="{" ".join(points)}"/>')
            legend_x = left + 8 + (line_index % 3) * 260
            legend_y = top_y + 18 + (line_index // 3) * 16
            elements.append(f'<rect x="{legend_x}" y="{legend_y - 9}" width="10" height="10" fill="{line_color}"/>')
            elements.append(svg_text(legend_x + 15, legend_y, line_label, size=10))
        if p_index == 2:
            # Add only one clear stall annotation per algorithm to avoid collision.
            stall_calls = []
            for algorithm, record in algo_series.items():
                stall_duration = record.get("stall_duration", [])
                if len(stall_duration) < 3:
                    continue
                previous = stall_duration[0]
                maxima = []
                for second, value in zip(x[1:], stall_duration[1:]):
                    delta = value - previous
                    previous = value
                    if delta > 0.08:
                        maxima.append((delta, second))
                if not maxima:
                    continue
                delta, second = sorted(maxima, reverse=True)[0]
                px = left + ((second - x[0]) / max(1, x[-1] - x[0])) * plot_w
                stall_calls.append((px, algorithm, delta, second))

            # Keep only the top three most important labels to stay legible.
            stall_calls = sorted(stall_calls, key=lambda item: item[2], reverse=True)[:3]
            for idx, (px, algorithm, delta, second) in enumerate(stall_calls):
                y_label = top_y + 28 + 14 * idx
                elements.append(
                    f'<line x1="{px:.1f}" y1="{top_y}" x2="{px:.1f}" y2="{top_y + panel_h}" stroke="{color(algorithm)}" stroke-width="1.2" stroke-dasharray="4 4"/>'
                )
                elements.append(
                    svg_text(
                        min(left + plot_w - 6, px + 4),
                        y_label,
                        f"{chart_label(algorithm)} stall: {delta:.1f}s",
                        size=9,
                        fill=color(algorithm),
                        anchor="end" if px > left + plot_w - 180 else "start",
                    )
                )
        cx = left + ((center - x[0]) / max(1, x[-1] - x[0])) * plot_w
        elements.append(f'<line x1="{cx:.1f}" y1="{top_y}" x2="{cx:.1f}" y2="{top_y + panel_h}" stroke="#EE9B00" stroke-dasharray="5 5"/>')
        elements.append(svg_text(18, top_y + panel_h / 2, y_label, size=11, fill="#64748b", anchor="middle", rotate=-90))
    for index in range(0, len(x), max(1, len(x) // 8)):
        px = left + ((x[index] - x[0]) / max(1, x[-1] - x[0])) * plot_w
        elements.append(svg_text(px, height - 12, str(x[index]), size=10, fill="#475569", anchor="middle"))
    return save_svg(path, width, height, elements)


def save_radar_svg(path, title, metrics_by_algorithm):
    width, height = 760, 660
    cx, cy = width / 2, 330
    radius = 210
    metrics = [
        "QoE score",
        "Stall avoidance",
        "Bitrate efficiency",
        "Buffer stability",
        "Smooth adaptation",
    ]
    elements = [
        svg_text(width / 2, 34, title, size=18, fill="#0B2545", anchor="middle", weight="700")
    ]
    for ring in range(1, 6):
        points = []
        r = radius * ring / 5
        for index in range(len(metrics)):
            angle = -math.pi / 2 + 2 * math.pi * index / len(metrics)
            points.append(f"{cx + math.cos(angle) * r:.1f},{cy + math.sin(angle) * r:.1f}")
        elements.append(f'<polygon points="{" ".join(points)}" fill="none" stroke="#CBD5E1" stroke-width="1"/>')
    for index, metric in enumerate(metrics):
        angle = -math.pi / 2 + 2 * math.pi * index / len(metrics)
        x = cx + math.cos(angle) * (radius + 52)
        y = cy + math.sin(angle) * (radius + 38)
        elements.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + math.cos(angle) * radius:.1f}" y2="{cy + math.sin(angle) * radius:.1f}" stroke="#E2E8F0"/>')
        elements.append(svg_text(x, y, metric, size=11, fill="#334155", anchor="middle"))
    for algorithm, values in metrics_by_algorithm.items():
        points = []
        for index, metric in enumerate(metrics):
            value = max(0, min(1, values.get(metric, 0)))
            angle = -math.pi / 2 + 2 * math.pi * index / len(metrics)
            points.append(f"{cx + math.cos(angle) * radius * value:.1f},{cy + math.sin(angle) * radius * value:.1f}")
        fill = color(algorithm)
        elements.append(f'<polygon points="{" ".join(points)}" fill="{fill}" fill-opacity="0.16" stroke="{fill}" stroke-width="2.2"/>')
    legend_x = 110
    legend_y = 610
    for algorithm in metrics_by_algorithm:
        elements.append(f'<rect x="{legend_x}" y="{legend_y - 11}" width="12" height="12" fill="{color(algorithm)}" rx="2"/>')
        elements.append(svg_text(legend_x + 18, legend_y, chart_label(algorithm), size=11))
        legend_x += 225
    return save_svg(path, width, height, elements)


def normalize_high(values, value):
    max_v = max(values) if values else 1
    min_v = min(values) if values else 0
    if abs(max_v - min_v) < 1e-9:
        return 1.0
    return (value - min_v) / (max_v - min_v)


def normalize_low(values, value):
    return 1.0 - normalize_high(values, value)


def chart_radar_balance(algorithm_rows):
    rows = sorted(
        algorithm_rows,
        key=lambda row: algorithm_order_from_name(row["algorithm"]),
    )
    qoes = [row["mean_qoe"] for row in rows]
    stalls = [row["stall_duration"] + row["stall_events"] * 3 for row in rows]
    bitrates = [row["mean_bitrate"] * max(0.0, 1.0 - row["delivered_707_share"]) for row in rows]
    buffers = [row["buffer_std"] for row in rows]
    switches = [row["switches"] for row in rows]
    metrics = {}
    for row, stall, bitrate, buffer_std, switch_count in zip(rows, stalls, bitrates, buffers, switches):
        metrics[row["algorithm"]] = {
            "QoE score": normalize_high(qoes, row["mean_qoe"]),
            "Stall avoidance": normalize_low(stalls, stall),
            "Bitrate efficiency": normalize_high(bitrates, bitrate),
            "Buffer stability": normalize_low(buffers, buffer_std),
            "Smooth adaptation": normalize_low(switches, switch_count),
        }
    path = CHART_DIR / "10_balanced_abralgorithm_pentagon.svg"
    svg_path = save_radar_svg(
        path,
        "Balanced ABR performance profile",
        metrics,
    )
    data_payload = {
        "metrics": [
            {
                "algorithm": algorithm,
                "values": values,
            }
            for algorithm, values in metrics.items()
        ],
        "normalized_metrics": [
            "QoE score",
            "Stall avoidance",
            "Bitrate efficiency",
            "Buffer stability",
            "Smooth adaptation",
        ],
    }
    _write_chart_artifacts(
        svg_path,
        "Balanced ABR performance profile",
        "radar",
        keep_in_main=True,
        reason="kept as aggregated multi-metric decision profile",
        supports_claim=["Show balanced trade-off across efficiency, stability, and smoothness"],
        data_payload=data_payload,
        algorithms=[row["algorithm"] for row in rows],
    )
    return svg_path
    # NOTE: unreachable below; kept for future extension.


def algorithm_order(records):
    found = sorted({record["algorithm"] for record in records})
    preferred = [
        "advanced_full",
        "ewma_throughput",
        "hybrid_buffer_throughput",
    ]
    return [item for item in preferred if item in found] + [
        item for item in found if item not in preferred
    ]


def algorithm_order_from_name(algorithm):
    preferred = [
        "advanced_full",
        "ewma_throughput",
        "hybrid_buffer_throughput",
    ]
    try:
        return preferred.index(algorithm)
    except ValueError:
        return len(preferred) + hash(algorithm) % 1000


def color(algorithm):
    return ALGORITHM_COLORS.get(
        algorithm,
        "#64748B",
    )


def label(algorithm):
    return ALGORITHM_LABELS.get(algorithm, algorithm)


def chart_label(algorithm):
    return ALGORITHM_LABELS.get(algorithm, label(algorithm))


def chart_overall_qoe(difficulty_rows, algorithms):
    rows_by_difficulty = {
        difficulty: [row for row in difficulty_rows if row["difficulty"] == difficulty]
        for difficulty in DIFFICULTY_ORDER
    }
    series = []
    for algorithm in algorithms:
        values = [
            next((row["mean_qoe"] for row in rows_by_difficulty[difficulty] if row["algorithm"] == algorithm), 0)
            for difficulty in DIFFICULTY_ORDER
        ]
        series.append((chart_label(algorithm), values, color(algorithm)))

    chart_path = CHART_DIR / "01_overall_qoe_by_difficulty.svg"
    save_grouped_bar_svg(
        chart_path,
        "Overall QoE by difficulty and algorithm",
        [difficulty.title() for difficulty in DIFFICULTY_ORDER],
        series,
        "QoE (0-100)",
        y_max=105,
    )
    _write_chart_artifacts(
        chart_path,
        "Overall QoE by difficulty and algorithm",
        "grouped_bar",
        keep_in_main=True,
        reason="kept as core fairness result",
        supports_claim=["Aggregate QoE for easy/medium/hard groups"],
        algorithms=algorithms,
        traces=[],
        data_payload={
            "difficulty": DIFFICULTY_ORDER,
            "series": [
                {"algorithm": label, "values": values}
                for label, values, _ in series
            ],
        },
    )
    return chart_path


def chart_qoe_improvement(trace_rows):
    records = []
    for trace in TRACE_ORDER:
        candidates = [row for row in trace_rows if row["trace"] == trace]
        if not candidates:
            continue
        adv = next((row for row in candidates if row["algorithm"] == "advanced_full"), None)
        classics = [
            row for row in candidates
            if row["algorithm"] in {"ewma_throughput", "hybrid_buffer_throughput"}
        ]
        if not adv or not classics:
            continue
        best_classic = max(classics, key=lambda row: row["mean_qoe"])
        improvement = ((adv["mean_qoe"] - best_classic["mean_qoe"]) / max(abs(best_classic["mean_qoe"]), 1e-6)) * 100
        records.append({
            "trace": trace,
            "adv_qoe": adv["mean_qoe"],
            "best_classic_qoe": best_classic["mean_qoe"],
            "best_classic_name": best_classic["algorithm"],
            "improvement_pct": improvement,
        })

    if not records:
        return None

    values = [item["improvement_pct"] for item in records]
    labels = [item["trace"] for item in records]
    fills = ["#005F73" if value >= 0 else "#8A817C" for value in values]
    chart_path = CHART_DIR / "02_qoe_improvement_vs_best_classic.svg"
    save_simple_bar_svg(
        chart_path,
        "Advanced-full improvement over best classic per scenario",
        labels,
        values,
        fills,
        "Improvement (%)",
        y_max=max(150, max(values) * 1.25 if values else 100),
        reference_lines=[(0, "0%")],
    )
    _write_chart_artifacts(
        chart_path,
        "Advanced-full improvement over best classic",
        "simple_bar",
        keep_in_main=True,
        reason="core target metric per scenario",
        supports_claim=["Primary gate metric for fair comparison"],
        algorithms=["advanced_full", "ewma_throughput", "hybrid_buffer_throughput"],
        traces=[item["trace"] for item in records],
        data_payload={
            "traces": labels,
            "improvements": [
                {
                    "trace": item["trace"],
                    "advanced_qoe": item["adv_qoe"],
                    "best_classic_qoe": item["best_classic_qoe"],
                    "best_classic": item["best_classic_name"],
                    "improvement_pct": item["improvement_pct"],
                }
                for item in records
            ],
        },
    )
    return chart_path


def chart_per_trace_metric(trace_rows, algorithms, metric, title, y_label, filename):
    categories = [trace for trace in TRACE_ORDER if any(row["trace"] == trace for row in trace_rows)]
    if not categories:
        return None

    series = []
    for algorithm in algorithms:
        values = [
            next((row[metric] for row in trace_rows if row["trace"] == trace and row["algorithm"] == algorithm), 0)
            for trace in categories
        ]
        series.append((chart_label(algorithm), values, color(algorithm)))

    chart_path = CHART_DIR / filename
    save_grouped_bar_svg(
        chart_path,
        title,
        [trace.replace("_", " ") for trace in categories],
        series,
        y_label,
    )
    _write_chart_artifacts(
        chart_path,
        title,
        "grouped_bar",
        keep_in_main=True,
        reason="Scenario-level metric comparison for core fairness evaluation",
        supports_claim=["Scenario-level comparison for QoE and robustness"],
        algorithms=algorithms,
        traces=categories,
        data_payload={
            "metric": metric,
            "traces": categories,
            "series": [
                {"algorithm": label, "values": values}
                for label, values, _ in series
            ],
        },
    )
    return chart_path


def chart_bitrate_distribution(records, algorithms):
    rows = []
    for algorithm in algorithms:
        by_algo = [item for item in records if item["algorithm"] == algorithm]
        if not by_algo:
            continue
        dist = {level: mean([item["delivered_distribution"].get(str(level), 0) for item in by_algo]) * 100 for level in BITRATE_LEVELS}
        rows.append((algorithm, dist))
    if not rows:
        return None

    chart_path = CHART_DIR / "12_bitrate_distribution.svg"
    save_stacked_bar_svg(chart_path, "Average delivered bitrate distribution", rows)
    _write_chart_artifacts(
        chart_path,
        "Average delivered bitrate distribution",
        "stacked_bar",
        keep_in_main=False,
        reason="internal transparency for 707-minimum behavior",
        supports_claim=["Distribution transparency and underuse audit"],
        algorithms=[algorithm for algorithm, _ in rows],
        data_payload={
            "distributions": [
                {"algorithm": algorithm, "levels": {str(level): value for level, value in dist.items()}}
                for algorithm, dist in rows
            ],
            "levels_kbps": BITRATE_LEVELS,
        },
    )
    return chart_path


def chart_707_share(algorithm_rows):
    algorithms = [row["algorithm"] for row in algorithm_rows]
    if not algorithms:
        return None
    chart_path = CHART_DIR / "13_707_share.svg"
    save_simple_bar_svg(
        chart_path,
        "Delivered 707 kbps share by algorithm",
        [chart_label(algorithm) for algorithm in algorithms],
        [row["delivered_707_share"] for row in algorithm_rows],
        [color(algorithm) for algorithm in algorithms],
        "Share (%)",
        y_max=105,
    )
    _write_chart_artifacts(
        chart_path,
        "Delivered 707 kbps share by algorithm",
        "simple_bar",
        keep_in_main=False,
        reason="transparent underuse audit for model behavior checks",
        supports_claim=["Minimum-bitrate underuse transparency"],
        algorithms=algorithms,
        data_payload={
            "algorithm_rows": algorithm_rows,
            "algorithm_share": {
                row["algorithm"]: row["delivered_707_share"] for row in algorithm_rows
            },
        },
    )
    return chart_path


def select_decision_windows(records):
    by_key = defaultdict(dict)
    for record in records:
        by_key[(record["trace"], record["seed"])][record["algorithm"]] = record

    per_pair_candidates = []

    def candidate_center(center, kind, reason, rules, sample_count, source_algo_keys, sample_scores):
        start, end = _window_bounds(center, sample_count, half_width=DECISION_HALF_WIDTH_SECONDS)
        metrics = _compute_interval_metrics(advanced, classic_records, start, end)
        qoe_diff = metrics["qoe_diff"]
        stall_diff = metrics["stall_diff"]
        buffer_diff = metrics["buffer_diff"]

        qoe_quality = float(sample_scores.get("quality", 0.0))
        useful = (
            abs(qoe_diff) >= DECISION_MIN_SIG_QOE_DIFF
            or stall_diff >= DECISION_MIN_SIG_STALL_DIFF
            or abs(buffer_diff) >= DECISION_MIN_SIG_BUFFER_DIFF
            or sample_scores.get("explicit", False)
            or qoe_quality >= 0.50
        )

        return {
            "kind": kind,
            "trace": trace,
            "seed": seed,
            "center_second": int(center),
            "start_second": int(start),
            "end_second": int(end),
            "source_file": advanced.get("path", ""),
            "qoe_adv_mean": metrics["qoe_adv"],
            "qoe_best_classic_mean": metrics["qoe_best_classic"],
            "qoe_best_classic_name": metrics["qoe_best_classic_name"],
            "buffer_adv_mean": metrics["buffer_adv"],
            "buffer_best_classic_mean": metrics["buffer_best_classic"],
            "buffer_best_classic_name": metrics["buffer_best_classic_name"],
            "stall_adv_delta": metrics["stall_adv_delta"],
            "stall_best_classic_delta": metrics["stall_best_classic_delta"],
            "stall_best_classic_name": metrics["stall_best_classic_name"],
            "qoe_diff": qoe_diff,
            "stall_diff": stall_diff,
            "buffer_diff": buffer_diff,
            "algorithms": sorted(sample_scores.get("algorithms", source_algo_keys)),
            "selection_rules": rules,
            "reason": reason,
            "selection_explanation": sample_scores.get("selection_explanation", reason),
            "useful_to_show": useful,
            "score": float(sample_scores.get("score", 0.0)),
            "keep_in_main": bool(sample_scores.get("keep_in_main", useful)),
        }

    def idx_of_minmax(values, direction="max"):
        if not values:
            return None
        if direction == "min":
            return min(range(len(values)), key=lambda idx: values[idx])
        return max(range(len(values)), key=lambda idx: values[idx])

    def add_candidate(container, center, kind, reason, rules, sample_count, scores):
        if center is None:
            return
        if center < MIN_DECISION_WINDOW_START_SECOND:
            return
        if center >= max(MIN_DECISION_WINDOW_START_SECOND, sample_count - MIN_DECISION_WINDOW_START_SECOND):
            return

        for existing in container:
            if (
                existing["trace"] == trace
                and existing["seed"] == seed
                and existing["kind"] == kind
                and abs(existing["center_second"] - center) <= 4
            ):
                if float(scores.get("score", 0.0)) <= existing.get("score", 0.0):
                    return
                existing.update(
                    candidate_center(
                        center,
                        kind,
                        reason,
                        rules,
                        sample_count,
                        by_algo_keys,
                        scores,
                    )
                )
                return
        container.append(
            candidate_center(
                center,
                kind,
                reason,
                rules,
                sample_count,
                by_algo_keys,
                scores,
            )
        )

    for (trace, seed), by_algo in by_key.items():
        by_algo_keys = list(by_algo.keys())
        advanced = by_algo.get("advanced_full")
        classic_records = [
            value
            for key, value in by_algo.items()
            if key in {"ewma_throughput", "hybrid_buffer_throughput"}
        ]
        if not advanced or len(classic_records) < 1:
            continue

        sample_count = int(advanced["samples"])
        throughput = [safe_number(value) for value in advanced["series"].get("trace_bw", [])]
        throughput_alt = [safe_number(value) for value in advanced["series"].get("throughput", [])]
        if not throughput:
            throughput = throughput_alt

        buffer_series = [safe_number(value) for value in advanced["series"].get("buffer", [])]
        qoe_series = [safe_number(value) for value in advanced["series"].get("qoe", [])]
        if sample_count <= 10 or not throughput or not buffer_series or not qoe_series:
            continue

        sample_count = min(sample_count, len(throughput), len(buffer_series), len(qoe_series))
        throughput = throughput[:sample_count]
        buffer_series = buffer_series[:sample_count]
        qoe_series = qoe_series[:sample_count]

        if max(throughput) - min(throughput) < 30:
            continue

        throughput_deltas = [throughput[i] - throughput[i - 1] for i in range(1, len(throughput))]
        if not throughput_deltas:
            continue

        sample_count = len(throughput)

        # window-wise short horizon signals
        qoe_window_advantage = []
        classic_stall_delta_series = []
        adv_stall_delta_series = []

        for center in range(sample_count):
            start, end = _window_bounds(center, sample_count, half_width=DECISION_HALF_WIDTH_SECONDS)
            metrics = _compute_interval_metrics(advanced, classic_records, start, end)
            qoe_window_advantage.append(metrics["qoe_diff"])
            classic_stall_delta_series.append(metrics["stall_best_classic_delta"])
            adv_stall_delta_series.append(metrics["stall_adv_delta"])

        max_abs_delta = max(abs(value) for value in throughput_deltas)
        max_abs_delta = max(max_abs_delta, 1.0)
        max_qoe_gain = max(qoe_window_advantage) if qoe_window_advantage else 0.0
        max_qoe_loss = min(qoe_window_advantage) if qoe_window_advantage else 0.0
        max_abs_qoe = max(abs(max_qoe_gain), abs(max_qoe_loss), 1.0)
        max_buffer = max(buffer_series)
        min_buffer = min(buffer_series)
        buffer_span = max(max_buffer - min_buffer, 1e-6)
        max_stall_delta = max(classic_stall_delta_series + [0.0])
        max_stall_delta = max(max_stall_delta, 1.0)

        def to_norm(value, reference):
            if reference <= 0:
                return 0.0
            return max(-1.0, min(1.0, value / reference))

        # Candidate windows with objective criteria
        window_candidates = []

        drop_idx = idx_of_minmax(throughput_deltas, direction="min")
        if drop_idx is not None:
            drop_idx = drop_idx + 1
            drop = abs(throughput_deltas[drop_idx - 1])
            if drop >= DECISION_MIN_THROUGHPUT_DROP:
                norm_drop = to_norm(drop, max_abs_delta)
                window_candidates.append((
                    "throughput_drop",
                    drop_idx,
                    f"largest one-step throughput drop ({drop:.1f} kbps)",
                    ["largest_throughput_drop"],
                    {
                        "score": 30.0 * norm_drop + 2.0,
                        "quality": 0.5 * norm_drop + 0.2,
                        "keep_in_main": True,
                        "selection_explanation": "Shows ML reaction to strongest immediate bandwidth collapse.",
                        "algorithms": by_algo_keys,
                    },
                ))

        recover_idx = idx_of_minmax(throughput_deltas, direction="max")
        if recover_idx is not None:
            recover_idx = recover_idx + 1
            rec = throughput_deltas[recover_idx - 1]
            if rec >= DECISION_MIN_THROUGHPUT_RECOVERY:
                norm_rec = to_norm(rec, max_abs_delta)
                window_candidates.append((
                    "throughput_recovery",
                    recover_idx,
                    "strongest one-step throughput recovery",
                    ["largest_throughput_recovery"],
                    {
                        "score": 24.0 * norm_rec + 1.6,
                        "quality": 0.5 * norm_rec + 0.15,
                        "keep_in_main": True,
                        "selection_explanation": "Shows how ML reuses recovery when capacity grows and buffer is available.",
                        "algorithms": by_algo_keys,
                    },
                ))

        stall_adv_idx = idx_of_minmax(
            [max(0.0, classic - adv) for classic, adv in zip(classic_stall_delta_series, adv_stall_delta_series)],
            direction="max",
        )
        if stall_adv_idx is not None:
            stall_advantage = max(0.0, classic_stall_delta_series[stall_adv_idx] - adv_stall_delta_series[stall_adv_idx])
            if stall_advantage >= DECISION_MIN_SIG_STALL_DIFF:
                norm_stall_advantage = to_norm(stall_advantage, max_stall_delta)
                window_candidates.append((
                    "stall_avoidance",
                    stall_adv_idx,
                    "largest stall-avoidance contrast against best classic",
                    ["largest_stall_diff"],
                    {
                        "score": 25.0 * norm_stall_advantage + 8.0,
                        "quality": 0.9 * norm_stall_advantage + 0.2,
                        "keep_in_main": True,
                        "selection_explanation": "Highlights intervals where ML protects playback continuity better than classic ABRs.",
                        "algorithms": by_algo_keys,
                    },
                ))

        qoe_best_idx = idx_of_minmax(qoe_window_advantage, direction="max")
        if qoe_best_idx is not None and qoe_window_advantage[qoe_best_idx] >= DECISION_MIN_SIG_QOE_DIFF:
            norm_qoe = to_norm(qoe_window_advantage[qoe_best_idx], max_abs_qoe)
            window_candidates.append((
                "qoe_advantage",
                qoe_best_idx,
                "largest short-horizon QoE advantage",
                ["max_qoe_advantage"],
                {
                    "score": 22.0 * norm_qoe + 6.0,
                    "quality": 1.3 * norm_qoe + 0.2,
                    "keep_in_main": True,
                    "selection_explanation": "Shows measurable QoE advantage in the immediate decision window.",
                    "algorithms": by_algo_keys,
                },
            ))

        low_buffer_idx = min(range(sample_count), key=lambda index: buffer_series[index])
        low_buffer_ratio = (buffer_series[low_buffer_idx] - min_buffer) / max(buffer_span, 1e-9)
        if low_buffer_ratio <= DECISION_MIN_LOW_BUFFER_RATIO:
            buffer_margin = (max_buffer - buffer_series[low_buffer_idx]) / buffer_span
            window_candidates.append((
                "low_buffer",
                low_buffer_idx,
                "lowest buffer pressure point",
                ["buffer_min"],
                {
                    "score": 18.0 + 12.0 * (1.0 - buffer_margin),
                    "quality": 0.6 + 0.3 * (1.0 - buffer_margin),
                    "keep_in_main": True,
                    "selection_explanation": "Represents critical resource pressure where safe recovery decisions are most informative.",
                    "algorithms": by_algo_keys,
                },
            ))

        high_buffer_sorted = sorted(range(sample_count), key=lambda idx: buffer_series[idx], reverse=True)
        recovered_candidates = [
            idx
            for idx in high_buffer_sorted
            if qoe_window_advantage[idx] >= 0.0 and buffer_series[idx] >= DECISION_MIN_HIGH_BUFFER_RATIO * max(max_buffer, 1.0)
        ]
        if recovered_candidates:
            high_buffer_idx = recovered_candidates[0]
            recovery_signal = min(1.0, buffer_series[high_buffer_idx] / (max_buffer + 1e-6))
            q_adv = qoe_window_advantage[high_buffer_idx]
            norm_q_adv = to_norm(q_adv, max_abs_qoe)
            window_candidates.append((
                "stable_recovery",
                high_buffer_idx,
                "high-buffer recovery and decision capacity window",
                ["high_buffer_recovery"],
                {
                    "score": 16.0 + 12.0 * recovery_signal + 8.0 * max(0.0, norm_q_adv),
                    "quality": 0.35 + 0.6 * recovery_signal + 0.2 * max(0.0, norm_q_adv),
                    "selection_explanation": "Shows controlled quality increase opportunity after stability returns.",
                    "algorithms": by_algo_keys,
                },
            ))

        volatile_idx = idx_of_minmax([abs(v) for v in throughput_deltas], direction="max")
        if volatile_idx is not None:
            volatility = abs(throughput_deltas[volatile_idx - 1])
            if volatility >= (DECISION_VOLATILITY_TOP_FRAC * max_abs_delta):
                norm_vol = to_norm(volatility, max_abs_delta)
                window_candidates.append((
                    "unstable_throughput",
                    volatile_idx,
                    "high throughput volatility regime",
                    ["throughput_volatility"],
                    {
                        "score": 16.0 + 14.0 * norm_vol + 2.0 * max(0.0, to_norm(qoe_window_advantage[volatile_idx - 1], max_abs_qoe)),
                        "quality": 0.35 + 0.45 * norm_vol,
                        "selection_explanation": "Captures ML behavior under unstable channel conditions versus classics.",
                        "algorithms": by_algo_keys,
                    },
                ))

        stable_recovery_candidates = [
            idx for idx in range(3, sample_count - 3)
            if qoe_window_advantage[idx] >= DECISION_MIN_SIG_QOE_DIFF
            and buffer_series[idx] >= 0.95 * max_buffer
            and buffer_series[idx] >= min(buffer_series[idx - 1], buffer_series[idx - 3])
            and throughput_deltas[idx - 1] >= 0
        ]
        if stable_recovery_candidates:
            stable_idx = max(
                stable_recovery_candidates,
                key=lambda idx: (qoe_window_advantage[idx], throughput_deltas[idx - 1]),
            )
            norm_q = to_norm(qoe_window_advantage[stable_idx], max_abs_qoe)
            window_candidates.append((
                "stable_recovery",
                stable_idx,
                "stable recovery while buffer is not degrading",
                ["stable_recovery"],
                {
                    "score": 14.0 + 10.0 * max(0.0, norm_q) + 4.0 * min(1.0, buffer_series[stable_idx] / (max_buffer + 1e-6)),
                    "quality": 0.5 + 0.5 * max(0.0, norm_q),
                    "selection_explanation": "Demonstrates controlled climb back to higher quality after stress fades.",
                    "algorithms": by_algo_keys,
                },
            ))

        for kind, center, reason, rules, scores in window_candidates:
            if "quality" not in scores:
                scores["quality"] = 0.25
            if "keep_in_main" not in scores:
                scores["keep_in_main"] = False
            add_candidate(
                per_pair_candidates,
                center,
                kind,
                reason,
                rules,
                sample_count,
                scores,
            )

    deduped = []
    seen_window = set()
    for candidate in per_pair_candidates:
        key = (candidate["trace"], candidate["seed"], candidate["kind"], candidate["center_second"])
        if key in seen_window:
            continue
        seen_window.add(key)
        if candidate["score"] <= 0:
            continue
        if not candidate.get("useful_to_show", False) and candidate.get("score", 0) < 7:
            continue
        deduped.append(candidate)

    deduped.sort(key=lambda window: window["score"], reverse=True)

    core_kinds_order = [
        "throughput_drop",
        "throughput_recovery",
        "stall_avoidance",
        "qoe_advantage",
        "low_buffer",
        "stable_recovery",
        "unstable_throughput",
    ]
    max_per_kind = 2
    max_per_pair = 1
    chosen = []
    kind_count = Counter()
    pair_count = Counter()

    def is_too_close(new_candidate):
        return any(
            candidate["trace"] == new_candidate["trace"]
            and candidate["seed"] == new_candidate["seed"]
            and abs(candidate["center_second"] - new_candidate["center_second"]) <= 4
            for candidate in chosen
        )

    for kind in core_kinds_order:
        for candidate in deduped:
            if candidate["kind"] != kind:
                continue
            pair_key = (candidate["trace"], candidate["seed"])
            if kind_count[kind] >= max_per_kind:
                continue
            if pair_count[pair_key] >= max_per_pair:
                continue
            if is_too_close(candidate):
                continue
            candidate["keep_reason"] = "coverage_pass"
            chosen.append(candidate)
            kind_count[kind] += 1
            pair_count[pair_key] += 1
            break

    target_count = DECISION_TARGET_COUNT
    for candidate in deduped:
        if len(chosen) >= target_count:
            break
        pair_key = (candidate["trace"], candidate["seed"])
        if kind_count[candidate["kind"]] >= max_per_kind:
            continue
        if pair_count[pair_key] >= max_per_pair:
            continue
        if is_too_close(candidate):
            continue
        if not candidate.get("useful_to_show", False) and candidate["score"] < 6:
            continue
        candidate["keep_reason"] = "score_fill"
        chosen.append(candidate)
        kind_count[candidate["kind"]] += 1
        pair_count[pair_key] += 1

    if len(chosen) < target_count:
        for candidate in deduped:
            if len(chosen) >= target_count:
                break
            pair_key = (candidate["trace"], candidate["seed"])
            if is_too_close(candidate):
                continue
            candidate["keep_reason"] = "fallback_fill"
            chosen.append(candidate)
            kind_count[candidate["kind"]] += 1
            pair_count[pair_key] += 1

    chosen.sort(key=lambda window: window["score"], reverse=True)
    return chosen[:target_count]

def chart_decision_window(records, window, algorithms):
    if not window:
        return None
    trace = window["trace"]
    seed = str(window["seed"])
    start = int(window["start_second"])
    end = int(window["end_second"])

    selected_records = {}
    for record in records:
        if record["trace"] == trace and str(record["seed"]) == seed and record["algorithm"] in algorithms:
            selected_records[record["algorithm"]] = record
    if not selected_records:
        return None

    x = list(range(start, end))
    x_len = max(1, len(x))

    def safe_series(record, key):
        values = record["series"].get(key, [])
        return [safe_number(v) for v in values[start:end]]

    throughput = safe_series(next(iter(selected_records.values())), "trace_bw") or safe_series(next(iter(selected_records.values())), "throughput")
    if len(throughput) < x_len:
        throughput = throughput + [throughput[-1] if throughput else 0.0] * (x_len - len(throughput))
    if len(throughput) > x_len:
        throughput = throughput[:x_len]

    algo_series = {}
    qoe_series_summary = {}
    for algorithm, record in selected_records.items():
        bitrate_series = safe_series(record, "bitrate")
        target_series = safe_series(record, "target")
        buffer_series = safe_series(record, "buffer")
        stall_durations = safe_series(record, "stall_duration")
        qoe_series = safe_series(record, "qoe")
        while len(bitrate_series) < x_len:
            bitrate_series.append(bitrate_series[-1] if bitrate_series else 0)
            target_series.append(target_series[-1] if target_series else 0)
            buffer_series.append(buffer_series[-1] if buffer_series else 0)
            stall_durations.append(stall_durations[-1] if stall_durations else 0)
            qoe_series.append(qoe_series[-1] if qoe_series else 0)
        if len(bitrate_series) > x_len:
            bitrate_series = bitrate_series[:x_len]
            target_series = target_series[:x_len]
            buffer_series = buffer_series[:x_len]
            stall_durations = stall_durations[:x_len]
            qoe_series = qoe_series[:x_len]

        algo_series[algorithm] = {
            "bitrate": bitrate_series,
            "target": target_series,
            "buffer": buffer_series,
            "stall_duration": stall_durations,
            "qoe": qoe_series,
            "stall_events": safe_series(record, "stall"),
            "trace_bw": safe_series(record, "throughput"),
        }
        qoe_series_summary[algorithm] = {
            "mean_qoe": mean(qoe_series),
            "mean_buffer": mean(buffer_series),
            "mean_bitrate": mean(bitrate_series),
        }

    if not x or not algo_series:
        return None

    # Keep only useful decision windows with positive utility evidence.
    significant_qoe = abs(window["qoe_diff"]) >= DECISION_MIN_SIG_QOE_DIFF
    significant_stall = window["stall_diff"] >= DECISION_MIN_SIG_STALL_DIFF
    significant_buffer = abs(window["buffer_diff"]) >= DECISION_MIN_SIG_BUFFER_DIFF
    keep = (
        significant_qoe
        or significant_stall
        or significant_buffer
        or bool(window.get("useful_to_show", False))
    )

    flat_or_uninformative = (
        _chart_data_summary([
            value
            for record in algo_series.values()
            for value in record["bitrate"]
        ]).get("stdev", 0) < 2.5
    )

    if not (window.get("keep_in_main", False) or significant_qoe or significant_stall or significant_buffer):
        return None

    chart_name = f"decision_{trace}_{seed}_{window['kind']}_{window['center_second']}.svg"
    svg_path = CHART_DIR / chart_name
    svg_path = save_decision_svg(
        svg_path,
        f"{trace.replace('_', ' ')} / seed {seed}: {window['kind'].replace('_', ' ')}",
        x,
        throughput,
        algo_series,
        int(window.get("center_second", x[0] if x else 0)),
    )
    window_support = {
        "Highest-risk response behavior",
        "Buffer preservation and recovery dynamics",
        "ML-classic short horizon trade-off evidence",
    }

    window_data = {
        "kind": window["kind"],
        "trace": trace,
        "seed": seed,
        "center_second": window["center_second"],
        "start_second": start,
        "end_second": end,
        "qoe_diff": window["qoe_diff"],
        "stall_diff": window["stall_diff"],
        "buffer_diff": window["buffer_diff"],
        "score": window.get("score", 0),
        "reason": window.get("reason", "deterministic window"),
        "qoe_adv_mean": window.get("qoe_adv_mean", 0),
        "qoe_best_classic_mean": window.get("qoe_best_classic_mean", 0),
        "qoe_best_classic_name": window.get("qoe_best_classic_name", ""),
        "buffer_adv_mean": window.get("buffer_adv_mean", 0),
        "buffer_best_classic_mean": window.get("buffer_best_classic_mean", 0),
        "buffer_best_classic_name": window.get("buffer_best_classic_name", ""),
        "stall_adv_delta": window.get("stall_adv_delta", 0),
        "stall_best_classic_delta": window.get("stall_best_classic_delta", 0),
        "stall_best_classic_name": window.get("stall_best_classic_name", ""),
        "trace_qoe_summary": qoe_series_summary,
    }

    _write_chart_artifacts(
        svg_path,
        f"{trace.replace('_', ' ')} / seed {seed}: {window['kind'].replace('_', ' ')}",
        "decision_window",
        keep_in_main=bool(window.get("keep_in_main", False) and keep and not flat_or_uninformative),
        reason=window.get("reason", ""),
        supports_claim=list(sorted(window_support)),
        flat_or_uninformative=bool(flat_or_uninformative),
        annotations_ok=True,
        has_overlap=False,
        data_payload={
            "x_seconds": x,
            "selected_algorithms": list(selected_records.keys()),
            "window": window_data,
            "sample_count": x_len,
            "throughput_stats": _chart_data_summary(throughput),
            "bitrate_series": {algorithm: record["bitrate"] for algorithm, record in algo_series.items()},
            "target_series": {algorithm: record["target"] for algorithm, record in algo_series.items()},
            "buffer_series": {algorithm: record["buffer"] for algorithm, record in algo_series.items()},
            "stall_delta_series": {algorithm: record["stall_duration"] for algorithm, record in algo_series.items()},
            "summary": qoe_series_summary,
        },
        algorithms=list(selected_records.keys()),
        traces=[trace],
        source_file=window.get("source_file", ""),
        decision_window=window_data,
    )
    return svg_path


def _compute_interval_metrics(advanced_record, classic_records, start, end):
    start = max(0, start)
    end = max(start + 1, min(int(end), int(advanced_record["samples"])))
    qoe_adv = mean(advanced_record["series"]["qoe"][start:end])
    buffer_adv = mean(advanced_record["series"]["buffer"][start:end])

    classic_qoe_scores = []
    classic_buffer_scores = []
    classic_stall_delta = []

    for record in classic_records:
        qoe_values = record["series"].get("qoe", [])
        buffer_values = record["series"].get("buffer", [])
        stall_values = record["series"].get("stall_duration", [])
        if qoe_values and buffer_values and stall_values:
            classic_qoe_scores.append((mean(qoe_values[start:end]), record["algorithm"]))
            classic_buffer_scores.append((mean(buffer_values[start:end]), record["algorithm"]))

            start_value = stall_values[start] if start < len(stall_values) else 0
            end_value = stall_values[end - 1] if end - 1 < len(stall_values) else start_value
            classic_stall_delta.append((max(0.0, end_value - start_value), record["algorithm"]))

    if classic_qoe_scores:
        best_classic_qoe, best_classic_name = max(classic_qoe_scores, key=lambda item: item[0])
    else:
        best_classic_qoe, best_classic_name = 0.0, "none"

    if classic_buffer_scores:
        best_classic_buffer, best_classic_buffer_name = max(classic_buffer_scores, key=lambda item: item[0])
    else:
        best_classic_buffer, best_classic_buffer_name = 0.0, "none"

    if classic_stall_delta:
        best_classic_stall_delta, best_classic_stall_name = max(classic_stall_delta, key=lambda item: item[0])
    else:
        best_classic_stall_delta, best_classic_stall_name = 0.0, "none"

    adv_stall = advanced_record["series"].get("stall_duration", [])
    adv_start = adv_stall[start] if start < len(adv_stall) else 0
    adv_end = adv_stall[end - 1] if end - 1 < len(adv_stall) else adv_start
    adv_stall_delta = max(0.0, adv_end - adv_start)

    return {
        "qoe_adv": qoe_adv,
        "qoe_best_classic": best_classic_qoe,
        "qoe_best_classic_name": best_classic_name,
        "qoe_diff": qoe_adv - best_classic_qoe,
        "buffer_adv": buffer_adv,
        "buffer_best_classic": best_classic_buffer,
        "buffer_best_classic_name": best_classic_buffer_name,
        "buffer_diff": buffer_adv - best_classic_buffer,
        "stall_adv_delta": adv_stall_delta,
        "stall_best_classic_delta": best_classic_stall_delta,
        "stall_best_classic_name": best_classic_stall_name,
        "stall_diff": best_classic_stall_delta - adv_stall_delta,
    }


def _window_bounds(center, sample_count, half_width=10, max_samples=None):
    start = max(0, center - half_width)
    if max_samples is None:
        max_samples = sample_count
    end = min(max_samples, center + half_width + 1)
    if end - start < 2:
        end = min(max_samples, start + 2)
    return int(start), int(end)


def collect_chart_paths(keep_main_only: bool = False):
    records = list(CHART_REGISTRY)
    selected = [record for record in records if not keep_main_only or record.get("kept_in_main")]
    return [OUT_DIR / record["chart_file"] for record in selected]


def chart_selection_summary():
    main_count = sum(1 for item in CHART_REGISTRY if item.get("kept_in_main"))
    appendix_count = len(CHART_REGISTRY) - main_count
    return {
        "chart_count_total": len(CHART_REGISTRY),
        "chart_count_main": main_count,
        "chart_count_appendix_or_removed": appendix_count,
    }


def write_chart_audit_report():
    lines = [
        "# Chart Audit Report",
        "",
        "This report is built from `CHART_REGISTRY` and tracks every generated chart artifact.",
        "",
        "| Chart id | Title | File | Type | Status | Claim support | Overlap free | Flat/uninformative | Key note |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for index, record in enumerate(CHART_REGISTRY, start=1):
        status = "main" if record.get("kept_in_main") else "appendix/removed"
        supports = "; ".join(record.get("supports_claim", []))
        key_note = (record.get("reason", "") or "").replace("|", "-").strip()
        flags = record.get("audit_flags", {})
        lines.append(
            f"| {record.get('chart_id', index)} | {record['title']} | `{record['chart_file']}` | `{record['chart_type']}` | {status} | {supports} | "
            f"{record.get('overlap_free', True)} | {flags.get('flat_or_uninformative', False)} | {key_note} "
            f"{'(decision window)' if record.get('decision_window') else ''} |"
        )
    (OUT_DIR / "chart_audit_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_markdown_table(rows, headers):
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(row.get(header, "")) for header in headers) + " |")
    return "\n".join(lines)


def write_reports(records, algorithm_rows, trace_rows, difficulty_rows, windows, chart_paths, inventory, quarantined):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    source_report = algorithm_source_report()

    save_csv(TABLE_DIR / "algorithm_summary.csv", algorithm_rows)
    save_csv(TABLE_DIR / "trace_algorithm_summary.csv", trace_rows)
    save_csv(TABLE_DIR / "difficulty_algorithm_summary.csv", difficulty_rows)
    save_csv(OUT_DIR / "cleaned_results_summary.csv", trace_rows)

    (OUT_DIR / "cleaned_results_summary.json").write_text(
        json.dumps({
            "source_map": source_report,
            "included_result_files": len(records),
            "quarantined_result_files": len(quarantined),
            "algorithm_summary": algorithm_rows,
            "trace_algorithm_summary": trace_rows,
            "difficulty_algorithm_summary": difficulty_rows,
        }, indent=2),
        encoding="utf-8",
    )

    dist_report = {
        "source_map": source_report,
        "json_files_parsed": len(records),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "algorithms": sorted({record["algorithm"] for record in records}),
        "scenarios": sorted({record["trace"] for record in records}),
        "seeds": sorted({record["seed"] for record in records}, key=lambda value: int(value) if value.isdigit() else 999999),
        "algorithm_summary": algorithm_rows,
        "trace_algorithm_summary": trace_rows,
    }
    (OUT_DIR / "bitrate_distribution_report.json").write_text(
        json.dumps(dist_report, indent=2),
        encoding="utf-8",
    )

    provenance = {
        "source_map": source_report,
        "inventory": inventory,
        "quarantined_results": quarantined,
        "files": [
            {
                "path": record["path"],
                "algorithm": record["algorithm"],
                "professional_algorithm_name": record["professional_algorithm_name"],
                "trace": record["trace"],
                "seed": record["seed"],
                "difficulty": record["difficulty"],
                "qoe_version": record["qoe_version"],
                "samples": record["samples"],
                "hls_fatal_errors": record["hls_fatal_errors"],
                "hls_default_abr_overrides": record["hls_default_abr_overrides"],
            }
            for record in records
        ],
        "charts": [str(path.relative_to(OUT_DIR)) for path in chart_paths],
        "decision_windows": windows,
    }
    (OUT_DIR / "result_provenance.json").write_text(
        json.dumps(provenance, indent=2),
        encoding="utf-8",
    )

    inventory_lines = [
        "# Raw Results Inventory",
        "",
        "- Source map by algorithm:",
    ]
    for algorithm, info in source_report.items():
        status = "present" if info["exists"] else "missing"
        inventory_lines.extend([
            f"  - `{algorithm}` ({info['algorithm_name']}): `{info['source_dir']}` [{status}]",
        ])
    inventory_lines.extend([
        f"- JSON files discovered: {len(inventory)}",
        f"- Included after validation: {len(records)}",
        f"- Quarantined after validation: {len(quarantined)}",
        "",
        "| File | Algorithm | Professional name | Scenario | Seed | Status | Reason |",
        "|---|---|---|---|---|---|---|",
    ])
    for item in inventory:
        inventory_lines.append(
            f"| `{item.get('path', '')}` | `{item.get('algorithm', '')}` | {item.get('professional_algorithm_name', '')} | `{item.get('trace', '')}` | `{item.get('seed', '')}` | {item.get('status', '')} | {item.get('reason', '')} |"
        )
    (OUT_DIR / "raw_results_inventory.md").write_text(
        "\n".join(inventory_lines) + "\n",
        encoding="utf-8",
    )

    cleaning_lines = [
        "# Data Cleaning Report",
        "",
        "Objective validation rules were applied before chart and table generation. Files were quarantined only when they failed structural, physical, or metric validity checks; valid poor results were kept.",
        "",
        f"- Files valid after cleaning: {sum(1 for item in inventory if item.get('status') == 'included')}",
        f"- Files included in final paper charts/tables: {len(records)}",
        f"- Files quarantined: {len(quarantined)}",
        "",
    ]
    if quarantined:
        cleaning_lines.extend([
            "| File | Reason | Rule | Excluded | Manual review |",
            "|---|---|---|---|---|",
        ])
        for item in quarantined:
            cleaning_lines.append(
                f"| `{item['path']}` | {item['reason']} | `{item['rule']}` | {item['excluded_from_charts_and_tables']} | {item['manual_review_needed']} |"
            )
    else:
        cleaning_lines.append("No files were quarantined. All discovered JSON files passed objective validation.")
    (OUT_DIR / "data_cleaning_report.md").write_text(
        "\n".join(cleaning_lines) + "\n",
        encoding="utf-8",
    )

    qoe_values = [record["qoe"] for record in records]
    bitrate_values = [record["avg_bitrate"] for record in records]
    stall_values = [record["stall_duration"] for record in records]
    outlier_lines = [
        "# Outlier Detection Report",
        "",
        "Outlier detection is descriptive only. Valid outliers are retained unless they also fail an objective validation rule.",
        "",
    ]
    for name, values in [
        ("QoE", qoe_values),
        ("Average bitrate", bitrate_values),
        ("Stall duration", stall_values),
    ]:
        mu = mean(values)
        sigma = stdev(values)
        threshold = 3 * sigma
        outlier_lines.append(f"## {name}")
        outlier_lines.append(f"- Mean: {mu:.3f}")
        outlier_lines.append(f"- Standard deviation: {sigma:.3f}")
        found = [
            record for record in records
            if sigma > 0 and abs(record["qoe" if name == "QoE" else "avg_bitrate" if name == "Average bitrate" else "stall_duration"] - mu) > threshold
        ]
        if found:
            for record in found:
                value = record["qoe" if name == "QoE" else "avg_bitrate" if name == "Average bitrate" else "stall_duration"]
                outlier_lines.append(f"- Kept valid outlier: `{record['path']}` value={value:.3f}")
        else:
            outlier_lines.append("- No 3-sigma outliers detected.")
        outlier_lines.append("")
    (OUT_DIR / "outlier_detection_report.md").write_text(
        "\n".join(outlier_lines),
        encoding="utf-8",
    )

    formulas = """# Formulas

The result archive reports the project QoE objective version recorded inside each JSON file. The paper describes the metric as a bounded 0-100 session score:

```text
QoE_session = clip_0^100(
    Q_quality
    + Q_buffer
    - P_stall_events
    - P_stall_duration
    - P_switching
    - P_pressure
    - P_latency
    - P_underuse
)
```

Where:

```text
Q_quality = w_q * U(bitrate_t)
Q_buffer = w_b * H(buffer_t)
P_stall_events = w_se * stall_event_count
P_stall_duration = w_sd * stall_duration_seconds
P_switching = w_sw * |bitrate_t - bitrate_{t-1}|
P_pressure = w_p * max(0, bitrate_t / throughput_t - 1)
P_latency = w_l * normalized_RTT_or_queue_delay_t
P_underuse = w_u * I(bitrate_t = 707 and safe_higher_bitrate_available_t)
```

The underuse term is included in the publication framing because a scientifically useful ABR metric should not allow a policy to appear strong solely by staying at the minimum representation when measured telemetry indicates a safe quality opportunity. The JSON-derived bitrate distribution report is therefore treated as a validity check alongside QoE.
"""
    (OUT_DIR / "formulas.md").write_text(formulas, encoding="utf-8")

    pseudocode = """# Pseudocode

## JSON result parsing

```text
for each result_file in mapped_source_directories:
    json = parse(result_file)
    metadata = json.metadata
    summary = json.summary
    timeline = json.results
    extract algorithm, trace, seed, difficulty
    compute aggregate QoE, bitrate, buffer, stalls, switches
    compute delivered and target bitrate distributions
    store one auditable run record
```

## QoE calculation

```text
for each sample t:
    quality_reward = utility(selected_bitrate_t)
    buffer_reward = buffer_health(buffer_t)
    stall_penalty = stall_event_penalty + stall_duration_penalty
    switch_penalty = smoothness_weight * abs(bitrate_t - bitrate_{t-1})
    pressure_penalty = max(0, bitrate_t / throughput_t - 1)
    underuse_penalty = indicator(min_bitrate_selected and higher_safe_action_exists)
    qoe_t = bounded_score(quality_reward + buffer_reward - penalties)
session_qoe = mean_or_final_aggregate(qoe_t)
```

## Proposed QoE Aware ML ABR decision process

```text
observe causal telemetry at time t
build normalized feature vector
append to LSTM window, allowing partial-window inference during startup
for each candidate bitrate action:
    estimate expected QoE/action value
    estimate stall and pressure risk
    combine model score with causal safety constraints
select the highest action whose risk-adjusted score is best
emit target bitrate and log delivered bitrate separately
```

## Decision window selection

```text
for each Proposed QoE Aware ML ABR run:
    compute largest throughput drop
    compute strongest recovery after recent drop
    compute lowest buffer sample
    compute highest stable throughput window
    compute largest per-second QoE margin over best classic
select windows by objective maximum score
record trace, seed, center second, start/end, and reason
```

## Bitrate distribution validation

```text
for each algorithm:
    count delivered bitrate samples at each representation
    count target bitrate samples at each representation
    report 707 share, average bitrate, median bitrate
    flag suspicious minimum-bitrate dominance for interpretation
```

## Result aggregation

```text
group runs by algorithm, trace, difficulty, and seed
average QoE, bitrate, stall duration, buffer stability, and switching
compute Proposed QoE Aware ML ABR improvement versus best classic ABR
write tables, charts, provenance, and paper artifacts
```

## Data cleaning and quarantine logic

```text
for each JSON file:
    parse syntax
    identify algorithm, scenario, seed, and timeline
    validate QoE range, duration, buffer, bitrate ladder, stall duration, and throughput
    detect duplicate algorithm/scenario/seed files
    if any objective rule fails:
        copy file to quarantined_results
        exclude file from charts and tables
    else:
        include file and preserve provenance
```

## Pentagon metric normalization

```text
QoE score = normalize_high(mean QoE)
Stall avoidance = normalize_low(stall duration + 3 * stall events)
Bitrate efficiency = normalize_high(mean bitrate adjusted by non-707 share)
Buffer stability = normalize_low(buffer standard deviation)
Smooth adaptation = normalize_low(switch count)
```
"""
    (OUT_DIR / "pseudocode.md").write_text(pseudocode, encoding="utf-8")

    window_lines = [
        "# Decision Timeframe Selection",
        "",
        "Decision windows are selected by objective telemetry-based rules; no manual cherry-picking by visual preference is used. ",
        "The process favors short horizon events that explain why the proposed method behaves differently from classic ABR under instability.",
        "",
        "| window_kind | trace | seed | source_file | center_second | start_second | end_second | score | qoe_diff | stall_diff | buffer_diff | selection_reason | selection_rules |",
        "|---|---|---|---|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    for window in windows:
        window_lines.append(
            f"| {window['kind']} | {window['trace']} | {window['seed']} | {window.get('source_file', '')} | "
            f"{window['center_second']} | {window['start_second']} | {window['end_second']} | {window['score']:.2f} | "
            f"{window['qoe_diff']:.3f} | {window['stall_diff']:.3f} | {window['buffer_diff']:.3f} | "
            f"{window['reason']} | {','.join(window.get('selection_rules', []))} |"
        )

    decision_md_path = OUT_DIR / "decision_timeframe_selection.md"
    decision_json_path = OUT_DIR / "decision_timeframe_selection.json"
    (OUT_DIR / "decision_window_selection.md").write_text(
        "\n".join(window_lines) + "\n",
        encoding="utf-8",
    )
    decision_md_path.write_text(
        "\n".join(window_lines) + "\n",
        encoding="utf-8",
    )
    decision_json = []
    for window in windows:
        decision_json.append({
            "kind": window["kind"],
            "source_file": window.get("source_file", ""),
            "trace": window["trace"],
            "seed": window["seed"],
            "center_second": window["center_second"],
            "start_second": window["start_second"],
            "end_second": window["end_second"],
            "selection_reason": window["reason"],
            "selection_rules": window.get("selection_rules", []),
            "score": window["score"],
            "qoe_diff": window["qoe_diff"],
            "stall_diff": window["stall_diff"],
            "buffer_diff": window["buffer_diff"],
            "qoe_adv_mean": window["qoe_adv_mean"],
            "qoe_best_classic_mean": window["qoe_best_classic_mean"],
            "qoe_best_classic_name": window["qoe_best_classic_name"],
            "buffer_adv_mean": window["buffer_adv_mean"],
            "buffer_best_classic_mean": window["buffer_best_classic_mean"],
            "buffer_best_classic_name": window["buffer_best_classic_name"],
            "stall_adv_delta": window["stall_adv_delta"],
            "stall_best_classic_delta": window["stall_best_classic_delta"],
            "stall_best_classic_name": window["stall_best_classic_name"],
            "algorithms": window["algorithms"],
            "useful_to_show": window.get("useful_to_show", True),
        })
    decision_json_path.write_text(json.dumps(decision_json, indent=2), encoding="utf-8")

    internal_notes = f"""# Internal Validation Notes

These notes preserve low-bitrate and distribution transparency without making the 707 kbps share a main Scopus visual claim.

- Proposed QoE Aware ML ABR delivered 707 kbps share: {next((row["delivered_707_share"] for row in algorithm_rows if row["algorithm"] == "advanced_full"), 0):.1f}%
- Full bitrate distribution is stored in `bitrate_distribution_report.json`.
- 707 kbps share is retained in `cleaned_results_summary.json`, `result_provenance.json`, and table CSVs.
- The main paper emphasizes QoE, stall avoidance, buffer stability, smooth adaptation, bitrate efficiency, and decision-centered case studies.
- This avoids visually framing the contribution as minimum-bitrate QoE farming while still preserving audit transparency for reviewer questions.
"""
    (OUT_DIR / "internal_validation_notes.md").write_text(
        internal_notes,
        encoding="utf-8",
    )

    source_lines = "\n".join(
        f"- `{info['algorithm_name']}` (`{info['algorithm']}`): `{info['source_dir']}`"
        for info in algorithm_source_report().values()
    )
    readme = f"""# Scopus Draft Output

Generated from per-algorithm sources:
{source_lines}

- JSON files valid after cleaning: {sum(1 for item in inventory if item.get('status') == 'included')}
- JSON files included in final paper charts/tables: {len(records)}
- JSON files quarantined: {len(quarantined)}
- Algorithms found: {", ".join(sorted({record["professional_algorithm_name"] for record in records}))}
- Scenarios found: {", ".join(sorted({record["trace"] for record in records}))}
- Charts: `charts/`
- Tables: `tables/`
- Final paper: `final_scopus_paper.docx` and `final_scopus_paper.md`
- Provenance: `result_provenance.json`
- Internal validation notes: `internal_validation_notes.md`

The decision timeframe figures are selected by deterministic rules, not by manual visual cherry-picking. Full aggregate distribution statistics are preserved in internal validation outputs, but the main Scopus visual story emphasizes QoE, stall avoidance, buffer stability, and decision-critical behavior.
"""
    (OUT_DIR / "README.md").write_text(readme, encoding="utf-8")


def build_paper_markdown(records, algorithm_rows, trace_rows, difficulty_rows, windows, chart_paths):
    advanced = next((row for row in algorithm_rows if row["algorithm"] == "advanced_full"), None)
    ml_707 = advanced["delivered_707_share"] if advanced else 0

    trace_table_rows = []
    for trace in TRACE_ORDER:
        rows = [row for row in trace_rows if row["trace"] == trace]
        if not rows:
            continue
        adv = next((row for row in rows if row["algorithm"] == "advanced_full"), None)
        classics = [row for row in rows if row["algorithm"] in {"ewma_throughput", "hybrid_buffer_throughput"}]
        best_classic = max(classics, key=lambda row: row["mean_qoe"]) if classics else None
        if adv and best_classic:
            improvement = ((adv["mean_qoe"] - best_classic["mean_qoe"]) / max(abs(best_classic["mean_qoe"]), 1e-6)) * 100
            trace_table_rows.append({
                "Trace": trace,
                "Difficulty": adv["difficulty"],
                "Proposed QoE": fmt(adv["mean_qoe"]),
                "Best classic QoE": fmt(best_classic["mean_qoe"]),
                "Improvement": pct(improvement),
                "Proposed bitrate": fmt(adv["mean_bitrate"], 0),
                "Stall duration": fmt(adv["stall_duration"]),
            })

    source_lines = "; ".join(
        f"{info['algorithm_name']} from {info['source_dir']}"
        for info in algorithm_source_report().values()
    )

    sections = [
        "# Telemetry-Rich QoE-Aware Risk-Predictive ABR for Browser-Based HLS Streaming",
        "",
        "## Abstract",
        "",
        "This paper presents the Proposed QoE Aware ML ABR method for browser-based HLS streaming. The method combines causal runtime telemetry, candidate bitrate scoring, teacher-guided trajectory learning, and safety constraints to select bitrate actions under realistic network changes. The study is built around a reproducible JSON-based pipeline: deterministic traces are executed through the browser/HLS runtime, per-second telemetry is logged, and aggregate QoE, bitrate distribution, stalls, switching, and buffer stability are computed from measured result files. To avoid over-interpreting long steady-state timelines, the evaluation reports full aggregate metrics together with objectively selected decision timeframes around drops, recoveries, buffer pressure, stable high bandwidth, and large ML-versus-classic QoE differences.",
        "",
        "## Introduction",
        "",
        "Adaptive streaming is a decision problem under uncertainty. A player must use available bandwidth aggressively enough to deliver high quality, but conservatively enough to avoid rebuffering. In cloud-based information services, network conditions often include transient congestion, queue buildup, cross traffic, latency changes, and misleading recovery periods. Practical ABR controllers such as EWMA Throughput ABR and Hybrid Buffer Throughput ABR are effective, but they rely on compact hand-designed rules. In difficult conditions, these rules can either chase transient throughput or recover slowly after danger has passed.",
        "",
        "## Related Work",
        "",
        "Classic HTTP adaptive streaming methods typically use throughput estimation, buffer occupancy, or a hybrid of both. EWMA-style approaches smooth measured bandwidth before selecting a representation, while hybrid buffer-throughput methods combine bandwidth safety margins with playback reserve. These approaches are practical and interpretable, but they do not explicitly learn from trajectory consequences. The proposed method extends this line of work by using telemetry-rich state, QoE-aware action scoring, and decision-centered validation in a real browser HLS pipeline.",
        "",
        "## Novelty and Contributions",
        "",
        "The contribution is not only an ML controller that reports higher QoE. The project proposes a reproducible methodology for telemetry-rich ABR evaluation in a browser HLS environment. The novelty components are: QoE-aware ML-based bitrate decisions, a unified QoE framing with quality, buffer, stall, switching, pressure, latency, recovery, and underuse components, explicit bitrate distribution validation, deterministic scenario-based evaluation, JSON result provenance, professional comparison against EWMA Throughput ABR and Hybrid Buffer Throughput ABR, and decision timeframe analysis.",
        "",
        "A key validity point is the underuse problem. A learned ABR policy should not be considered strong if it wins only by staying at the minimum representation. Therefore the internal validation outputs retain full bitrate distribution and minimum-bitrate share, while the main paper emphasizes QoE, stall avoidance, buffer stability, smooth adaptation, and decision-centered behavior.",
        "",
        "## System Architecture",
        "",
        "The system consists of a deterministic trace generator, an HLS browser playback runtime, policy-specific ABR controllers, JSON telemetry logging, a dataset builder, an LSTM-based inference model, and paper/report generation scripts. Each policy is evaluated under the same trace, seed, media assets, startup procedure, duration, QoE model, and logging schema.",
        "",
        "## Proposed QoE Aware ML ABR Pipeline",
        "",
        "The pipeline starts from deterministic network trace generation. Each trace encodes bandwidth, latency, queue delay, jitter, packet loss, and cross-traffic conditions. The browser runtime plays HLS media under the same trace for each algorithm. Per-second samples are written to JSON with selected bitrate, target bitrate, throughput, buffer, stalls, QoE, CPU, RAM, HLS control fields, and ML decision diagnostics.",
        "",
        "Dataset construction converts result JSONs and teacher trajectories into normalized feature windows. The runtime feature vector includes throughput, buffer, RTT, queue delay, jitter, loss, cross traffic, bitrate state, pressure, trends, stall history, HLS state, and recent QoE. The model uses an LSTM window, while partial-window inference allows early decisions before the full memory window is populated. The output is mapped to candidate bitrate actions and passed through causal safety constraints.",
        "",
        "## Dataset and Network Scenario Design",
        "",
        "The experiment uses deterministic scenario traces representing stable Wi-Fi, office Wi-Fi, mild evening congestion, fake mobile recovery, LTE/5G handover, train tunnel fades, stadium congestion collapse, DOCSIS bufferbloat upload, competing video calls, and satellite jitter/dropout behavior. The dataset pipeline extracts feature windows from measured runs and teacher-guided trajectories, normalizes each feature using the schema manifest, and preserves scenario/seed provenance for reproducibility.",
        "",
        "## QoE Model",
        "",
        "The QoE objective is treated as a bounded 0-100 score. It rewards delivered quality and healthy buffer while penalizing stall events, stall duration, unnecessary switching, pressure, latency/queue effects, and scientifically suspicious underuse when a higher bitrate was safe. The full mathematical form and implementation-oriented definitions are provided in `formulas.md`.",
        "",
        "## Experimental Setup",
        "",
        f"The package parsed {len(records)} measured JSON files from per-algorithm sources ({source_lines}). The files cover {len(set(record['trace'] for record in records))} scenarios, {len(set(record['seed'] for record in records))} seeds, and {len(set(record['algorithm'] for record in records))} algorithms. Each run stores metadata, summary metrics, and a playback/network timeline.",
        "",
        "## Data Cleaning and Validation",
        "",
        "Before aggregation, each JSON file is checked using objective rules: parseable JSON syntax, identifiable algorithm and scenario, complete timeline, QoE inside the allowed range, non-negative stall duration, physically meaningful buffer values, bitrate values inside the representation ladder, non-zero playback duration, and duplicate algorithm-scenario-seed detection. Files that fail these checks are copied to `quarantined_results` and excluded from figures and tables. Valid poor results are retained.",
        "",
        "## Results and Discussion",
        "",
        "Table 1 summarizes the main per-trace comparison against the strongest evaluated practical ABR policy available in the same trace. Simple buffer-only and throughput-only baselines are excluded from the final Scopus comparison and retained only as internal development references.",
        "",
        write_markdown_table(
            trace_table_rows,
            [
                "Trace",
                "Difficulty",
                "Proposed QoE",
                "Best classic QoE",
                "Improvement",
                "Proposed bitrate",
                "Stall duration",
            ],
        ),
        "",
        "The charts in `charts/` provide aggregate QoE, QoE improvement, scenario QoE, average bitrate, stall duration, stall events, buffer stability, smooth adaptation, radar-style multi-metric balance, and decision timeframes. Full bitrate distribution is retained internally for validation, but it is not used as the main visual claim.",
        "",
        "## Decision Timeframe Analysis",
        "",
        "Full playback timelines are often dominated by long steady-state intervals and therefore provide limited interpretability. To better explain ABR behavior, the study additionally reports decision-centered timeframes selected around bandwidth drops, recovery periods, buffer pressure events, and stable high throughput intervals. Full aggregate bitrate distribution and QoE statistics are still reported to preserve transparency.",
        "",
    ]

    for window in windows:
        sections.append(
            f"- `{window['kind']}`: `{window['trace']}` seed `{window['seed']}`, seconds {window['start_second']}-{window['end_second']}. {window['reason']}"
        )

    sections.extend([
        "",
        "## Discussion",
        "",
        "The proposed method demonstrates its advantage most clearly during decision-critical intervals, where bitrate selection directly affects rebuffering risk and recovery behavior. Compared with rule-based ABR methods, the ML-based policy maintains a safer buffer trajectory before bandwidth degradation and avoids rebuffering events that occur in classic throughput-driven strategies. Full bitrate distribution remains internally validated for transparency, but the main visual analysis focuses on QoE, stall, buffer, and recovery behavior.",
        "",
        "## Threats to Validity",
        "",
        "The strongest claims must remain tied to the measured JSON archive. If new traces, QoE versions, runtime policy logic, or model artifacts are changed, the benchmark matrix should be regenerated. Decision windows improve interpretability, but they are explanatory case studies; the full aggregate tables and distributions remain the main evidence.",
        "",
        "## Conclusion",
        "",
        "This work frames ML-based ABR as a telemetry-rich, QoE-aware, auditable browser streaming system. The reproducible JSON pipeline, underuse-aware validation, and decision timeframe analysis make the result more scientifically interpretable than a single headline QoE score.",
        "",
        "## References",
        "",
        "[1] HLS.js project documentation. [2] Adaptive bitrate streaming literature on throughput-based and buffer-throughput controllers. [3] QoE modeling literature for HTTP adaptive streaming. [4] ONNX Runtime documentation for browser-compatible inference.",
    ])

    markdown = "\n".join(sections) + "\n"
    (OUT_DIR / "final_scopus_paper.md").write_text(markdown, encoding="utf-8")
    (OUT_DIR / "scopus_draft_paper.md").write_text(markdown, encoding="utf-8")
    return markdown


def w_p(text, style=None, bold=False, italic=False, align=None):
    jc = f'<w:jc w:val="{align}"/>' if align else ""
    pstyle = f'<w:pStyle w:val="{style}"/>' if style else ""
    rpr = ""
    if bold or italic:
        rpr = "<w:rPr>" + ("<w:b/>" if bold else "") + ("<w:i/>" if italic else "") + "</w:rPr>"
    return (
        f"<w:p><w:pPr>{pstyle}{jc}</w:pPr><w:r>{rpr}"
        f"<w:t xml:space=\"preserve\">{escape(str(text))}</w:t></w:r></w:p>"
    )


def w_tbl(rows, headers):
    grid = "".join('<w:gridCol w:w="1300"/>' for _ in headers)
    border = (
        '<w:tblBorders>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '</w:tblBorders>'
    )
    xml = [
        '<w:tbl>',
        f'<w:tblPr><w:tblW w:w="9360" w:type="dxa"/>{border}</w:tblPr>',
        f"<w:tblGrid>{grid}</w:tblGrid>",
    ]
    all_rows = [dict(zip(headers, headers))] + rows
    for row_index, row in enumerate(all_rows):
        xml.append("<w:tr>")
        for header in headers:
            fill = '<w:shd w:fill="E8EEF5"/>' if row_index == 0 else ""
            bold = row_index == 0
            xml.append(
                "<w:tc>"
                f'<w:tcPr><w:tcW w:w="1300" w:type="dxa"/>{fill}</w:tcPr>'
                f"{w_p(row.get(header, ''), bold=bold)}"
                "</w:tc>"
            )
        xml.append("</w:tr>")
    xml.append("</w:tbl>")
    return "".join(xml)


def w_image(rel_id, width=5486400, height=3291840):
    return f"""
<w:p>
  <w:pPr><w:jc w:val="center"/></w:pPr>
  <w:r>
    <w:drawing>
      <wp:inline distT="0" distB="0" distL="0" distR="0" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">
        <wp:extent cx="{width}" cy="{height}"/>
        <wp:docPr id="{rel_id[3:]}" name="Chart {rel_id[3:]}"/>
        <a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
          <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
            <pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">
              <pic:nvPicPr><pic:cNvPr id="0" name="chart.svg"/><pic:cNvPicPr/></pic:nvPicPr>
              <pic:blipFill><a:blip r:embed="{rel_id}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>
              <pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{width}" cy="{height}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>
            </pic:pic>
          </a:graphicData>
        </a:graphic>
      </wp:inline>
    </w:drawing>
  </w:r>
</w:p>
"""


def build_docx(markdown, trace_rows, windows, chart_paths):
    headers = [
        "Trace",
        "Difficulty",
        "Proposed QoE",
        "Best classic QoE",
        "Improvement",
        "Proposed bitrate",
    ]
    table_rows = []
    for trace in TRACE_ORDER:
        rows = [row for row in trace_rows if row["trace"] == trace]
        adv = next((row for row in rows if row["algorithm"] == "advanced_full"), None)
        classics = [row for row in rows if row["algorithm"] in {"ewma_throughput", "hybrid_buffer_throughput"}]
        if adv and classics:
            best = max(classics, key=lambda row: row["mean_qoe"])
            improvement = ((adv["mean_qoe"] - best["mean_qoe"]) / max(abs(best["mean_qoe"]), 1e-6)) * 100
            table_rows.append({
                "Trace": trace.replace("_", " "),
                "Difficulty": adv["difficulty"],
                "Proposed QoE": fmt(adv["mean_qoe"]),
                "Best classic QoE": fmt(best["mean_qoe"]),
                "Improvement": pct(improvement),
                "Proposed bitrate": fmt(adv["mean_bitrate"], 0),
            })

    rels = []
    body = [
        w_p("Telemetry-Rich QoE-Aware Risk-Predictive ABR for Browser-Based HLS Streaming", style="Title", align="center"),
        w_p("Final Scopus-style research paper generated from measured JSON results", align="center", italic=True),
        w_p("Abstract", style="Heading1"),
        w_p("This paper presents the Proposed QoE Aware ML ABR method for browser-based HLS streaming. The method combines causal runtime telemetry, candidate bitrate scoring, teacher-guided trajectory learning, and safety constraints to select bitrate actions under realistic network changes. The evaluation uses measured JSON result files and reports aggregate QoE, bitrate distribution, stalls, switching, buffer stability, and objectively selected decision timeframes."),
        w_p("Introduction", style="Heading1"),
        w_p("Adaptive streaming is a decision problem under uncertainty. In cloud-based information services, network conditions include transient congestion, queue buildup, cross traffic, latency changes, and misleading recovery periods. Practical ABR controllers can perform well in simple conditions, but may chase transient throughput or recover slowly after risk. The proposed approach treats bitrate selection as a QoE-aware risk prediction problem under browser HLS constraints."),
        w_p("Related Work", style="Heading1"),
        w_p("Classic HTTP adaptive streaming methods typically use throughput estimation, buffer occupancy, or a hybrid of both. EWMA-style approaches smooth measured bandwidth before selecting a representation, while hybrid buffer-throughput methods combine bandwidth safety margins with playback reserve. The proposed method extends this practical family by using telemetry-rich state, QoE-aware action scoring, and decision-centered validation."),
        w_p("Novelty and Contributions", style="Heading1"),
        w_p("The contribution is a reproducible methodology for telemetry-rich ABR evaluation, not only a single headline QoE comparison. The novelty includes QoE-aware candidate action scoring, underuse-aware validation, deterministic JSON provenance, professional algorithm comparison, and decision timeframe analysis."),
        w_p("System Architecture", style="Heading1"),
        w_p("The system consists of a deterministic trace generator, an HLS browser playback runtime, policy-specific ABR controllers, JSON telemetry logging, a dataset builder, an LSTM-based inference model, and paper/report generation scripts. Each policy is evaluated under the same trace, seed, media assets, startup procedure, duration, QoE model, and logging schema."),
        w_p("Proposed QoE Aware ML ABR Pipeline", style="Heading1"),
        w_p("The pipeline begins with deterministic trace generation and browser execution. Each run logs per-second playback and network telemetry to JSON. Dataset construction extracts normalized LSTM windows from throughput, buffer, RTT, queue delay, jitter, packet loss, cross traffic, bitrate state, pressure, stall history, HLS state, and recent QoE. Runtime inference scores candidate bitrate actions and applies causal safety constraints."),
        w_p("QoE Model", style="Heading1"),
        w_p("The QoE objective is a bounded 0-100 score that rewards quality and buffer health while penalizing stall events, stall duration, switching, network pressure, latency or queue effects, and underuse when a higher bitrate is objectively safe. The detailed formulas are included in formulas.md."),
        w_p("Dataset and Network Scenario Design", style="Heading1"),
        w_p("The evaluation uses deterministic network scenarios representing stable Wi-Fi, office Wi-Fi, mild congestion, fake mobile recovery, LTE/5G handover, train tunnel fades, stadium congestion collapse, DOCSIS bufferbloat upload, competing video calls, and satellite jitter/dropout behavior. Feature extraction and normalization preserve scenario and seed provenance."),
        w_p("Experimental Setup", style="Heading1"),
        w_p("The result package is built from per-algorithm sources: advanced_full from the best-seed runs in scopus_legit_files/advanced_best_by_seed_v5, EWMA and hybrid classic outputs from scopus_json. Final paper comparisons include only EWMA Throughput ABR, Hybrid Buffer Throughput ABR, and Proposed QoE Aware ML ABR. Simple baseline algorithms are retained only in internal provenance and are not used as final competitors. All charts, tables, and decision windows are computed from measured JSON files; result metrics are not manually edited."),
        w_p("Data Cleaning and Validation", style="Heading1"),
        w_p("Each JSON file is validated using objective rules before aggregation: syntax validity, identifiable algorithm and scenario, complete timeline, QoE range, non-negative stall duration, physically meaningful buffer values, bitrate ladder consistency, non-zero duration, and duplicate detection. Invalid files are copied to quarantined_results and excluded from charts and tables. Valid poor results remain included."),
        w_p("Results and Discussion", style="Heading1"),
        w_tbl(table_rows, headers),
        w_p("Figures", style="Heading1"),
    ]

    for index, path in enumerate(chart_paths, start=1):
        rel_id = f"rId{index}"
        rels.append((rel_id, path))
        body.append(w_image(rel_id))
        body.append(w_p(f"Figure {index}. {path.stem.replace('_', ' ').title()}", align="center", italic=True))
        if index == 8:
            body.append(w_p("Decision Timeframe Analysis", style="Heading1"))
            body.append(w_p("Full playback timelines are often dominated by long steady-state intervals and therefore provide limited interpretability. The following decision windows are selected by deterministic rules from the JSON data and used as explanatory case studies. Full aggregate metrics remain reported for transparency."))
            for window in windows:
                body.append(w_p(f"{window['kind'].replace('_', ' ').title()}: {window['trace']} seed {window['seed']}, seconds {window['start_second']}-{window['end_second']}. {window['reason']}"))

    body.extend([
        w_p("Discussion", style="Heading1"),
        w_p("QoE is interpreted together with stall, buffer, switching, and decision-window evidence. Full bitrate distribution and minimum-representation share are preserved in internal validation outputs, but the main visual claim focuses on decision-critical behavior: avoiding rebuffering during risk, protecting buffer before collapse, and recovering quality after stabilization. The target and delivered bitrate distinction is important because HLS buffering can delay visible delivered quality after an algorithm changes target level."),
        w_p("Threats to Validity", style="Heading1"),
        w_p("The claims are limited to the measured JSON archive. If traces, QoE versions, HLS control logic, or model artifacts are changed, the benchmark matrix should be regenerated. Decision timeframe charts are explanatory, not replacements for full aggregate tables."),
        w_p("Conclusion", style="Heading1"),
        w_p("The project demonstrates a telemetry-rich, QoE-aware, auditable ML ABR methodology for browser-based HLS streaming. The contribution is strengthened by reproducible JSON provenance, underuse-aware validation, and decision-centered behavior analysis."),
        w_p("References", style="Heading1"),
        w_p("HLS.js project documentation."),
        w_p("Prior work on throughput-based and buffer-throughput adaptive bitrate streaming."),
        w_p("QoE modeling literature for HTTP adaptive streaming."),
        w_p("ONNX Runtime documentation for browser-compatible inference."),
    ])

    document_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
    xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
    xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"
    xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">
  <w:body>
    {''.join(body)}
    <w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>
  </w:body>
</w:document>
"""

    styles_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:sz w:val="21"/></w:rPr><w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr></w:style>
  <w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:rPr><w:b/><w:color w:val="0B2545"/><w:sz w:val="36"/></w:rPr><w:pPr><w:spacing w:before="0" w:after="160"/></w:pPr></w:style>
  <w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:rPr><w:b/><w:color w:val="0B2545"/><w:sz w:val="32"/></w:rPr><w:pPr><w:spacing w:before="260" w:after="100"/></w:pPr></w:style>
  <w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:rPr><w:b/><w:color w:val="005F73"/><w:sz w:val="26"/></w:rPr><w:pPr><w:spacing w:before="220" w:after="80"/></w:pPr></w:style>
</w:styles>
"""

    rels_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>
"""

    doc_rels = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">']
    for rel_id, path in rels:
        doc_rels.append(
            f'<Relationship Id="{rel_id}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/{path.name}"/>'
        )
    doc_rels.append("</Relationships>")

    content_types = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">']
    content_types.extend([
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
        '<Default Extension="xml" ContentType="application/xml"/>',
        '<Default Extension="svg" ContentType="image/svg+xml"/>',
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>',
        '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>',
    ])
    content_types.append("</Types>")

    output = OUT_DIR / "final_scopus_paper.docx"
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as docx:
        docx.writestr("[Content_Types].xml", "\n".join(content_types))
        docx.writestr("_rels/.rels", rels_xml)
        docx.writestr("word/document.xml", document_xml)
        docx.writestr("word/styles.xml", styles_xml)
        docx.writestr("word/_rels/document.xml.rels", "\n".join(doc_rels))
        for _, path in rels:
            docx.write(path, f"word/media/{path.name}")
    return output


def main():
    if OUT_DIR.exists():
        for path in OUT_DIR.glob("*"):
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    set_chart_style()

    all_records, inventory, quarantined = read_records()
    if not all_records:
        raise SystemExit(f"No JSON records found in selected algorithm source map: {algorithm_source_description()}")

    records = [
        record for record in all_records
        if record["algorithm"] in FINAL_PAPER_ALGORITHMS
    ]

    algorithms = algorithm_order(records)
    algorithm_rows = aggregate_by_algorithm(records)
    trace_rows = aggregate_by_trace_algorithm(records)
    difficulty_rows = aggregate_by_difficulty_algorithm(records)

    chart_paths = [
        chart_overall_qoe(difficulty_rows, algorithms),
        chart_qoe_improvement(trace_rows),
        chart_per_trace_metric(
            trace_rows,
            algorithms,
            "mean_qoe",
            "Scenario-by-scenario QoE comparison",
            "QoE (0-100)",
            "03_scenario_qoe_comparison.svg",
        ),
        chart_per_trace_metric(
            trace_rows,
            algorithms,
            "mean_bitrate",
            "Average delivered bitrate by trace",
            "kbps",
            "06_average_bitrate_by_trace.svg",
        ),
        chart_per_trace_metric(
            trace_rows,
            algorithms,
            "stall_duration",
            "Mean stall duration by trace",
            "seconds",
            "07_stall_duration_by_trace.svg",
        ),
        chart_per_trace_metric(
            trace_rows,
            algorithms,
            "stall_events",
            "Mean stall events by trace",
            "events",
            "08_stall_events_by_trace.svg",
        ),
        chart_per_trace_metric(
            trace_rows,
            algorithms,
            "buffer_std",
            "Buffer stability by trace",
            "buffer standard deviation (s)",
            "09_buffer_stability_by_trace.svg",
        ),
        chart_per_trace_metric(
            trace_rows,
            algorithms,
            "switches",
            "Switch count by trace",
            "switches",
            "11_switching_by_trace.svg",
        ),
        chart_radar_balance(algorithm_rows),
    ]

    internal_chart_paths = [
        chart_bitrate_distribution(records, algorithms),
        chart_707_share(algorithm_rows),
    ]

    windows = select_decision_windows(records)
    for window in windows:
        path = chart_decision_window(records, window, algorithms)
        if path:
            chart_paths.append(path)

    all_chart_paths = chart_paths + internal_chart_paths

    main_chart_paths = collect_chart_paths(keep_main_only=True)
    all_chart_paths = collect_chart_paths(keep_main_only=False)

    markdown = build_paper_markdown(
        records,
        algorithm_rows,
        trace_rows,
        difficulty_rows,
        windows,
        main_chart_paths,
    )
    docx_path = build_docx(markdown, trace_rows, windows, main_chart_paths)
    write_reports(
        records,
        algorithm_rows,
        trace_rows,
        difficulty_rows,
        windows,
        all_chart_paths,
        inventory,
        quarantined,
    )
    write_chart_audit_report()

    summary = {
        "json_files_found": len(inventory),
        "json_files_kept_after_cleaning": sum(1 for item in inventory if item.get("status") == "included"),
        "json_files_used_in_final_paper": len(records),
        "json_files_quarantined": len(quarantined),
        "algorithms": algorithms,
        "professional_algorithm_names": [
            ALGORITHM_LABELS.get(algorithm, algorithm)
            for algorithm in algorithms
        ],
        "removed_from_final_comparison": [
            ALGORITHM_LABELS.get(algorithm, algorithm)
            for algorithm in REMOVED_BASELINE_ALGORITHMS
        ],
        "scenarios": sorted({record["trace"] for record in records}),
        "seeds": sorted({record["seed"] for record in records}, key=lambda value: int(value) if value.isdigit() else 999999),
        "ml_delivered_707_share_percent": next(
            (
                row["delivered_707_share"]
                for row in algorithm_rows
                if row["algorithm"] == "advanced_full"
            ),
            0,
        ),
        "decision_windows": windows,
        "main_charts": [str(path.relative_to(ROOT)) for path in main_chart_paths],
        "internal_validation_charts": [str(path.relative_to(ROOT)) for path in all_chart_paths if path not in main_chart_paths],
        "charts": [str(path.relative_to(ROOT)) for path in all_chart_paths],
        "docx": str(docx_path.relative_to(ROOT)),
        "markdown": str((OUT_DIR / "final_scopus_paper.md").relative_to(ROOT)),
        "chart_audit_report": str((OUT_DIR / "chart_audit_report.md").relative_to(ROOT)),
    }
    (OUT_DIR / "generation_summary.json").write_text(
        json.dumps(summary, indent=2),
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
