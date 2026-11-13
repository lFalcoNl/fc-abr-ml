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
