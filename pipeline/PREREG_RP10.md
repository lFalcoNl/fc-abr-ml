# RP10: real-player test of the ML (r11c) against all six comparators, on 6000 windows

Frozen 2026-10-29. It is binding from the commit that writes `RP10.lock`, which comes before the RP10 look is logged.
It follows the owner's standing instruction ("work autonomously until ml wins all") and RP9's lesson: RP9 failed one
test of 48, and a new claim needs a new pre-registration on a never-read week.

## 0. Why, and what is already known

**RP9** (`PREREG_RP9.md`, report section 10e): r10b against TTP-MPC, TTP-MPC6, MPC, RobustMPC, BOLA and
Pensieve-Puffer in the real player, 3000 windows of 2024-07-01..07. **FAIL, 47 of 48.** The one miss: QoE against
TTP-MPC, +0.013 (95% CI -0.008 to +0.035, p 0.107). Every stall test passed; the simulator on the same windows
passed 48 of 48.

**Research step R11** (development data only: RP9's week, burned since `LEDGER` R11-start, and TRAIN):
- **The cause.** The ML abandoned far more in the real player than in the simulator, and about nine in ten of its
  real abandonments were false alarms: finishing the download would not have stalled, yet each refetched the lowest
  rung (`r11_gap.py`, `r11_replay.py`, the instrumented runs in `realplayer11/runs`). The real player's progress in
  a download's first seconds arrives in bursts (real over trace kbit at second 1: q10 0.71), which the trigger,
  trained on the simulator's smooth progress, reads as a failing link.
- **What does not work.** A buffer guard (blocks nothing), persistence (misses real stalls; fails the simulator's
  stall test against BOLA), and a trigger retrained on the real player's measured noise (`abandonnet11.py`: no
  better trade-off on real data). In a download's first seconds a real outage and the player's noise look alike: every
  false alarm removed costs some catches made a second later (`r11_obseval.py`, `r11_trigeval.py` on 10207 whole real
  downloads with abandonment off).
- **The candidate r11c** takes a point on that trade-off: r10b with its learned trigger at 1.5 times each seed's
  threshold. On the observe-only real data it removes a fifth of the false alarms (326 to 258) and fires no later
  than R10's rule on 42 of the 57 stalling downloads it fires on. In the simulator on RP9's week (physics v5) it
  passes 288 of 288 (QoE 13.696 against 13.683; ML minus BOLA stalled share +0.0059, p 0.0004).
- **A sharper point failed its pilot.** r11a (2 times, steady test from the third second) closed the QoE gap in the
  real player (+0.17 against TTP-MPC on 293 windows) but stalled in 11 of 160 hard windows against 4 for r10b.
- **r11c's real pilot** (the same 293 windows, the ML alone, `realplayer11/runs/r11c_pilot*`): on the 160 hard
  windows, against r10b replayed on the same machine the same day, QoE +0.21 (95% CI 0.08 to 0.35), 0.43 fewer
  abandonments a session, rebuffering unchanged, and 9 stalled sessions against 4 (+3.1 points, CI 0 to 6.3). On the
  133 other windows it plays as r10b.
- **Why 6000 windows.** Scaled by the share of hard windows (about 8% of a week), the pilots move the population along
  a straight frontier: from r10b (RP9's real margins: QoE against TTP-MPC +0.013, standard error 0.011; stalled share
  against BOLA +0.0077 and stall count against RobustMPC +0.0080, standard errors about 0.002) toward r11a (QoE
  +0.037, stall margins -0.0035). The weakest QoE test and the weakest stall test are equally strong about halfway,
  which is r11c's point, at about z = 2.9 on 3000 windows: likely to pass each, not all together. On 6000 windows the
  same margins give about z = 4.0. This projection assumes a week like RP9's; it is not a guarantee.

## 1. Harness (`realplayer11/`, locked)

RP9's harness (`realplayer9/`), copied, with these changes only:
1. The ML's abandonment rule runs through `abr.eval.abandon11.Learned11`, the step-function port of
   `fetch_learned11` (parity with the simulator's rule: `realplayer11/tests/test_abandon11_parity.py`, 4 of 4).
2. The decider can log every decision and progress check (`RP11_CHECKLOG`); RP10 runs with it off.
3. Observe-only development candidates (never abandon) exist in `control.py`; RP10 does not use them.
4. The decider sockets are renamed (`/tmp/rp11_decider*.sock`).

Everything else is RP9's: the network (mahimahi), the media (locked by digest), the player page, the server, the
browser (Chromium 141.0.7390.37) and the metrics.

## 2. Claim (RP9's, `claim_rp9.py`, unchanged)

In the real player, the ML beats every comparator on Part B's tests:
- **The ML:** r11c (`p11_specs/cand_r11c.json`), seed rotated by window: window i plays seed i mod 5.
- **The comparators:** PREREG9's six, each playing every window with rule A1.
- **Superior** on linear QoE, rebuffer time, rebuffer ratio, stall count, longest stall and stalled share;
  **non-inferior** on startup (margin max(10% of the comparator's mean, 0.25 s)) and bitrate (2% of its mean).

48 tests (`claim_rp9.tests`, unchanged); the claim passes only if every one passes (intersection-union). One-sided recording-clustered paired
bootstrap with 10,000 resamples; bootstrap seed 10050 decides, 10051 is reported.

## 3. Group-sequential design (RP9's, at twice its size; `claim_rp10.py`)

Looks after 2000, 4000 and 6000 windows, nominal levels 0.00068, 0.01609 and 0.04518 (Lan-DeMets O'Brien-Fleming
spending of one-sided 0.05). PASS at the first look where all 48 tests pass. Non-binding futility at looks 1 and 2: a
test on the wrong side of its boundary with p above 0.9. The last look decides PASS or FAIL. Each look is appended to
`TEST_LOOKS.jsonl` and committed by the gate; nothing is inspected between looks.

## 4. Data

- **Week:** drawn by `draw_rp10.py` (seed 20261028) from the 19 never-read months of 2022-2024 (draw_rp9's set minus
  2024-07), file metadata only: **2024-04-01..07** (`p11_runs/draw_rp10.json`; first in the shuffled order, complete). No study here has read it.
- **Windows:** the first 6000 in hash order, with PREREG4's trace rule (`puffer6`). Only `gate_rp10.py` builds or
  reads the week.
- **Order:** each window plays all 7 policies back to back on one lane, in an order drawn from seed 10052.

## 5. Execution (fixed now; `gate_rp10.py`)

- **Ten identical machines from the start**, each with 8 lanes and nothing else running: machine 0 is this
  coordinating session's container, machines 1-9 are cloud sessions set up by `rp9_machine_setup.sh` with the same
  pinned versions (mahimahi f1346c3, Chromium 141.0.7390.37, torch 2.14.1, numpy 2.5.3, scipy 1.18.1, pandas 3.0.5,
  itu-p1203 1.11.0) and started together.
- **Window i is played by machine i mod 10** (600 windows each). Each machine plays its windows in segments ending at every multiple of
  250 and at each look, and after each segment pushes its rows and player logs (`p11_runs/sealed_rp10/shards/m{K}.*`).
- **Keepers** (`rp10_machine_keeper.sh`): restart a machine's run when it stops without finishing, after a lane
  failure, or after 45 minutes without a new window; windows in flight replay from scratch, unseen. A container
  restart is followed by restarting the keeper. A machine lost for good is taken over by a new session under the same
  number, which first gets back its pushed rows. Every restart is logged (`p11_runs/rp10_ops/m{K}/`).
- **Looks:** machine 0 runs `gate_rp10.py look` every 20 minutes; it scores a look only when every window of it has
  been pushed, refuses any row that is not its machine's or does not match the week, and commits the look.
- **No window changes machine.** Any deviation from this plan is an amendment, written before it takes effect and
  disclosed in the report.

## 6. Reporting

The decision; all 48 tests at each look; the second seed; the simulator's score of the same windows (not
registered); descriptive checks by machine (real minus simulated QoE, browser hiccups, CPU load); and every
interruption from the machines' logs.

## 7. Rules

No row is inspected before its look; no look is rerun; the claim is not changed after any result; the locked files are
not edited (`python pipeline/lock_rp10.py check`).
