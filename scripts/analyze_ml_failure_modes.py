#!/usr/bin/env python3
"""Analyze ABR result JSONs for ML training failure modes.

This script does not change benchmark metrics.  It turns persisted JSON
telemetry into an auditable report that can guide the next dataset build and
training run:
- safe-but-asleep 707 playback
- missed 1390/3937 opportunities
- unsafe-aggression stall windows
- target-vs-delivered lag
"""

from __future__ import annotations

import json
import math
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DIRS = [ROOT / "backend" / "final_results"]
OUT = ROOT / "results" / "ml_failure_modes.json"
BITRATES = [707, 1390, 3937, 7435]


def number(value, default=0.0):
    try:
        value = float(value)
    except (TypeError, ValueError):
        return default
    return value if math.isfinite(value) else default


def collect_files(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if not path.exists():
            continue
        if path.is_file() and path.suffix == ".json":
            files.append(path)
        elif path.is_dir():
            files.extend(
                sorted(
                    item
                    for item in path.rglob("*.json")
                    if item.name != "run_manifest.json"
                )
            )
    return sorted(files)


def algorithm_of(path: Path, doc: dict) -> str:
    meta = doc.get("metadata") or {}
    return (
        meta.get("algorithm") or
        meta.get("algo") or
        doc.get("algorithm") or
        path.name.split("_", 2)[1]
    )


def profile_of(path: Path, doc: dict) -> str:
    meta = doc.get("metadata") or {}
    profile = (
        meta.get("profile") or
        meta.get("trace") or
        meta.get("trace_name") or
        doc.get("profile") or
        doc.get("trace")
    )
    if profile:
        return str(profile)
    stem = path.stem
    for algo in [
        "advanced_full",
        "ewma_throughput",
        "hybrid_buffer_throughput",
        "buffer_basic",
        "throughput_basic",
    ]:
        marker = f"_{algo}_"
        if marker in f"_{stem}_":
            return stem.split(f"{algo}_", 1)[1].rsplit("_seed", 1)[0]
    return "unknown"


def seed_of(path: Path, doc: dict) -> str:
    meta = doc.get("metadata") or {}
    if meta.get("seed") is not None:
        return str(meta.get("seed"))
    if "_seed" in path.stem:
        return path.stem.rsplit("_seed", 1)[1]
    return "unknown"


def nearest_level(value: float) -> int:
    return min(BITRATES, key=lambda level: abs(level - value))


def summarize_file(path: Path) -> dict | None:
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return {
            "file": str(path),
            "error": str(exc),
        }

    rows = doc.get("results") or doc.get("samples") or []
    if not isinstance(rows, list) or not rows:
        return None

    summary = doc.get("summary") or {}
    algo = algorithm_of(path, doc)
    profile = profile_of(path, doc)
    seed = seed_of(path, doc)

    delivered_counts: Counter[int] = Counter()
    target_counts: Counter[int] = Counter()
    safe_moderate_asleep = 0
    safe_high_asleep = 0
    target_delivery_lag = 0
    target_samples = 0
    total_samples = 0
    stall_windows = 0
    previous_stall = 0.0
    avg_buffer_values = []
    avg_bitrate_values = []
    avg_target_values = []

    for row in rows:
        bitrate = number(row.get("bitrate"))
        target = number(row.get("targetBitrate"))
        throughput = max(
            120.0,
            number(
                row.get("traceBw"),
                number(row.get("throughput"), 120.0),
            ),
        )
        runtime_tp = max(120.0, number(row.get("throughput"), throughput))
        buffer_s = max(0.0, number(row.get("buffer")))
        rtt = max(
            0.0,
            number(row.get("rtt_latency"), number(row.get("rtt_ms"), 45.0)),
        )
        queue = max(
            0.0,
            number(row.get("queue_delay_ms"), number(row.get("queueDelay"), 0.0)),
        )
        jitter = max(
            0.0,
            number(row.get("jitter_ms"), number(row.get("jitter"), 0.0)),
        )
        loss = max(
            0.0,
            number(row.get("packet_loss"), number(row.get("loss"), 0.0)),
        )
        if loss > 1.0:
            loss /= 100.0

        if bitrate > 0:
            delivered_counts[nearest_level(bitrate)] += 1
            avg_bitrate_values.append(bitrate)
        if target > 0:
            target_counts[nearest_level(target)] += 1
            avg_target_values.append(target)
            target_samples += 1
        avg_buffer_values.append(buffer_s)
        total_samples += 1

        moderate_download = 4.0 * BITRATES[1] / throughput + rtt / 1000.0
        high_download = 4.0 * BITRATES[2] / throughput + rtt / 1000.0

        moderate_safe = (
            buffer_s >= 4.2 and
            throughput >= BITRATES[1] * 0.86 and
            runtime_tp >= BITRATES[1] * 0.70 and
            moderate_download <= max(0.75, buffer_s * 0.82) and
            rtt < 760 and
            queue < 250 and
            jitter < 170 and
            loss < 0.018
        )

        high_safe = (
            buffer_s >= 6.2 and
            throughput >= BITRATES[2] * 0.95 and
            runtime_tp >= BITRATES[2] * 0.78 and
            high_download <= max(0.95, buffer_s * 0.62) and
            rtt < 320 and
            queue < 90 and
            jitter < 100 and
            loss < 0.008
        )

        if bitrate <= BITRATES[0] * 1.08 and moderate_safe:
            safe_moderate_asleep += 1
        if bitrate <= BITRATES[1] * 1.08 and high_safe:
            safe_high_asleep += 1
        if target >= BITRATES[1] and bitrate <= BITRATES[0] * 1.08:
            target_delivery_lag += 1

        stall_total = max(
            0.0,
            number(
                row.get("stallDuration"),
                number(row.get("total_stall_duration_s"), 0.0),
            ),
        )
        if stall_total - previous_stall > 0.05:
            stall_windows += 1
        previous_stall = max(previous_stall, stall_total)

    def share(counter: Counter[int], level: int) -> float:
        return counter[level] / max(1, total_samples) * 100.0

    return {
        "file": str(path.relative_to(ROOT)),
        "algorithm": algo,
        "trace": profile,
        "seed": seed,
        "samples": total_samples,
        "qoe": number(
            summary.get("qoe_0_100_v7_balanced_opportunity"),
            number(
                summary.get("final_qoe"),
                number(summary.get("mean_qoe"), number(summary.get("avgQoe"))),
            ),
        ),
        "avg_bitrate": (
            sum(avg_bitrate_values) / len(avg_bitrate_values)
            if avg_bitrate_values else 0.0
        ),
        "avg_target_bitrate": (
            sum(avg_target_values) / len(avg_target_values)
            if avg_target_values else 0.0
        ),
        "avg_buffer": (
            sum(avg_buffer_values) / len(avg_buffer_values)
            if avg_buffer_values else 0.0
        ),
        "stalls": number(summary.get("stalls"), number(summary.get("total_stalls"))),
        "stall_s": number(
            summary.get("stallDuration"),
            number(summary.get("total_stall_duration_s")),
        ),
        "hls_fatal": number(
            summary.get("hlsFatalErrors"),
            number(summary.get("hls_fatal_errors")),
        ),
        "delivered_707_share": share(delivered_counts, 707),
        "target_707_share": share(target_counts, 707),
        "delivered_distribution": {
            str(level): share(delivered_counts, level)
            for level in BITRATES
        },
        "target_distribution": {
            str(level): share(target_counts, level)
            for level in BITRATES
        },
        "safe_moderate_asleep_samples": safe_moderate_asleep,
        "safe_high_asleep_samples": safe_high_asleep,
        "target_delivery_lag_samples": target_delivery_lag,
        "stall_windows": stall_windows,
    }


def main() -> int:
    paths = [
        Path(arg).resolve()
        for arg in sys.argv[1:]
    ] or DEFAULT_DIRS
    files = collect_files(paths)
    rows = [
        row
        for row in (summarize_file(path) for path in files)
        if row
    ]

    advanced = [
        row
        for row in rows
        if row.get("algorithm") == "advanced_full"
    ]

    by_algorithm: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_algorithm[row.get("algorithm", "unknown")].append(row)

    def avg(items: list[float]) -> float:
        clean = [value for value in items if math.isfinite(value)]
        return sum(clean) / len(clean) if clean else 0.0

    aggregate = {
        algorithm: {
            "runs": len(items),
            "avg_qoe": avg([number(item.get("qoe")) for item in items]),
            "avg_bitrate": avg([number(item.get("avg_bitrate")) for item in items]),
            "avg_target_bitrate": avg([
                number(item.get("avg_target_bitrate"))
                for item in items
            ]),
            "avg_delivered_707_share": avg([
                number(item.get("delivered_707_share"))
                for item in items
            ]),
            "total_safe_moderate_asleep_samples": int(sum(
                number(item.get("safe_moderate_asleep_samples"))
                for item in items
            )),
            "total_safe_high_asleep_samples": int(sum(
                number(item.get("safe_high_asleep_samples"))
                for item in items
            )),
            "total_stall_windows": int(sum(
                number(item.get("stall_windows"))
                for item in items
            )),
        }
        for algorithm, items in sorted(by_algorithm.items())
    }

    worst_advanced = sorted(
        advanced,
        key=lambda item: (
            -number(item.get("safe_moderate_asleep_samples")),
            -number(item.get("safe_high_asleep_samples")),
            -number(item.get("stall_s")),
        ),
    )[:12]

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "input_dirs": [str(path) for path in paths],
        "files": len(files),
        "runs": len(rows),
        "aggregate": aggregate,
        "worst_advanced_failure_modes": worst_advanced,
        "interpretation": [
            "safe_moderate_asleep_samples counts moments where 1390 looked download-safe but delivered bitrate stayed near 707.",
            "safe_high_asleep_samples counts moments where 3937 looked download-safe but delivered bitrate stayed <=1390.",
            "target_delivery_lag_samples separates policy intent from HLS-delivered bitrate lag.",
            "stall_windows marks observed stall increments and should drive risk supervision."
        ],
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(json.dumps({
        "wrote": str(OUT.relative_to(ROOT)),
        "runs": len(rows),
        "advanced_runs": len(advanced),
        "advanced_avg_707_share": aggregate.get("advanced_full", {}).get(
            "avg_delivered_707_share",
            0.0,
        ),
        "advanced_safe_moderate_asleep": aggregate.get("advanced_full", {}).get(
            "total_safe_moderate_asleep_samples",
            0,
        ),
        "advanced_safe_high_asleep": aggregate.get("advanced_full", {}).get(
            "total_safe_high_asleep_samples",
            0,
        ),
        "advanced_stall_windows": aggregate.get("advanced_full", {}).get(
            "total_stall_windows",
            0,
        ),
    }, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
