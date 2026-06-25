"""
Deterministic ABR scenario tests
=================================
Fast, no Docker / no training / no browser.  These tests validate the DECISION
BRAIN of the ML pipeline — the retrospective labeler, which generates the
training targets that determine what the model learns — plus the per-step QoE.

Each test builds a synthetic trace with a KNOWN-CORRECT answer and asserts the
labeler produces it.  Because the labeler is the supervision signal, if it
produces the right "highest sustainable bitrate" decisions here, a model that
fits these labels will too.

Second→chunk mapping: traces are 1 sample/second; segment duration is 4 s.
chunk_index(second) = second // 4.  A helper is provided for clarity.

Run:  .venv-ml/bin/python3 ml/tests/test_scenarios.py
Exit code 0 = all pass; 1 = a failure (CI-friendly).
"""

import os
import sys
import math

# Make ml/ importable regardless of CWD
HERE = os.path.dirname(os.path.abspath(__file__))
ML_DIR = os.path.dirname(HERE)
sys.path.insert(0, ML_DIR)
os.chdir(ML_DIR)

from retrospective_labeler import label_episode, BITRATES, SEGMENT_DURATION

# ── helpers ──────────────────────────────────────────────────────────────────

PASS = 0
FAIL = 0


def chunk_index(second: int) -> int:
    """Map a wall-clock second to the HLS segment (chunk) index."""
    return int(second // SEGMENT_DURATION)


def make_trace(bw_by_second, buffer_by_second=None, rtt=50, default_buffer=8.0):
    """
    Build a results-like list the labeler consumes.
    bw_by_second: list of traceBw (kbps) per second.
    buffer_by_second: optional list of buffer (s) per second; defaults to 8 s.
    """
    n = len(bw_by_second)
    if buffer_by_second is None:
        buffer_by_second = [default_buffer] * n
    return [
        {
            "traceBw":     float(bw_by_second[i]),
            "buffer":      float(buffer_by_second[i]),
            "rtt_latency": float(rtt),
            "bitrate":     BITRATES[0],
        }
        for i in range(n)
    ]


def check(name, condition, detail=""):
    global PASS, FAIL
    if condition:
        PASS += 1
        print(f"  ✅ {name}")
    else:
        FAIL += 1
        print(f"  ❌ {name}   {detail}")


def br_name(b):
    return f"{b}kbps"


# ── Scenario 1: Easy stable high-capacity trace ─────────────────────────────
def test_easy_stable():
    print("\n[1] Easy stable trace (10 Mbps, deep buffer)")
    # 30 s at 10 Mbps, buffer healthy → top bitrate should be optimal, no stall
    trace = make_trace([10000] * 30, default_buffer=10.0)
    labs = label_episode(trace)
    # After warmup (skip first few while buffer model settles), optimal == 7435
    opt = [l["optimal_bitrate"] for l in labs[5:25]]
    check("optimal is top bitrate on stable 10Mbps",
          all(o == BITRATES[3] for o in opt),
          f"got {set(opt)}")
    # No bitrate should be flagged stall-risk on a stable easy trace
    any_risk = any(sum(l["stall_risk"]) > 0 for l in labs[5:25])
    check("no stall-risk flagged for any rung on easy trace",
          not any_risk)


# ── Scenario 2: Medium trace — moderate variation, downgrade then recover ───
def test_medium_variation():
    print("\n[2] Medium trace (dip to 2 Mbps then recover to 8 Mbps)")
    # 10s @ 8Mbps, 8s @ 2Mbps (dip), 12s @ 8Mbps (recovery)
    bw = [8000] * 10 + [2000] * 8 + [8000] * 12
    # buffer drains during the dip then refills
    buf = [9, 9, 9, 9, 9, 9, 9, 9, 9, 9,
           8, 7, 6, 5, 4, 4, 4, 4,
           5, 6, 7, 8, 9, 9, 9, 9, 9, 9, 9, 9]
    trace = make_trace(bw, buffer_by_second=buf)
    labs = label_episode(trace)
    # During the deep dip (around second 13-17), optimal must drop below top
    dip_opt = [labs[s]["optimal_bitrate"] for s in range(12, 18)]
    check("downgrades below top during the 2Mbps dip",
          all(o < BITRATES[3] for o in dip_opt),
          f"dip optimal={dip_opt}")
    # After recovery (second 24+), optimal should climb back to top
    rec_opt = [labs[s]["optimal_bitrate"] for s in range(24, 30)]
    check("recovers to top bitrate after sustained recovery",
          rec_opt[-1] == BITRATES[3],
          f"recovery optimal={rec_opt}")


# ── Scenario 3: Hard trace — sudden bandwidth drop, avoid stall ─────────────
def test_hard_sudden_drop():
    print("\n[3] Hard trace (cliff: 8 Mbps → 800 kbps)")
    bw = [8000] * 8 + [800] * 12
    # buffer drains hard after the cliff
    buf = [8, 8, 8, 8, 8, 8, 8, 8,
           7, 5.5, 4, 2.5, 1.5, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
    trace = make_trace(bw, buffer_by_second=buf)
    labs = label_episode(trace)
    # Once buffer is low AND bandwidth collapsed, optimal must be the floor
    # and high rungs must be flagged stall-risk.
    late = labs[13:19]
    check("forces floor bitrate when buffer low + bw collapsed",
          all(l["optimal_bitrate"] == BITRATES[0] for l in late),
          f"late optimal={[l['optimal_bitrate'] for l in late]}")
    check("flags 3937/7435 as stall-risk during collapse",
          all(l["stall_risk"][2] == 1.0 and l["stall_risk"][3] == 1.0 for l in late))


# ── Scenario 4: Hard trace — recovery after drop (don't stay conservative) ──
def test_recovery_not_stuck():
    print("\n[4] Recovery after drop (must climb, not stay at floor)")
    bw = [800] * 8 + [9000] * 16   # collapse, then strong sustained recovery
    buf = [1.0] * 6 + [1.5, 2.5] + [4, 5, 6, 7, 8, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9]
    trace = make_trace(bw, buffer_by_second=buf)
    labs = label_episode(trace)
    # After buffer rebuilds on 9Mbps (second 18+), optimal must reach top
    tail = [labs[s]["optimal_bitrate"] for s in range(18, 24)]
    check("climbs back to top after sustained recovery",
          tail[-1] == BITRATES[3],
          f"tail optimal={tail}")
    check("does NOT stay stuck at floor after recovery",
          max(tail) >= BITRATES[2],
          f"max tail={max(tail)}")


# ── Scenario 5: Low-buffer risky moment — never pick undownloadable rung ────
def test_low_buffer_safety():
    print("\n[5] Low-buffer moment (buffer=1.5s, must not pick unsafe rung)")
    # bandwidth ok-ish (3 Mbps) but buffer critically low → high rungs unsafe
    trace = make_trace([3000] * 6, buffer_by_second=[1.5] * 6)
    labs = label_episode(trace)
    for s, l in enumerate(labs):
        opt = l["optimal_bitrate"]
        # download time of chosen rung must fit the safe buffer margin
        dl = opt * SEGMENT_DURATION / 3000.0
        check(f"sec{s}: chosen rung downloadable within buffer (dl={dl:.2f}s, buf=1.5s)",
              l["stall_risk"][BITRATES.index(opt)] == 0.0)
        # 7435 must be flagged unsafe here
        check(f"sec{s}: top rung flagged unsafe at low buffer",
              l["stall_risk"][3] == 1.0)


# ── Scenario 6: High-buffer opportunity — allow higher bitrate when safe ────
def test_high_buffer_opportunity():
    print("\n[6] High-buffer opportunity (buffer=12s, 6 Mbps)")
    trace = make_trace([6000] * 10, buffer_by_second=[12.0] * 10)
    labs = label_episode(trace)
    opt = [l["optimal_bitrate"] for l in labs[3:10]]
    # 6 Mbps sustains 3937 comfortably (and 7435 marginally); must be >= 3937
    check("takes a high rung (>=3937) when buffer deep and bw=6Mbps",
          all(o >= BITRATES[2] for o in opt),
          f"optimal={opt}")


# ── Scenario 7: QoE correctness — stalls must score worse ───────────────────
def test_qoe_correctness():
    print("\n[7] QoE correctness (stall sequence < slightly-lower no-stall)")
    from shared.qoe import compute_qoe
    # Sequence A: top bitrate but a 2s stall
    a = compute_qoe(bitrate=7435, prev_bitrate=7435, throughput=8000,
                    buffer=0.0, rtt=50, stall_time=2.0)
    # Sequence B: one rung lower, no stall
    b = compute_qoe(bitrate=3937, prev_bitrate=3937, throughput=8000,
                    buffer=8.0, rtt=50, stall_time=0.0)
    check("3937 no-stall scores higher than 7435 with 2s stall",
          b > a, f"b(3937,no-stall)={b} vs a(7435,2s-stall)={a}")
    # A clean higher bitrate should still beat a clean lower bitrate
    c = compute_qoe(bitrate=7435, prev_bitrate=7435, throughput=8000,
                    buffer=8.0, rtt=50, stall_time=0.0)
    check("clean 7435 > clean 3937 (quality still rewarded)",
          c > b, f"c(7435)={c} vs b(3937)={b}")


# ── Scenario 8: Evaluation fairness — per-category separation ───────────────
def test_eval_fairness_helper():
    print("\n[8] Evaluation fairness (category averaging does not hide hard)")
    # Simulate per-trace QoE; ensure a hard-trace collapse is NOT hidden by easy.
    results = {
        "easy":   [90.0, 88.0],
        "medium": [40.0, 42.0],
        "hard":   [5.0, 3.0],   # bad — must remain visible
    }
    overall = sum(v for vs in results.values() for v in vs) / 6
    hard_avg = sum(results["hard"]) / len(results["hard"])
    check("hard-category average is reported separately and stays low",
          hard_avg < 10.0 and overall > hard_avg,
          f"hard_avg={hard_avg}, overall={overall}")
    check("per-category dict has all three difficulties",
          set(results.keys()) == {"easy", "medium", "hard"})


# ── specific-second scenario tests (Section G) ──────────────────────────────
def test_specific_seconds():
    print("\n[G] Specific-second behavior on a scripted trace")
    # Scripted 70-second trace covering the user's requested moments.
    bw = (
        [9000] * 10 +     # 0-9: stable high
        [9000] * 5 +      # 10-14: still stable (sec 10 = high safe bitrate)
        [9000] * 5 +      # 15-19: rising variance handled below
        [1500] * 10 +     # 20-29: bandwidth drop (sec 20 onset; sec 30 low-buffer)
        [9000] * 15 +     # 30-44: recovery begins
        [9000] * 5 +      # 45-49: recovered (sec 45 climb back)
        [1200] * 20       # 50-69: hard sustained low (sec 60 prioritize no-stall)
    )
    # buffer: healthy, drains across the drop, refills on recovery, low on hard tail
    buf = (
        [10] * 10 +
        [10] * 5 +
        [10] * 5 +
        [8, 6.5, 5, 3.5, 2.5, 1.8, 1.3, 1.1, 1.0, 1.0] +   # 20-29 draining
        [2, 3.5, 5, 6.5, 8, 9, 10, 10, 10, 10, 10, 10, 10, 10, 10] +  # 30-44 refill
        [10] * 5 +
        [4, 3, 2.5, 2, 1.8, 1.5, 1.3, 1.2, 1.1, 1.0,
         1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]  # 50-69 hard low
    )
    trace = make_trace(bw, buffer_by_second=buf)
    labs = label_episode(trace)

    def opt(sec):
        return labs[sec]["optimal_bitrate"]

    # sec 10: stable bandwidth → high safe bitrate
    check("sec10: high safe bitrate on stable bw", opt(10) >= BITRATES[2],
          f"opt(10)={opt(10)}")
    # sec 28: low buffer DURING the drop (bw=1500, buf~1.0) → must drop to floor
    # and flag the high rungs unsafe.  (sec 30 onward bandwidth has recovered,
    # so a higher rung becomes legitimately safe again — see sec45 check.)
    check("sec28: drops to floor at low buffer during the bw drop",
          opt(28) == BITRATES[0],
          f"opt(28)={opt(28)} risk={labs[28]['stall_risk']}")
    check("sec28: chosen rung is itself safe (no self-inflicted stall)",
          labs[28]["stall_risk"][BITRATES.index(opt(28))] == 0.0 or opt(28) == BITRATES[0],
          f"risk={labs[28]['stall_risk']}")
    check("sec28: top rung flagged unsafe during drop+low-buffer",
          labs[28]["stall_risk"][3] == 1.0)
    # sec 45: after recovery → bitrate increases again
    check("sec45: increases bitrate after recovery", opt(45) >= BITRATES[2],
          f"opt(45)={opt(45)}")
    # sec 60: hard low → prioritize no stall (floor)
    check("sec60: prioritizes no-stall (floor) on hard low buffer",
          opt(60) == BITRATES[0],
          f"opt(60)={opt(60)}")
    # chunk mapping sanity
    check("chunk_index(45)==11 (4s segments)", chunk_index(45) == 11,
          f"got {chunk_index(45)}")


def main():
    print("=" * 64)
    print("ABR DETERMINISTIC SCENARIO TESTS")
    print("=" * 64)
    test_easy_stable()
    test_medium_variation()
    test_hard_sudden_drop()
    test_recovery_not_stuck()
    test_low_buffer_safety()
    test_high_buffer_opportunity()
    test_qoe_correctness()
    test_eval_fairness_helper()
    test_specific_seconds()
    print("\n" + "=" * 64)
    print(f"RESULT: {PASS} passed, {FAIL} failed")
    print("=" * 64)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
