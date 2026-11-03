#!/usr/bin/env python3
"""Segment server for the R14 media (Tears of Steel DASH, ffmpeg numbering seg1..seg76, no padding).

``realplayer13/server.py`` unchanged, except how media are loaded: the files are served as they are (no trailing
free box), and ffmpeg's ``segN.m4s`` (N from 1) is published as ``seg<N-1>.m4s`` so the request log and the MPD
(startNumber 0) are 0-based as the event log (EVENT_LOG_FORMAT.md) requires.
    python realdash14/server14.py --media DIR [--port 8800]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "realplayer13"))
import server as S  # noqa: E402


def load_media(media: Path):
    heads: dict[str, bytes] = {}
    for f in sorted(media.rglob("*.m4s")) + sorted(media.rglob("init.mp4")):
        rel = str(f.relative_to(media))
        m = re.match(r"^(r\d+)/seg(\d+)\.m4s$", rel)
        if m:
            rel = f"{m.group(1)}/seg{int(m.group(2)) - 1}.m4s"
        heads["/media/" + rel] = f.read_bytes()
    return heads, {k: 0 for k in heads}, bytes(1)


S.load_media = load_media

if __name__ == "__main__":
    S.main()
