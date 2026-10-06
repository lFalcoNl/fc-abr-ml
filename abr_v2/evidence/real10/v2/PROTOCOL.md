# RC-ABR v2 protocol (written before any v2 controller ran on real data)

## Data roles

| data | used for |
|---|---|
| TRAIN windows of the 10 v1 scenarios | the v1 forecaster (unchanged, rc_s0.pt) and the v2 allocation search |
| VALIDATION windows of the 10 v1 scenarios | the CRC certificate and every development comparison |
| scenarios v1 did not choose (pool.json) | **primary v2 test**, scored once; all their recordings are unseen by the forecaster, the allocation and the calibration |
| v1 TEST windows | secondary v2 test; these were already scored once for v1 and their results are known, so they are reported only as secondary |

## Fixed before development

* The forecaster is the locked v1 rc_s0.pt (seeds 1 and 2 are robustness rows). v2 changes only how
  the stall budget is spent.
* Competitors: the same 7 real-world algorithms with the same parameters (../BASELINES.md).
* Primary metric: faithful linear QoE, mu = 16, startup priced. Every other metric (../../src/abr/eval/
  extra_metrics.py, METRIC_TABLE and BENCH_TABLE) is secondary.
* Stall budget: alpha = 0.03, as in v1.
* The extended metrics were added after the v1 test. On the v1 test windows they are reported by a
  replay that must reproduce v1's committed QoE exactly; they describe the v1 result and select nothing.

## Selection rule for the v2 lock (applied on validation only)

The locked v2 is the development variant with the highest pooled validation QoE among those that:
1. have a feasible CRC certificate at alpha;
2. keep every per-cell and global stream bound on the validation stream.

The v2 lock also names its ablations:
* allocation off (uniform levels, certified the same way);
* cells off (one level);
* v1 as locked;
* forecaster seeds 1 and 2.

It is committed with sha256 digests before the test runs. The test is scored once; the script refuses a
second run. Every outcome is reported, including a loss to v1 or to a competitor.
