# Pre-registration 3

Written 2026-10-13, approved by the project owner (FalcoN) on 2026-10-14 as written. No Puffer measurement
had been read: only the bucket's file names and sizes and the CSV column headers, to write the rules below.
Hashed into `PREREG3.lock` with its code before any Puffer data is downloaded.

## 0. Why

PREREG and PREREG2 are closed (`FINAL_REPORT.md`). The owner asks for a claim on many metrics at once:
the ML must **significantly beat the best baseline on every metric**, with startup delay the only exception
(must not be worse, because in this simulator every controller starts at the lowest rung, so no controller
can win it). The Lumos5G test showed the forecasters were trained on a different network domain (mobile)
than the test (fast links). This round therefore trains, develops and tests within one domain, Puffer, on
disjoint dates.

## 1. Data: Stanford Puffer public data release

Source: `https://storage.googleapis.com/puffer-data-release/<day>/`, files `video_sent_<day>.csv` and
`video_acked_<day>.csv` (gzip CSV). Days are named `YYYY-MM-DDT11_YYYY-MM-(DD+1)T11`.

| split | days (11:00 UTC to 11:00 UTC) | use |
|---|---|---|
| train | 2022-01-01 to 2022-01-14 (14 days) | forecaster training only, together with the 95 real10 train recordings |
| dev | 2022-03-01 to 2022-03-07 (7 days) | all development, baseline tuning, the dev gate |
| test | 2022-06-01 to 2022-06-07 (7 days) | the single confirmatory run, read only by the sealed runner |

A session (Puffer `session_id`) is one recording and the bootstrap cluster. Splits are disjoint by date,
so no session crosses splits.

### 1.1 Trace rule (fixed now, applied identically to every split)

For each chunk of a session: send time from `video_sent`, ack time from `video_acked` (joined on
`session_id`, `index`, `video_ts`), `size` in bytes, `rtt` in microseconds.
* Chunk throughput = 8 x size / (ack time minus send time), in kbit/s; chunks with a non-positive duration
  or no ack are dropped.
* Per-second capacity series: each second covered by a chunk transfer takes that chunk's throughput (the
  mean if several overlap); a second with no transfer in progress (the player was idle, buffer full) takes
  the `delivery_rate` (bytes/s, x 8 / 1000) of the most recent chunk sent before it. RTT per second likewise
  from the covering or most recent chunk's `rtt`.
* A session is split wherever no chunk is sent for more than 10 s. Each piece is cut into non-overlapping
  240 s windows from its start; a remainder shorter than 240 s is dropped.
* Sampling: windows are ordered by sha256 of `session_id + "#" + window index`; dev keeps the first 1500,
  test the first 1000, train keeps all.

### 1.2 Scenarios

`common.assign_scenarios` (the bandwidth-only difficulty bands of PREREG section 2), computed separately on
the dev windows and on the test windows from capacity alone, before any controller runs on them. Scenario
results are secondary (section 3).

## 2. The 14 metrics (5-seed mean per window; "better" direction in brackets)

Segment bitrate R in Mb/s, ladder 0.2 / 0.4 / 0.8 / 1.5 / 3 / 6 / 10 / 16 Mb/s, segment 4 s.

1. QoE linear [higher]: the PREREG metric (faithful linear, mu 16, startup priced), unchanged.
2. QoE log [higher]: same form with q(R) = ln(R / 0.2) and mu 2.66 (Pensieve's log QoE), startup priced.
3. QoE HD [higher]: same form with q(R) by rung = 1, 1, 2, 3, 12, 15, 20, 20 and mu 8 (Pensieve's HD
   reward mapped onto this ladder by rate), startup priced.
4. ITU-T P.1203 mode 0 MOS, O46 [higher]: as in Amendment 1.
5. Top-quality share [higher]: share of segments at 10 or 16 Mb/s.
6. Rebuffer time, s, excluding startup [lower].
7. Rebuffer ratio [lower]: rebuffer time / (rebuffer time + played time).
8. Stall count per session [lower].
9. Longest stall, s [lower].
10. Stalled-session share [lower]: 1 if the session has any stall, else 0.
11. Mean bitrate, Mb/s [higher].
12. Switch count per session [lower].
13. Mean switch size, Mb/s, |R(k) minus R(k-1)| averaged over switches (0 if none) [lower].
14. Startup delay, s [lower]: **non-inferiority only**, margin the larger of 10% of the best baseline's mean
    and 0.25 s.

## 3. Win criterion (dev gate and test)

* Best baseline: the single baseline with the highest pooled mean of metric 1 on that split (never chosen
  per metric). Baselines: the 10 of PREREG section 4, re-tuned on Puffer dev over their PREREG grids
  (Puffer is a new domain); the tuned parameters are frozen before any candidate is scored.
* For metrics 1 to 13: one-sided recording-clustered paired bootstrap (10,000 resamples) of ML minus best
  baseline in the metric's better direction; **significant win** if the mean difference is in the better
  direction and the BH-adjusted p (across the 13) is below alpha. Metric 14: non-inferior at alpha.
* **PASS = all 13 significant wins AND startup non-inferior**, pooled over all windows of the split.
* alpha: 0.05 for the single test run; 0.05 on dev for the dev gate, plus the candidate must beat the
  previous best candidate on metric 1 (p < 0.05) to be frozen.
* Secondary, reported whatever they show: every metric per scenario, all baselines, all seeds.

## 4. Procedure

1. `PREREG3.lock` hashes this file and its code: `puffer.py` (trace rule, splits), `metrics3.py` (the 14
   metrics), `p3.py` (tuning, scoring, the gate `gate3`), `sealed_eval3.py` (the single test run) and
   `test_p3.py` (their unit tests on synthetic data), plus the PREREG-locked `common.py`. Committed and
   pushed; only then are the train and dev days downloaded.
2. Development loop on Puffer train/dev only (the existing loop rules: hypothesis before each run, every
   result in `LEDGER.jsonl`, checkpoints pushed). The test days are not downloaded until step 3.
3. When a candidate passes the dev gate: freeze it, log the run, commit and push, then download the test
   days and run the sealed runner once. One test run; a confirm run with a new bootstrap seed beside it.
4. Time cap: 2026-10-30. If no candidate passes the dev gate by then, stop and report.

## 5. Prohibitions

As in PREREG section 10: no reading test data outside the sealed runner, no edits after approval, no
dropping windows or seeds, no claim from a secondary result, every number from committed code and files.
Puffer is fixed-broadband web video: a pass is a claim about that domain, in simulation.
