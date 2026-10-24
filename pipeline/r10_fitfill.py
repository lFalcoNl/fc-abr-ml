"""Fit physics v5's queue fill to the pilot's real refetch delays (dev data).

For every abandonment in the real-player pilot: the refetch's measured time to first byte against v5's prediction,
the time to deliver min(fill x queue, unreceived bits of the aborted segment) from the abort, plus two round trips.
"""
import json
import sys

import numpy as np

sys.path.insert(0, "/tmp/claude-0/-home-user/d63fbc55-fd72-5232-8d3e-8b866b3c03a0/scratchpad/rp9")
sys.path.insert(0, "/home/user/fc-abr/pipeline")
from gzlines import lines  # noqa: E402

from abr.config import Config  # noqa: E402
from abr.eval.abandon import _deliver  # noqa: E402
from abr.eval.physics5 import queue_kbit  # noqa: E402


def main():
    import puffer6
    pos = json.load(open("/home/user/fc-abr/realplayer9/runs/pilot_positions.json"))
    lad = Config().ladder
    obs, pred = [], {f: [] for f in (0.0, 0.25, 0.5, 0.75, 1.0)}
    for r in lines("/home/user/fc-abr/realplayer9/runs/pilot_dev6_100.jsonl.logs.jsonl.gz"):
        w = puffer6.load("dev6", [pos[r["i"]]])[0]
        q = queue_kbit(w)
        rtt = float(np.median([s.rtt_ms for s in w.samples])) / 1000.0
        for slot, lg in r["logs"].items():
            for e in lg["log"]:
                if not e["abandoned"]:
                    continue
                k, at = e["k"], e["abandoned_info"]["at_s"]
                frm = e["abandoned_info"]["from"]
                size = lad.real_sizes[frm][k % len(lad.real_sizes[frm])]
                t0 = e["request_t"]
                got = _deliver(w, t0, size, rtt, True, stop_at=t0 + at)[1]
                obs.append(e["ttfb_s"])
                for f in pred:
                    stale = min(f * q, max(0.0, size - got))
                    end = _deliver(w, t0 + at, stale + 1e-6, 2 * rtt, True)[0]
                    pred[f].append(end - (t0 + at))
    obs = np.array(obs)
    print(len(obs), "abandonments; observed refetch ttfb median %.2f mean %.2f p90 %.2f" % (np.median(obs), obs.mean(), np.percentile(obs, 90)))
    for f, p in pred.items():
        p = np.array(p)
        print(f"fill {f:4.2f}: predicted median {np.median(p):.2f} mean {p.mean():.2f} p90 {np.percentile(p, 90):.2f}; "
              f"median abs err {np.median(np.abs(p - obs)):.2f}; corr {np.corrcoef(p, obs)[0, 1]:.2f}")


main()
