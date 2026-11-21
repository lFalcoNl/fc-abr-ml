"""Real per-segment sizes of the encoded ladder, for VBR-accurate physics.

The simulator and the certificate both model a segment as
``bitrate_kbps * segment_duration_s`` bits, which is constant per rung. That is
a convenient fiction: the testbed's actual encodes vary by about 10 percent
around the nominal size on the top rung, and the first-generation browser
deployment used the real sizes precisely because, as its provenance note put
it, "nominal CBR would mis-certify".

Two consequences of the fiction, both of which this module exists to remove:

* The lemma is stated over ``size(r, n)``, indexed by segment, while the code
  has no ``n`` dependence at all. With real sizes the index means something.
* A "next segment size per rung" model input carries no information under CBR,
  because it is a constant. Under VBR it is the other half of the download-time
  estimate, and it is a standard Pensieve input.

Sizes come from the committed encode manifest, the same file the browser
testbed's player downloads against, so the simulator and the player agree on
what a segment weighs.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

_MANIFEST = "_work/scopus/pensieve/video_sizes.json"


@lru_cache(maxsize=4)
def load_sizes(repo_root: str) -> tuple[tuple[float, ...], ...]:
    """Per-rung tuples of real segment sizes in kbit, indexed by rung then segment.

    Returns an empty tuple when the manifest is absent, so callers fall back to
    the nominal model rather than failing.
    """
    path = Path(repo_root) / _MANIFEST
    if not path.exists():
        return ()
    raw = json.loads(path.read_text(encoding="utf-8"))
    rungs = sorted(raw, key=int)
    return tuple(tuple(float(b) * 8.0 / 1000.0 for b in raw[r]) for r in rungs)


def size_kbit(sizes: tuple[tuple[float, ...], ...], rung: int, segment: int,
              nominal_kbit: float) -> float:
    """Real size of segment ``segment`` at ``rung``, or the nominal size if unavailable.

    The encode manifest is finite, so segments beyond it wrap, which keeps long
    sessions on real sizes instead of silently reverting to the nominal model.
    """
    if not sizes or rung >= len(sizes) or not sizes[rung]:
        return nominal_kbit
    row = sizes[rung]
    return row[segment % len(row)]


def nominal_ratio(sizes: tuple[tuple[float, ...], ...], bitrates_kbps: tuple[int, ...],
                  segment_duration_s: float) -> list[float]:
    """Per-rung ratio of the largest real segment to the nominal size.

    A ratio above 1 is exactly the case the CBR certificate under-estimates: a
    segment heavier than ``bitrate * duration`` takes longer than the bound
    assumed, so the certified trajectory is optimistic by that factor.
    """
    out: list[float] = []
    for r, br in enumerate(bitrates_kbps):
        nominal = br * segment_duration_s
        if not sizes or r >= len(sizes) or not sizes[r] or nominal <= 0:
            out.append(1.0)
        else:
            out.append(max(sizes[r]) / nominal)
    return out
