# Pre-registration 5 (DRAFT, not approved, not locked): strict five-seed dominance over equal-startup comparators

Written 2026-10-17 on the PREREG3 branch after merging the PREREG4 line. **Nothing here is binding until the project owner approves it and `PREREG5.lock` is committed.** Until then only Puffer TRAIN may be read, as in every earlier round.

## 0. Why a new round

* PREREG4 is closed with a pass of what it registered (QoE non-inferior, five stall metrics superior, startup non-inferior; `SEALED_AUDIT_c2.md`). Its test days (Puffer 2022-06-01 to 07) are spent: one sealed run was made. They cannot be reused as a test.
* The independent review (`REVIEW_PREREG4.md`) found that c2's QoE and startup leads over MPC and TTP-MPC come from a startup rule those comparators did not have. With the same rule (dev-select, confirmatory physics) c2 is 0.052 QoE below TTP-MPC, for each of its 5 seeds (-0.048 to -0.062), while stalling about half as often (4.5% against 8.3% of sessions) and streaming 0.2 Mb/s less (12.50 against 12.71).
* The owner asks for dominance on all 5 seeds. PREREG4 did not register superiority on QoE.
* Not attempted, because it is not reachable: fewer stalls than BOLA (BOLA stalls in 2.0% of test sessions; the always-lowest-rung floor is about 1%; a planner with the true mean future capacity as its forecast still stalls more than BOLA; `FINAL_REPORT.md`, DOM1). BOLA stays a secondary result.

## 1. Claim

Against each comparator B in {TTP-MPC with the startup rule, MPC with the startup rule, Pensieve-Puffer} (the startup rule is the one the ML uses: the lowest rung until playback starts; Pensieve-Puffer already follows it):

1. linear QoE **superior**: mean(ML - B) > 0;
2. superior on each of the five stall metrics (rebuffer time excluding startup, rebuffer ratio, stall count, longest stall, stalled-session share);
3. startup non-inferior, margin max(10% of B's mean, 0.25 s).

It must hold (a) for the ML's 5-seed per-window mean (the unit of PREREG3 and PREREG4) **and (b) for each of the 5 training seeds on its own**. One-sided recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05, intersection-union (no multiplicity adjustment). All other metrics, BOLA and every other baseline are reported and are not part of the claim.

## 2. Data

| split | days | use |
|---|---|---|
| train | 2022-01-01 to 14 | every learned component of every controller; setting selection on TRAIN slices not used by PREREG4 (positions 8000 to 9999; PREREG4 used 0 to 7999) |
| dev-select | 2022-03-01 to 07, positions 0 to 1499 | candidate scoring and baseline tuning (as PREREG4; already seen) |
| dev-confirm-5 | 2022-04-01 to 07, first 1500 windows in hash order | one look at the frozen candidate, never scored before |
| test-5 | 2022-09-01 to 07, first 3000 windows in hash order | the single sealed run, downloaded only by the sealed runner after the dev gate passes |

All sessions are disjoint across splits by date; session overlap is checked and logged before each look. Trace rule and physics: PREREG4 sections 2 and 3 (physics v4 plus abandonment A1), unchanged.

## 3. Candidate and selection (only TRAIN is read)

* c3 = c2 with its stall-safety quantile index z0 (c2: 5, the 10% forecast quantile, constant because the online control is off) as a setting (`abr.policy.rcabr5.RCABR5`; `abr.policy.rcabr` stays untouched under `PREREG4.lock`). Other levers, in this order, only if the previous one cannot reach the criterion: the planning horizon and the QoE weight of the plan (TRAIN sweep), a re-trained forecaster with an extra DAgger round on the comparators' situations, more forecaster training data.
* Selection rule (committed before the first sweep result): on TRAIN positions 8000 to 8799 with forecaster seed 0, the objective is the weakest cluster-robust t over all claim components and comparators of section 1 (`pipeline/ml5.py`). The setting with the largest objective is adopted if its weakest t exceeds 1.645; ties go to the smaller departure from c2. It is then confirmed on TRAIN positions 8800 to 9999 with all 5 seeds before dev-select is touched.
* Candidate selection on dev-select uses the section 1 claim, for the 5-seed mean and each seed.

## 4. Gates and looks

1. The candidate passes section 1 on dev-select (mean and each seed) -> frozen: checkpoints hashed, file committed and pushed, `PREREG5.lock` extended.
2. One look on dev-confirm-5, logged in `TEST_LOOKS.jsonl` (candidate and lock hashes) before it runs. At most two candidates may be sent to dev-confirm-5.
3. Only if both pass: the test-5 days are downloaded by the sealed runner, one run plus a confirm with a new bootstrap seed, logged before it runs.
4. Time cap 2026-11-30: if no candidate passes by then, stop and report; test-5 stays unread.

## 5. Prohibitions

As PREREG4 section 9: no reading test or dev-confirm data outside their gates; no tuning, selection or re-tuning of any comparator or setting on dev-confirm-5 or test-5; no dropping windows or seeds; every number from committed code and files. Comparators are tuned once on dev-select with the startup rule applied and then frozen. If the claim in section 1 cannot be reached with the levers listed, the outcome is reported as not reached; the claim is not weakened afterwards.
