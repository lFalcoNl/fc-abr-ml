"""Browser-decider parity: the same /decide and /progress calls to the experimental decider and to fcabr.

Reference = W1's browser bookkeeping (realplayer13/control.py ``MeasuredSession``: download records, physics-v4
state, the candidate's own first rung as in realdash14/decider14.py) around W3's Candidate15 srch_abm policy and its
stepwise abandonment rule (``Candidate15.stepwise_abandon``). New = :class:`fcabr.adapters.DeciderSession`.

A small player emulator drives both through W1's ``realplayer13/decider.answer`` (the harness's wire bodies) on a
capacity trace: one /decide per segment (with the record of the previous download), one /progress per second of a
download under the rule, a refetch at the answered rung after an abandonment. The emulator follows the reference's
answers; every answer of fcabr (rung, rule, check flag, abandon, refetch rung) must equal it.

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
            self.policy, self.abandon = (
                cand.policy,
                cand.stepwise_abandon(),
            )  # never: abandon15.NeverStepwise (7fcbb652)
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
    from fcabr.adapters import DeciderSession
    from fcabr.controller import Controller

    return DeciderSession(Controller.build(seed, stacks.PKG_ROOT / "fcabr" / "configs" / f"{stacks.CONFIG}.json"))


def drive(trace_kbps: list[float], rtt_ms: list[float], seed: int) -> dict[str, Any]:
    """Emulate one session through W1's ``decider.answer`` (wire bodies); return call counts and mismatches."""
    sys.path.insert(0, str(W1 / "realplayer13"))
    from decider import answer

    from fcabr.ttp import CapacityPath, deliver

    ref, new = reference_session(seed), fcabr_session(seed)
    sizes_of = new.session.ctl.media.size_row
    path = CapacityPath(tuple(trace_kbps), 0.0)
    rtt_at = lambda t: rtt_ms[max(0, int(t)) % len(rtt_ms)] / 1000.0  # noqa: E731
    t, buf, playing = 0.0, 0.0, False
    last: dict[str, Any] | None = None
    calls = {"decide": 0, "progress": 0, "abandon": 0, "fast_switch_off": 0}
    bad: list[tuple[Any, ...]] = []
    for idx in range(new.session.ctl.cfg.player.n_segments):  # the whole video the configuration plans for
        body = {"path": "/decide", "k": idx, "buffer_s": buf, "playing": playing, "last": last}
        a_ref, a_new = answer(ref, dict(body)), answer(new, dict(body))
        calls["decide"] += 1
        if a_ref != a_new:
            bad.append(("decide", idx, a_ref, a_new))
        # R15 N3: the fastSwitch setting the page applies to this request (W3: Candidate15.last_fast_switch)
        fs_ref = True if idx == 0 else bool(getattr(ref.policy, "last_fast_switch", True))
        if fs_ref != new.fast_switch:
            bad.append(("fast_switch", idx, fs_ref, new.fast_switch))
        calls["fast_switch_off"] += not fs_ref
        rung = a_ref["rung"]
        target = 30.0 if rung == 7 else 12.0
        if playing and buf + SEG_S > target + SEG_S:
            w = buf + SEG_S - target - SEG_S
            t, buf = t + w, buf - w
        sizes = sizes_of(idx)
        buf_req, t0, rtt = buf, t, rtt_at(t)
        end, _, _ = deliver(path, t0, sizes[rung], rtt)
        final_rung, t_final = rung, t0
        if a_ref["check"]:
            k = 1.0
            while t0 + k < end:
                got = deliver(path, t0, sizes[rung], rtt, stop_at=t0 + k)[1]
                pb = {"path": "/progress", "sec": k, "got_kbit": got, "ttfb_s": rtt, "buffer_s": buf_req}
                p_ref, p_new = answer(ref, dict(pb)), answer(new, dict(pb))
                calls["progress"] += 1
                if p_ref != p_new:
                    bad.append(("progress", idx, k, p_ref, p_new))
                if p_ref["abandon"]:
                    calls["abandon"] += 1
                    final_rung, t_final = p_ref["rung"], t0 + k
                    end, _, _ = deliver(path, t_final, sizes[final_rung], rtt)
                    break
                k += 1.0
        dl, final = end - t0, end - t_final
        t = end
        if playing:
            buf = max(0.0, buf - dl) + SEG_S
        else:
            buf += SEG_S
            playing = buf >= 2.0
        last = {
            "rung": final_rung,
            "bytes": sizes[final_rung] * 1000 / 8,
            "fetch_s": dl,
            "final_s": final,
            "ttfb_s": rtt,
            "abandoned": final_rung != rung,
        }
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
    tot = {"sessions": 0, "decide": 0, "progress": 0, "abandon": 0, "fast_switch_off": 0, "mismatches": 0}
    for name, kbps, rtt, seeds in traces(n_sel):
        for s in seeds:
            r = drive(kbps, rtt, s)
            tot["sessions"] += 1
            for k in ("decide", "progress", "abandon", "fast_switch_off"):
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
