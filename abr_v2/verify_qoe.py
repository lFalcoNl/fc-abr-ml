#!/usr/bin/env python3
"""Independent QoE verifier. Standard library only: it imports NOTHING from this project.

Reads per-segment session records (scripts_export_sessions.py) and recomputes linear QoE two
ways, so a reviewer can check both the numbers and the choice of formula:

A. "committed": the scorer the papers report.
       QoE = (1/N) * [ sum q_n  -  mu * sum T_n  -  sum_{n>=2} |q_n - q_{n-1}| ]
   q_n = nominal bitrate of segment n in Mb/s, T_n = stall while fetching it. The startup
   fill is not charged, and the first segment has no switch term.

B. "pensieve-faithful": a verbatim port of the per-chunk reward in the Pensieve authors'
   released code (github.com/hongzimao/pensieve, sim/multi_agent.py):
       reward = VIDEO_BIT_RATE[r]/M_IN_K - REBUF_PENALTY*rebuf
                - SMOOTH_PENALTY*|VIDEO_BIT_RATE[r] - VIDEO_BIT_RATE[last_r]|/M_IN_K
   with SMOOTH_PENALTY = 1, last_r initialised to DEFAULT_QUALITY = 1 (the second rung),
   and, as in that code's environment, the buffer starting empty, so every second spent
   waiting for the startup fill counts as rebuffering. Averaged per chunk.

Both are the linear QoE of Yin et al. (SIGCOMM 2015, doi:10.1145/2785956.2787486) as used
by Pensieve (Mao et al., SIGCOMM 2017, doi:10.1145/3098822.3098843), whose mu = 4.3 equals
its top bitrate in Mb/s; mu = R_max is the same convention at a 16 Mb/s top rung.

Usage: python3 verify_qoe.py sessions.json [mu ...]
"""
import json
import statistics
import sys


def qoe_committed(segs, mu):
    n = len(segs)
    q = [s["bitrate_kbps"] / 1000.0 for s in segs]
    stall = sum(s["rebuffer_s"] for s in segs)
    smooth = sum(abs(q[i] - q[i - 1]) for i in range(1, n))
    return (sum(q) - mu * stall - smooth) / n


def qoe_pensieve(segs, mu, ladder_kbps, default_quality=1):
    total, last = 0.0, default_quality
    for s in segs:
        r = s["rung"]
        # the startup fill is a wait with nothing playing: Pensieve's environment charges it
        rebuf = s["rebuffer_s"] + (s["download_s"] if not s["playing_before"] else 0.0)
        total += (ladder_kbps[r] / 1000.0 - mu * rebuf
                  - abs(ladder_kbps[r] - ladder_kbps[last]) / 1000.0)
        last = r
    return total / len(segs)


def main():
    data = json.load(open(sys.argv[1]))
    mus = [float(x) for x in sys.argv[2:]] or [16.0, 4.3]
    lad = data["ladder_kbps"]
    by = {}
    for s in data["sessions"]:
        by.setdefault((s["substrate"], s["controller"]), []).append(s["segments"])
    for mu in mus:
        for sub in sorted({k[0] for k in by}):
            print(f"\n=== {sub}, mu = {mu}  ({data['suite']}, {data['model']})")
            rows = []
            for (sb, ctl), sess in by.items():
                if sb != sub:
                    continue
                a = statistics.fmean(qoe_committed(x, mu) for x in sess)
                b = statistics.fmean(qoe_pensieve(x, mu, lad) for x in sess)
                st = statistics.fmean(sum(g["download_s"] for g in x if not g["playing_before"]) for x in sess)
                rows.append((ctl, a, b, st))
            ra = {c: i for i, (c, *_ ) in enumerate(sorted(rows, key=lambda r: -r[1]), 1)}
            rb = {c: i for i, (c, *_ ) in enumerate(sorted(rows, key=lambda r: -r[2]), 1)}
            print(f"   {'controller':>11} {'committed':>10} {'rank':>4} {'pensieve-faithful':>18} {'rank':>4} {'startup wait s':>14}")
            for ctl, a, b, st in sorted(rows, key=lambda r: -r[2]):
                print(f"   {ctl:>11} {a:10.3f} {ra[ctl]:>4} {b:18.3f} {rb[ctl]:>4} {st:14.2f}")


if __name__ == "__main__":
    main()
