# v11 feasibility: does more real data open headroom against Pensieve?

Prepared 2026-10-03, before any v11 training. Only training and validation recordings were read;
the 18 held-out recordings (43 windows) were not touched. Data provenance:
`../datasets/real_traces/DATASETS.md`. Numbers: `evidence/data_v11/`.

## The target

On the frozen held-out suite (corrected metric, mu = 16) Pensieve scores 6.278, v8 5.697 and
v10 5.659; the clairvoyant certified beam reaches 7.605. A +10% win over Pensieve means 6.91,
which needs about 47% of the clairvoyant gap above Pensieve to be won by a causal controller.
v8's deficit is concentrated in rebuffering (164 s against Pensieve's 74 s), and one Norway
metro window costs about 0.49 of the mean.

## What the new data contains (`regimes.json`)

| group | rec. | windows | h | median Mb/s | s < 200 kb/s | s >= 16 Mb/s | 4 s blocks < 200 kb/s | segment collapses /h |
|---|---|---|---|---|---|---|---|---|
| eval (unchanged) | 18 | 43 | 2.9 | 3.71 | 4.9% | 40.2% | 2.9% | 1.4 |
| original train | 25 | 90 | 6.0 | 1.46 | 21.6% | 25.1% | 20.8% | 0.2 |
| NEW Norway train | 58 | 213 | 14.2 | 0.98 | 13.2% | 0.0% | 10.9% | 0.0 |
| NEW 5G train | 18 | 117 | 7.8 | 14.78 | 7.4% | 47.8% | 1.2% | 0.4 |
| expanded train | 101 | 420 | 28.0 | 1.45 | 13.4% | 18.7% | 10.3% | 0.1 |

(A segment collapse is a 4 s block below 200 kb/s right after two blocks at or above 2 Mb/s:
a healthy link dying within one segment, the event that cost us the stall gap.)

* **Deep fade and below-lowest-rung time.** New Norway training adds 1.5 h of 4 s blocks below the lowest
  rung (the original training data had 1.25 h), and 14 more logs (train and val) of the very
  metro route whose tunnel produces our worst held-out window.
* **High-rate collapse.** The new data adds very little of it: about 3 segment collapses from 5G
  and none from Norway, against about 1 before. The 5G per-second record is dense with one-
  and two-second dips to zero (88% of its below-rung runs last 2 s or less). Averaged over a
  4 s segment these mostly vanish.

## Is a fade predictable, and does more data help? (`feasibility*.json`)

Same event, features, logistic model and grouped-by-recording CV as the v10 study. The test
decisions are always the 30 ORIGINAL train/val recordings, under identical folds; only the
data the predictor is fit on changes. AUC is for an onset within K segments.

| label, subset, horizon | fit on original | + new Norway | + 5G | + all | throughput level alone |
|---|---|---|---|---|---|
| per-second, healthy link, K=3 | 0.614 | 0.728 | 0.585 | 0.601 | 0.728 |
| per-second, healthy link, K=5 | 0.561 | 0.694 | 0.544 | 0.573 | 0.714 |
| 4 s block, healthy link, K=3 (9 events) | 0.699 | 0.846 | 0.966 | **0.966** [0.93, 0.98] | 0.855 [0.66, 0.94] |
| 4 s block, healthy link, K=5 (16 events) | 0.351 | 0.820 | 0.845 | 0.896 [0.78, 0.97] | 0.859 [0.75, 0.94] |
| per-second, all decisions, K=3 | 0.786 | 0.805 | 0.456 | 0.560 | 0.805 |
| 4 s block, all decisions, K=3 | 0.843 | 0.862 | 0.841 | 0.863 | 0.862 |

Brackets: 95% CI, bootstrap clustered by recording.

1. **The v10 finding reproduces.** With the original data, a per-second fade from a healthy link
   scores 0.56 to 0.61, below the throughput level alone (0.71 to 0.73).
2. **More data cures overfitting; it does not reveal a precursor at per-second scale.** Adding the
   Norway logs brings the full feature set UP TO the level-alone score (0.728 = 0.728), never
   above it. On all decisions the best pool only matches the level-alone AUC. Throughput-only
   recordings carry no warning beyond "the link is already low".
3. **Mixing 5G naively is harmful at per-second scale** (0.46 to 0.60). Its sub-segment blips are a
   different event with a 37% to 53% base rate, and they swamp the label. Any v11 must train
   the stall/fade signal on segment-scale outcomes. The simulator already downloads whole
   segments, so the rollouts themselves are fine.
4. **The one positive sign** is at segment scale, on healthy links, 12 s ahead. With all the data
   the predictor beats level alone (0.966 vs 0.855; paired gain CI [0.03, 0.29]; bootstrap
   P(gain <= 0) = 0.003). It would flag 2.5% of healthy decisions to catch half of these
   collapses, against 13.8% for level alone (`feasibility_alarm_cost.json`): about 5× cheaper
   hedging. **But it rests on 9 events from 3 recordings**, and 20 s ahead (K=5, 16 events) the
   gain is not significant (CI [-0.09, 0.14]). Treat it as a lead, not a result.

## Honest read

* **Plausible headroom to beat Pensieve on real held-out: low to moderate. For +10%: low.**
  Most of the new data repeats the regime we already lose in (slow 3G decline, tunnel fades)
  without adding causal foresight beyond the level. More of it should make the controller's
  hedging better calibrated. It also helps that Pensieve's own win came from learning to hedge,
  so more data narrows a learning gap rather than an information gap. That argues for
  closing toward a tie, not for a 10% margin.
* **What could move it:** the segment-scale healthy-collapse signal (point 4). It is the exact event
  class behind the stall gap, and it is the only measurement here where more data bought
  something level alone does not have. Whether it survives more events is unknown. Lumos5G
  (user-only download) and more 4G recordings with real collapses would test it.
* **Fairness constraint:** under the hard rules, Pensieve and Comyco must be retrained on the same
  expanded split (`ABR_REAL_SPLIT=expanded BASELINE_CONTROLLER_SPLIT=1`). Pensieve may gain as
  much as we do.
* **Eval-set limit:** the held-out suite has about 4 segment collapses in total. Even a perfect
  predictor moves the mean through few episodes, and significance must come from consistent
  per-episode wins (v8 won 26/43).

## Staged and verified for an instant launch

* Split: `ABR_REAL_SPLIT=expanded` makes `scripts_train_v7.py`, `scripts_train_v10.py` and
  `scripts_retrain_baselines.py` train on 160 synthetic + 420 real windows (was 160 + 90) and
  validate on synthetic + 77 real (was + 16). The default is unchanged.
* Guards: `tests/unit/test_real_split_v11.py` pins the 43 eval windows to
  `evidence/data_v11/eval_manifest.json` and asserts zero recording and content overlap. The
  DAgger end-to-end smoke test passes with the switch on. Full unit suite: 136 passed.
* Cost estimate: data collection and on-policy rounds scale with the trace count (×2.3), so a
  v8-style DAgger chain (H=10, 4 rounds, about 2 h before) becomes about 5 h. The two
  baseline retrains add about 2.3× their previous time.
* Still to commit BEFORE any held-out scoring: a V11_SELECTION_RULE.md (method, seeds,
  validation-only adoption threshold over v8), as for v7 to v10.

v8 and v10 verdicts and evidence are untouched.
