# Independent review of R20 development round 2 (dev2)

Reviewer: independent agent, 2026-11-13 ~03:55 UTC. I edited nothing except this file. Scratch re-scores were written to my session scratchpad and deleted afterwards.

## Verdict: OK WITH FIXES

The round followed its own written rules. The half-B pass/fail table recomputes exactly. The committed R19n rows are unchanged, and the rule selects e_ihc_l4 as the only frozen setting. The outcome, **R20b remains**, is correct. The defects below are about records and reporting. None of them changes the outcome.

## What I checked and found

1. **Order and ledger (RUNS2.md).**
   - The rules are dated 23:20:53 UTC. That is before row 3, the first new setting (23:23:54).
   - The rule-5 amendment for the half-A p99 line is dated 23:25:01. That is before the first score of a new setting: e_i1's score.json is dated 23:44:31.
   - For every setting, the ledger row comes before the mtime of its score.json.
   - The logs directory has no run of a round-2 config that is missing from the ledger. The `pensieve*` logs belong to the other agent.
2. **Number of settings.** 12 settings were used:
   - e_i1, e_i2 (aborted), e_l5, e_r1, e_i1h, e_i05h (aborted), e_ic1, e_ic1l4, e_ih118, e_ihc_l4, e_ih05_l4, e_ihc_l4_r5.
   - Both aborted settings were stopped after the results of other settings had been read, and both still count. That is correct under rule 2.
   - The identity rows (1, 2, 7, 11, 14) are not settings. I re-ran `tools2/cmp2.py` on all five, and each gives 0 of 200 rows differing.
   - Row 10 was refused at start and wrote no rows.
3. **Tuning only on half A.** Every `_A` run file has 3000 rows, all with even ids (1537 slow, 1463 normal). `tools2/probe.py` asserts even ids.
4. **One half-B run.** There is exactly one half-B run of a round-2 setting: `runs2/e_ihc_l4_B` (3000 rows, all odd ids, 1463 slow, 1537 normal; log `rv_31ebe5e614`). The tree hash is 6b7522f5 for both the A and the B run, so both used the same code.
5. **Scorer recompute.** I re-ran `score_variant.py --b 10000 --seed 20050` and `tools/tails.py` on `e_ihc_l4_A` and `e_ihc_l4_B`. Both score.json and both tails.json are **byte-identical** to the builder's files. `crit.lines_42` on my files gives:
   - **Half B:** 1 line fails: slow switches +1.0321 [+0.893, +1.168] against a limit of +1.0.
   - Every other 4.2 line passes, and so do all comparator-sign lines and the half-A signs.
   - New line: slow Yin QoE +9.936 % against +7.79 %. Pass.
   - Base kill-rule lines on half B: none fires.
   - **Half A:** all lines pass under the amended p99 form. Switches are +0.99545. The p99 stall time is 18.4689708 s, which is bitwise equal to R20b's half-A p99, so the "<=" check passes.
   - E1 holds (share -0.520 pt, stalls -0.185). E2 holds (+10.94 % >= +8.25 %).
6. **The rule selects e_ihc_l4.** From the summ.json files, only e_ihc_l4 is eligible on half A, and also only e_ihc_l4 under the no-E1 fallback.
   - e_ih05_l4 fails on switches +1.0254. e_ic1l4 fails on switches +1.37.
   - Freeze #1 = e_ihc_l4 and Freeze #2 = none, as rule 5 requires.
   - The reference values are right: R20b half A gives QoE 8.2492 % (8.25 after rounding) and share -0.260. R20b half B gives QoE 7.7856 % and share +0.820.
7. **R19n rows and protected trees.**
   - All 24 committed row files in /home/user/desc_work/sim match the sha256 in their manifests. This covers r19n s0-s3, R15, and the comparators. The files date from 2026-11-11 21:18.
   - Tree hashes recomputed: r19n 4c6f982e, R15 b92fedba, r20b_5 2b414315.
   - The git repos main-wt, paper-wt and fc-abr have clean working trees and no new commits.
8. **Side tables.** I spot-checked the "vs R20b" numbers (QoE +54.6, stalls -0.051, VMAF p5 -0.124, switches +0.493) and the "vs R15" numbers (QoE +263.2, VMAF +0.225, stalls -0.062, share +0.82 pt) in `tails_vs_*.txt`. They match.

## Defects (fixes needed; none changes the outcome)

- **D1: half-B read during tuning not in the RUNS2.md disclosure.** `runs2/r15_B/score.json` and `tails.json` were written at 01:23-01:24 UTC. That is during wave 3/4, before the freeze. These are the committed R15 rows vs R19n on half B, with per-capacity-bin tables that also include comparator means. They say nothing about any new setting, and this data was probably already known from R19. But RUNS2.md section 0 says what was looked at, and this read is not there. It is listed only in R20_DEV2_RESULT.md, line 207, without its time. Fix: add a timestamped disclosure line to RUNS2.md.
- **D2: incomplete "vs R15" summary in the report.** The builder lists "share with a stall +0.82 pt" next to the gains without saying that this means *worse* than R15. The report also leaves out other places where e_ihc_l4 is worse than R15 on half B: slow switches +0.98 [+0.84, +1.12], slow VMAF p5 -0.38 [-0.53, -0.23], over-5 s share +0.21 pt, and normal stall share +0.07 pt. This matters for the owner's goal to "win every previous". Also, "R19n keeps its advantage over ThroughputRule and BOLA" should read "the candidate keeps R19n's advantage…".
- **D3: module edited while a run was going, and the evidence was later deleted.**
  - r20e.py was changed (fc8ae04c -> 624d0e84) at 01:00:15, during row 12 (e_ic1, started 00:59:16). The claim that it ran on fc8ae04c relies on the processes having imported the module before the edit.
  - The chunk run manifests that would show this were deleted in the 03:36 cleanup.
  - The impact is small: e_ic1 was not frozen, and the change only touches the ramp1 path, which row 14 checked.
  - Fix: record this limit in RUNS2.md. In future, do not edit a module while a run that imports it is going, and keep the run manifests (they are small) when deleting chunk rows.
- **D4: cosmetic errors in R20_DEV2_RESULT.md section 3.**
  - The e_ihc_l4_r5 row lists its failed lines as "…; normal; normal". These are the two normal-stratum comparator-sign lines on switches (cand 2.54, R19n 1.31, ThroughputRule 1.48, BOLA 1.67). Their labels are cut off.
  - The ledger's "switches +1.23" for e_ihc_l4_r5 is the normal-stratum value. Slow is +1.16. It should be labelled.
- **D5: "extended to the new arms" not addressed.** DECISIONS 2026-11-13 01:08 asks for the development criterion "extended to the new arms". RUNS2.md uses the 4.2 comparator guard (ThroughputRule, BOLA only) and reports RobustMPC/Fugu descriptively. Pensieve is absent because its training is not finished. RUNS2 or the result file should say so explicitly.
- **D6: wording.** "Freeze" in RUNS2 means "settings frozen for the half-B check". That is not the plan section 5.4 freeze, which requires the browser smoke and pilot. The result file should say this, so that a reader does not take e_ihc_l4 as frozen in the plan's sense. It cannot be, since it failed.

## Overfitting risk

- **Choosing at the boundary.**
  - 12 settings were tuned one after another, adaptively, on half A, which was also round 1's tuning half. The one setting that qualified sat exactly at two limits: switches +0.995 and p99 equal to R20b's.
  - With a winner's-curse effect, a half-B regression past the line was the expected result, and the builder said so before the half-B run.
  - Half A to half B, the candidate moved: switches +0.995 -> +1.032, QoE +10.94 % -> +9.94 %, share -0.52 -> +0.62 pt, stalls -0.185 -> -0.062, VMAF p5 -0.366 -> -0.457.
  - The half-A stall advantage did not hold up. R20b moved the same way (share -0.26 -> +0.82), so part of this is a difference between the halves.
- **Effect of the amendment.** e_ihc_l4 qualified only because of the p99 amendment: 18.469 s against the literal 1.10 x 15.175 = 16.69 s. The amendment was justified (R20b fails the literal line on half A) and recorded before any score. Under the literal rule no setting would have qualified, so no half-B run would have been made, and the outcome would be the same: R20b remains.
- **Half B is now spent for this family.** Half B was already seen in round 1 and in earlier design subsamples, and it now has a look at the idle and lowcap levers.
  - A follow-up "rescue" (for example alpha 0.8, a tighter cap, or a switch penalty) checked again on half B would be tuning on half B. Any further round on these levers needs data it has not yet used, or must treat half B as a development set.
  - The +54.6 QoE and -0.051 stalls over R20b are from one look and should not be cited as a confirmed improvement.

## Builder claims checked

- The outcome (R20b remains), the half-B table, the eligibility table, the counts and the protected hashes are all correct.
- The 94 MB cleanup is consistent with the files on disk. About 1.6 GB is free.
- The builder correctly left the Pensieve training alone. I did not audit the Pensieve training.
