# FC-ABR research loop: pre-registration (frozen)

Written 2026-10-09, before any controller has been run on the test data. Once this file is committed, it never
changes. `PREREG.lock` holds the sha256 of this file, of `SPLITS.json`, `common.py` and `sealed_eval.py`, and
`sealed_eval.py` refuses to run if any of them differs. The commit that introduces this file is recorded as
the first line of `LEDGER.jsonl`.

## 0. Why the test set is not eb0711a

The master prompt names commit `eb0711a` (10 GPS scenarios and a 183-window pool, 75 recordings) as the test
suite. That suite has already been seen. Every controller was scored on it on 2026-10-03
(`abr_v2/evidence/gps_scenarios/report.md`, commit `4be1739`), and its recordings appear in 56 later real10
development and test runs (v1 to v4). On 2026-10-09 FalcoN chose a fresh test set on the decision card. So
eb0711a becomes **dev**, and the test is built from recordings this project has never acquired or scored.

## 1. Splits (`SPLITS.json`, recording level)

* **train**: the 95 training recordings of the real10 split (`abr_v2/evidence/real10/scenarios.json`, split
  `train`). These are the only recordings an ML candidate may be trained on. Forecasters trained on any dev
  recording are not admissible, which rules out the v4 cross-fitted `xf*` models.
* **dev**: 1015 windows. They come from the v4 development pool (v1 validation, v2 external, v1 test, Irish 4G)
  and the eb0711a pool. Six eb0711a recordings that are real10 train recordings stay in train. The Irish 5G
  pieces carry content digests: at the first raw-data load, any dev window whose digest is a train digest is
  excluded from dev (`dev_eval.dev_windows`). That exclusion is decided here, before any result.
* **test**: the Lumos5G Verizon 4G and 5G throughput traces (Narayanan et al., SIGCOMM 2021 artifact,
  `github.com/SIGCOMM21-5G/artifact` at commit `35aaf2857550c7f4c736fe9b01e894253a777e4e`, folder
  `Video-Streaming/Network-Traces/Lumous5G`). That is 296 traces at 1 s resolution, giving 660 non-overlapping
  240 s windows from 272 recordings. No model or report of this project has ever used them (until now,
  `datasets/real_traces/DATASETS.md` listed Lumos5G as "not acquired"). The traces carry no GPS, so GPS can
  never be a test-time input (see section 5). The SHA-256 of the sorted test window list is
  `66ad394266ccb9fc0fd62c17bb6f9f02652d7645e8a48dcb6619932fda5e0a01`.
* **Reserve**: the Malaysian set (Mendeley 8vvn3k3hmz) stays untouched. It is not dev and not test. If the look
  budget runs out, it is the start of a new test set.

## 2. Scenarios (bandwidth only, fixed before any controller runs)

Each 240 s window gets eb0711a's difficulty index: the mean percentile rank over the pool of four numbers,
namely the share of seconds below 0.2 Mb/s, healthy-link collapses per minute (from at least 2 Mb/s to under
0.5 Mb/s within 4 s), the coefficient of variation, and minus the log of the median Mb/s. The 10 scenarios are
difficulty-percentile bands: 2 easy, 3 medium and 5 hard, with the hard ones in the upper tail.

| scenario | level | percentile band | test windows |
|---|---|---|---|
| L1, L2 | easy | 0 to 10, 10 to 20 | 66, 67 |
| L3, L4, L5 | medium | 20 to 40, 40 to 60, 60 to 75 | 131, 132, 99 |
| L6 to L10 | hard | 75 to 80, 80 to 85, 85 to 90, 90 to 95, 95 to 100 | 33 each |

The pool is all 660 windows. Dev uses the same rule over the dev windows.

## 3. Metric (unchanged)

Faithful linear QoE (`abr.eval.metrics.faithful_qoe`), with the startup wait priced as rebuffering. The terms
are a bitrate utility of the mean Mb/s, a rebuffer penalty of mu = 16 per second, and a smoothness penalty of
1 x the mean absolute Mb/s change. The ladder is 0.2 to 16 Mb/s, segments are 4.004 s, the buffer cap is 15 s
and playback is real-time. None of these are ever re-tuned.

## 4. Baselines and the best baseline

The baselines are dash.js ThroughputRule, BOLA, dash.js DYNAMIC, BBA-0, hls.js, FESTIVE, RobustMPC, MPC (Yin et
al., without the robust discount), Pensieve v12 and Pensieve ctrl13 (`common.BASELINES`).

Tuning budget:
* Each tunable baseline has a pre-registered dev grid (`common.BASELINE_GRIDS`). The defaults are the
  published values of every earlier study.
* Before each test look, each baseline is set to its grid point with the best dev pool mean QoE, and those
  values are frozen in the candidate file.
* The ML candidate is likewise chosen on dev. Neither side ever sees a test number before the look.
* The Pensieve checkpoints are fixed. Their training budget already exceeds the ML forecasters'.

**Best baseline**: the single baseline with the highest mean QoE over the whole evaluated pool (dev pool for
the dev gate, test pool for a look), computed inside `common.gate`. It is never chosen per scenario. Taking
the strongest one on the evaluated set itself is the stricter choice.

## 5. Information parity

The ML controller may use only the inputs the baselines can also observe: past throughput, buffer, the last
rung and segment sizes. If a candidate ever uses GPS or location, a GPS-aware baseline (a location-conditioned
harmonic-mean predictor feeding MPC) must be added before its look. Lumos5G has no GPS, so such a candidate
cannot be looked at on this test set at all.

## 6. Seeds

Every candidate declares exactly N_SEEDS = 5 seeds before it is evaluated. These are 5 independently trained
forecaster sets (training seeds declared in the candidate file). The ML QoE of a window is the mean over the 5
seeds' controllers. No seed is ever dropped or selected.

## 7. Win criterion (`common.gate`)

Both of the following must hold for the 5 seeds' mean:

1. **Pool**: the mean QoE difference (ML minus best baseline) is above 0, with a one-sided p < alpha. The test
   is a recording-clustered paired bootstrap (10,000 resamples of recordings, p = (1 + #{boot mean <= 0}) /
   10,001).
2. **Each of the 10 scenarios**: ML beats the best baseline, with a one-sided clustered bootstrap p,
   Benjamini-Hochberg adjusted across the 10 scenarios, below alpha.
   * **Non-inferiority instead** is allowed only for a scenario that has fewer than 20 windows, or where the
     best baseline's mean QoE is already at least 98% of the top-rung bound (16). There, the
     scenario passes if the mean difference is above minus 2% of |best baseline mean| (one-sided clustered
     bootstrap, BH across the scenarios that qualify, p < alpha).
   * Every other scenario needs a significant win.

alpha is 0.01 on dev (the dev gate) and alpha_look = 0.05 / K_MAX = 0.0125 on the test.

## 8. Test looks

At most K_MAX = 4 looks over the whole project (Bonferroni, alpha_look = 0.0125). A look happens only when
the candidate:
* passes the full criterion on dev at alpha 0.01, and
* beats the previous best candidate on dev (one-sided clustered bootstrap, p < 0.01).

Each look is logged in `TEST_LOOKS.jsonl` (append-only), committed and pushed BEFORE `sealed_eval.py run`.
`sealed_eval.py` is the only code that reads test windows, and it prints only the gate output. A failed look
records only that output. The next hypothesis comes from dev diagnosis alone. On a pass, `sealed_eval.py
confirm` re-runs the same look with a different bootstrap seed. That is not a new look and spends no alpha.

## 9. Stop conditions

* **Success**: a passed look, then confirmation and FINAL_REPORT.md.
* **Look budget exhausted**: 4 looks without a pass.
* **Time cap**: 21 days from 2026-10-09 (to 2026-10-30). The work runs on CPU, so there is no GPU-hour cap.
* **Futility**: 8 consecutive iterations without a dev improvement in pool QoE (the vs-previous test above),
  or every hypothesis in the queue refuted on dev.

On any stop other than success, `pipeline/FINAL_REPORT.md` is written as an honest negative or partial result.

## 10. Prohibitions (from the master prompt)

* No reading, plotting or debugging of test windows outside `sealed_eval.py`.
  `build_splits.py` read only the test bandwidth to fix the scenarios above, once, and printed counts.
* No edits to the metric, scenarios, pool, splits, baseline grids or this file.
* No dropping windows, recordings or seeds after seeing results.
* No baseline tuned worse than its dev-best grid point, and no ML input the baselines cannot use.
* No "just to see" looks.
