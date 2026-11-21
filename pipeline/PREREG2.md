# Pre-registration 2

Status: approved by the project owner (FalcoN) on 2026-10-13, with test data A (Lumos5G) and the primary
endpoint of section 3. Hashed into `PREREG2.lock` with the frozen candidate and the runner
(`sealed_eval2.py`), committed and pushed before the run is logged and before any test window is read.

## 0. Why a second pre-registration

The first pre-registration (`PREREG.md`, Amendment 1) let a candidate see the test only after it passed the
full gate on dev. After 20 dev iterations (`LEDGER.jsonl`: c1 to c14, the futility stop on 2026-10-12 and
the owner's override on 2026-10-13), the best candidate reaches a significant pooled QoE win over tuned BOLA
and passes all five Amendment 1 metrics on dev, but only 6 of 10 scenarios at alpha 0.01, and further dev
tuning has plateaued. Continuing to tune on the same dev set raises the risk of overfitting it. This
document therefore freezes the best candidate now and tests it **once** on data no model or report of this
project has read, under rules fixed before that data is read.

Everything below is decided before any test window is read. What was learned on dev (which scenarios fail
and why) is stated openly in section 6; it informs the choice of endpoints, and that is why the endpoints are
registered here, before the test.

## 1. Frozen candidate

* `pipeline/candidates/c9_ens67.json`: the controller settings of c2 (q_log_w 1, clean_z 2, low_sw_w 5,
  sw_w 2, on the v4 d18 recipe) with a 10-member forecaster ensemble per seed (DAgger rounds 5 and 6), all
  trained only on the 95 real10 train recordings. 5 seeds. Every checkpoint is pinned by sha256 in the
  candidate file; `sealed_eval.py` refuses to run if any differs.
* Chosen because it is the best on dev by pooled QoE among candidates of similar standing (c9 +0.508,
  c14 +0.507, c11 +0.505) and the simplest of those (10 members rather than 15). No other candidate is tested.
* Baselines: the 10 baselines of PREREG section 4 with the dev-tuned parameters already in the candidate file
  (`baseline_params`, tuned 2026-10-09). The best baseline is chosen as in PREREG (highest pool mean QoE on
  the test), never per metric.

## 2. Test data

Lumos5G, exactly as PREREG section 1 defines it: SIGCOMM'21 artifact at commit
`35aaf2857550c7f4c736fe9b01e894253a777e4e`, 660 windows from 272 recordings, sorted window list sha256
`66ad394266ccb9fc0fd62c17bb6f9f02652d7645e8a48dcb6619932fda5e0a01`, scenarios by `common.assign_scenarios`
(bandwidth only, fixed 2026-10-09, `SPLITS.json`). Never read by any model or report; 0 of 4 looks used
under PREREG. This run spends it: the PREREG look budget ends here, and the Malaysian set (Mendeley
8vvn3k3hmz, 40 windows, only bandwidth statistics ever computed) stays in reserve. Before approval, only the
artifact's file list and sizes were checked (296 files, 1.78 MB, no Git LFS), to confirm it can be fetched.

## 3. Endpoints and decision rule (one run, no second look)

Primary endpoint (the claim this study makes or does not make), all on the 5 seeds' mean:

1. Pooled QoE (faithful linear, mu 16, startup priced): ML minus the best baseline, one-sided
   recording-clustered paired bootstrap (10,000 resamples), **alpha 0.05**.
2. Amendment 1, unchanged in content: P.1203 significant win; rebuffer non-inferior pooled and on the hard
   levels together; bitrate non-inferior; switches non-inferior; same margins; BH over the four tests;
   **alpha 0.05**.

The primary result is a **pass** only if both 1 and 2 pass. One run; a confirm run with a different
bootstrap
seed is reported beside it and is not a second look.

Secondary (reported whatever it shows, never upgraded to the claim): the full PREREG section 7 criterion,
all 10 scenarios with BH at alpha 0.05 (non-inferiority rule as in PREREG), plus every scenario's effect and
CI, all baselines, all seeds, stall share, longest stall and startup delay.

Why alpha 0.05 and why the per-scenario criterion is secondary: alpha 0.0125 per look existed to share the
PREREG budget of 4 looks; this is one confirmatory run, so the conventional 0.05 applies. On dev, wins in
all 10 scenarios at 0.01 were not reached by any of 14 candidates, chiefly because the hard scenarios have
about 50 windows each and contain rare link collapses no causal controller anticipates (section 6). That is
stated as the reason, before the test is read; the per-scenario result is still reported in full.

## 4. Procedure

1. `PREREG2.lock` hashes this file, the candidate file, `sealed_eval2.py`, and the PREREG-locked files
   (`common.py`, `SPLITS.json`). Commit and push.
2. `sealed_eval2.py log` records the run in `TEST_LOOKS.jsonl` (append-only) with the PREREG2 hash; it is
   committed and pushed **before** the test data is fetched. `sealed_eval2.py run` refuses unless that log
   entry is committed and pushed and every locked file matches.
3. Fetch the test data (`fetch_test.sh`), verify the window-list hash, run `sealed_eval2.py run` once. It
   prints only gate output (`common.gate` at alpha 0.05) and the primary decision.
4. Report the primary result, the confirm run and every secondary number, pass or fail. No further
   candidate is tested on this data under any rule.

## 5. Prohibitions (unchanged)

No reading, plotting or debugging of test windows outside `sealed_eval.py`; no edits to the metric,
scenarios, splits, baselines, grids or this document after approval; no dropping windows, recordings or
seeds; no claim from a secondary endpoint; every number from a committed script and file.

## 6. Disclosures that go with any result

* The 20 dev iterations, the futility stop and its override, and every candidate's dev result
  (`LEDGER.jsonl`, `FINAL_REPORT.md`, `dev_runs/`).
* On dev, c9: pooled QoE +0.508 [0.370, 0.678] over tuned BOLA; P.1203 +0.045; rebuffer, bitrate and
  switches non-inferior or better; scenarios passed 6/10 (fail L4, L6, L9, L10).
* 75 Irish 5G dev windows appear twice in the dev pool (frozen by the splits).
* The decision to keep simulator physics frozen (no mid-segment abandonment) for the primary analysis.
* Simulation only: a real-player claim still needs the browser campaign.
