"""SYNTHETIC higher ladder from the R14 Tears of Steel tables (development stand-in until real media exists).
Writes OUT/<name>/media.json (vmaf_table.json schema) and OUT/<name>/ssim_table.json (ssim_db schema).
  python3 -I synth_ladder.py VMAF_TABLE SSIM_TABLE OUT
Ladders: s0 (the 8 real rungs, copy), flat16/flat25 (VMAF vs the 1080p reference extrapolated: saturates near 99-100),
ref4k16/ref4k25 (ASSUMED 4K-referenced scale: the real rungs' VMAF x 0.88, new rungs at assumed means).
New-rung sizes = top real rung's per-segment sizes x (nominal / 6000). SSIM dB = top rung + 1.6 dB per octave of bitrate."""
import json, sys, math
from pathlib import Path
v = json.load(open(sys.argv[1])); s = json.load(open(sys.argv[2])); OUT = Path(sys.argv[3])
NEW = [(9000, "2560x1066"), (12000, "2560x1066"), (16000, "3840x1600"), (25000, "3840x1600")]
REF4K_MEAN = {9000: 91.5, 12000: 93.5, 16000: 96.0, 25000: 98.0}; SCALE_1080 = 0.88
n = 8; nseg = len(v["per_segment"]["0"])
V = [[float(x) for x in v["per_segment"][str(r)]] for r in range(n)]
B = [[int(x) for x in v["sizes_bytes"][str(r)]] for r in range(n)]
S = [[float(x) for x in s["ssim_db"][str(r)]] for r in range(n)]
def build(name, mode, top):
    new = [x for x in NEW if x[0] <= top] if mode != "s0" else []
    lad = list(v["ladder_kbps"]) + [b for b, _ in new]
    Vo = [[x * (SCALE_1080 if mode == "ref4k" else 1.0) for x in row] for row in V]
    Bo, So, res = [list(r) for r in B], [list(r) for r in S], [v["resolution"][str(r)] for r in range(n)]
    d7 = [100 - x for x in V[7]]; md7 = sum(d7) / nseg; m7 = sum(Vo[7]) / nseg
    for b, rs in new:
        f = b / 6000.0
        Bo.append([int(round(x * f)) for x in B[7]])
        So.append([round(x + 1.6 * math.log2(f), 4) for x in S[7]])
        if mode == "flat":
            row = []
            for j in range(nseg):
                d6, dd7 = max(100 - V[6][j], 1e-3), max(100 - V[7][j], 1e-3)
                g = min(2.0, max(0.3, math.log(d6 / dd7) / math.log(6000 / 4500)))
                row.append(round(100 - dd7 * f ** (-g), 3))
        else:
            gain = REF4K_MEAN[b] - m7
            row = [round(min(100.0, Vo[7][j] + gain * min(2.0, max(0.5, d7[j] / md7))), 3) for j in range(nseg)]
        Vo.append(row); res.append(rs)
    for r in range(1, len(Vo)):  # keep VMAF non-decreasing in the rung per segment for new rungs
        if r >= n: Vo[r] = [max(a, b) for a, b in zip(Vo[r], Vo[r - 1])]
    d = OUT / name; d.mkdir(parents=True, exist_ok=True)
    media = {"source": "SYNTHETIC " + name + " from " + v["source"], "synthetic": True, "ladder_kbps": lad, "segment_s": v["segment_s"], "fps": v["fps"],
             "per_segment": {str(r): [round(x, 3) for x in Vo[r]] for r in range(len(lad))}, "sizes_bytes": {str(r): Bo[r] for r in range(len(lad))},
             "resolution": {str(r): res[r] for r in range(len(lad))}}
    (d / "media.json").write_text(json.dumps(media))
    (d / "ssim_table.json").write_text(json.dumps({"source": "SYNTHETIC " + name, "segment_s": 2.0, "ssim_db": {str(r): So[r] for r in range(len(lad))}}))
    print(name, len(lad), "rungs", lad[-4:], "mean VMAF", [round(sum(x) / nseg, 1) for x in Vo][-6:])
build("s0", "s0", 6000)
for top in (16000, 25000):
    build(f"flat{top // 1000}", "flat", top); build(f"ref4k{top // 1000}", "ref4k", top)
