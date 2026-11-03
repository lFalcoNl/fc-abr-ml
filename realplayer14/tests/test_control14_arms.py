"""The planner-ablation arms of the browser pilot (AUDIT_R14 6.3): ``control.py`` resolves ``trig:<comp>:s<k>``,
``a1:<cand>:ml_s<k>`` and ``a1:ttp_mpc``. No browser, no mahimahi, no sealed data: a FAKE session (the measurements are
the simulator's own deliveries on RP9-week windows, development data).

    cd abr_v2 && FCABR_REPO=<checkout> PYTHONPATH=src:../pipeline python -m pytest <this file> -q

1. the spec of every browser arm equals the spec of the simulator ablation arm (``planner_ablation.arms("all")``), so the
   browser arm and the simulator arm are the same controller;
2. the rule each arm runs (A1 or the ML's learned11 port) and the malformed names that raise;
3. parity: ``MeasuredSession``'s step port (what the browser asks each second) abandons at the second the simulator's
   ``fetch_rule`` of the same controller does, or not at all, for the trigger arms of Fugu, BBA, RobustMPC and TTP-MPC;
4. the A1 arms attach no ML rule and decide the same rungs as the simulator.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any

import pytest

RP = Path(__file__).resolve().parent.parent
ROOT = Path(os.environ.get("FCABR_REPO") or RP.parents[2])
os.environ.setdefault("PLANNER_REPO", str(ROOT))
for p in (str(RP.parents[0]), str(ROOT / "pipeline" / "r14"), str(ROOT / "pipeline"), str(ROOT / "abr_v2" / "src"), str(RP)):
    if p not in sys.path:
        sys.path.insert(0, p)

import control  # noqa: E402

# browser name -> planner_ablation label
LABELS = {**{f"ml_s{k}": f"full_ml_s{k}" for k in range(5)},
          **{f"a1:r11c:ml_s{k}": f"planner_a1_s{k}" for k in range(5)},
          **{f"trig:ttp_mpc:s{k}": f"ttpmpc_trig_s{k}" for k in range(5)},
          **{f"trig:ttp_mpc6:s{k}": f"ttpmpc6_trig_s{k}" for k in range(5)},
          "a1:ttp_mpc": "ttpmpc_a1", "a1:ttp_mpc6": "ttpmpc6_a1",
          **{f"trig:{c}:s0": f"pool_trig_{c}_s0" for c in control.COMPARATORS_R13},
          **{c: f"pool_{c}" for c in control.COMPARATORS_R13}}


def test_every_browser_arm_has_the_simulator_arms_spec() -> None:
    import planner_ablation
    sim = planner_ablation.arms("all")
    assert set(LABELS.values()) <= set(sim)
    for name, label in LABELS.items():
        assert control._spec(name) == sim[label], (name, label)


def test_the_rule_each_arm_runs() -> None:
    for name in ("a1:r11c:ml_s2", "a1:ttp_mpc", "bba", "robustmpc", "fugu"):
        assert control.make_abandon(name, control.make_policy(name)) is None, name
    for name in ("ml_s1", "trig:ttp_mpc:s1", "trig:robustmpc:s4", "trig:bba:s0", "trig:fugu:s3", "trig:mpc:s2"):
        pol = control.make_policy(name)
        ab = control.make_abandon(name, pol)
        assert ab is not None and type(ab).__name__ == "Learned11", name
        assert getattr(pol, "fetch_rule", None) is not None, name          # the simulator side of the same arm
        if name.startswith("trig:"):                                         # the trigger reads the session's download history
            assert hasattr(pol, "_hist"), name


@pytest.mark.parametrize("bad", ["trig:bba", "trig:bba:s7", "trig:bba:x1", "trig:nope:s0", "a1:bba", "a1:ttp_mpc:extra:y",
                                 "a1", "trig"])
def test_malformed_arms_raise(bad: str) -> None:
    with pytest.raises(Exception):
        control.make_policy(bad)


def _windows(positions: list[int]) -> list[Any]:
    """RP9-week windows (development data since R11-start) as abr Trace objects; only that cache file is read."""
    import numpy as np

    from abr.data.traces import Trace, TraceSample
    z = np.load(ROOT / "datasets" / "puffer" / "windows6_rp9.npz")
    return [Trace(name=str(z["names"][i]), seed=0,
                  samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0,
                                            packet_loss=0.0, cross_traffic=0.0) for b, r in zip(z["cap"][i], z["rtt"][i])))
            for i in positions]


POSITIONS = [1042, 1100, 1175, 1330, 1414, 1560]                                  # six of the 160 r10b_extra hard windows
ARMS = ["ml_s0", "trig:ttp_mpc:s1", "trig:robustmpc:s2", "trig:bba:s3", "trig:fugu:s4"]
COUNT: dict[str, list[int]] = {}


@pytest.mark.parametrize("name", ARMS)
def test_the_port_abandons_when_the_simulator_does(name: str) -> None:
    """The fake session: the simulator delivers the segments; for each download, the step port is asked every whole
    second (as the page does) and must agree with the simulator's own rule of the same controller."""
    import specs13
    from p4 import sim_config

    from abr.config import Config
    from abr.eval.abandon import _deliver
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    from abr.policy.fugu13 import SimTCP
    lad, sc, tcp = Config().ladder, sim_config(True), specs13.tcp_stats()
    n = n_ab = 0
    for w in _windows(POSITIONS):
        pol = control.make_policy(name)
        port = control.make_abandon(name, pol)
        inner = pol.fetch_rule
        f = specs13.needs_tcp(pol)
        if f is not None:
            f.bind(SimTCP(w, lad, tcp["cwnd_over_bdp"], tcp["inflight_over_cwnd"]))

        def rule(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap, inner=inner, port=port):  # type: ignore[no-untyped-def]
            nonlocal n, n_ab
            fe = inner(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
            port.start(rung, sizes, seg_s, buffer_s, playing)
            end, _, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
            at, k = None, 1.0
            while t0 + k < end:
                if port.check(k, _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)[1], rtt_s):
                    at = k
                    break
                k += 1.0
            assert (fe.abandoned, fe.wasted_s if fe.abandoned else None) == (at is not None, at), (name, w.name)
            n += 1
            n_ab += int(fe.abandoned)
            return fe
        with use(penalized(rule, 0.5)):
            simulate(pol, w, lad, sc)
    COUNT[name] = [n, n_ab]
    assert n > 100, n
    assert n_ab >= 1, f"{name}: no download was abandoned on these windows ({n} downloads): the parity check is vacuous"


@pytest.mark.parametrize("name", ["a1:r11c:ml_s0", "a1:ttp_mpc", "trig:bba:s0", "trig:fugu:s0", "trig:ttp_mpc:s2"])
def test_a_fake_measured_session_runs_every_arm(name: str, monkeypatch: pytest.MonkeyPatch) -> None:
    """``MeasuredSession`` on fake downloads (no player): the rule is "a1" for the A1 arms and "ml" for the trigger arms,
    the first segment is the lowest rung, every later rung is valid, and the session accepts the player's measurements."""
    monkeypatch.setattr(control.RealTCP, "observe", lambda self, state: None)    # Fugu reads the segment server: none here
    ms = control.MeasuredSession(name, "fake-sid-never-used")
    assert ms.rule == ("a1" if name.startswith("a1:") else "ml")
    assert (ms.abandon is None) == name.startswith("a1:")
    buf, playing = 0.0, False
    for k in range(10):
        rung = ms.decide(buf, playing)
        assert (rung == 0) if k == 0 else (0 <= rung < ms.ladder.n_rungs)
        kbit = float(ms.ladder.bitrates_kbps[rung]) * ms.ladder.segment_duration_s
        ms.record(control.Download(rung=rung, size_kbit=kbit, fetch_s=1.5, final_s=1.5, rtt_ms=40.0))
        buf, playing = min(15.0, buf + ms.ladder.segment_duration_s - 1.5 * playing), k >= 1
    assert ms.ps.segment_index == 10


A1_ARMS = ["bba", "mpc", "robustmpc", "a1:ttp_mpc", "a1:r11c:ml_s0"]


class _Rec:
    """Wraps a controller in the simulator: records every State it is shown and its answer."""

    def __init__(self, pol: Any) -> None:
        self.pol, self.states, self.out = pol, [], []
        self.fetch_rule = None

    @property
    def name(self) -> str:
        return "rec"

    def reset(self) -> None:
        self.pol.reset()

    def decide(self, state: Any) -> int:
        self.states.append(state)
        self.out.append(int(self.pol.decide(state)))
        return self.out[-1]


@pytest.mark.parametrize("name", A1_ARMS)
def test_a1_arms_decide_the_simulators_rungs_on_fake_downloads(name: str) -> None:
    """A1 rung parity (F-planner-4): the simulator plays the window under rule A1 with the controller wrapped in a recorder;
    each download it made (size, whole fetch time, delivered goodput, RTT: all read back from the next State) is fed to a
    ``MeasuredSession`` of the same arm, whose ``decide(buffer, playing)`` must return the simulator's rung every time."""
    from p4 import sim_config

    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    lad, sc = Config().ladder, sim_config(True)
    n = n_ab = 0
    for w in _windows(POSITIONS[:3]):
        rec = _Rec(control.make_policy(name))
        with use(penalized(abandon.fetch_a1, 0.5)):
            sess = simulate(rec, w, lad, sc)
        n_ab += sess.abandons
        ms = control.MeasuredSession(name, "fake-sid-never-used")
        assert ms.rule == "a1"
        assert ms.decide(0.0, False) == 0                              # segment 0: lowest rung, the policy is not consulted
        for k, st in enumerate(rec.states):                            # the simulator's state for segment k + 1
            kbit, fetch = st.size_history_kbit[-1], st.download_history_s[-1]      # the download just finished
            final = kbit / st.throughput_kbps if st.throughput_kbps > 1e-9 else fetch
            ms.record(control.Download(rung=st.last_rung, size_kbit=kbit, fetch_s=fetch, final_s=final,
                                       rtt_ms=st.rtt_ms, abandoned=False))
            got = ms.decide(st.buffer_s, st.playing)
            assert got == rec.out[k], (name, w.name, k + 1, got, rec.out[k])
            n += 1
    assert n > 100, n


def test_the_roster_is_claim14s_and_every_comparator_runs() -> None:
    """F-fairness-3: control.COMPARATORS is claim14.comparators() (R13's six, TTP-MPC, the three stall-conservative specs)
    and each one builds, decides, and runs under rule A1 (no ML abandonment keys); the page needs no change for them."""
    import claim14
    assert control.COMPARATORS == tuple(claim14.comparators())
    assert control.COMPARATORS[:6] == control.COMPARATORS_R13 and len(control.COMPARATORS) == 10
    assert "ttp_mpc" in control.COMPARATORS and sum(c.startswith("cons_") for c in control.COMPARATORS) == 3
    for c in control.COMPARATORS:
        assert c in control.policy_names()
        assert not any(k in control._spec(c) for k in control.ABANDON_KEYS), c
        assert control.make_abandon(c, control.make_policy(c)) is None, c
        ms = control.MeasuredSession(c, "fake-sid-never-used") if c != "fugu" else None
        if ms is not None:
            assert ms.rule == "a1" and ms.decide(0.0, False) == 0
    ab = control.make_policy("trig:cons_mpc_h8:s0")                   # a conservative spec also takes the ML's trigger
    assert getattr(ab, "fetch_rule", None) is not None
    page = (Path(__file__).resolve().parent.parent / "player.html").read_text()
    assert "robustmpc" not in page and "pensieve" not in page        # the page names no comparator: it only asks the decider
