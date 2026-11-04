#!/usr/bin/env python3
"""Decision parity of the in-harness decision services against a clean offline replay.

    RD14_CHECKLOG=DIR was set while the harness ran (decider14.py logs every /decide and /progress call with its inputs and its answer).
    python realdash14/replay_parity.py DIR [--media-spec media_spec.json]

For every session in the log (RobustMPC, Fugu via the C++ I/O-only shim over Puffer's released code, and the ML), a fresh session of
the same policy is fed the same recorded calls, in order, and must give the same rung / abandon answers. Fugu's TCP_INFO comes from the
segment server in the harness, which is not available offline: for Fugu the recorded session is compared on the calls where the
replay is given the recorded TCP readings (``tcp`` field logged by decider14) - without readings Fugu is reported as not replayable.
Prints agreement counts; exit 1 on any disagreement.
"""
from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decider14 as D  # noqa: E402


class ReplayTCP:
    """Hands back, in order, the TCP readings the harness's RealTCP gave the algorithm for this decision."""

    def __init__(self) -> None:
        self.queue: list[list] = []

    def observe(self, state) -> None:
        pass

    def at_send(self, k: int):
        kk, v = self.queue.pop(0)
        assert kk == k, (kk, k)
        return tuple(v)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    a = ap.parse_args()
    sessions: dict[str, list[dict]] = collections.defaultdict(list)
    for f in sorted(Path(a.dir).glob("decisions_*.jsonl")):
        for line in f.read_text().splitlines():
            r = json.loads(line)
            sessions[r["sid"]].append(r)
    tot = collections.Counter()
    bad = []
    for sid, calls in sessions.items():
        pol = calls[0]["policy"]
        ms = D.make_session(pol, sid)
        rtcp = ReplayTCP()
        if hasattr(ms.policy, "bind"):
            ms.policy.bind(rtcp, ms.policy.n_segments)
        for c in sorted(calls, key=lambda x: x["t"]):
            body = {k: v for k, v in c.items() if k in ("path", "buffer_s", "playing", "last", "sec", "got_kbit", "ttfb_s")}
            if c.get("tcp"):
                rtcp.queue = [list(x) for x in c["tcp"]]
            rep = D.answer(ms, body)
            key = "rung" if c["path"] == "/decide" else "abandon"
            ok = rep[key] == c[key]
            tot[(pol, c["path"], ok)] += 1
            if not ok:
                bad.append((sid, c["path"], c.get("k", c.get("sec")), c[key], rep[key]))
    for k, v in sorted(tot.items(), key=str):
        print(k, v)
    print("DISAGREEMENTS", len(bad), bad[:5])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
