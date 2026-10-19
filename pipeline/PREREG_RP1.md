# RP1: real-player test of RC-ABR 6 (h1) against the Fugu approximation (TTP-MPC)

Frozen 2026-10-19. It is binding from the commit that writes `RP1.lock`, which comes before the rp1 look is
logged. It follows the owner's instruction: if the ML wins in simulation, run a real player, after an audit of the
player code.

## 0. Why, and what is already known

- **Simulation:** PREREG7 (2023-03-01..07, 3000 sealed windows) passed its primary claim on both bootstrap seeds,
  for the 5-seed mean and every seed. h1 is strictly better than TTP-MPC, MPC and Pensieve-Puffer on linear QoE
  and all five stall metrics. The effect against TTP-MPC is small:
  - QoE +0.027 (12.867 vs 12.840);
  - stalled sessions 3.6% vs 6.1%;
  - stalls per session 0.071 vs 0.116.
- **Audit:** the legacy browser testbed was unfit (`PLAYER_AUDIT.md`, findings P1 to P7). It is replaced by
  `realplayer/`, built and checked before this freeze (section 2).
- **What a real player can confirm:** at these effect sizes, QoE superiority over TTP-MPC needs about 600 windows
  and superiority on every stall duration about 3000. Real-time sessions cannot reach that here. RP1 therefore
  tests the part of the result a feasible real-player run can power: **fewer stalls than Fugu, with no loss of QoE,
  stall duration or startup.** This is PREREG6's registered tier against TTP-MPC, unchanged. Strict superiority is
  reported as a secondary result.

## 1. Harness (`realplayer/`, locked)

**Network: mahimahi** (`mm-delay` + `mm-link`, built from source), the trace-driven emulator of the ABR literature.
- The one-way delay is half the window's median RTT, so every packet sees a real round trip.
- The downlink delivers trace second s as evenly spaced 1500-byte delivery opportunities, so the TCP payload
  goodput of second s is the trace's capacity:
  - a zero-capacity second delivers nothing (no floor, no token debt);
  - the window repeats past its end, as the simulator wraps.
- The uplink is 200 Mbit/s. The downlink queue is drop-tail, holding 0.5 s at the window's median capacity
  (64 kB to 4 MB).
- 20 unshaped seconds come first, for start-up. The player sends its first media request at exactly that offset,
  so trace second 0 is the first request.
- Server TCP is the host's (BBR).

**Media.** 8 rungs (0.2 to 16 Mb/s), each 60 segments of 4.004 s:
- real VP9 in fragmented MP4, 320x180 for every rung;
- every segment padded with an ISO-BMFF `free` box to exactly the simulator's segment size;
- built by `media.py`; the bytes are locked as one digest.

The uniform small resolution is deliberate: the testbed decodes in software on 4 shared vCPUs, where a 1080p
session took 55% of the machine and starved the network timing. Viewers decode in hardware, so that load would be
an artefact, and one that penalises high-rung controllers.

**Player.** Headless Chromium launched as a plain process per session (fresh profile, no automation protocol)
plays through Media Source Extensions, with:
- buffer cap 15 s and startup at 6 s buffered;
- the first segment at the lowest rung;
- abandonment rule A1 (dash.js defaults).

It downloads every byte but appends only the media part of each segment, before the `free` padding.

**Decisions.** The exact Python controllers (`control.MeasuredSession`, run by one long-lived `decider.py` per
lane), fed with the browser's measurements and the simulator's own state bookkeeping. They are reached over a
Unix socket from an in-shell proxy, never through the emulated link.

**Server.** A plain static server on the host. It holds the media parts in memory and sends padding zeros from
one buffer; the bytes on the wire equal the files' bytes (checked at start).

**Metrics.** The simulator's `metrics4`, from the player's log:
- rung and download time per segment, as measured;
- a stall is a `waiting` -> `playing` interval that began with less than 0.2 s buffered. A `waiting` with more
  buffered is a browser hiccup: counted and reported, not rebuffering;
- startup is the time from the first request to the first `playing`.

## 2. Checks passed before the freeze (synthetic traces and open dev data only)

1. **Decision parity.** Fed the simulator's measurements, all 9 controllers reproduce the simulator's decisions on
   TRAIN-select windows (`realplayer/tests/test_control_parity.py`).
2. **Link accuracy.** Through the full browser pipeline (`harness.py sanity`, `realplayer/runs/sanity_mm.*`):
   - median download time within 0.3% of the simulator's at 6 and 25 Mbit/s and on step and outage traces;
   - no hiccups;
   - 5-8% machine CPU per session;
   - rung sequences close to the simulator's.
3. **Dev pilot.** 30 dev-select-6 windows, ML against TTP-MPC, 3 lanes (`realplayer/runs/pilot*`):
   - end to end with no errors;
   - 0.017 browser hiccups per session, 15% machine CPU per session;
   - real QoE close to simulated (ML 12.54 real vs 12.55 sim, TTP-MPC 12.36 vs 12.65);
   - the real player is noisier: paired per-window SD of QoE 0.91 (0.34 simulated) and of the stalled share
     0.25 (0.18 simulated);
   - at n = 30 the differences mean nothing (ML 3 stalled sessions, TTP-MPC 1), and the pilot decides nothing.

Defects found and fixed on the way, all before any sealed data:
- the kernel shapers (tbf wedges after rate changes, htb token debt, no netem), hence mahimahi;
- starved ARP replies;
- TCP collapse with a near-zero path RTT;
- browser hiccups miscounted as stalls;
- decode load and DevTools instrumentation starving the CPU;
- the VM's cold memory: media and Chromium are staged in RAM, decision workers stay loaded.

## 3. Claim (`claim_rp1.py`)

**Primary** (decides PASS), ML against TTP-MPC in the real player:
- stall count and stalled share: superior;
- linear QoE: non-inferior (margin 2% of |TTP-MPC mean|);
- rebuffer time, rebuffer ratio and longest stall: non-inferior (max(10%, 0.05 s), 10%, max(10%, 0.05 s));
- startup: non-inferior (max(10%, 0.25 s)).

**Secondary** (reported, decides nothing):
- strict superiority on QoE and all five stall metrics;
- the same claim scored in the simulator on the same windows (sim-to-real agreement);
- browser hiccups and machine CPU per session.

**Statistics:**
- one-sided recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05;
- intersection-union over the tests;
- bootstrap seed 9700, and the confirm seed 9701 must also pass.

The ML is candidate h1, with seed i mod 5 playing window i (all five seeds, one session per window).

## 4. Data and run

**Windows.**
- Puffer 2023-08-01 to 07: the first N_WINDOWS = 600 windows in hash order, built with PREREG4's trace rule,
  windowing and RTT filling (`puffer6.build`).
- The week was chosen by file size only (every day non-empty). No study has read it.
- Only `gate_rp1.py` builds or reads it.

**Order.** Each window plays the ML and TTP-MPC back to back on one lane, in an order drawn from seed 9702.

**Execution.**
- 6 parallel lanes (the dev pilot ran 3 lanes at 13-19% machine CPU, no hiccups); nothing else runs on the
  machine during the run.
- The run is resumable: rows are appended per window, and a completed window is never replayed. If the container
  restarts, the same command continues.
- A session that fails (a browser or harness error) stops the run. It is then resumed, and the failed window
  plays again from scratch, with both policies. Failures are reported.

**Power.**
- The paired SD of the stalled share is 0.25 in the real-player pilot (0.21 in dev-select-6 simulation).
- Against the simulated effect of 0.026 to 0.029, a one-sided test at N = 600 has roughly 70% power, and the stall
  count is similar.
- The non-inferiority tests are well powered (QoE margin 0.25 against a paired SD of 0.9).
- Overall power is roughly 50 to 70%. A failure is therefore weak evidence against the effect, and RP1 says so.
- Run time: about 15 hours.

## 5. Procedure

1. This file, the harness, the claim, the gate and `RP1.lock` are committed and pushed.
2. The look is logged in `TEST_LOOKS.jsonl`, committed and pushed, then run once.
3. The result is reported whatever it says. A failure is not rescued: no re-run, no new windows, no harness change.
4. A pass is a claim about this emulated network (mahimahi with trace capacity and the window's median RTT, real
   TCP, real browser and media pipeline) on Puffer fixed-broadband traces. It is not a claim about the open
   Internet.
