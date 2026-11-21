"""VMAF (Netflix libvmaf, model vmaf_v0.6.1) for every segment of every rung vs the source, at 1080p.

    python compute_vmaf.py --media DIR --out vmaf_table.json [--ref-dir REFDIR]

Needs an ffmpeg built with --enable-libvmaf (record `ffmpeg -version`, `ffmpeg -filters | grep libvmaf`, sha256 of the
binary: written into the output). The reference is the lossless source regenerated from the deterministic
testsrc2 clip of realplayer/media.py (320x180, 29.97 fps); reference and distorted are both bicubic-upscaled to
1920x1080 (standard practice for a 1080p display) before libvmaf. Each segment = init.mp4 + segK.m4s (padding `free`
boxes are skipped by the demuxer). STATUS: not run -- no libvmaf available in the build environment (see METRICS.md).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

MODEL = "version=vmaf_v0.6.1"
FILTER = ("[0:v]scale=1920:1080:flags=bicubic,setpts=PTS-STARTPTS[d];[1:v]scale=1920:1080:flags=bicubic,setpts=PTS-STARTPTS[r];"
          f"[d][r]libvmaf=model={MODEL}:log_fmt=json:log_path={{log}}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--media", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    ff = shutil.which("ffmpeg")
    if not ff or "libvmaf" not in subprocess.run([ff, "-hide_banner", "-filters"], capture_output=True, text=True).stdout:
        raise SystemExit("ffmpeg with libvmaf not available")
    media = Path(a.media)
    man = json.loads((media / "manifest.json").read_text())
    n, seg_s = man["n_segments"], man["segment_duration_s"]
    out: dict = {"model": MODEL, "filter": FILTER, "ffmpeg": subprocess.run([ff, "-version"], capture_output=True, text=True).stdout.splitlines()[0],
                 "ffmpeg_sha256": hashlib.sha256(Path(ff).read_bytes()).hexdigest(), "per_segment": {}}
    with tempfile.TemporaryDirectory() as td:
        ref = Path(td) / "ref.mkv"
        subprocess.run([ff, "-y", "-f", "lavfi", "-i", "testsrc2=size=320x180:rate=30000/1001:duration=240.24", "-c:v", "ffv1", str(ref)], check=True, capture_output=True)
        for r in range(len(man["bitrates_kbps"])):
            vals = []
            for k in range(n):
                seg = Path(td) / "s.mp4"
                seg.write_bytes((media / f"r{r}" / "init.mp4").read_bytes() + (media / f"r{r}" / f"seg{k}.m4s").read_bytes())
                log = Path(td) / "v.json"
                cmd = [ff, "-y", "-i", str(seg), "-ss", f"{k * seg_s:.3f}", "-t", f"{seg_s:.3f}", "-i", str(ref), "-lavfi", FILTER.format(log=log), "-f", "null", "-"]
                subprocess.run(cmd, check=True, capture_output=True)
                vals.append(json.loads(log.read_text())["pooled_metrics"]["vmaf"]["mean"])
            out["per_segment"][str(r)] = vals
            print("rung", r, sum(vals) / len(vals), flush=True)
    Path(a.out).write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
