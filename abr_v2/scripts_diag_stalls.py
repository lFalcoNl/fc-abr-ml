#!/usr/bin/env python3
"""Where does v8's extra stall time come from? VALIDATION ONLY; held-out is never read.

For every segment the controller fetches, record the state it decided in and what happened,
then attribute each stalled segment to one cause, checked in this order:
  floor          fetched at the lowest rung: unavoidable at that moment, so the cause is the
                 buffer drain BEFORE it;
  bound_overshot the throughput realised for that segment fell below the bound the
                 certificate used: the premise failed;
  after_upswitch the rung rose within the last two decisions;
  other          everything else.
For each stall also record how many earlier decisions sat ABOVE the lowest rung while the
buffer was falling, which is the bitrate that could have bought the buffer back.
"""
from __future__ import annotations

import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, "src")
import abr.eval.simulator as simmod  # noqa: E402
from abr.cli import _roster  # noqa: E402
from abr.config import Config  # noqa: E402
from abr.data.real_traces import train_val_suites  # noqa: E402
from abr.data.scenarios import build_suite  # noqa: E402
from abr.policy.neural import NeuralPolicy  # noqa: E402

LOG: list[dict] = []
_orig = simmod.player_step


def _rec(ps, trace, ladder, rung):
    pre = {"buf": ps.buffer_s, "playing": ps.playing, "rung": rung, "last": ps.last_rung}
    res = _orig(ps, trace, ladder, rung)
    pre.update(rebuf=res.rebuffer_s, tp=res.measured_tp_kbps)
    LOG.append(pre)
    return res


class Spy(NeuralPolicy):
    def decide(self, state):
        r = super().decide(state)
        self.bounds.append(max(self._own.lcb(), 0.0) if self._policy.bound_mode != "sim" else state.lcb_kbps)
        self.tops.append(self.last_safe[-1])
        return r


def main() -> None:
    model = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v8/model.pt")
    cfg = Config()
    roster = _roster(cfg, model)
    full = roster["fcabr_full"]
    _, rv = train_val_suites(Path(".").resolve().parent)
    simmod.player_step = _rec
    try:
        for sname, suite in (("synthetic val", build_suite(cfg.seeds.val, duration_s=240)), ("real val", rv)):
            stall = defaultdict(float)
            causes = defaultdict(float); counts = defaultdict(int)
            drain_above = []
            for t in suite:
                for n in ("pensieve", "bola"):
                    LOG.clear(); simmod.simulate(roster[n], t, cfg.ladder, simmod.SimConfig(policy=cfg.policy))
                    stall[n] += sum(g["rebuf"] for g in LOG)
                spy = Spy(full._model, cfg.ladder, full._policy, "v8"); spy.bounds, spy.tops = [], []
                LOG.clear(); simmod.simulate(spy, t, cfg.ladder, simmod.SimConfig(policy=cfg.policy))
                segs = list(LOG)
                stall["fcabr_full"] += sum(g["rebuf"] for g in segs)
                for i, g in enumerate(segs):
                    if g["rebuf"] <= 1e-6:
                        continue
                    if g["rung"] == 0:
                        c = "floor"
                    elif i < len(spy.bounds) and g["tp"] < spy.bounds[i]:
                        c = "bound_overshot"
                    elif any(segs[j]["rung"] > segs[j - 1]["rung"] for j in range(max(1, i - 1), i + 1)):
                        c = "after_upswitch"
                    else:
                        c = "other"
                    causes[c] += g["rebuf"]; counts[c] += 1
                    # decisions in the 5 before the stall that sat above the lowest rung while
                    # the buffer was falling: bitrate that could have bought buffer instead
                    win = segs[max(0, i - 5):i]
                    drain_above.append(sum(1 for k in range(1, len(win))
                                           if win[k]["rung"] > 0 and win[k]["buf"] < win[k - 1]["buf"]))
            tot = stall["fcabr_full"]
            print(f"\n=== {sname}: {len(suite)} episodes")
            print(f"   total stall s: v8 {tot:.1f} | retrained Pensieve {stall['pensieve']:.1f} | BOLA {stall['bola']:.1f}")
            for c in ("floor", "bound_overshot", "after_upswitch", "other"):
                print(f"     {c:>15}: {causes[c]:7.1f} s  ({100 * causes[c] / tot if tot else 0:5.1f}%)  in {counts[c]} segments")
            if drain_above:
                print(f"   in the 5 decisions before a stall, v8 sat above the lowest rung on a falling "
                      f"buffer {statistics.fmean(drain_above):.2f} times on average")
    finally:
        simmod.player_step = _orig


if __name__ == "__main__":
    main()
