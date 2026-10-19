# RP1: real-player test of RC-ABR 6 (h1) against the Fugu approximation (TTP-MPC)

Frozen 2026-10-19. It is binding from the commit that writes `RP1.lock`, which comes before the rp1 look is
logged. It follows the owner's instruction: if the ML wins in simulation, run a real player, after an audit of the
player code.

## 0. Why, and what is already known

- **Simulation:** PREREG7 (2023-03-01..07, 3000 sealed windows) passed its primary claim on both bootstrap seeds,
  for the 5-seed mean and every seed. h1 is strictly better than TTP-MPC, MPC and Pensieve-Puffer on linear QoE
  and all five stall metrics. The effect against TTP-MPC is small:
  - QoE +0.027;
  - stalled sessions 3.6% vs 6.1%;
  - stalls per session 0.071 vs 0.116.
- **Audit:** the legacy browser testbed was unfit (`PLAYER_AUDIT.md`, findings P1 to P7). It is replaced by
  `realplayer/`, built and checked before this freeze.
- **What a real player can confirm:** at these effect sizes, QoE superiority over TTP-MPC needs about 600 windows
  and superiority on every stall duration about 3000. Real-time sessions cannot reach that here. RP1 therefore
  tests the part of the result a feasible real-player run can power: **fewer stalls than Fugu, with no loss of QoE,
  stall duration or startup.** This is PREREG6's registered tier against TTP-MPC, unchanged. Strict superiority is
  reported as a secondary result.

## 1. Harness (`realplayer/`, locked)

**Network.** Each lane is its own network namespace with a veth pair, offloads off.
- The server-to-client direction is shaped by a token bucket (tbf). Its rate follows the trace's capacity of
  second i from t = i, on an absolute schedule:
  - t = 0 is the session's first segment request;
  - the rate is set so TCP payload goodput equals the capacity (x 1514/1448);
  - a 1-byte kick runs the queue after every change;
  - there is no floor (1 kbit/s during a zero second) and no other factor.
- The server's TCP send buffer is capped at 64 kB, which bounds the queue.
- ARP and control traffic never cross the shaped link.
- The segment server waits the trace's RTT, timed from each request's arrival, then sends with `sendfile`.

**Media.** 8 rungs (0.2 to 16 Mb/s), each 60 segments of 4.004 s:
- real VP9 in fragmented MP4, resolution ladder 180p to 1080p;
- every segment padded with an ISO-BMFF `free` box to exactly the simulator's segment size;
- built by `media.py`; the bytes are locked as one digest.

**Player.** Headless Chromium (fresh context per session) plays through Media Source Extensions, with:
- buffer cap 15 s and startup at 6 s buffered;
- the first segment at the lowest rung;
- abandonment rule A1 (dash.js defaults).

**Decisions.** The exact Python controllers (`control.MeasuredSession`), fed with the browser's measurements and
the simulator's own state bookkeeping.

**Metrics.** The simulator's `metrics4`, from the player's log:
- rung and download time per segment, as measured;
- a stall is a `waiting` -> `playing` interval that began with less than 0.2 s buffered. A `waiting` with more
  buffered is a browser hiccup: counted and reported, not rebuffering;
- startup is the time from the first request to the first `playing`.

## 2. Checks passed before the freeze (synthetic traces and open dev data only)

1. **Decision parity.** Fed the simulator's measurements, all 9 controllers reproduce the simulator's decisions on
   TRAIN-select windows (`realplayer/tests/test_control_parity.py`).
2. **Shaping accuracy.** Payload goodput is within 1% of the target from 1.5 to 100 Mbit/s, and 5% fast at
   300 kbit/s (a small optimistic bias for every controller).
3. **Outage behaviour.** A transfer across a 1-s outage finishes in 1.74 s against the simulator's 1.75 s.
4. **Synthetic sessions.** On constant traces, real and simulated download times agree (median ratio within 1%)
   and rung sequences match the simulator closely. The three lanes run concurrently and agree with each other.
5. **Dev pilot.** A pilot on 30 dev-select-6 windows ran end to end (`realplayer/runs/pilot.log`).

Defects the checks found and fixed (all before any sealed data):
- htb token debt and lost queue wake-ups after rate changes;
- starved ARP replies;
- TCP collapse on a short queue with a near-zero path RTT;
- browser micro-hiccups miscounted as stalls.

## 3. Claim (`claim_rp1.py`)

**Primary** (decides PASS), ML against TTP-MPC in the real player:
- stall count and stalled share: superior;
- linear QoE: non-inferior (margin 2% of |TTP-MPC mean|);
- rebuffer time, rebuffer ratio and longest stall: non-inferior (max(10%, 0.05 s), 10%, max(10%, 0.05 s));
- startup: non-inferior (max(10%, 0.25 s)).

**Secondary** (reported, decides nothing):
- strict superiority on QoE and all five stall metrics;
- the same claim scored in the simulator on the same windows (sim-to-real agreement);
- browser hiccups per session.

**Statistics:**
- one-sided recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05;
- intersection-union over the tests;
- bootstrap seed 9700, and the confirm seed 9701 must also pass.

The ML is candidate h1, with seed i mod 5 playing window i (all five seeds, one session per window).

## 4. Data and run

**Windows.**
- Puffer 2023-08-01 to 07: the first N_WINDOWS = 400 windows in hash order, built with PREREG4's trace rule,
  windowing and RTT filling (`puffer6.build`).
- The week was chosen by file size only (every day non-empty). No study has read it.
- Only `gate_rp1.py` builds or reads it.

**Order.** Each window plays the ML and TTP-MPC back to back on one lane, in an order drawn from seed 9702.

**Execution.**
- Lanes run in parallel, and nothing else runs on the machine during the run.
- The run is resumable: rows are appended per window, and a completed window is never replayed. If the container
  restarts, the same command continues.
- A session that fails (a browser or harness error) stops the run. It is then resumed, and the failed window
  plays again from scratch, with both policies. Failures are reported.

**Power.** The paired standard deviation is estimated from dev-select-6 simulation:
- 0.21 for the stalled share, against an effect of 0.026 to 0.029, which gives about 80% power at N = 400;
- the non-inferiority tests are well powered;
- overall power is roughly 60 to 75%. A failure is therefore weak evidence against the effect, and RP1 says so.

## 5. Procedure

1. This file, the harness, the claim, the gate and `RP1.lock` are committed and pushed.
2. The look is logged in `TEST_LOOKS.jsonl`, committed and pushed, then run once.
3. The result is reported whatever it says. A failure is not rescued: no re-run, no new windows, no harness change.
4. A pass is a claim about this emulated network (trace-driven capacity and RTT, real TCP, real browser and media
   pipeline) on Puffer fixed-broadband traces. It is not a claim about the open Internet.
