#!/usr/bin/env python3
"""media_spec.json of the R14 media (built by pipeline/r14/media/build_media.sh): what the harness, the MPD and the decision
services need. Per rung: resolution, codec string, nominal and actual bitrate; per segment: bytes (files as served) and the
SSIM of the rung's segment against the 1080p source (Puffer's MPC/Fugu take an SSIM per chunk; ffmpeg ssim filter, rung
upscaled bicubic to 1920x800 like the VMAF pass, Y-plane 'All' mean over the segment's frames).

    python realdash14/make_spec.py /home/user/r14media OUT/media_spec.json [--no-ssim]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

NOMINAL = [145, 365, 730, 1100, 2000, 3000, 4500, 6000]      # build_media.sh LADDER


def probe(ffprobe: str, f: Path) -> dict:
    out = subprocess.run([ffprobe, "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=codec_name,profile,level,width,height,r_frame_rate", "-of", "json", str(f)],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)["streams"][0]


def codec_string(ffprobe: str, init: Path) -> str:
    out = subprocess.run([ffprobe, "-v", "error", "-show_entries", "stream=codec_tag_string", "-of", "csv=p=0", str(init)],
                         capture_output=True, text=True).stdout
    # ffmpeg's dash muxer writes avc1.<profile><constraints><level> in its own MPD; read it from there
    mpd = (init.parent / "manifest.mpd").read_text()
    m = re.search(r'codecs="([^"]+)"', mpd)
    return m.group(1) if m else "avc1.640028"


def ssim_segments(ff: str, root: Path, r: int, n: int, seg_s: float, src: Path, work: Path) -> list[float]:
    cat = work / f"r{r}.mp4"
    with cat.open("wb") as fh:
        fh.write((root / f"r{r}" / "init.mp4").read_bytes())
        for k in range(1, n + 1):
            fh.write((root / f"r{r}" / f"seg{k}.m4s").read_bytes())
    log = work / f"ssim{r}.log"
    subprocess.run([ff, "-hide_banner", "-loglevel", "error", "-i", str(cat), "-i", str(src), "-lavfi",
                    "[0:v]scale=1920:800:flags=bicubic,format=yuv420p,setpts=PTS-STARTPTS[d];"
                    "[1:v]fps=24,format=yuv420p,setpts=PTS-STARTPTS[s];[d][s]ssim=stats_file=" + str(log), "-f", "null", "-"], check=True)
    per = {}
    for line in log.read_text().splitlines():
        m = re.search(r"n:(\d+) .* All:([0-9.]+)", line)
        if m:
            per.setdefault((int(m.group(1)) - 1) // int(round(seg_s * 24)), []).append(float(m.group(2)))
    return [sum(per[k]) / len(per[k]) for k in range(n)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("out")
    ap.add_argument("--no-ssim", action="store_true")
    ap.add_argument("--ff", default="/home/user/r14media/ff")
    ap.add_argument("--src", default="/home/user/r14media/src.mov")
    a = ap.parse_args()
    root, ff = Path(a.root), str(Path(a.ff) / "bin" / "ffmpeg")
    ffprobe = str(Path(a.ff) / "bin" / "ffprobe")
    seg_s = 2.0
    rungs = sorted(int(p.name[1:]) for p in root.glob("r[0-9]"))
    n = min(len(list((root / f"r{r}").glob("seg*.m4s"))) for r in rungs)
    sizes, res, codecs = [], [], []
    for r in rungs:
        st = probe(ffprobe, root / f"r{r}" / "init.mp4")
        res.append(f"{st['width']}x{st['height']}")
        codecs.append(codec_string(ffprobe, root / f"r{r}" / "init.mp4"))
        sizes.append([(root / f"r{r}" / f"seg{k}.m4s").stat().st_size for k in range(1, n + 1)])
    actual = [sum(s) * 8 / 1000 / (n * seg_s) for s in sizes]
    spec = {"segment_duration_s": seg_s, "n_segments": n, "bitrates_kbps": [round(x, 1) for x in actual], "nominal_kbps": NOMINAL,
            "resolutions": res, "codecs": codecs, "fps": 24, "sizes_bytes": sizes, "init_bytes": [(root / f"r{r}" / "init.mp4").stat().st_size for r in rungs]}
    if not a.no_ssim:
        work = Path(a.out).parent / "ssim_work"
        work.mkdir(parents=True, exist_ok=True)
        spec["ssim"] = [ssim_segments(ff, root, r, n, seg_s, Path(a.src), work) for r in rungs]
    Path(a.out).write_text(json.dumps(spec))
    print(f"{len(rungs)} rungs x {n} segments; actual kbps {spec['bitrates_kbps']}")


if __name__ == "__main__":
    main()
