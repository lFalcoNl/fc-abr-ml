#!/usr/bin/env python3
"""R13: a per-segment SSIM table for the study's ladder (R13_DESIGN.md section 3), for Fugu's objective and the
SSIM-based QoE metric.

    python pipeline/ssim13.py --src /path/to/intel-iot-devkit/sample-videos     # -> p13/ssim_ladder.json

Why not the browser media's own SSIM: ``realplayer/media`` is a decode-light stand-in (a synthetic 320x180 clip whose
encoder bitrate is capped at 500 kbit/s, padded to the ladder's sizes with a ``free`` box; ``realplayer/media.py``).
Its picture is the same from rung 3 up, so its SSIM would say rungs 3-7 look alike, which no real encode of a
1.5-16 Mb/s ladder does. The table here is what those bitrates buy on real camera footage instead:

- source: 240.24 s (60 segments of 4.004 s) of 1080p camera video, CC BY 4.0 (github.com/intel-iot-devkit/
  sample-videos: classroom, worker-zone-detection, bolt-multi-size-detection, driver-action-recognition from 60 s),
  converted to 29.97 fps and stored losslessly;
- each rung encoded once with libx264 (preset medium, 2-pass ABR at the rung's nominal bitrate, keyframe every 120
  frames = every segment) at the resolution a ladder of that rate uses (RES below);
- SSIM per frame (ffmpeg's ssim filter, luma+chroma "All") of the encode scaled to 1920x1080 (bicubic) against the
  source, as Puffer scores each format against the canonical source; a segment's SSIM is its frames' mean, and its
  dB value is Puffer's ``ssim_db`` (-10 log10(1 - ssim), clamped to [0, 60]).

Output ``pipeline/p13/ssim_ladder.json``: {"ssim": [[seg ssim] per rung], "db": [[...]], "mean_db": [...], ...}.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
from pathlib import Path

PIPE = Path(__file__).resolve().parent
OUT = PIPE / "p13"
WORK = Path("/tmp/ssim13")
KBPS = (200, 400, 800, 1500, 3000, 6000, 10000, 16000)
RES = ((320, 180), (480, 270), (640, 360), (960, 540), (1280, 720), (1920, 1080), (1920, 1080), (1920, 1080))
CLIPS = (("classroom.mp4", 0.0, None), ("worker-zone-detection.mp4", 0.0, None),
         ("bolt-multi-size-detection.mp4", 0.0, None), ("driver-action-recognition.mp4", 60.0, None))
FPS = "30000/1001"
SEG_FRAMES, N_SEG = 120, 60
N_FRAMES = SEG_FRAMES * N_SEG


def ssim_db(s: float) -> float:
    return 60.0 if s >= 1.0 else max(0.0, min(60.0, -10.0 * math.log10(1.0 - s)))


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def source(src: Path) -> Path:
    out = WORK / "src.mkv"
    if out.exists():
        return out
    ins, parts = [], []
    for k, (f, ss, _) in enumerate(CLIPS):
        ins += ["-ss", str(ss), "-i", str(src / f)]
        parts.append(f"[{k}:v]scale=1920:1080:flags=bicubic,setsar=1,fps={FPS},format=yuv420p[v{k}]")
    graph = ";".join(parts) + ";" + "".join(f"[v{k}]" for k in range(len(CLIPS))) + \
        f"concat=n={len(CLIPS)}:v=1:a=0,trim=end_frame={N_FRAMES}[out]"
    run(["ffmpeg", "-y", *ins, "-filter_complex", graph, "-map", "[out]", "-c:v", "libx264", "-qp", "0",
         "-preset", "ultrafast", str(out)])
    return out


def encode(srcf: Path, r: int) -> Path:
    out = WORK / f"r{r}.mp4"
    if out.exists():
        return out
    w, h = RES[r]
    common = ["-i", str(srcf), "-vf", f"scale={w}:{h}:flags=bicubic", "-c:v", "libx264", "-preset", "medium",
              "-b:v", f"{KBPS[r]}k", "-g", str(SEG_FRAMES), "-keyint_min", str(SEG_FRAMES), "-sc_threshold", "0",
              "-passlogfile", str(WORK / f"r{r}")]
    run(["ffmpeg", "-y", *common, "-pass", "1", "-an", "-f", "null", "-"])
    run(["ffmpeg", "-y", *common, "-pass", "2", "-an", str(out)])
    return out


def frame_ssim(srcf: Path, enc: Path, r: int) -> list[float]:
    log = WORK / f"r{r}.ssim"
    if not log.exists():
        tmp = log.with_suffix(".part")
        run(["ffmpeg", "-y", "-i", str(enc), "-i", str(srcf), "-lavfi",
             f"[0:v]scale=1920:1080:flags=bicubic[d];[d][1:v]ssim=stats_file={tmp}", "-f", "null", "-"])
        tmp.rename(log)
    by_n: dict[int, float] = {}
    for m in re.finditer(r"n:(\d+) .*?All:([0-9.]+)", log.read_text()):
        by_n.setdefault(int(m.group(1)), float(m.group(2)))
    vals = [by_n[n] for n in range(1, N_FRAMES + 1) if n in by_n]     # the filter repeats the last frame once
    if len(vals) != N_FRAMES:
        raise SystemExit(f"rung {r}: {len(vals)} SSIM frames, expected {N_FRAMES}")
    return vals


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    a = ap.parse_args()
    WORK.mkdir(parents=True, exist_ok=True)
    srcf = source(Path(a.src))
    ssim, db, kbps_real = [], [], []
    for r in range(len(KBPS)):
        enc = encode(srcf, r)
        f = frame_ssim(srcf, enc, r)
        seg = [sum(f[k * SEG_FRAMES:(k + 1) * SEG_FRAMES]) / SEG_FRAMES for k in range(N_SEG)]
        ssim.append(seg)
        db.append([ssim_db(s) for s in seg])
        kbps_real.append(enc.stat().st_size * 8 / 1000 / (N_FRAMES * 1001 / 30000))
        print(f"[ssim13] rung {r} {KBPS[r]} kbit/s {RES[r]}: mean SSIM {sum(seg) / N_SEG:.5f}, "
              f"{sum(db[-1]) / N_SEG:.2f} dB, encoded {kbps_real[-1]:.0f} kbit/s", flush=True)
    OUT.mkdir(exist_ok=True)
    ff = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.splitlines()[0]
    (OUT / "ssim_ladder.json").write_text(json.dumps({
        "ssim": ssim, "db": db, "mean_db": [sum(d) / N_SEG for d in db], "kbps": KBPS, "res": RES,
        "encoded_kbps": kbps_real, "clips": CLIPS, "ffmpeg": ff, "segment_frames": SEG_FRAMES}, indent=1))


if __name__ == "__main__":
    main()
