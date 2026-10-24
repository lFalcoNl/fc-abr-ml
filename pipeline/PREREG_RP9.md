# RP9: real-player test of the ML against all six comparators

Frozen 2026-10-24. It is binding from the commit that writes `RP9.lock`, which comes before the RP9 look is logged.

It follows the owner's standing rule (RP1-freeze): when the ML wins in simulation, run a real player after an audit
of the player code. The player code is audited by its parity tests and checks (section 2).

## 0. Why, and what is already known

**Simulation.** PREREG9 passed on both sealed weeks, 288 of 288 tests each, on both bootstrap seeds:
- confirm9: 2023-05-01..07, 1500 windows;
- test9: 2024-06-01..07, 3000 windows.

Its candidate r9i (RC-ABR 10 with its own learned abandonment rule) beat TTP-MPC, TTP-MPC6, MPC, RobustMPC, BOLA
and Pensieve-Puffer. It was superior on linear QoE and all five stall metrics, and non-inferior on startup and
bitrate, as the 5-seed mean and as every seed.

**What the real player showed, on development data only** (`LEDGER.jsonl`, R10-*):
- **Abandoning costs more on a real link.** The aborted transfer's bytes stay in the bottleneck queue and drain
  ahead of the refetch, which also needs a new connection. On the pilot's 441 abandonments the refetch's time to
  first byte had median 0.65 s; it is 0.07 s for other requests. Physics v5 (`abr.eval.physics5`) charges this
  cost. With fill 0.5, fitted to those abandonments, it predicts the refetch delays (median 0.66 s) and the real
  rebuffering of every policy better than physics v4.
- **r9i's real stall-frequency edge is not established.** On the dev pilot (100 dev-select-6 windows, all seven
  policies, `realplayer9/runs/pilot_dev6_100*`), r9i stalled in as many windows as BOLA (7 vs 7). Under v5 it fails
  the stall tests against RobustMPC on confirm8 (development use).
- **Research step R10 built r10b**, the candidate tested here, by adapting the ML to the real link:
  1. a drain-aware abandonment rule (`abr.eval.abandon10.fetch_learned10`): PREREG9's rule with the stale bits and
     the second round trip in its usefulness guard and steady-rate test, on PREREG9's trigger networks and
     thresholds;
  2. a stall classifier trained on v5 labels under that rule (`stallnet10.py`, stall10, 28000 TRAIN windows);
  3. stall prices recalibrated under v5 on TRAIN-select, to TTP-MPC's v5 QoE + 0.075. The prices by seed are
     [458.1, 617.8, 720.5, 316.0, 448.5].
- **r10b under v5 on the development weeks:**

  | Week | Tests passed | Misses |
  |---|---|---|
  | dev6 | 288/288 | none |
  | devcheck | 288/288 | none |
  | confirm8 | 258/288 | stall tests against RobustMPC (stalled-share p 0.076) |
  | test8 | 267/288 | stalled share against RobustMPC and BOLA |

  In the stall-light weeks its stall-frequency edge over RobustMPC and BOLA is about 0.3 points.
- **Neither variant tried closes that edge.** A v5-trained trigger (AUC equal to PREREG9's) does not, nor does a
  lower threshold (r10c; dev weeks 285, 288, 262, 241).
- **A clairvoyant abandonment would.** It removes nearly all of those stalls, so the limit is foresight of outages.
- **The real re-pilot of r10b** (the pilot's 100 windows, its ML sessions replayed):

  | Policy | Windows stalled (of 100) |
  |---|---|
  | r10b | 5 |
  | r9i | 7 |
  | BOLA | 7 |
  | RobustMPC | 8 |
  | TTP-MPC | 28 |

  Population-weighted, its QoE lead over TTP-MPC is +0.026, and its stall-frequency leads over BOLA and RobustMPC
  are +0.005 and +0.0075.

## 1. Harness (`realplayer9/`, locked)

RP1's harness (`realplayer/`, PREREG_RP1.md section 1) with these changes:
1. **Each controller downloads with its own abandonment rule.**
   - The comparators keep rule A1 in the page, as in RP1.
   - The ML runs its own rule in the decision worker. The page reports an ML download's progress at every whole
     second (kbit received, time to first byte, buffer at the request). The worker answers whether to abandon; an
     abandoned download is refetched at the lowest rung.
   - The rule runs through `abr.eval.abandon_rt.Learned10`, the step-function port of `fetch_learned10`.
2. **Decide, then wait.** The page asks for the rung first, then idles while the buffer is too full for one more
   segment, then sends the request, as the simulator does. RP1 waited first.

Everything else is RP1's and unchanged: the network (mahimahi), the media (locked by digest), the player, the
server and the metrics.

## 2. Checks before the freeze (synthetic traces and open or spent development data only)

1. **Decision parity** (`realplayer9/tests/test_control_parity.py`, 16 of 16 pass). All 16 controllers make the
   simulator's decisions when fed its measurements: PREREG9's 5 ML seeds, the 6 comparators and r10b's 5 seeds.
   For every ML seed, the session's own abandonment port also abandons exactly where the simulator does.
2. **Port parity.**
   - `test_abandon_parity.py`: PREREG9's port, 5 of 5.
   - `test_abandon10_parity.py`: r10b's port, 5 of 5, under v5.
   - Each seed is checked on 25 TRAIN-select windows: same abandonment, same second.
3. **Link sanity** on a synthetic outage trace: real download times were within 0.3% of the simulator's.
4. **Dev pilots.**
   - Everything ran end to end with no errors.
   - Browser hiccups ran 0.02 to 0.1 per session; the higher figure came while development jobs shared the machine.
   - At 8 lanes the machine averages about 0.6 CPU.
   - Decision latency: median 12 ms for the ML, 3-5 ms for the comparators.

## 3. Claim (`claim_rp9.py`)

In the real player, the ML beats every comparator on Part B's tests:
- **The ML:** r10b (`p10_specs/cand_r10b.json`), with its seed rotated by window: window i plays seed i mod 5.
- **The comparators:** PREREG9's six (`p8_runs/comparators8.json` through `specs8`), each playing every window.
- **Superior** on linear QoE, rebuffer time, rebuffer ratio, stall count, longest stall and stalled share.
- **Non-inferior** on startup (margin max(10% of the comparator's mean, 0.25 s)) and bitrate (2% of its mean).

That is 48 tests, and the claim passes only if every one passes. This is an intersection-union claim, so no
multiplicity correction is needed.

The statistic is a one-sided recording-clustered paired bootstrap with 10,000 resamples. Bootstrap seed 9950
decides; seed 9951 is reported.

## 4. Group-sequential design

There are looks after 1000, 2000 and 3000 windows.
- **Pass:** at look k, a test passes when its p-value is below the nominal level for that look and its mean
  difference is past the margin. The nominal levels are 0.00068, 0.01609 and 0.04518: Lan-DeMets O'Brien-Fleming
  spending of one-sided alpha 0.05 at information 1/3, 2/3 and 1 (`test_gate_rp9.py` checks them). The claim
  PASSES at the first look where all 48 tests pass.
- **Futility (non-binding).** At look 1 or 2, the run stops if any test points the wrong way with evidence: its
  mean difference is on the wrong side of its boundary (superiority: at most 0; non-inferiority: at most minus the
  margin), and its one-sided p-value exceeds 0.9. Because the futility stop is non-binding, it cannot raise the type
  I error.
- **The last look** decides PASS or FAIL.

Each look is appended to `TEST_LOOKS.jsonl` and committed and pushed by the gate as it happens. Nothing is
inspected between looks.

## 5. Data and run

- **Week: 2024-07-01..07.** It was drawn by `draw_rp9.py` (seed 20261024) from the never-read months of 2022-2024,
  using file metadata only (`p9_runs/draw_rp9.json`). No study here has read it.
- **Windows:** the first 3000 in hash order, built with PREREG4's trace rule (`puffer6.build`). Only `gate_rp9.py`
  builds or reads the week.
- **Order:** each window plays all 7 policies back to back on one lane, in an order drawn from seed 9952.
- **Execution:**
  - 8 lanes, with nothing else running on the machine.
  - The run is resumable: rows are appended per window, and a completed window is never replayed. If the
    container restarts, the same command continues.
  - A failed session stops the run. It is then resumed, the failed window replays from scratch with all its
    policies, and the failure is reported.
- **Run time:** about 19 windows an hour, so about 53, 105 and 158 hours to the three looks.

## 6. Power

- **Real re-pilot resampled:** 3000 windows drawn, population-weighted, from the re-pilot's 100 real windows, and
  the claim scored as above. It passed 27 of 30 times (1 at look 1, 16 at look 2, 10 at look 3), with no futility
  stops. This is optimistic: it takes the pilot's 100 windows as the population.
- **v5 simulation of the stall-light development weeks** puts r10b's stall-frequency tests against RobustMPC and
  BOLA at p 0.05-0.1 with 1500-3000 windows.
- **Realistic power is perhaps 40-70%.** A FAIL is weak evidence against an effect of this size.

## 7. Procedure

1. This file, the harness, the claim, the gate, the draw and `RP9.lock` are committed and pushed.
2. `python pipeline/gate_rp9.py log` is run, and the logged look is committed and pushed.
3. `cd abr_v2 && python ../pipeline/gate_rp9.py run --lanes 8` runs detached. It stops at PASS, FUTILITY or the
   last look.
4. The result is reported whatever it is, with the simulator's score of the same windows (v4, not registered) and
   the real-versus-simulated comparison.
