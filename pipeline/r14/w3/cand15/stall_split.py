"""Audit-2 reporting: stall split by context x rung, from the rows alone (st.copies = per-index (rung, arrival wall time) of every copy; st.playhead = the
playhead breakpoints (wall t, media position), slope 1 playing / 0 stalled).  Every stall interval (startup excluded: it is startup_time) is attributed to
the NEW segment j the playhead waits at (j = position / 2 s), with
  rung    = rung of j's first copy (0 vs >= 1)
  context = 'startup'   j <= 4 (segments k1-4 after the first)
            'up_rep_b3-9' / 'up_rep_other'   replacement copies of earlier indices arrived between j-1's and j's first copy (a fastSwitch chain), and the
                          buffer when j-1 arrived was in [3, 9] s / outside
            'new'       otherwise
Per cell: stall seconds summed over the windows, divided by the number of ML instances (s per instance-run of the 1200 windows), per category.
  python3 -I stall_split.py ROWS_DIR KEY[,KEY...]     (rows: runs/<dir>/<key>*.jsonl, any shard / seed layout)"""
import glob
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEG = 2.0


def pos_at(ph, t):
    if not ph or t <= ph[0][0]:
        return 0.0
    for (t0, p0), (t1, p1) in zip(ph, ph[1:]):
        if t <= t1:
            return p0 + (p1 - p0) * (t - t0) / max(t1 - t0, 1e-12)
    return ph[-1][1]


def split(st):
    cp, ph = st["copies"], st["playhead"]
    arr = [c[0][1] for c in cp]
    out = defaultdict(float)
    for (t0, p0), (t1, p1) in zip(ph, ph[1:]):
        stall = (t1 - t0) - (p1 - p0)
        if stall <= 1e-6:
            continue
        j = min(len(cp) - 1, int((p1 + 1e-6) // SEG))
        r = cp[j][0][0]
        if j <= 4:
            ctx = "startup"
        else:
            lo, hi = arr[j - 1], arr[j]
            chain = any(t > lo + 1e-9 and t < hi + 1e-9 for i in range(j) for (_, t) in cp[i][1:])
            if chain:
                b = SEG * j - pos_at(ph, lo)
                ctx = "up_rep_b3-9" if 3.0 <= b <= 9.0 else "up_rep_other"
            else:
                ctx = "new"
        out[f"{ctx}|r{'0' if r == 0 else '1+'}"] += stall
    return out


def main():
    d, keys = sys.argv[1], sys.argv[2].split(",")
    cats = [f"{c}|r{r}" for c in ("startup", "up_rep_b3-9", "up_rep_other", "new") for r in ("0", "1+")]
    print("| cell | instances | total | " + " | ".join(cats) + " |")
    print("|" + "---|" * (3 + len(cats)))
    for k in keys:
        tot, seeds = defaultdict(float), set()
        for f in glob.glob(str(HERE / "runs" / d / f"{k}.*jsonl")) + glob.glob(str(HERE / "runs" / d / f"{k}.jsonl")):
            for l in open(f):
                r = json.loads(l)
                if r.get("key", k) != k and not Path(f).name.startswith(k + "."):
                    continue
                seeds.add(r.get("seed"))
                for c, v in split(r["st"]).items():
                    tot[c] += v
        n = max(1, len(seeds))
        print(f"| {k} | {len(seeds)} | {sum(tot.values()) / n:.1f} | " + " | ".join(f"{tot[c] / n:.1f}" for c in cats) + " |")


if __name__ == "__main__":
    main()
