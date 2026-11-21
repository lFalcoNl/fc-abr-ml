"""Real encodes are heavier than the nominal CBR model assumes.

``policy/safety.py`` documents its segment model as "constant-bitrate segment
size in kbit (a conservative upper bound for VBR ladders)". On this testbed's
own encodes that is false on every rung, which matters because the lemma's
premise is a bound on download time and the bound is computed from that size.
"""

from __future__ import annotations

from pathlib import Path

from abr.config import LadderConfig
from abr.data.chunk_sizes import load_sizes, nominal_ratio, size_kbit

_REPO = str(Path(__file__).resolve().parents[3])


def test_the_encode_manifest_is_present_and_well_formed() -> None:
    sizes = load_sizes(_REPO)
    ladder = LadderConfig()
    assert len(sizes) == ladder.n_rungs
    assert all(len(row) > 0 for row in sizes)
    assert all(x > 0 for row in sizes for x in row)


def test_nominal_cbr_is_not_an_upper_bound_on_real_segments() -> None:
    """The documented conservatism does not hold: every rung has heavier segments.

    This is the measured basis for scoping the certificate's guarantee. Under CBR
    the certified download time is optimistic by up to the ratio below, so a rung
    certified under the nominal model can still overrun on real content.
    """
    ladder = LadderConfig()
    ratios = nominal_ratio(load_sizes(_REPO), ladder.bitrates_kbps, ladder.segment_duration_s)
    assert all(r > 1.0 for r in ratios), (
        "if this ever passes with ratios <= 1 the manifest changed; the certificate's "
        "CBR assumption would then be genuinely conservative and this test should be revisited")
    assert max(ratios) > 1.15, f"expected a material gap, measured {max(ratios):.3f}"


def test_real_sizes_vary_across_segments() -> None:
    """The lemma indexes size by segment; under CBR that index means nothing."""
    sizes = load_sizes(_REPO)
    top = sizes[-1]
    assert max(top) > min(top) * 1.05


def test_size_lookup_falls_back_and_wraps() -> None:
    """Missing manifest returns the nominal size; long sessions wrap rather than revert."""
    assert size_kbit((), 0, 0, 1234.0) == 1234.0
    sizes = load_sizes(_REPO)
    n = len(sizes[0])
    assert size_kbit(sizes, 0, n, 0.0) == size_kbit(sizes, 0, 0, 0.0)
