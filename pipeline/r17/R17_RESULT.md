# R17 result: stopped at Step 0. The targeted stall excess does not reproduce.

Date: 2026-11-06 (UTC). Pre-registration: pipeline/r17/R17_PREREG.md (9d5265d0 + Amendments 1–2 and the DECISIONS lines 19:12Z–19:37Z).

## Bottom line
R17 was built to fix R15's browser stall excess vs ThroughputRule (Thr), which R16 had localized to about 10 hard windows. Its registered Step 0 replayed R15 and Thr 5 times on those windows, interleaved and blind. The excess does **not** reproduce:

- The pooled R15−Thr rebuffer difference is +0.0099 (R15 still slightly worse on average).
- The 20th percentile of the recording-clustered bootstrap is −0.0026, below 0.
- It is not borderline: SD_boot is 0.0136.

Per §2, R17 **stops**. No candidate was screened, no draw was run, and the Option A never-read months remain never-read.

Two independent computations agree exactly, per window and pooled:
- W1's registered script: claude/r17-kit 66af6293, realdash14/results/r17/step0/
- R16-V2's own code: claude/r16-v2 7fd30833

Inputs: 100/100 sessions (10 windows × 2 arms × 5 replays), 0 failures, 9 recording clusters, B 4000, seed 17.

Per window, R15−Thr as the mean of 5 replays:

| Window (rp13 id) | 4704 | 3153 | 3864 | 4563 | 1826 | 5105 | 523 | 3208 | 4351 | 2998 |
|---|---|---|---|---|---|---|---|---|---|---|
| Δ rebuffer | +0.0855 | +0.0107 | +0.0596 | −0.0740 | +0.0059 | +0.0081 | −0.0193 | −0.0300 | +0.0064 | +0.0464 |

## What it means
- The R16 diagnosis put 84% of R15's excess in 10 windows, using a single browser replay per window. Replayed five times with the arms interleaved, the excess is unstable: 4 of 10 windows reverse sign. Much of the concentrated excess was replay noise, not a fixed ML-specific failure.
- This is consistent with R16's other findings: R15 beats Thr on burned strict-slow windows (z −2.91, n = 416), and its fresh reserve_fresh look was a tie (z 0.33, n = 297). R15's real browser stall gap vs Thr is small, so a powered look matters more than a stall fix.
- F1/F2 (the buffer-floor variants) were never screened. Their simulator kill check was cancelled to save the shared usage limit. They remain registered but untested.

## Operations and hygiene (all disclosed in DECISIONS)
- **Fresh workers.** 45 fresh workers were built from claude/r17-kit, without sealed paths. windows4_test was removed from the tree; it was never on disk.
- **Setup and data files.** Setup network resets were fixed with a shallow, retried media fetch. Large inputs were materialized via git cat-file into /home/user/r17data, sha-pinned. A safety-classifier refusal on worker 19 was not retried.
- **Usage limit.** The account's 5-hour usage limit paused sessions from about 20:00Z to 20:20Z.
- **Blindness.** No outcome other than Step 0 was produced. Step 0 was read only after all 5 replays were pushed.
