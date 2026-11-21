# Pre-registration: P2 - Zero-compute distributional, tail, and cloud-egress rescoring

Dated 2026-07-23. Written and committed BEFORE any scoring is run, per OPUS_MAX_PLAN Section 0.3 rule 3 and Section 2 P2. This file fixes the scope, the metrics, and the honesty gate in advance. No metric, controller, scenario, seed, or session may be selected or dropped after results are seen.

## 0. Item and intent

OPUS_MAX_PLAN item P2 (systems-1, LOW cost, zero new experiments). Post-hoc analyses over the frozen per-tick session JSONs that have only ever been summarised by their means:
- (a) tail / distributional tables: P10 QoE, worst-session QoE, stall-second distribution, switching statistics, for every controller;
- (b) cloud-egress economics: per-session delivered GB, segment counts, QoE-per-egress-GB, for every controller;
- (c) mu*_browser crossover (shared with P1(c)): computed once, saved to `_work/fcabr/analysis/results/mu_star.json`.

This is a characterisation, not a hypothesis test. The honesty gate is FULL-TABLE PUBLICATION of every controller whatever the numbers say (plan P2 GATE). There is no pass/fail, so there is nothing to shop for; the discipline is that the scope below is frozen now.

## 1. Controllers (ALL, no exclusions)

Six controllers, exactly as they exist in the frozen evidence:
1. `fcabr`
2. `pensieve_trained`
3. `advanced_full`
4. `bola_enhanced`
5. `ewma_throughput`
6. `robust_mpc`

### 1.1 Provenance split (declared up front, load-bearing)

The frozen evidence is NOT one harness. Verified by inventory before scoring:
- BROWSER cohort (real HLS client, `_work/fcabr/browser/calib2/campaign_results/`, schema v4): `fcabr`, `pensieve_trained`, `advanced_full`. 41 sessions each = 10 scenarios x seeds {8,13,37,71,91} (office_wifi_easy carries one extra seed-8 session; kept, present for all three controllers).
- ISOLATED cohort (isolated Docker sim testbed, `backend/heldout_isolated/` + `backend/heldout_isolated_ext/`, schema v4): `advanced_full`, `bola_enhanced`, `ewma_throughput`, `robust_mpc`. 80 sessions each = 10 scenarios x seeds {8,29,47,61}+{13,37,71,91}.

`fcabr` and `pensieve_trained` exist ONLY in the browser cohort; the three classics exist ONLY in the isolated cohort; `advanced_full` exists in BOTH and is the bridge controller. Therefore tables are published PER COHORT. Cross-cohort reading is done ONLY through `advanced_full`, never by placing a browser controller and an isolated controller in the same comparison cell. Declaring this now so the split cannot be read as post-hoc convenience.

## 2. Sessions and seeds (ALL, no exclusions)

Every `*.json` in the three frozen folders whose `metadata.algo`, `metadata.profile` and `results` are present is included. `.fcabr_dec.json` decision sidecars are NOT session results and are excluded (they carry no `results` playback array). Seed discipline is respected automatically: these are all held-out {8,29,47,61} or reserved-browser {13,37,71,91} seeds (plus, in the browser cohort, the single extra office_wifi_easy seed-8); none are training seeds {7,42,123,999}. No session is dropped for being an outlier, a stall, or a loss.

## 3. Metrics (fixed now)

### 3.1 QoE (per session, so distributions exist)
Linear QoE of Yin (2015) / Mao-Pensieve (2017), computed by replicating the committed scorer `scripts/score_linear_qoe.py` `linear_qoe()` EXACTLY per session:

    QoE(mu) = mean_n q(R_n) - mu * (stall_seconds / N) - mean_n |q(R_n) - q(R_{n-1})|

with q(R_n) = target_bitrate_n / 1000 (chosen-rung utility, Mb/s; the committed scorer's `target_bitrate or bitrate` convention), N = number of ticks, stall_seconds = `summary.stall_seconds`.
- Primary weight mu = R_max = 16 (plan primary).
- Sensitivity weight mu = 4.3 (Pensieve) reported alongside.

Reported per controller per cohort: mean, median, P10 (10th percentile, the risk-averse lens), worst-session (min). P10 and worst are the tail headline.

### 3.2 Stall distribution (per session)
`summary.stall_seconds` (verified identical to `summary.total_stall_duration_s`). Reported: mean, median, P90, max, and fraction of sessions with stall > 1 s. Stall-event count from `summary.total_stalls`.

### 3.3 Switching (per session)
`summary.switches` (verified identical to `summary.total_switches` and `summary.bitrate_switch_count`). Reported: mean, median, P90, max.

### 3.4 Egress (per session) - primary metric fixed now
Delivered-bitrate integral:

    egress_GB = mean_delivered_bitrate [kbps] * duration_sec / 8 / 1e6

using `summary.mean_delivered_bitrate` (verified equal to the per-tick mean of `delivered_bitrate`, which is verified equal to `bitrate` and `deliveredBitrate` in every tick of every controller sampled) and `summary.duration_sec` (= 120 for every session). Since duration is identical, egress_GB is exactly proportional to delivered bitrate, so the egress ranking equals the delivered-bitrate ranking; this is a transparent proxy, stated as such.

QoE-per-egress-GB = QoE(mu=16) / egress_GB, per session, reported as controller mean and median.

Delivered vs targeted: `target_bitrate` (chosen rung, drives QoE utility) and `delivered_bitrate` (bytes on the wire, drives egress) are DISTINCT fields with a systematic gap (`target_delivered_gap_kbps`). QoE credits target; egress bills delivered. Both reported.

### 3.5 Segment count (per session) - reported with caveat
`n_seg_rendered` = count of distinct `lastFragmentDebug.sn` over the session (distinct video segments appended to the media element). Reported as a 1 Hz-sampled measure and explicitly caveated (see Section 4).

### 3.6 mu*_browser (shared with P1(c))
Over the BROWSER cohort, the pooled mean QoE(mu) of `fcabr` and `pensieve_trained` is computed on a mu grid; mu*_browser = the smallest mu at which mean fcabr QoE >= mean pensieve_trained QoE. Also reported per-scenario. Saved to `_work/fcabr/analysis/results/mu_star.json`. If P1 has already written that file, it is reused unchanged and NOT recomputed.

## 4. Field-semantics validation done BEFORE scoring (the judge-flagged bottleneck)

Verified on samples spanning all six controllers and both sources, all schema_version 4:
- VERIFIED, TRUSTED: per tick `bitrate == delivered_bitrate == deliveredBitrate`; `summary.mean_delivered_bitrate == summary.mean_bitrate ==` per-tick mean of delivered; `target_bitrate == targetBitrate`; `stall_seconds == total_stall_duration_s`; `switches == total_switches == bitrate_switch_count`; `duration_sec == samples == 120`. These fields drive the tables.
- NOT TRUSTED for absolute egress: summing `lastLoaderDebug.totalBytes` over distinct loader URLs. Reason found before scoring: 1 Hz sampling misses segments during fast downloads (undercount) while distinct-URL summing double-counts segments re-requested at a different quality level and counts abandoned in-flight loads (overcount); observed distinct-loader-URL count exceeded distinct-rendered-segment count by up to 55% (42 vs 27 in one advanced_full session) and the real-bytes / integral ratio swung 0.75 to 2.18 across controllers. Per the plan KILL clause, the loader-bytes field is therefore reported ONLY as a data-limitation note and is NOT used in the egress table. Egress is restricted to the verified delivered-bitrate integral (Section 3.4).
- CAVEATED: `n_seg_rendered` (distinct `lastFragmentDebug.sn`) is a 1 Hz-sampled count of rendered segments; it can miss a segment that appeared and was superseded between two 1 s samples, so it is a near-lower-bound, reported for context, not used as an egress denominator.

## 5. Honesty gate (from plan P2)

Not pass/fail. The gate is: every controller in each cohort appears in every table, every session contributes, no metric is chosen after seeing results, and the provenance split is disclosed rather than hidden. Negative or unflattering FC-ABR numbers (e.g. if it does NOT win the tail lens, or its egress saving is smaller than the ~15% headline) are published as-is. FC-ABR is stall-optimal by construction, so it is expected to look good on the risk-averse (tail / worst-case) and egress lenses and worse on mean QoE; whatever the tables actually show is what is reported.

## 6. Deliverables

- Scripts: `_work/fcabr/analysis/p2_tail_egress.py` (+ mu* computation).
- Result JSONs: `_work/fcabr/analysis/results/p2_tail_egress.json`, `_work/fcabr/analysis/results/mu_star.json`.
- Report: `_work/fcabr/analysis/p2_distributional_egress.md` with all tail tables and egress tables (every controller, per cohort) and the field-semantics limitation note.
