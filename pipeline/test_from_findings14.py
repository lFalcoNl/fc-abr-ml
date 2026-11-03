"""Tests of pipeline/from_findings14.py. Plain functions: ``pytest pipeline/test_from_findings14.py`` (from
abr_v2 with PYTHONPATH set as the gates do) or ``run_all()`` (used by ``exp_from_findings.py --dry``).

Pure tests need no repository; the ``repo_`` tests import the read-only main checkout. Finding ids in brackets."""
from __future__ import annotations

import io
import json
import logging
import os
import sys
import tempfile
import threading
import time
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import from_findings14 as ff  # noqa: E402

LOOKS = ff.MAIN / "pipeline" / "TEST_LOOKS.jsonl"
S11_LINE = {"prereg": "PREREG_S11", "event": "abandoned", "kind": "s11", "ledger_line": 382,
            "utc": "2026-10-31T00:26:19Z", "by": "owner",
            "note": "owner stopped the r11c simulator look before it finished; no result computed or seen; 2024-08 week burned"}


def _looks() -> list[dict]:
    return [json.loads(x) for x in LOOKS.read_text().splitlines() if x.strip()]


# ------------------------------------------------------------------------------------------------ C. protocol
def test_abandoned_look_is_closed() -> str:
    """[statistics-3, leakage-5] S11 is logged without a result; with the abandoned event every R14 gate refuses it. RP13 has
    its result (FAIL 58/60) and is closed, so S11 is the only open look today and none is open after the abandonment."""
    looks = _looks()
    before = ff.open_looks(looks)
    assert before == ["s11"], before
    ff.check_looks14(looks, "s11")                                    # today nothing in TEST_LOOKS stops s11 (leakage-5)
    after = looks + [S11_LINE]
    try:
        ff.check_looks14(after, "s11")
        raise AssertionError("s11 not refused")
    except SystemExit as e:
        assert "closed" in str(e)
    assert ff.open_looks(after) == []
    for closed in ("rp13", "confirm13"):                              # finished looks are refused as well
        try:
            ff.check_looks14(after, closed)
            raise AssertionError(f"{closed} not refused")
        except SystemExit as e:
            assert "closed" in str(e)
    return f"open before {before}, after {ff.open_looks(after)}; s11, rp13 and confirm13 refused"


def test_gate_binds_lock_and_constants() -> str:
    """[leakage-1, leakage-3] a gate edit + lock rewrite is refused unless a later amendment event names the new lock."""
    look = {"kind": "rp14", "event": "logged", "lock_sha256": "AAA", "machines": 10, "push_every": 500, "windows": 6000}
    consts = {"machines": 10, "push_every": 500, "windows": 6000}
    ff.check_gate_vs_look(look, [], lock_sha256="AAA", consts=consts)
    for bad_lock, bad_consts in (("BBB", consts), ("AAA", {**consts, "machines": 60})):
        try:
            ff.check_gate_vs_look(look, [], lock_sha256=bad_lock, consts=bad_consts)
            raise AssertionError("edited gate accepted")
        except SystemExit:
            pass
    am = {"event": "amendment", "kind": "rp14", "lock_sha256": "BBB", "machines": 60}
    ff.check_gate_vs_look(look, [am], lock_sha256="BBB", consts={**consts, "machines": 60})
    try:                                                                # amendment names another lock hash
        ff.check_gate_vs_look(look, [{**am, "lock_sha256": "CCC"}], lock_sha256="BBB", consts={**consts, "machines": 60})
        raise AssertionError("amendment with the wrong lock accepted")
    except SystemExit:
        pass
    stale_consts = {**consts, "machines": 10}                          # F-leakage-1: a process holding the pre-amendment constants
    am2 = {"event": "amendment", "kind": "rp14", "machines": 60}
    try:
        ff.check_gate_vs_look(look, [am2], lock_sha256="AAA", consts=stale_consts | {"machines": 10})
        raise AssertionError("stale old-constant process accepted")
    except SystemExit:
        pass
    ff.check_gate_vs_look(look, [am2, {**am2, "machines": 10}], lock_sha256="AAA", consts=consts)      # the latest amendment wins
    try:
        ff.check_gate_vs_look({k: v for k, v in look.items() if k != "push_every"}, [], lock_sha256="AAA", consts=consts)
        raise AssertionError("a look lacking a constant was accepted")
    except SystemExit:
        pass
    return "lock/constant edit refused without an amendment event; accepted with a matching one; stale process and incomplete look refused"


def test_owner_rule_covers_all_seeds() -> str:
    """[statistics-6, leakage-4] i % M gives each machine one seed (RP10: M=10, RP13: M=60); (i // 5) % M gives all five."""
    old = ff.seed_coverage(60, 6000, lambda i, m: i % m)
    new10, new60 = ff.seed_coverage(10, 6000), ff.seed_coverage(60, 6000)
    assert all(len(v) == 1 for v in old.values())
    assert all(len(v) == 5 for v in new10.values()) and all(len(v) == 5 for v in new60.values())
    sizes = sorted({sum(1 for i in range(6000) if ff.owner14(i, 60) == m) for m in range(60)})
    assert sizes == [100], sizes                                       # 6000 / 60, balanced
    assert ff.foreign_windows([0, 5, 10, 300], 0, 60) == [5, 10]       # windows 5, 10 belong to machines 1, 2
    return f"old rule: seeds per machine {sorted({len(v) for v in old.values()})}; new: {sorted({len(v) for v in new60.values()})}; 100 windows each"


def test_pvalue_floor_label() -> str:
    assert ff.fmt_p(1 / 10001, 10000) == "p < 0.00010" and ff.fmt_p(0.0312, 10000) == "p 0.03120"
    return "p at the 1/10001 floor prints as 'p < 0.00010'"


def test_failure_row() -> str:
    r = ff.failure_row("ml", 1200.0)
    assert r["imputed"] and r["qoe_lin"] < -300 and r["stalled"] == 1.0
    return f"worst-case imputed row qoe {r['qoe_lin']:.1f} (sensitivity only; primary rule = exclusion + disclosure)"


# ------------------------------------------------------------------------------------------------ D. operations
def test_launch_check_refuses_429() -> str:
    """[operations-1] a fabricated 429 in the coordinator's last result creates nothing; ceiling and batch hold."""
    now = 1_000_000.0
    ev429 = [{"t": now - 600, "status": 429, "text": "usage_limit_reached"}]
    assert ff.launch_decision(ev429, 0, now=now)[0] == 0
    assert ff.launch_decision([{"t": now - 600, "status": 200, "text": "created"}], 0, now=now) == (4, "ok")
    assert ff.launch_decision([], 10, ceiling=12, batch=4, now=now)[0] == 2
    assert ff.launch_decision([], 12, ceiling=12, now=now)[0] == 0
    assert ff.launch_decision([{"t": now - 7 * 3600, "status": 429, "text": ""}], 0, now=now)[0] == 4   # cooldown over
    return "429 -> 0 sessions; ok -> batch 4; ceiling 12 -> 0; old 429 (> 6 h) does not block"


def test_launch_check_cli() -> str:
    """[operations-1] the dry run of the launch check with a fabricated 429 creates nothing (exit 3), a clean log says GO."""
    import subprocess
    with tempfile.TemporaryDirectory() as d:
        ev = Path(d) / "events.jsonl"
        now = 2_000_000.0
        ev.write_text(json.dumps({"t": now - 300, "status": 429, "text": "usage_limit_reached"}) + "\n")
        run = lambda *a: subprocess.run([sys.executable, "-B", str(HERE / "from_findings14.py"), *a],  # noqa: E731
                                        capture_output=True, text=True)
        r = run("launch-check", "--events", str(ev), "--created", "0", "--now", str(now))
        assert r.returncode == 3 and r.stdout.startswith("STOP"), (r.returncode, r.stdout, r.stderr)
        ev.write_text(json.dumps({"t": now - 300, "status": 200, "text": "created session"}) + "\n")
        g = run("launch-check", "--events", str(ev), "--created", "4", "--now", str(now))
        assert g.returncode == 0 and g.stdout.strip() == "GO 4", g.stdout
        dk = run("disk-check", "--path", d, "--min-free-gb", "100000")
        assert dk.returncode == 4 and dk.stdout.startswith("REFUSE")
    return f"fabricated 429 -> '{r.stdout.strip()[:60]}' (exit 3); clean log -> '{g.stdout.strip()}'; disk guard exit 4 below limit"


def test_retry_keeps_lane_alive() -> str:
    """[operations-2, operations-5] one failing session is replayed (whole window, same order), recorded, classified."""
    calls: list[str] = []
    state = {"n": 0}

    def run_slot(sid: str, pol: str) -> str:
        calls.append(sid)
        state["n"] += 1
        if state["n"] == 2:
            raise RuntimeError("player error in w7-b: Failed to fetch\n  at fetch_init player.html:118")
        return f"ok:{pol}"

    res, tries = ff.run_window_with_retry(run_slot, [("a", "x"), ("b", "y"), ("c", "z")], "w7", retries=3, sleep=lambda s: None)
    assert set(res) == {"a", "b", "c"} and len(tries) == 1 and tries[0]["class"] == "init_fetch" and tries[0]["slot"] == "b"
    assert calls == ["w7-a", "w7-b", "w7-a-r1", "w7-b-r1", "w7-c-r1"], calls
    try:                                                                # persistent failure surfaces after 1 + retries tries
        ff.run_window_with_retry(lambda s, p: (_ for _ in ()).throw(RuntimeError("session produced no result")), [("a", "x")],
                                 "w8", retries=2, sleep=lambda s: None)
        raise AssertionError("no raise")
    except RuntimeError as e:
        assert "failed 3 times" in str(e)
    import subprocess

    def hang(sid: str, pol: str) -> str:
        raise subprocess.TimeoutExpired("mm-delay", 1200)

    try:
        ff.run_window_with_retry(hang, [("a", "x")], "w9", retries=1)
    except RuntimeError as e:
        assert "timeout" in str(e)
    return f"1 failure -> 1 retry recorded {tries[0]['class']}, lane alive, 3 slots present; persistent failure raises after 3 tries"


def test_failure_classes() -> str:
    cases = {"Failed to fetch at player.html:118": "init_fetch", "subprocess.TimeoutExpired: Command mm-delay": "timeout",
             "session produced no result (exit 1)": "no_result", "no player event for 180 s": "quiet_hang",
             "ConnectionRefusedError: [Errno 111]": "conn_refused", "segfault": "other"}
    for t, c in cases.items():
        assert ff.classify_failure(t) == c, (t, ff.classify_failure(t))
    return f"{len(cases)} synthetic tracebacks classified"


def test_quiet_watchdog() -> str:
    """[operations-2] the post-restart hang (no player event) fails after quiet_s, not after the 1200 s hard limit."""
    done = threading.Event()
    t = time.time()
    r = ff.quiet_watchdog(done, lambda: t, hard_s=60, quiet_s=0.6, poll_s=0.1)
    assert r == "quiet" and time.time() - t < 3
    fresh = threading.Event()
    threading.Timer(0.3, fresh.set).start()
    assert ff.quiet_watchdog(fresh, time.time, hard_s=60, quiet_s=5, poll_s=0.1) == "done"
    assert ff.quiet_watchdog(threading.Event(), time.time, hard_s=0.3, quiet_s=60, poll_s=0.1) == "timeout"
    return "silent session -> 'quiet' in under 3 s (limit 0.6 s here, 180 s proposed); reporting session -> 'done'; hard limit -> 'timeout'"


def test_profile_cleanup_and_disk() -> str:
    """[operations-4] stale rp_profile_* are removed, fresh ones kept; the free-space guard returns a verdict."""
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        for n, age_h in (("rp_profile_old1", 5), ("rp_profile_old2", 24), ("rp_profile_new", 0.5), ("other_dir", 50)):
            (tmp / n).mkdir()
            (tmp / n / "x").write_text("x")
            os.utime(tmp / n, (time.time() - age_h * 3600,) * 2)
        gone = sorted(ff.clean_profiles(tmp, 3 * 3600))
        assert gone == ["rp_profile_old1", "rp_profile_old2"] and (tmp / "rp_profile_new").exists() and (tmp / "other_dir").exists()
        ok, free = ff.disk_ok(tmp, 1e9)                                  # an impossible requirement: refuses
        assert not ok
    return f"removed {gone}; kept the fresh profile and unrelated dirs; disk guard refuses an impossible 1e9 GB ({free:.0f} GB free)"


# ------------------------------------------------------------------------------------------------ A/B. repo tests
def repo_dashjs_rule_properties() -> str:
    """[fairness-2] the dash.js-faithful rule: stable-buffer skip, no abandon on a fast link, abandons a slow one
    (with a bytes-remaining test), refetches by bandwidth, and differs from A1 where the audit says it does."""
    ff.use_repo()
    from abr.config import Config
    from abr.data.traces import Trace, TraceSample
    from abr.eval.abandon import _deliver, fetch_a1
    lad = Config().ladder
    rule = ff.make_fetch_dashjs(lad.bitrates_kbps)
    sizes = [b * lad.segment_duration_s for b in lad.bitrates_kbps]        # kbit
    seg = lad.segment_duration_s

    def tr(kbps: float) -> Trace:
        return Trace("t", 0, tuple(TraceSample(kbps, 40.0, 0.0, 0.0, 0.0, 0.0) for _ in range(400)))

    fast = rule(tr(40000), 0.0, 7, sizes, 0.04, seg, 8.0, True, True)
    assert not fast.abandoned and fast.rung == 7
    # 16 Mb/s rung over a 3 Mb/s link: ~21 s download. buffer 14 s -> above the stable buffer: no abandonment for ~2 s
    slow = rule(tr(3000), 0.0, 7, sizes, 0.04, seg, 8.0, True, True)
    assert slow.abandoned and slow.rung < 7 and slow.wasted_s <= 1.0, slow          # fires right after the 0.5 s grace
    full = rule(tr(3000), 0.0, 7, sizes, 0.04, seg, 14.0, True, True)
    assert full.abandoned and full.wasted_s > 1.9, full                             # skipped while buffer > 12 s
    a1 = fetch_a1(tr(3000), 0.0, 7, sizes, 0.04, seg, 8.0, True, True)
    assert a1.abandoned and a1.wasted_s >= 1.0                                      # A1 starts at 1 s; both abandon here
    # A1 does not abandon while no stall is projected; dash.js does: 16 Mb/s rung over a 6 Mb/s link takes 10.7 s, which
    # is >= 1.8 x 4 s, but with 12 s of buffer no stall is projected (A1: projected - k > left never holds)
    mid_a1 = fetch_a1(tr(6000), 0.0, 7, sizes, 0.04, seg, 12.0, True, True)
    mid_dj = rule(tr(6000), 0.0, 7, sizes, 0.04, seg, 12.0, True, True)
    assert not mid_a1.abandoned and mid_dj.abandoned, (mid_a1, mid_dj)
    assert mid_dj.rung == 4 and sizes[mid_dj.rung] > 0                               # 0.9 x 6000 = 5400 >= 3000 (rung 4), < 6000
    return (f"fast link: no abandon; slow, buffer 8 s: abandon at {slow.wasted_s:.2f} s to rung {slow.rung}; buffer 14 s: at "
            f"{full.wasted_s:.2f} s; 16 Mb/s rung over 6 Mb/s with 12 s buffer: A1 keeps it, dash.js abandons to rung {mid_dj.rung}")


def repo_p1203_parity_and_silence() -> str:
    """[metrics-1, metrics-2] with the registered arguments p1203_input14 reproduces extra_metrics.p1203_o46 exactly;
    R14's input scores differently; the registered path warns, the explicit-audio path does not."""
    ff.use_repo()
    import ssim13

    from abr.config import Config
    from abr.eval.extra_metrics import p1203_o46
    from abr.eval.metrics import Session
    lad = Config().ladder

    def sess(rungs, reb, startup=0.5) -> Session:
        return Session(rungs=tuple(rungs), rebuffer_s=tuple(reb), ladder=lad, scenario="syn", startup_s=startup)

    n = 49
    syn = {"top": sess([7] * n, [0.0] * n), "low": sess([1] * n, [0.0] * n),
           "mixed_stall": sess([5] * 20 + [2] * 10 + [6] * 19, [0.0] * 20 + [3.0] + [0.0] * 28)}
    rows = {}
    for k, s in syn.items():
        reg = p1203_o46(s)
        mine = ff.p1203_o46(ff.p1203_input14(s, display="3840x2160", audio_o21=None))
        assert abs(reg - mine) < 1e-12, (k, reg, mine)
        v = ff.p1203_variants(s)
        assert abs(v["p1203_reg"] - reg) < 1e-12
        rows[k] = {a: round(b, 3) for a, b in v.items()}
    assert any(abs(r["p1203_14"] - r["p1203_reg"]) > 0.01 for r in rows.values())
    inp14 = ff.p1203_input14(syn["top"], display="1920x1080", res_by_rung=ssim13.RES, audio_o21=5.0)
    assert inp14["IGen"]["displaySize"] == "1920x1080" and "I11" not in inp14 and len(inp14["O21"]) == 197
    assert [s["resolution"] for s in ff.p1203_input14(sess(list(range(8)) * 6 + [0], [0.0] * 49), res_by_rung=ssim13.RES,
                                                      audio_o21=None)["I13"]["segments"]][:8] == \
        [f"{w}x{h}" for w, h in ssim13.RES]
    from itu_p1203 import P1203Standalone

    class H(logging.Handler):
        def __init__(self) -> None:
            super().__init__(logging.WARNING)
            self.recs: list[logging.LogRecord] = []

        def emit(self, r: logging.LogRecord) -> None:
            self.recs.append(r)

    lg = logging.getLogger("itu_p1203")
    h = H()
    lg.addHandler(h)
    lg.setLevel(logging.WARNING)
    P1203Standalone(ff.p1203_input14(syn["top"], audio_o21=None)).calculate_complete()
    n_reg = len(h.recs)
    h.recs.clear()
    P1203Standalone(ff.p1203_input14(syn["top"], audio_o21=5.0)).calculate_complete()
    n_exp = len(h.recs)
    lg.removeHandler(h)
    lg.setLevel(logging.ERROR)
    assert n_reg >= 1 and n_exp == 0, (n_reg, n_exp)
    return f"parity exact on 3 sessions; O46 {json.dumps(rows)}; warnings registered path {n_reg}, explicit O21 {n_exp}"


def repo_conservative_selection() -> str:
    """[fairness-1] the pre-stated rule (lowest stalled share within 1.0 QoE of the QoE-max point) applied to the 160 tune8
    points on dev6 reproduces RobustMPC h8 mu16 own, MPC h8 mu24 lowest, BOLA bt12 lowest."""
    ff.use_repo()
    m = ff.tune8_means()
    got = {}
    for fam, key in (("robustmpc", "robustmpc_h8"), ("mpc", "mpc_h8"), ("bola", "bola_bt12")):
        best, cons = ff.select_conservative(m, fam)
        assert ff.spec_from_label(cons) == ff.CONSERVATIVE[key], (cons, ff.CONSERVATIVE[key])
        got[fam] = (best, cons)
    return "; ".join(f"{f}: {b} -> {c}" for f, (b, c) in got.items())


def repo_binned_ttp_and_sendbuf() -> str:
    """[fairness-3, fairness-6] BinnedTTP with all factors 1 is the identity and with c keeps total mass <= 1; SendTimeBuffer
    clips the decision buffer to cap - segment while playing and leaves the startup fill alone."""
    ff.use_repo()
    import numpy as np
    import specs13

    from abr.config import Config
    from abr.policy.base import State
    pol = specs13.build(specs13.pool()["fugu"])
    ttp = getattr(pol, "inner", pol).ttp
    rng = np.random.default_rng(0)
    x = rng.normal(size=(8, 62)) * 3
    x[:, -1] = [100, 400, 800, 1500, 2500, 3500, 4600, 5800]
    p0 = ttp.probs(0, x)
    same = ff.BinnedTTP(ttp, [1.0] * ff.N_BINS).probs(0, x)
    assert np.allclose(p0, same)
    q = ff.BinnedTTP(ttp, [1.0, 1.0, 1.0, 1.0, 1.3, 1.3]).probs(0, x)
    assert (q.sum(axis=1) <= 1 + 1e-9).all() and np.allclose(q[:4], p0[:4])
    shifted = float(ff.trunc_mean_time(q)[7] / ff.trunc_mean_time(p0)[7])
    assert 1.1 < shifted < 1.4, shifted

    class Echo:
        name = "echo"

        def reset(self) -> None:
            pass

        def decide(self, s: State) -> int:
            return int(s.buffer_s * 10)

    lad = Config().ladder
    w = ff.SendTimeBuffer(Echo(), lad.buffer_cap_s, lad.segment_duration_s)
    mk = lambda b, pl: State(buffer_s=b, last_rung=0, throughput_kbps=1.0, throughput_history_kbps=(), rtt_ms=1.0,  # noqa: E731
                             lcb_kbps=1.0, playing=pl)
    lim = lad.buffer_cap_s - lad.segment_duration_s
    assert w.decide(mk(14.9, True)) == int(lim * 10) and w.decide(mk(5.0, True)) == 50 and w.decide(mk(14.9, False)) == 149
    return f"identity at c=1; c=1.3 stretches the top-bin mean time x{shifted:.2f}, mass conserved; send-time buffer limit {lim:.3f} s"


def repo_play_parity() -> str:
    """The experiment's runner is the registered one: play_one14 reproduces r13.play_one exactly (ML seed 0 with its own
    rule, and three comparators under A1) on 3 windows, every metric."""
    ff.use_repo()
    import logging as _l
    _l.getLogger("itu_p1203").setLevel(_l.ERROR)
    import r13
    import specs13
    tcp = specs13.tcp_stats()
    wins = r13.r9.windows("rp9", [0, 163, 861])
    arms = ff.arms_def(1)
    worst = 0.0
    for lab in ("ml_s0", "a1_robustmpc", "a1_fugu", "a1_bba"):
        pa, pb = ff.build_arm(arms[lab]), ff.build_arm(arms[lab])
        for w in wins:
            a = ff.play_one14(pa, w, tcp, ff.rule_for(arms[lab]["rule"]), False)[0]
            b = r13.play_one(pb, w, tcp)
            worst = max(worst, max(abs(a[k] - b[k]) for k in b))
    assert worst == 0.0, worst
    return f"max |difference| over 4 arms x 3 windows x all metrics = {worst}"


ALL_PURE = [test_abandoned_look_is_closed, test_gate_binds_lock_and_constants, test_owner_rule_covers_all_seeds,
            test_pvalue_floor_label, test_failure_row, test_launch_check_refuses_429, test_launch_check_cli, test_retry_keeps_lane_alive,
            test_failure_classes, test_quiet_watchdog, test_profile_cleanup_and_disk]
ALL_REPO = [repo_play_parity, repo_dashjs_rule_properties, repo_p1203_parity_and_silence, repo_conservative_selection,
            repo_binned_ttp_and_sendbuf]


def run_all(repo: bool = True) -> list[tuple[str, bool, str]]:
    out = []
    for f in [*ALL_PURE, *(ALL_REPO if repo else [])]:
        try:
            out.append((f.__name__, True, f()))
        except BaseException as e:                                         # noqa: BLE001 - report every failure
            out.append((f.__name__, False, f"{type(e).__name__}: {e}\n{traceback.format_exc(limit=3)}"))
    return out


# pytest collection: the plain functions above are discovered by name
def test_repo_dashjs() -> None:
    repo_dashjs_rule_properties()


def test_repo_p1203() -> None:
    repo_p1203_parity_and_silence()


def test_repo_selection() -> None:
    repo_conservative_selection()


def test_repo_binned() -> None:
    repo_binned_ttp_and_sendbuf()


if __name__ == "__main__":
    bad = 0
    for n, ok, d in run_all():
        print(("PASS " if ok else "FAIL ") + n + " :: " + d)
        bad += not ok
    sys.exit(1 if bad else 0)
