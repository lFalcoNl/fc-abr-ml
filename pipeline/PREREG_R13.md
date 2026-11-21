# PREREG_R13: the R13 candidate against real Fugu and the full pool, in the simulator and the real browser

Frozen 2026-10-31. It is binding from the commit that writes `R13.lock`, which comes before any R13 week is
drawn and before any look is logged. Design: `R13_DESIGN.md` (pool, Fugu port, TCP_INFO, SSIM, metrics); development
record: `LEDGER.jsonl` R13-*.

## 0. Why

The owner's requirement (machine 0, 2026-10-31): one clean winning algorithm, approved by long tests, against a
professional pool that includes the real Fugu. RP10 and PREREG9 compared against TTP-MPC and TTP-MPC6, our Fugu
approximations; R13 ports Puffer's Fugu and adds BBA, Puffer's SSIM metrics and ITU-T P.1203.

## 1. Candidate

**r11c** (`p11_specs/cand_r11c.json`), unchanged: RP10's candidate (r10b's planner, stall classifier, prices and
learned triggers; the abandonment rule `learned11` at 1.5 times each seed's threshold), five seeds `ml_s0`..`ml_s4`
through `cand13.specs("r11c")` (= `r11.ml_specs`, as PREREG_S11). The same frozen candidate plays the simulator looks
and the browser test.

**Why r11c and not a successor** (LEDGER R13-dev1 to R13-freeze, development data only): against the new pool on
RP9's week (simulator v5, 3000 windows, 5 seeds) r11c passes 360 of 360 primary tests (weakest: stall share and count
against BOLA, p <= 0.0065); three successors were tried and none was better: an SSIM-aware planning objective (cannot
beat Fugu's SSIM-QoE without losing linear QoE to MPC), a graded recovery after drops (lower P.1203), and a graded
refetch after an abandonment (r13a: 360 of 360 in the simulator, but no gain in the real player, P.1203 -0.005 against
r11c on 81 windows). The expected weakest browser test is P.1203 against BBA (real pilots: +0.024 on 81 windows, twice;
-0.029 on 40 windows with one outlier); this registration accepts that risk rather than tune further.

## 2. Comparators and players

R13's pool (`specs13.POOL`): Fugu, BBA, MPC, RobustMPC, BOLA, Pensieve-Puffer, each with the player's rule A1.
- **Simulator:** physics v5 (fill 0.5), as R10/R11/S11; Fugu on the trace-estimated TCP_INFO (`fugu13.SimTCP`).
- **Browser:** `realplayer13` (RP10's harness; Fugu reads the segment server's TCP_INFO), Chromium 141.0.7390.37,
  mahimahi f1346c3, the locked media.

## 3. Claim (`claim13.py`)

Primary tests, per comparator (`claim13.TESTS`; fixed in `R13_DESIGN.md` section 4 before any week was drawn):
- **superiority:** linear QoE, rebuffer time, rebuffer ratio, stall count, longest stall, stalled share, ITU-T
  P.1203 (mode 0);
- **non-inferiority:** startup (margin max(10% of the comparator's mean, 0.25 s)), bitrate (2% of its mean), mean
  SSIM (0.2 dB).
10 tests x 6 comparators. **Secondary** (reported in full, not decisive): Puffer's SSIM-QoE (Fugu's own objective)
and SSIM variation; on development data the ML loses SSIM-QoE to Fugu (R13_DESIGN.md section 4 explains the conflict
between the objectives).

Statistic: one-sided recording-clustered paired bootstrap, 10,000 resamples; intersection-union (every test must
pass). Bootstrap seed 13050 decides, 13051 is reported.
- **Simulator:** units = the 5-seed mean and each seed, each against each comparator, alpha 0.05: 360 tests per
  look. The gate reproduced the development rows exactly on 40 RP9-week windows (8800 values, 0 differences).
- **Browser:** the ML slot (window i plays seed i mod 5) against each comparator, alpha 0.05, one analysis of all
  6000 windows: 60 tests.

## 4. Data (`draw_r13.py`, seed 20261113)

Three weeks drawn after the lock, from the never-read months of 2022-2024 (draw_s11's set minus 2024-08; 2024-04 and
2024-07 were already out), file metadata only: the first three complete months in the shuffled order give
`confirm13` (1500 windows), `test13` (3000 windows) and `rp13` (6000 windows). PREREG4's trace rule (`puffer6`),
windows in hash order. Only `gate_r13.py` builds or reads them.

## 5. Execution (`gate_r13.py`)

- **Simulator** (this session): `sim confirm13`, then `sim test13` only after a committed confirm13 PASS (PREREG9's
  order). Each look is logged and committed before it runs, played once, scored and committed at once.
- **Browser** (10 machines, launched by machine 0): window i is played by machine i mod 10 (600 each), 8 lanes per
  machine, in segments of 50 windows per machine (`PUSH_EVERY` 500), each segment's rows and player logs pushed to
  `p13_runs/sealed_rp13/shards/m{K}.*`. Every window is played; there is no early stopping. Machine 0 runs
  `gate_r13.py final` every 20 minutes (`rp13_final_poller.sh`); it scores once, when all 6000 windows are pushed.
- Setup `rp13_machine_setup.sh`, keeper `rp13_machine_keeper.sh K`, kill `rp13_kill.py`; worker instructions
  `RP13_WORKER.md`.

## 6. Rules

No row is inspected before its analysis; no look is rerun; the claim is not changed after any result; the locked
files are not edited (`python pipeline/lock_r13.py check`). Any deviation is an amendment written before it takes
effect.
