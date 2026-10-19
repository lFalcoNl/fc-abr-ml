#!/usr/bin/env python3
"""Real H.264 media for the real-player harness, with the simulator's exact segment sizes.

    python realplayer/media.py [--out realplayer/media]

For every ladder rung r (abr.config ladder: 0.2..16 Mb/s) and segment k (60 segments of 4.004 s), it writes a
fragmented-MP4 media segment whose size in bytes is exactly the simulator's ladder.real_sizes[r][k] (kbit x 125):
- a 240 s synthetic clip (ffmpeg testsrc2, 1280x720, 29.97 fps, keyframe every 120 frames = every segment) is
  encoded once per rung with x264 at 70% of the rung's mean bitrate, capped, so every segment comes in under its
  target size;
- each segment is then padded to its target with an ISO-BMFF `free` box, which every MP4 parser and the browser's
  Media Source Extensions skip.

So the controllers see the same sizes in the real player as in simulation, and the browser decodes and plays real
video. It writes <out>/r{rung}/init.mp4, <out>/r{rung}/seg{k}.m4s and <out>/manifest.json (sizes in bytes,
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
SIZE = "1280x720"
CODEC = "avc1.64001f"           # H.264 High, level 3.1


def free_box(n_bytes: int) -> bytes:
    """An ISO-BMFF 'free' box of exactly n_bytes (n_bytes >= 8)."""
    if n_bytes < 8:
        raise ValueError("a free box needs at least 8 bytes")
    return struct.pack(">I", n_bytes) + b"free" + b"\0" * (n_bytes - 8)


def encode_rung(src: Path, kbps: float, workdir: Path) -> list[Path]:
    """Encode the clip at ~70% of ``kbps`` into fMP4 HLS segments; return [init, seg0, seg1, ...]."""
    target = int(0.70 * kbps)
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-an", "-c:v", "libx264", "-preset", "veryfast",
           "-profile:v", "high", "-level", "3.1", "-pix_fmt", "yuv420p", "-b:v", f"{target}k",
           "-maxrate", f"{target}k", "-bufsize", f"{target}k", "-g", str(GOP), "-keyint_min", str(GOP),
           "-sc_threshold", "0", "-f", "hls", "-hls_time", "4.004", "-hls_segment_type", "fmp4",
           "-hls_flags", "independent_segments", "-hls_playlist_type", "vod",
           "-hls_fmp4_init_filename", "init.mp4", "-hls_segment_filename", str(workdir / "seg%d.m4s"),
           str(workdir / "index.m3u8")]
    subprocess.run(cmd, check=True)
    segs = sorted(workdir.glob("seg*.m4s"), key=lambda p: int(p.stem[3:]))
    return [workdir / "init.mp4", *segs]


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
        src = Path(td) / "src.mp4"
        dur = n_seg * lad.segment_duration_s
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                        f"testsrc2=size={SIZE}:rate={FPS}:duration={dur}", "-c:v", "libx264", "-qp", "0",
                        "-preset", "ultrafast", str(src)], check=True)
        manifest = {"codec": CODEC, "segment_duration_s": lad.segment_duration_s, "n_segments": n_seg,
                    "bitrates_kbps": list(lad.bitrates_kbps), "sizes_bytes": sizes,
                    "ffmpeg": subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.splitlines()[0],
                    "padding_bytes": []}
        for r, kbps in enumerate(lad.bitrates_kbps):
            wd = Path(td) / f"r{r}"
            wd.mkdir()
            files = encode_rung(src, kbps, wd)
            init, segs = files[0], files[1:]
            if len(segs) < n_seg:
                raise SystemExit(f"rung {r}: {len(segs)} segments encoded, {n_seg} needed")
            rd = out / f"r{r}"
            rd.mkdir()
            shutil.copy(init, rd / "init.mp4")
            pads = []
            for k in range(n_seg):
                data = segs[k].read_bytes()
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
