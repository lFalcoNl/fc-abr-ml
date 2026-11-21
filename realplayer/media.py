#!/usr/bin/env python3
"""Real VP9 media for the real-player harness, with the simulator's exact segment sizes.

    python realplayer/media.py [--out realplayer/media]

For every ladder rung r (abr.config ladder: 0.2..16 Mb/s) and segment k (60 segments of 4.004 s), it writes a
fragmented-MP4 media segment whose size in bytes is exactly the simulator's ladder.real_sizes[r][k] (kbit x 125):
- a 240 s synthetic clip (ffmpeg testsrc2, 320x180 at 29.97 fps, keyframe every 120 frames = every segment) is
  encoded once per rung with libvpx-vp9 at constant bitrate, 60% of the rung's mean but at most 500 kbit/s, into one fragmented MP4 with
  one fragment per keyframe; the file is split into the init segment (ftyp + moov) and one media segment per
  fragment (moof + mdat), so every segment comes in under its target size. VP9, not H.264: the open-source
  Chromium of the harness has no H.264 decoder;
- each segment is then padded to its target with an ISO-BMFF `free` box, which every MP4 parser and the browser's
  Media Source Extensions skip.

So the controllers see the same sizes in the real player as in simulation, and the browser decodes and plays real
video. Every rung has the same small resolution and an encoder bitrate of at most 500 kbit/s on purpose: the harness
decodes VP9 in software on 4 shared vCPUs, where one 1080p session took 55% of the machine and its decoding
starved the network timing (stalls, downloads 22% slower than the link). Viewers decode in hardware, so that load
is a testbed artefact, and one that would penalise whichever controller picks high rungs. Bytes on the wire are
unchanged by this choice; only the decode work is. It writes <out>/r{rung}/init.mp4, <out>/r{rung}/seg{k}.m4s and <out>/manifest.json (sizes in bytes,
codec string, segment duration). Run it once; the output is deterministic up to the ffmpeg version, which is
recorded.
"""
from __future__ import annotations

import argparse
import json
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))

FPS = "30000/1001"
GOP = 120                       # 120 frames at 29.97 fps = 4.004 s = one segment
SIZE = "320x180"                # every rung: decode cost small and equal across rungs (see the module docstring)
TARGET = 0.60                   # encoder bitrate / rung bitrate, at most ENCODE_CAP_KBPS; the rest is padding
ENCODE_CAP_KBPS = 500
CODEC = "vp09.00.31.08"         # VP9 profile 0, level 3.1, 8 bit


def free_box(n_bytes: int) -> bytes:
    """An ISO-BMFF 'free' box of exactly n_bytes (n_bytes >= 8)."""
    if n_bytes < 8:
        raise ValueError("a free box needs at least 8 bytes")
    return struct.pack(">I", n_bytes) + b"free" + b"\0" * (n_bytes - 8)


def boxes(data: bytes) -> list[tuple[bytes, bytes]]:
    """Top-level ISO-BMFF boxes of ``data`` as (type, bytes)."""
    out, i = [], 0
    while i < len(data):
        n, kind = struct.unpack(">I4s", data[i:i + 8])
        if n == 1:
            n = struct.unpack(">Q", data[i + 8:i + 16])[0]
        if n < 8:
            raise ValueError("unsupported box size")
        out.append((kind, data[i:i + n]))
        i += n
    return out


def encode_rung(kbps: int, duration_s: float, workdir: Path) -> tuple[bytes, list[bytes]]:
    """Encode the clip at TARGET x ``kbps``; return (init segment, [media segment per fragment])."""
    target = int(min(TARGET * kbps, ENCODE_CAP_KBPS))
    out = workdir / "rung.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                    f"testsrc2=size={SIZE}:rate={FPS}:duration={duration_s}", "-an", "-c:v", "libvpx-vp9",
                    "-deadline", "realtime", "-cpu-used", "8", "-row-mt", "1", "-pix_fmt", "yuv420p",
                    "-b:v", f"{target}k", "-minrate", f"{target}k", "-maxrate", f"{target}k", "-g", str(GOP),
                    "-keyint_min", str(GOP), "-movflags", "frag_keyframe+empty_moov+default_base_moof",
                    "-f", "mp4", str(out)], check=True)
    init, segs, cur = b"", [], b""
    for kind, b in boxes(out.read_bytes()):
        if kind in (b"ftyp", b"moov"):
            init += b
        elif kind == b"moof":
            if cur:
                segs.append(cur)
            cur = b
        elif kind == b"mdat":
            cur += b
    if cur:
        segs.append(cur)
    return init, segs


def main() -> None:
    from abr.config import Config
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "realplayer" / "media"))
    a = ap.parse_args()
    lad = Config().ladder
    sizes = [[int(round(k * 125)) for k in row] for row in lad.real_sizes]       # kbit -> bytes
    n_seg = len(sizes[0])
    out = Path(a.out)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    with tempfile.TemporaryDirectory() as td:
        dur = n_seg * lad.segment_duration_s
        manifest = {"codec": CODEC, "segment_duration_s": lad.segment_duration_s, "n_segments": n_seg,
                    "bitrates_kbps": list(lad.bitrates_kbps), "resolution": SIZE, "encode_kbps": [int(min(TARGET * b, ENCODE_CAP_KBPS)) for b in lad.bitrates_kbps],
                    "sizes_bytes": sizes,
                    "ffmpeg": subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.splitlines()[0],
                    "padding_bytes": []}
        for r, kbps in enumerate(lad.bitrates_kbps):
            wd = Path(td) / f"r{r}"
            wd.mkdir()
            init, segs = encode_rung(kbps, dur, wd)
            if len(segs) < n_seg:
                raise SystemExit(f"rung {r}: {len(segs)} segments encoded, {n_seg} needed")
            rd = out / f"r{r}"
            rd.mkdir()
            (rd / "init.mp4").write_bytes(init)
            pads = []
            for k in range(n_seg):
                data = segs[k]
                pad = sizes[r][k] - len(data)
                if pad < 8:
                    raise SystemExit(f"rung {r} segment {k}: encoded {len(data)} B exceeds the target {sizes[r][k]} B")
                (rd / f"seg{k}.m4s").write_bytes(data + free_box(pad))
                pads.append(pad)
            manifest["padding_bytes"].append(pads)
            print(f"rung {r} ({kbps} kbit/s): {n_seg} segments, padding {min(pads)}..{max(pads)} B", flush=True)
    (out / "manifest.json").write_text(json.dumps(manifest))


if __name__ == "__main__":
    main()
