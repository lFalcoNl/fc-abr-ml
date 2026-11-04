"""Calibration of firstdl14 on W1 browser logs (ALL five slots) of the calibration windows; prints the parameters and the fit error.
    python3 -I fit_firstdl14.py LOGDIR POS,POS,... K,K,...   (RP13 window positions; pilot branch numbers whose logs to read)
Models: ttfb = A + B x rtt (all requests; rtt = trace rtt at the request's time); first segment download: slow start from a new
connection, IW segments of 1460 B doubling per rtt, time after first byte = max(size/bw, r_last x rtt + last flight/bw); later downloads
(keep-alive connection) = no ramp (observed/ideal transfer time median 1.01-1.02); startup overhead = median(first_frame - play_request -
(end - start of the first segment request))."""
from __future__ import annotations

import gzip
import json
import statistics as S
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ladder14"))
import ladder14 as L  # noqa: E402

L.paths()
import datetime as dt  # noqa: E402

import puffer6  # noqa: E402

sys.path.insert(0, str(HERE))
import firstdl14 as F  # noqa: E402
from abr.eval.abandon import _bw  # noqa: E402


def main() -> None:
    logdir, cal = Path(sys.argv[1]), {int(x) for x in sys.argv[2].split(",")}
    puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    pts, first = [], []
    for f in [logdir / f"pilot_rp13_{k}.jsonl.logs.jsonl.gz" for k in sys.argv[3].split(",")]:
        for line in gzip.open(f, "rt"):
            w = json.loads(line)
            if w["i"] not in cal:
                continue
            tr = puffer6.load("rp13", [w["i"]])[0]
            for lg in w["logs"].values():
                pr = next(e["t"] for e in lg["events"] if e["type"] == "play_request")
                ff = next(e["t"] for e in lg["events"] if e["type"] == "first_frame")
                for n, q in enumerate(lg["extra"]["requests"]):
                    t0 = (q["t_end"] - (q["end"] - q["start"]) - pr) / 1000
                    if t0 < 0 or t0 > 200:
                        continue
                    rtt = tr.samples[min(len(tr.samples) - 1, int(t0))].rtt_ms / 1000
                    pts.append(((q["first_byte"] - q["start"]) / 1000, rtt))
                    if n == 0:
                        first.append((q["bytes"], rtt, _bw(tr, t0 + rtt, False), (q["end"] - q["first_byte"]) / 1000,
                                      (q["end"] - q["start"]) / 1000, (ff - pr) / 1000))
    n = len(pts)
    mx, my = sum(r for _, r in pts) / n, sum(t for t, _ in pts) / n
    b = sum((r - mx) * (t - my) for t, r in pts) / sum((r - mx) ** 2 for _, r in pts)
    a = my - b * mx
    print(f"requests {n}: ttfb = {a:.4f} + {b:.3f} x rtt, MAE {1000 * S.mean(abs(t - (a + b * r)) for t, r in pts):.1f} ms")
    for iw in (4, 10, 16, 20):
        err = [F.t_after_first_byte(s, bw, rt, iw) - obs for s, rt, bw, obs, _, _ in first]
        print(f"IW {iw}: first-download (after first byte) MAE {1000 * S.mean(abs(e) for e in err):.1f} ms, median err {1000 * S.median(err):.1f} ms")
    print(f"no ramp: MAE {1000 * S.mean(abs(s * 8 / 1000 / bw - obs) for s, rt, bw, obs, _, _ in first):.1f} ms")
    print(f"first requests {len(first)}; startup overhead = median(startup - first download) = {S.median(f[5] - f[4] for f in first):.3f} s")
    print(f"browser: first download median {S.median(f[4] for f in first):.3f} s, startup median {S.median(f[5] for f in first):.3f} s")
    pred = [F.TTFB_A + F.TTFB_B * rt + F.t_after_first_byte(s, bw, rt) for s, rt, bw, _, _, _ in first]
    print(f"model first download (ttfb + transfer): median {S.median(pred):.3f} s, MAE vs browser {1000 * S.mean(abs(p - f[4]) for p, f in zip(pred, first)):.1f} ms;"
          f" model startup = + {F.STARTUP_OVERHEAD_S} s: median {S.median(pred) + F.STARTUP_OVERHEAD_S:.3f} s, MAE {1000 * S.mean(abs(p + F.STARTUP_OVERHEAD_S - f[5]) for p, f in zip(pred, first)):.1f} ms")


if __name__ == "__main__":
    main()
