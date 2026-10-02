"""The generated browser feature builder must equal the Python schema, feature for feature.

Two independent checks:
1. the codegen's op declarations reproduce the schema's own lambdas (pure Python, always runs);
2. the EMITTED JavaScript, executed by node, produces the same normalized vectors as the Python
   pipeline on random telemetry windows (skipped if node is unavailable).

Check 2 is the one that actually forecloses train/serve skew in the browser port.
"""

from __future__ import annotations

import json
import random
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

from abr.features.codegen_js import assert_ops_match_schema, generate_js
from abr.features.schema import FEATURE_SCALES, FEATURES, RawTick

_FIELDS = (
    "throughput_kbps", "buffer_s", "rtt_ms", "queue_delay_ms", "jitter_ms", "packet_loss",
    "cross_traffic", "bitrate_kbps", "download_time_s", "stall_events", "stall_duration_s",
    "switch_count", "time_since_switch_s", "time_since_stall_s",
    "next_size_kbit", "next_size_ratio",
)
_RANGES = {
    "next_size_kbit": (100.0, 70000.0), "next_size_ratio": (0.8, 1.25),
    "throughput_kbps": (0.0, 20000.0), "buffer_s": (0.0, 15.0), "rtt_ms": (5.0, 900.0),
    "queue_delay_ms": (0.0, 700.0), "jitter_ms": (0.0, 300.0), "packet_loss": (0.0, 0.2),
    "cross_traffic": (0.0, 1.0), "bitrate_kbps": (200.0, 16000.0), "download_time_s": (0.0, 8.0),
    "stall_events": (0.0, 10.0), "stall_duration_s": (0.0, 40.0), "switch_count": (0.0, 40.0),
    "time_since_switch_s": (0.0, 60.0), "time_since_stall_s": (0.0, 120.0),
}


def _random_windows(n_windows: int = 60, window: int = 10, seed: int = 20260810) -> list[list[RawTick]]:
    rng = random.Random(seed)
    out = []
    for _ in range(n_windows):
        ticks = []
        for _ in range(window):
            kw = {f: rng.uniform(*_RANGES[f]) for f in _FIELDS}
            ticks.append(RawTick(**kw))
        out.append(ticks)
    # degenerate cases the browser will actually hit: zero throughput, flat buffer, single-value windows
    zero = [RawTick(**{f: (0.0 if f in ("throughput_kbps", "buffer_s", "download_time_s") else 1.0)
                       for f in _FIELDS}) for _ in range(window)]
    out.append(zero)
    flat = [RawTick(**{f: 3.0 for f in _FIELDS}) for _ in range(window)]
    out.append(flat)
    return out


def test_op_table_matches_schema_lambdas() -> None:
    """The codegen's explicit ops reproduce the schema's lambdas exactly."""
    worst = assert_ops_match_schema(_random_windows())
    assert worst <= 1e-9


@pytest.mark.skipif(shutil.which("node") is None, reason="node not available")
def test_generated_js_matches_python_features() -> None:
    """The emitted JavaScript produces the Python pipeline's normalized vectors."""
    windows = _random_windows()
    expected = []
    for w in windows:
        row = []
        for spec, scale in zip(FEATURES, FEATURE_SCALES, strict=True):
            v = spec.fn(w) / scale
            if v != v or v in (float("inf"), float("-inf")):
                v = 0.0
            row.append(min(3.0, max(-3.0, v)))
        expected.append(row)

    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d / "featuresGenerated.mjs").write_text(generate_js(), encoding="utf-8")
        payload = [[{f: getattr(t, f) for f in _FIELDS} for t in w] for w in windows]
        (d / "input.json").write_text(json.dumps(payload), encoding="utf-8")
        (d / "run.mjs").write_text(
            "import { readFileSync, writeFileSync } from 'node:fs';\n"
            "import { normalizedFeatures } from './featuresGenerated.mjs';\n"
            "const windows = JSON.parse(readFileSync('./input.json', 'utf-8'));\n"
            "writeFileSync('./out.json', JSON.stringify(windows.map((w) => normalizedFeatures(w))));\n",
            encoding="utf-8",
        )
        subprocess.run(["node", "run.mjs"], cwd=d, check=True, capture_output=True)
        got = json.loads((d / "out.json").read_text(encoding="utf-8"))

    assert len(got) == len(expected)
    worst = max(abs(a - b) for ra, rb in zip(got, expected, strict=True)
                for a, b in zip(ra, rb, strict=True))
    assert worst < 1e-9, f"generated JS diverges from Python features: max |diff| = {worst}"


def test_committed_js_module_is_not_stale() -> None:
    """The file the PLAYER loads must equal what the generator produces now.

    The test above generates a fresh module into a temp directory and checks it
    against the Python features, which proves the generator is correct and proves
    nothing about the file actually served. Those came apart: the schema went to 34
    features in v4 and the committed module stayed at 32, this suite stayed green,
    and the browser campaign failed at policy init with "contract/features
    mismatch: 34 vs 32" after a full image build. Comparing the committed bytes
    turns that into a unit-test failure.
    """
    from pathlib import Path

    from abr.features.codegen_js import generate_js

    served = (Path(__file__).resolve().parents[2].parent
              / "frontend/public/abr/featuresGenerated.js")
    assert served.exists(), f"the player's feature module is missing at {served}"
    assert served.read_text(encoding="utf-8") == generate_js(), (
        "frontend/public/abr/featuresGenerated.js is stale; regenerate it with\n"
        "  PYTHONPATH=src ../.venv-ml/bin/python -m abr.features.codegen_js "
        "../frontend/public/abr/featuresGenerated.js"
    )
