# R20 decision latency (pilot 2 S5: browser decider p99 r20 53.0 ms, ml 50.9, fugu 51.9; limit 50 ms)

Measured quantity: the decider-side duration of a /decide answer (`decide_ms` in the row's per-decision log, the same as S5 uses). All runs below use already-used R19 windows or synthetic sessions.

## 1. Where the time goes (cProfile, r20 arm, 360 synthetic decisions, idle machine)
- `controller.decide` accounts for 99.8 % of `answer()`. Of that, `fcabr/batch_search.py` (`values` → `_advance` → `_request` / `_transfer`, pure Python) takes about 84 %; the torch forecaster and the rest take about 16 %. The decision service glue (MeasuredSession bookkeeping, JSON, socket, warm-up) is under 0.1 ms.
- `batch_search.py` belongs to the frozen fcabr tree (R19n 4c6f982e, R15 b92fedba, R20b 2b414315). Making it faster means changing frozen code, which this task forbids, so the compute itself was not touched.
- Python garbage collection is not the cause: under 2 ms total across 840 decisions, max 0.7 ms per decision. `gc.freeze()` plus GC disabled during a decision gave the same p99 within noise, with identical replies.

## 2. Intrinsic compute (idle machine, 840 decisions per arm, synthetic closed-loop sessions)
| arm | p50 ms | p90 ms | p99 ms |
|---|---|---|---|
| ml (R19n) | 21.8 | 28.1 | 39.9 |
| r20 (r20b_5) | 22.0 | 28.9 | 40.7 |
| r15 | 21.6 | 29.6 | 38.6 |

So about 10 ms of the browser p99 (about 50 ms) comes from CPU contention on the runner (Chromium, mahimahi, the other lanes).

## 3. Harness-level change tried: decision service priority (`RD14_DECIDER_NICE=-10`, inherited by `puffer_adapter`) + one torch inter-op thread
Browser, R19 windows 0 and 1, 8 arms, 2 lanes, back to back on an otherwise idle machine:
| arm | nice 0: p50 / p99 / max ms | nice -10: p50 / p99 / max ms |
|---|---|---|
| ml | 23.9 / 47.0 / 48.5 | 20.8 / 49.8 / 65.8 |
| r20 | 23.3 / 53.6 / 65.0 | 24.0 / 58.7 / 64.3 |
| r15 | 23.1 / 44.2 / 44.4 | 21.7 / 48.4 / 51.9 |
| fugu | 6.0 / 76.9 / 86.7 | 6.0 / 66.7 / 100.4 |
| robustmpc | 2.2 / 23.6 / 29.9 | 2.4 / 22.0 / 31.7 |
| pensieve | 0.6 / 0.8 / 0.8 | 0.6 / 1.1 / 1.4 |
No measurable effect: with about 117 decisions per arm and run, the p99 is the top one or two values. The setting is kept as opt-in only (off by default) and changes no decision. Every arm's decisions are identical with and without it, because it does not touch any input or code path.

## 4. Options that need a coordinator decision (not done)
- **3 lanes per worker instead of 4:** less contention, so the p99 should move toward the idle 39-41 ms. Costs 25 % worker throughput. Changes no decision.
- **Pin each lane (its decider and its Chromium) to one core:** removes cross-lane interference, but confines Chromium's processes to one core and could change playback timing for every arm. Not recommended without a test.
- **Read S5 at the R19n level:** R19n, the frozen arm, itself sits at p99 47-51 ms in the browser (pilot 2: 50.89).

## 5. THE FIX: compiled, bit-identical batch-search transfer kernel (`realdash14/fcabr_accel.py`, `RD14_FCABR_ACCEL=1`, default in r20_run.sh / r20p2_run.sh)
- What it is: `fcabr.batch_search._transfer` (about 40 % of a decision) reimplemented element by element with the same IEEE double operations in the same order. It is compiled by numba (nopython, `fastmath=False`, `error_model='numpy'`) and installed in the decision service process for EVERY ML arm (R19n, R20b, R15 share the batch search). The frozen fcabr files are unchanged and still verified; only the module attribute is replaced at run time. `install()` refuses unless the kernel matches the original on a check batch. Every row records it (`arms[slot].warmup.fcabr_accel`: module sha256, numba version). Worker setup: `sh pipeline/realdash14/r20_accel_setup.sh`.
- Identity proofs (all 0 differences):
  - `realdash14/tests/test_fcabr_accel.py`: 800 random and adversarial batches, 155,056 elements, outputs bitwise equal (tick boundaries, exact capacity sums, integer start ticks, near-zero capacities through many chunks and the wrap, MAX_DOWNLOAD_S caps, zero sizes).
  - Exact-input replay of the pilot 2 browser sessions (inputs logged as sent; `pipeline/r20/pilot/exact_replay.py`), with and without the kernel: ml 559 sessions / 31,732 decisions, r20 560 / 31,820, r15 40 / 2,332. Every rung equals the rung the browser decider answered: 0 mismatches.
  - R19 browser histories (2,410 sessions, 143,097 decisions per arm) with the kernel vs without: ml rungs 0 differ; r20b rungs 0 differ and blend factors a 0 differ.
  - Synthetic closed-loop sessions (r20): reply sequence sha identical (3809aa3d…).
- Latency, offline: exact pilot 2 states, p50 / p99 ms, without -> with the kernel: ml 17.1 / 39.9 -> 9.5 / 23.6; r20 16.3 / 39.1 -> 9.0 / 22.8; r15 15.3 / 40.0 -> 8.9 / 23.6.
- **Latency, browser** (R19 windows 0 and 1, 8 arms, 2 lanes, back to back on an idle machine, decider-side decide_ms, the S5 quantity):

| arm | before: p50 / p99 / max ms | after (kernel): p50 / p99 / max ms |
|---|---|---|
| r20 | 23.3 / 53.6 / 65.0 | 14.4 / 30.9 / 31.5 |
| ml | 23.9 / 47.0 / 48.5 | 14.9 / 36.5 / 38.3 |
| r15 | 23.1 / 44.2 / 44.4 | 14.3 / 42.4 / 49.4 |
| fugu (not an fcabr arm) | 6.0 / 76.9 / 86.7 | 5.0 / 58.1 / 72.6 |
| robustmpc | 2.2 / 23.6 / 29.9 | 2.1 / 19.8 / 28.8 |
| pensieve | 0.6 / 0.8 / 0.8 | 0.6 / 1.0 / 1.2 |
  About 117 decisions per arm and run, so each browser p99 is roughly the top two values. The offline numbers on about 32,000 logged states per arm are the stable estimate.

## 6. Numerical environment (freeze review R7)
The kernel was first built with numba 0.61.2. Installing that version made pip downgrade numpy to 2.2.6, while runner_setup.sh and R19 use numpy 2.5.3. The kit now pins numba 0.68.1 with llvmlite 0.50.0 on numpy 2.5.3 (`pipeline/realdash14/r20_accel_setup.sh`, which checks the versions and fails on a failed identity test). `r20_run.sh` refuses unless numpy is 2.5.3 and numba is 0.68.1. Every row records numpy and numba in `env_hardware`. Under numba 0.68.1 / numpy 2.5.3: `test_fcabr_accel.py` gives FCABR_ACCEL_IDENTITY_OK (155,056 elements bitwise equal). The exact-input replays were re-run in this environment; see SELFCHECK.md for the freeze-candidate-3 re-run.
