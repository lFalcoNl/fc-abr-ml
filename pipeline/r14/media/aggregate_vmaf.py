"""Rebuild vmaf_table.json per_segment from the per-frame libvmaf logs (vmaf_frames/r<k>.vmaf.json.gz).

Segment j of a rung = frames with frameNum // 48 == j (24 fps x 2-s segments); per-segment VMAF = mean of those frames.
The last segment (index 75) has the remaining 3 frames. Usage: python3 -I aggregate_vmaf.py [--check]
--check compares against vmaf_table.json and exits 1 on any difference > 5e-4 (table is rounded to 3 decimals).
"""
import gzip, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent

def per_segment(k: int) -> list[float]:
    frames = json.loads(gzip.open(HERE / "vmaf_frames" / f"r{k}.vmaf.json.gz").read())["frames"]
    seg: dict[int, list[float]] = {}
    for f in frames:
        seg.setdefault(int(f["frameNum"]) // 48, []).append(float(f["metrics"]["vmaf"]))
    return [sum(v) / len(v) for _, v in sorted(seg.items())]

if __name__ == "__main__":
    out = {str(k): per_segment(k) for k in range(8)}
    if "--check" in sys.argv:
        t = json.loads((HERE / "vmaf_table.json").read_text())["per_segment"]
        bad = [(k, i) for k in out for i, (a, b) in enumerate(zip(out[k], t[k])) if abs(a - b) > 5.1e-4] + \
              [(k, "len") for k in out if len(out[k]) != len(t[k])]
        print("vmaf_table matches frames" if not bad else f"MISMATCH {bad[:5]}"); sys.exit(1 if bad else 0)
    print(json.dumps({k: [round(x, 3) for x in v[:3]] for k, v in out.items()}))
