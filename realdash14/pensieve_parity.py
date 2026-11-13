#!/usr/bin/env python3
"""R20 Pensieve arm: parity of the decision service adapter (decider14.PensieveSession) with the simulator's arm.

    RD14_MEDIA_SPEC=realdash14/media14/media_spec.json python3 realdash14/pensieve_parity.py DUMP.json

DUMP.json = decisions of the simulator's Pensieve arm (r20_work/pensieve/code/sim_latency_dump.py: per decision the last rung, buffer,
size and fetch time of the last download as the simulator's policy saw them, and the rung it chose). Each session is replayed through
the adapter exactly as the browser drives it (create = warm-up before the clock; /decide k=0 bookkeeping; then record(last download) +
decide(buffer, playing) per new segment). Prints the number of differing decisions (must be 0) and the adapter's decision latency.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decider14 as D  # noqa: E402
from control import Download  # noqa: E402


def main() -> None:
    dump = json.loads(Path(sys.argv[1]).read_text())
    diff = n = 0
    ts: list[float] = []
    warm: list[float] = []
    for s in dump["sessions"]:
        ms = D.make_session("pensieve", f"parity{s['i']}")
        ms.warmup()
        warm.append(ms.meta["warmup_ms"])
        ms.decide(0.0, False)                                       # k = 0: bookkeeping only (dash.js plays its start rung)
        for d in s["decisions"]:
            ms.record(Download(d["last_rung"], d["kbit"], d["dl_s"], d["dl_s"], 0.0, False))
            t0 = time.perf_counter()
            r = ms.decide(d["buffer_s"], d["playing"])
            ts.append((time.perf_counter() - t0) * 1000)
            n += 1
            diff += int(r != d["rung"])
    ts.sort()
    print(json.dumps({"sessions": len(dump["sessions"]), "decisions": n, "DISAGREEMENTS": diff, "adapter_decide_ms_p50": ts[len(ts) // 2],
                      "adapter_decide_ms_p99": ts[int(0.99 * (len(ts) - 1))], "adapter_decide_ms_max": ts[-1], "warmup_ms_max": max(warm)}))
    if diff:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
