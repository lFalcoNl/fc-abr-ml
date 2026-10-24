# RP9: real-player test of PREREG9's frozen ML against all six comparators

DRAFT, not frozen. It becomes binding with the commit that writes `RP9.lock`, which comes before the RP9 look is
logged. It follows the owner's standing rule (RP1-freeze): when the ML wins in simulation, run a real player, after
an audit of the player code.

## 0. Why, and what is already known

- **Simulation:** PREREG9 passed on both sealed weeks: confirm9 (2023-05-01..07, 1500 windows) and test9
  (2024-06-01..07, 3000 windows), 288 of 288 tests each, on both bootstrap seeds. The ML (RC-ABR 10 with its own
  learned abandonment rule, `p9_specs/final9.json`) beat TTP-MPC, TTP-MPC6, MPC, RobustMPC, BOLA and
  Pensieve-Puffer on linear QoE and all five stall metrics, and was non-inferior on startup and bitrate, as the
  5-seed mean and as every seed.
- **What is not known:** whether that holds in a real player, where the network is real TCP over an emulated link
  and an abandonment has a real cost (section 2).

## 1. Harness (`realplayer9/`, locked)

RP1's harness (`realplayer/`, PREREG_RP1.md section 1) with two changes, both needed to run PREREG9's
controllers as PREREG9 scored them:
1. **Each controller downloads with its own abandonment rule.** The comparators keep rule A1 in the page, as in RP1.
   The ML runs its own learned rule (PREREG9 section 3) in the decision worker. The page reports an ML download's
   progress at every whole second (kbit received, time to first byte, buffer at the request), and the worker
   answers whether to abandon. An abandoned download is refetched at the lowest rung. The rule runs through
   `abr.eval.abandon_rt.Learned`, a step-function port of the simulator's `abandon9.fetch_learned`.
2. **Decide, then wait.** The page asks for the rung first, then idles while the buffer is too full for one more
   segment, then sends the request, as the simulator does. RP1 waited first.

The network (mahimahi), the media (RP1's, locked by digest), the player, the server and the metrics are RP1's,
unchanged.

## 2. Checks before the freeze (synthetic traces and open dev data only)

1. **Decision parity.** Fed the simulator's measurements, all 11 controllers make the simulator's decisions on
   TRAIN-select windows (`realplayer9/tests/test_control_parity.py`). Each ML seed also abandons exactly where the
   simulator does, download by download: more than 1000 checked downloads and more than 5 abandonments per seed.
   The port matches `fetch_learned` at the same second on 25 windows per seed
   (`realplayer9/tests/test_abandon_parity.py`).
2. **Link sanity.** On a synthetic outage trace, both sessions completed and the real download times were within
   0.3% of the simulator's (`realplayer9/runs/sanity_outage.jsonl`).
   - Finding: an abandonment costs more on a real link than in the simulator. The aborted transfer's bytes stay
     in the bottleneck queue and drain ahead of the refetch, which also needs a new connection.
   - In RP1's 600 real sessions, the refetch's time to first byte had a median of 0.61 s (0.07 s for other
     requests).
   - Re-simulated with that cost (`abr.eval.physics5`, queue fill 0.5, dev6), the ML still passes 283 of 288,
     including 48 of 48 for the 5-seed mean.
3. **Dev pilot.** PILOT (filled in before the freeze).

## 3. Claim (`claim_rp9.py`)

In the real player, the ML beats every comparator on Part B's tests:
- **The ML:** PREREG9's frozen candidate with its seed rotated by window (window i plays seed i mod 5).
- **The comparators:** PREREG9's six, each playing every window.
- **Superior** on linear QoE, rebuffer time, rebuffer ratio, stall count, longest stall and stalled share.
- **Non-inferior** on startup (margin max(10% of the comparator's mean, 0.25 s)) and bitrate (2% of its mean).

That is 48 tests, and the claim passes only if every one passes. This is an intersection-union claim, so no
multiplicity correction is needed.

The statistic is PREREG9's: a one-sided recording-clustered paired bootstrap, 10,000 resamples. Bootstrap seed
9950 decides; seed 9951 is reported.

## 4. Group-sequential design

There are looks after 1000, 2000 and 3000 windows (`claim_rp9.LOOKS`).
- **Pass:** at look k, a test passes when its p-value is below the nominal level for that look and its mean
  difference is past the margin. The nominal levels are 0.00068, 0.01609 and 0.04518: Lan-DeMets O'Brien-Fleming
  spending of one-sided alpha 0.05 at information 1/3, 2/3 and 1 (`test_gate_rp9.py` checks them). The claim
  PASSES at the first look where all 48 tests pass.
- **Futility (non-binding):** at look 1 or 2, the run stops if any test's mean difference is on the wrong side of
  its boundary (superiority: at most 0; non-inferiority: at most minus the margin). Because the futility stop is
  non-binding, it cannot raise the type I error.
- **The last look** decides PASS or FAIL.

Each look is appended to `TEST_LOOKS.jsonl` and committed as it happens (`gate_rp9.py`). Nothing is inspected
between looks.

## 5. Data and run

- **Week:** drawn by `draw_rp9.py`, seed 20261024. It applies draw9's rule to the never-read months of 2022-2024,
  after removing the months PREREG9 then read (2023-05, 2024-06). It reads file metadata only. WEEK (filled in
  at the freeze).
- **Windows:** the first 3000 in hash order, built with PREREG4's trace rule (`puffer6.build`). Only
  `gate_rp9.py` builds or reads the week.
- **Order:** each window plays all 7 policies back to back on one lane, in an order drawn from seed 9952.
- **Execution:** LANES parallel lanes, with nothing else running on the machine. The run is resumable: rows are
  appended per window, and a completed window is never replayed. A failed session stops the run; it is then
  resumed, the failed window replays from scratch with all its policies, and the failure is reported.
- **Power:** POWER (filled in from the pilot before the freeze).

## 6. Procedure

1. This file, the harness, the claim, the gate, the draw and `RP9.lock` are committed and pushed.
2. `python pipeline/gate_rp9.py log` is run, and the logged look is committed and pushed.
3. `cd abr_v2 && python ../pipeline/gate_rp9.py run --lanes LANES` runs detached. It stops at PASS, FUTILITY or
   the last look.
4. The result is reported whatever it is, with the simulator's score of the same windows (not registered) and the
   real-vs-simulated comparison.
