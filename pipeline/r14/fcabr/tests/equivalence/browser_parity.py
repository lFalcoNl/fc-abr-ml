"""Browser-decider parity: the same /decide and /progress calls to the experimental decider and to fcabr.

Reference = W1's browser bookkeeping (realplayer13/control.py ``MeasuredSession``: download records, physics-v4
state, the candidate's own first rung as in realdash14/decider14.py) around W3's Candidate15 srch_abm policy and its
stepwise abandonment rule (``Candidate15.stepwise_abandon``). New = :class:`fcabr.adapters.BrowserSession`.

A small player emulator drives both on a capacity trace: one /decide per segment (with the record of the previous
download), one /progress per second of a download under the rule, a refetch at the answered rung after an
abandonment. The emulator follows the reference's answers; every answer of fcabr must equal it.

Traces: the five synthetic outage traces of the W1 decider parity set (pipeline/r14/w3/sim14/traces/synth_*.json),
seeds 0-4, plus the first SEL windows of each stratum.

    FCABR_W1MIN=/path/with/realplayer13 python3 -I tests/equivalence/browser_parity.py [N_SEL_PER_STRATUM]
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stacks  # noqa: E402

W1 = Path(os.environ.get("FCABR_W1MIN", "/home/user/w1min"))
SYNTH = stacks.W3 / "sim14" / "traces"
SEG_S = 2.0
N_SEGMENTS = 50


class NeverAbandon:
    """Stepwise form of W3's abandon15.fetch_none."""

    def start(self, *args: Any) -> None:
        pass

    def check(self, *args: Any) -> bool:
        return False


def reference_session(seed: int) -> Any:
    ctx = stacks.setup()
    sys.path.insert(0, str(W1 / "realplayer13"))
    from abr.config import Config
    from abr.eval.simulator import PlayerState, build_state, sizes_ahead
    from abr.policy.lcb import ConformalLCB
    from control import MeasuredSession
    from p4 import sim_config

    class Reference(MeasuredSession):
        def __init__(self) -> None:
            cand = ctx["run15"].cand15(seed, ctx["levers"])
            sc = sim_config(True)
            self.ladder, self.window = Config().ladder, sc.feature.window
            self.policy, self.abandon = cand.policy, cand.stepwise_abandon()
            if ctx["levers"].get("ab_rule") == "never":
                # W3's Candidate15.stepwise_abandon ignores ab_rule (it returns the learned rule): the browser form of
                # the world's fetch_none is a rule that is consulted and never fires
                self.abandon = NeverAbandon()
            self.ps = PlayerState(lcb=ConformalLCB(sc.policy.step_delta))
            self.policy.reset()
            self.first_rung = cand.decide_first()

        def decide(self, buffer_s: float, playing: bool) -> int:  # realdash14/decider14.py _decide_with_first
            self.ps.buffer_s, self.ps.playing = buffer_s, playing
            if self.ps.segment_index == 0:
                rung = max(0, min(self.ladder.n_rungs - 1, int(self.first_rung)))
            else:
                st = build_state(self.ps, None, self.window, None, "v4", self.ladder)
                rung = max(0, min(self.ladder.n_rungs - 1, int(self.policy.decide(st))))
            row = sizes_ahead(self.ps, self.ladder, 1)[0]
            self._request = (rung, [row[r] for r in range(self.ladder.n_rungs)], playing)
            return rung

    return Reference()


def fcabr_session(seed: int) -> Any:
    stacks.setup()
    from fcabr.adapters import BrowserSession
    from fcabr.controller import Controller

    return BrowserSession(Controller.build(seed, stacks.PKG_ROOT / "fcabr" / "configs" / f"{stacks.CONFIG}.json"))


def drive(trace_kbps: list[float], rtt_ms: list[float], seed: int) -> dict[str, Any]:
    """Emulate one session; return call counts and mismatches."""
    sys.path.insert(0, str(W1 / "realplayer13"))
    from control import Download

    from fcabr.ttp import CapacityPath, deliver

    ref, new = reference_session(seed), fcabr_session(seed)
    path = CapacityPath(tuple(trace_kbps), 0.0)
    rtt_at = lambda t: rtt_ms[max(0, int(t)) % len(rtt_ms)] / 1000.0  # noqa: E731
    t, buf, playing = 0.0, 0.0, False
    calls = {"decide": 0, "progress": 0, "abandon": 0}
    bad: list[tuple[Any, ...]] = []
    for idx in range(N_SEGMENTS):
        r_ref, r_new = ref.decide(buf, playing), new.decide(buf, playing)
        calls["decide"] += 1
        if r_ref != r_new:
            bad.append(("decide", idx, r_ref, r_new))
        rung = r_ref
        target = 30.0 if rung == 7 else 12.0
        if playing and buf + SEG_S > target + SEG_S:
            w = buf + SEG_S - target - SEG_S
            t, buf = t + w, buf - w
        sizes = ref._request[1]
        buf_req, t0, rtt = buf, t, rtt_at(t)
        end, _, _ = deliver(path, t0, sizes[rung], rtt)
        if ref.checking != new.checking:
            bad.append(("checking", idx, ref.checking, new.checking))
        final_rung, t_final = rung, t0
        if ref.checking:
            k = 1.0
            while t0 + k < end:
                got = deliver(path, t0, sizes[rung], rtt, stop_at=t0 + k)[1]
                a_ref = ref.check(k, got, rtt, buf_req)
                a_new = new.check(k, got, rtt, buf_req)
                calls["progress"] += 1
                if a_ref != a_new:
                    bad.append(("progress", idx, k, a_ref, a_new))
                if a_ref:
                    calls["abandon"] += 1
                    final_rung, t_final = 0, t0 + k
                    if new.refetch_rung != 0:
                        bad.append(("refetch", idx, 0, new.refetch_rung))
                    end, _, _ = deliver(path, t_final, sizes[0], rtt)
                    break
                k += 1.0
        dl, final = end - t0, end - t_final
        t = end
        if playing:
            buf = max(0.0, buf - dl) + SEG_S
        else:
            buf += SEG_S
            playing = buf >= 2.0
        size = sizes[final_rung]
        ref.record(Download(final_rung, size, dl, final, rtt * 1000.0, final_rung != rung))
        new.record(final_rung, size, dl, final, rtt)
    return {"calls": calls, "mismatches": bad}


def traces(n_sel: int) -> list[tuple[str, list[float], list[float], list[int]]]:
    out = []
    for f in sorted(SYNTH.glob("synth_*.json")):
        d = json.loads(f.read_text())
        out.append((f.stem, list(map(float, d["bandwidth_kbps"])), list(map(float, d["rtt_ms"])), [0, 1, 2, 3, 4]))
    ctx = stacks.setup()
    for stratum in ("slow", "normal"):
        for w in [w for w in ctx["windows"] if w["stratum"] == stratum][:n_sel]:
            tr = ctx["load"](w["set"], w["pos"])
            out.append(
                (f"sel{w['i']}", [s.bandwidth_kbps for s in tr.samples], [s.rtt_ms for s in tr.samples], [w["seed"]])
            )
    return out


def main() -> int:
    n_sel = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    tot = {"sessions": 0, "decide": 0, "progress": 0, "abandon": 0, "mismatches": 0}
    for name, kbps, rtt, seeds in traces(n_sel):
        for s in seeds:
            r = drive(kbps, rtt, s)
            tot["sessions"] += 1
            for k in ("decide", "progress", "abandon"):
                tot[k] += r["calls"][k]
            tot["mismatches"] += len(r["mismatches"])
            print(name, s, r["calls"], "mismatches", r["mismatches"][:3], flush=True)
    out = HERE / "results" if stacks.CONFIG == "srch_abm" else HERE / "results" / stacks.CONFIG
    out.mkdir(parents=True, exist_ok=True)
    (out / "BROWSER_PARITY.json").write_text(json.dumps(tot, indent=1) + "\n")
    print("BROWSER PARITY", tot)
    return 0 if tot["mismatches"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
