"""DASH MPD (ISO 23009-1, static, SegmentTemplate) of the harness media (realplayer/media, the same files as RP9..RP13).

One video AdaptationSet, eight Representations whose ``bandwidth`` is the nominal ladder rate (as a real service
declares it; the true per-segment sizes are in the files). The media server (``realplayer13/server.py``) serves
``/media/r<rung>/init.mp4`` and ``/media/r<rung>/seg<k>.m4s``; the session id rides in the segment URL's query so
the server logs the request.
"""
from __future__ import annotations

import json
from pathlib import Path


def build_mpd(manifest: dict, base_url: str, sid: str) -> str:
    seg_ms = round(manifest["segment_duration_s"] * 1000)           # 4004
    n = int(manifest["n_segments"])
    total_s = n * seg_ms / 1000
    res = manifest.get("resolutions") or [manifest["resolution"]] * len(manifest["bitrates_kbps"])
    codecs = manifest.get("codecs") or [manifest["codec"]] * len(res)
    fps = manifest.get("fps", 30)
    w, h = max((tuple(map(int, x.split("x"))) for x in res))
    reps = "".join(
        f'<Representation id="{r}" mimeType="video/mp4" codecs="{codecs[r]}" bandwidth="{round(float(b) * 1000)}" '
        f'width="{res[r].split("x")[0]}" height="{res[r].split("x")[1]}" frameRate="{fps}" sar="1:1" startWithSAP="1"/>'
        for r, b in enumerate(manifest["bitrates_kbps"]))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<MPD xmlns="urn:mpeg:dash:schema:mpd:2011" type="static" profiles="urn:mpeg:dash:profile:isoff-live:2011" '
            f'minBufferTime="PT4S" mediaPresentationDuration="PT{total_s:.3f}S">'
            f'<BaseURL>{base_url}/</BaseURL>'
            '<Period id="0" start="PT0S"><AdaptationSet contentType="video" segmentAlignment="true" '
            'subsegmentAlignment="true" startWithSAP="1" maxWidth="' + str(w) + '" maxHeight="' + str(h) + '">'
            f'<SegmentTemplate timescale="1000" duration="{seg_ms}" startNumber="0" '
            f'initialization="r$RepresentationID$/init.mp4" media="r$RepresentationID$/seg$Number$.m4s?sid={sid}"/>'
            f'{reps}</AdaptationSet></Period></MPD>')


if __name__ == "__main__":
    import sys
    m = json.loads(Path(sys.argv[1]).read_text())
    print(build_mpd(m, "http://h:8800/media", "S"))
