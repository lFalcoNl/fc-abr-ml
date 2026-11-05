"""The encoded video: per-segment sizes and per-segment VMAF of every rung.

The table is ``fcabr/data/media.json`` (the R14 encode: 8 rungs, 76 two-second segments; byte sizes from the MPD
segments, VMAF per segment from libvmaf). A session plays the first ``n_segments`` segments; indices beyond the
encode wrap around (``index % 76``), as the evaluation simulator does.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from functools import cache
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
MEDIA_FILE = DATA / "media.json"


@dataclass(frozen=True)
class Media:
    """Sizes (kbit) and VMAF of every segment of every rung, plus the segment duration."""

    segment_s: float
    sizes_kbit: tuple[tuple[float, ...], ...]  # sizes_kbit[rung][index]
    vmaf: tuple[tuple[float, ...], ...]  # vmaf[rung][index]
    sha256: str

    @property
    def n_rungs(self) -> int:
        return len(self.sizes_kbit)

    @property
    def n_encoded(self) -> int:
        return len(self.sizes_kbit[0])

    def size_row(self, index: int) -> list[float]:
        """The size (kbit) of segment ``index`` at every rung."""
        j = index % self.n_encoded
        return [self.sizes_kbit[r][j] for r in range(self.n_rungs)]

    def vmaf_row(self, index: int) -> list[float]:
        """The VMAF of segment ``index`` at every rung."""
        j = index % self.n_encoded
        return [self.vmaf[r][j] for r in range(self.n_rungs)]


@cache
def load_media(path: Path = MEDIA_FILE) -> Media:
    """Read the media table (sizes in bytes are converted to kbit as ``bytes * 8 / 1000``)."""
    raw = path.read_bytes()
    d = json.loads(raw)
    n = len(d["ladder_kbps"])
    sizes = tuple(tuple(int(b) * 8 / 1000.0 for b in d["sizes_bytes"][str(r)]) for r in range(n))
    vmaf = tuple(tuple(float(v) for v in d["per_segment"][str(r)]) for r in range(n))
    return Media(float(d["segment_s"]), sizes, vmaf, hashlib.sha256(raw).hexdigest())
