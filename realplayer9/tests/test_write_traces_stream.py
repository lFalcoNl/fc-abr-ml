"""RP9 Amendment 2: the streamed write_traces writes byte-identical trace files to the original (RP9.lock 59eb409447fb).

The reference below is the locked implementation, verbatim. The inputs are synthetic extremes and TRAIN-select windows
(open data); the TRAIN-select case skips when its cache is absent.
"""
from __future__ import annotations

import random
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path[:0] = [str(HERE.parent), str(REPO / "pipeline"), str(REPO / "abr_v2" / "src")]

import harness as H  # noqa: E402


def reference_opportunities(kbps_per_second: list[float]) -> list[int]:
    out: list[int] = []
    carry = 0.0
    for s, kbps in enumerate(kbps_per_second):
        exact = kbps * 1000 / 8 / H.PACKET_PAYLOAD_B + carry
        n = int(exact)
        carry = exact - n
        out += [s * 1000 + int((j + 0.5) * 1000 / n) for j in range(n)]
    return out


def reference_traces(bw_kbps: list[float]) -> tuple[str, str]:
    sched = reference_opportunities([H.WARMUP_KBPS] * H.WARMUP_S + list(bw_kbps) * H.REPEATS)
    return ("".join(f"{max(1, t)}\n" for t in sched),
            "".join(f"{max(1, t)}\n" for t in reference_opportunities([H.UPLINK_KBPS])))


def same(bw: list[float], tmp: Path) -> bool:
    down, up = H.write_traces(bw, tmp)
    ref_down, ref_up = reference_traces(bw)
    return down.read_text() == ref_down and up.read_text() == ref_up


def synthetic() -> list[list[float]]:
    rng = random.Random(7)
    cases = [[0.0] * 60, [1e-3] * 60, [11.584] * 60, [200_000.0] * 30, [3e5, 0.0, 7.7, 1e5, 0.0] * 12,
             [rng.choice([0.0, rng.uniform(0, 50), rng.uniform(0, 5e4), rng.uniform(1e4, 4e5)]) for _ in range(120)]]
    return cases + [[rng.uniform(0, 3e5) for _ in range(rng.randint(30, 90))] for _ in range(20)]


@pytest.mark.parametrize("k", range(26))
def test_synthetic_traces_are_byte_identical(k: int, tmp_path: Path) -> None:
    assert same(synthetic()[k], tmp_path)


def test_opportunities_unchanged() -> None:
    for bw in synthetic()[:8]:
        assert H.opportunities(bw) == reference_opportunities(bw)


def test_train_select_traces_are_byte_identical(tmp_path: Path) -> None:
    import puffer4
    if not (puffer4.CACHE / "windows6_train6.npz").exists():
        pytest.skip("TRAIN-select cache absent (python ../pipeline/puffer6.py build train6)")
    import puffer6
    for w in puffer6.load("train6", list(range(0, 30000, 300))):
        assert same([x.bandwidth_kbps for x in w.samples], tmp_path), w.name
