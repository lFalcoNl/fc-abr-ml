#!/usr/bin/env python3
"""python realdash14/lane_sweep_report.py realdash14/runs/sweep -> per lane count: wall, windows, cpu_busy mean/p95/max, dropped frames, failures,
startup/stall per arm vs the 1-lane (or lowest) run."""
import json, re, sys, statistics as st
from pathlib import Path
d = Path(sys.argv[1]); wall = {}
for l in (d / "sweep_wall.txt").read_text().splitlines():
    L, s, *_ = l.split(); wall[int(L)] = int(s)
for L in sorted(wall):
    f = d / f"sweep_{L}.jsonl"
    if not f.exists(): continue
    rows = [json.loads(x) for x in f.read_text().splitlines()]
    arms = [a for r in rows for a in r["arms"].values()]
    ok = [a for a in arms if "cpu_busy" in a]; cpu = sorted(a["cpu_busy"] for a in ok)
    drop = sum(a.get("dropped") or 0 for a in ok)
    su = []; sd = []
    for a in ok:
        m = re.search(r"startup ([0-9.]+)", a.get("summary", "")); su += [float(m.group(1))] if m else []
    print(f"lanes {L}: wall {wall[L]} s, {len(rows)} windows ({wall[L]/max(1,len(rows)):.0f} s/window), sessions {len(ok)}/{len(arms)}, cpu_busy mean {st.mean(cpu):.2f} "
          f"p95 {cpu[int(.95*(len(cpu)-1))]:.2f} max {cpu[-1]:.2f}, dropped frames {drop}, mean startup {st.mean(su):.2f} s" if ok else f"lanes {L}: no sessions")
