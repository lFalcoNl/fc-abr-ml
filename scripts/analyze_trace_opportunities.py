#!/usr/bin/env python3
"""Summarize safe bitrate opportunity in generated deterministic traces."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

BITRATE_LADDER_KBPS = (707, 1390, 3937, 7435)


def effective_loader_bandwidth(sample: dict) -> float:
    bw = float(sample.get("bw", sample.get("bandwidth", 0)) or 0)
    queue_delay = float(sample.get("queue_delay", 0) or 0)
    jitter = float(sample.get("jitter", 0) or 0)
    packet_loss = float(sample.get("packet_loss", 0) or 0)
    cross_traffic = float(sample.get("cross_traffic", 0) or 0)

    queue_factor = 1 - min(0.62, queue_delay / 620)
    jitter_factor = 1 - min(0.34, jitter / 620)
    loss_factor = 1 - min(0.72, packet_loss * 8.0)
    cross_factor = 1 - min(0.38, cross_traffic * 0.36)

    return max(60.0, bw * queue_factor * jitter_factor * loss_factor * cross_factor)


def safe_ladder_index(sample: dict) -> int:
    capacity = effective_loader_bandwidth(sample) * 0.72
    index = 0
    for idx, bitrate in enumerate(BITRATE_LADDER_KBPS):
        if bitrate <= capacity:
            index = idx
    return index


def summarize_trace(path: Path) -> dict:
    payload = json.loads(path.read_text())
    data = payload.get("data") or []
    count = max(1, len(data))
    safe_indices = [safe_ladder_index(sample) for sample in data]
    metadata = payload.get("metadata") or {}

    return {
        "trace": payload.get("type") or metadata.get("profile") or path.parent.name,
        "seed": payload.get("seed"),
        "difficulty": metadata.get("difficulty", "unknown"),
        "samples": len(data),
        "lowest_only_required_percent": round(safe_indices.count(0) / count * 100, 2),
        "safe_1390_plus_percent": round(sum(idx >= 1 for idx in safe_indices) / count * 100, 2),
        "safe_3937_plus_percent": round(sum(idx >= 2 for idx in safe_indices) / count * 100, 2),
        "safe_7435_percent": round(sum(idx >= 3 for idx in safe_indices) / count * 100, 2),
        "mean_effective_bandwidth_kbps": round(
            sum(effective_loader_bandwidth(sample) for sample in data) / count,
            2,
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default="backend/experiments/traces/generated")
    parser.add_argument("--output", default="results/trace_opportunity_report.json")
    args = parser.parse_args()

    root = Path(args.root)
    rows = [
        summarize_trace(path)
        for path in sorted(root.glob("*/*_seed*.json"))
    ]

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({"source": str(root), "rows": rows}, indent=2) + "\n")

    print(f"wrote {output}")
    for row in rows:
        if row["difficulty"] in {"medium", "hard"}:
            print(
                f"{row['trace']} seed={row['seed']} "
                f"lowest_only={row['lowest_only_required_percent']:.1f}% "
                f"safe1390+={row['safe_1390_plus_percent']:.1f}% "
                f"safe3937+={row['safe_3937_plus_percent']:.1f}%"
            )


if __name__ == "__main__":
    main()
