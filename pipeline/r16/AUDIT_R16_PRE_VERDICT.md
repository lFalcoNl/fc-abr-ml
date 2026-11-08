# R16 Audit: Final Report

*Source: the six per-dimension audits (advancement, pre-registration, hygiene, kit code, statistics, operations) and the adversarial verification verdicts on each. Times are UTC on 2026-11-06 unless stated otherwise. This report uses no evidence beyond what the auditors and verifiers recorded.*

---

## 1. Verdict

**Is R16 more advanced?** Yes in how it diagnoses the problem, in its process and in the quality of its evidence. No in the controller itself. R16 is the first release to act on the browser stall gap that was logged on 2026-11-04 and then put off through R14 and R15. It breaks down stalls by cause, tests a browser-faithful simulator on a held-out half and accepts the FAIL, kills C1b with a rule registered beforehand, screens candidates in the real browser on 610 burned windows that share no recordings with any protected list, and has an independent checker (R16-V) that found real errors. But every candidate is a small off-by-default overlay on the frozen R15 base: a 0.3 s margin, 19 ms of overhead, or a refill rule.

**Is it making mistakes?** Yes. The verifiers confirmed or partly confirmed 8 major problems and many minor ones. They found none that is critical, and no sign of a rule being changed after someone had seen the data it governs. No screen row has been read yet, so every major problem can still be fixed.

**Can the screen verdict be trusted as registered?** Not in its current state. Five problems could each produce a false PASS or a result that cannot be reproduced:
- The report at head (1847d2db) can fail to fetch the reassigned screenR slices.
- The dedupe can pair R15 and candidate rows from different hosts.
- Nothing stops a candidate from passing because its sessions failed on hard windows.
- C4's own registered sim kill rule was never checked.
- Four advancement rules overlap and none was retired.

Once the pre-verdict fixes in Section 7 are logged, the screen can be read as **development evidence**. Its fixed arm order (R15 always first, candidates later and with all lanes running ML) must be disclosed as a limitation.

---

## 2. Scorecard (1–5)

| Dimension | R14 | R15 | R16 | Notes |
|---|---|---|---|---|
| Problem diagnosis | 2 | 3 | 4 | R14 knew from sw15 that the ML lost stalls in the browser but kept optimising in the sim. R15 measured browser behaviour only after CONF. R16 has a per-cause stall breakdown, near-nominal browser coverage, and a characterisation of the starving windows. It loses a point because the diagnosis rests on one replay per window, with 84% of the excess in 10 windows, and nobody checked that this excess reproduces on replay. |
| Method rigor | 3 | 4 | 3 | R15 had one gate chain, a frozen package and one CONF look. R16 adds kill rules, a held-out fit check and a paired browser screen. It loses points for C4's unchecked kill rule, a fixed arm order that is not interleaved, analysis changes after launch, and stacked advancement rules. |
| Statistical safeguards | 3 | 2 | 3 | R15 made the gate-scale error and ran browser looks with roughly 19% (reserve_fresh) and 5% (holdout500) chance of passing. R16 has a recording-clustered bootstrap, CI-based rules and a disclosed winner bias. It has no registered confirmation N, no guard against a candidate missing more windows than R15, and its 09:00Z freeze gate repeats the z-vs-N scale error. |
| Data hygiene | 4 | 4 | 3 | The R16 screen windows share no recordings with any protected list, and the lists were frozen before launch. But R16 had several near-misses in one day: 12:25Z, 15:35Z, the R16-V grep, and two worker copies of stage data. The last is not disclosed, and sealed-set files are still on every worker. R15 had its own error: the wrong "67" overlap figure. The verifier could not check the claim that R15 had no incidents. |
| Likelihood of meeting the goal | 1 | 2 | 2 (3–4 if fixed) | The candidate levers are small (sim stall change of about 0 for C1a and C2a), so a null screen is the most likely result. The binding limit is still an underpowered browser confirmation. Registering one adequately powered look and a single freeze rule is worth more than any candidate. |

---

## 3. Confirmed issues, ranked

Duplicates found by several dimensions are merged. Where the verifiers gave the same issue different adjusted severities, this report gives one rating and notes the disagreement.

### Critical
None. K1 was filed as critical and the verifier downgraded it to major.

### Major

**M1. The report can silently drop the reassigned slices** (K1, partially confirmed, major)
- **Evidence.** screen_report.py:32 and :36 (1847d2db) pass every slice branch to one `git fetch` call, capture its output and never check the return code. git rejects the whole fetch if any one named ref is missing; the verifier reproduced this with git 2.43 (`fatal: couldn't find remote ref b-1`, rc=128, no ref created). The screenR fetch asks for screenR-0..44, but only about 15 of those branches exist. On a failed fetch, show() returns None, :43 skips the file, and the code falls back to whatever stale remote-tracking refs the clone already has. R16-V saw only 29 screen-* branches at 15:25Z.
- **Mitigation.** The output prints row counts and missing_per_arm, so a large hole would be visible to someone reading it.
- **Fix.** Fetch each branch on its own, or use a glob refspec, and check the return code. Record branches_found and branches_missing and the tip SHA of every branch scored. Refuse to produce verdict input when any (label, window) of the 610 is missing without a stated reason. R16-V re-runs the report independently and checks n per pair against 610.
- **Deadline:** before the screen verdict.

**M2. A candidate can pass by failing on hard windows** (SD-1 confirmed major; K2 partially confirmed major; verifier-found gaps on scoring failures and swallowed errors)
- **Evidence.**
  - play14.py:121-133 treats a session that hangs ("did not finish in 1100 s") as arm-caused. It is tried once and written with no logs.
  - score_window scores only the sessions that have logs, so the window drops out of that candidate's complete-case pair.
  - screen_report.py:49 discards `bad`, the count of sessions that could not be scored.
  - screen_run.sh follows each play14 call with `|| echo ... failed` and always prints SCREEN_RUN_DONE.
  - screen_verdict.py:17-20 never reads missing_per_arm.
  - SCREEN_PLAN.md:19 says the 3-attempt rule is not applied.
  - R16-V's reasoning that complete cases stop a candidate gaining from lost windows (CHECKS:325) has it backwards: complete cases allow exactly that.
  - Risk is highest for C4's new refill code on the 392 never-browser-played ultra-slow windows from 2022-03.
- **Fix.** Register a missingness rule in DECISIONS. Separate harness failures (re-play them) from arm-caused failures. Either impute arm-caused failures as worst-case stall, or FAIL any candidate whose arm-caused missing count exceeds R15's. Have the report count scoring failures and arm errors per arm and failure type, and have the verdict print and enforce the rule.
- **Deadline:** before any screen row is read.

**M3. The dedupe mixes hosts within a window, and changes made after launch are not in DECISIONS** (K4, OPS-2, PR-3 confirmed major; ADV-5, H5 minor; ADV-7 partially confirmed minor; rated major here because it changes which rows enter the primary contrast)
- **Evidence.**
  - Commit 1847d2db (15:56:17Z, 44 minutes after the 15:12Z launch) adds `--extra-prefixes` and keeps the earliest session for each (arm, window) independently.
  - R15, Thr and BOLA always play first, so in a stuck slice they likely come from the original container while the later candidates come from the screenR container. This affects about 15 of 45 slices.
  - Completeness is not checked, even though the code comment says "first complete session". "Earliest" compares requestStartDate clocks across different hosts.
  - The meta counter includes duplicates that are later dropped. The kept branch is not recorded.
  - DECISIONS has nothing on the reassignment, the dedupe rule, the refused `checkout -f`, the 30-slice secondary run, or R16-V's gate.json grep. The last entry is 2514ee4e at 16:30Z.
- **Mitigation.** The rule is outcome-blind as written. It was written while per-window summaries sat in worker logs (see K8), so the claim that nobody read a row depends on procedure.
- **Fix.** Add a DECISIONS entry with timestamps, the reassignment map, the dedupe rule and when it was committed, and a statement that no row had been read. Register a same-source rule: take all arms of a window from one branch. Keep first-by-time as a sensitivity analysis, add another that excludes the reassigned slices, and flag the verdict if they disagree. Record provenance (branch and timestamp) for each (arm, window). Make sure the original stuck sessions cannot wake up and push.
- **Deadline:** before any screen row is read.

**M4. The advancement and freeze rules were never reconciled** (ADV-2 confirmed major; PR-2 partially confirmed major; SD-2 confirmed major; plus verifier-found gaps)
- **The live rules.** Four rules could decide whether a candidate advances, and none has been retired:
  - **09:00Z:** browser stall margin vs Thr must reach z ≥ 3 on burned windows before freeze.
  - **12:00Z / LEDGER 492-493:** projected z ≥ 3, with gains below about 0.0011 counted as no gain, "for all R16 screens and confirms". This is built on the sim that 14:20Z declared untrusted.
  - **LEDGER 494:** "binding gate = each survivor's own browser rho", with no threshold.
  - **14:40Z:** rules (a) to (d).
- **What the code implements.** screen_verdict.py implements only (a) to (d). The 14:20Z/14:30Z noise floor ("no gain beyond the noise", the R15 replay spread) is computed but never used.
- **Problems with the 09:00Z gate:**
  - It is not scaled to N. z = 3 on 416 windows corresponds to about z = 1.78 at a 147-slow look, and about 1.47 if computed on 610.
  - The window set it uses is undefined. The only burned browser windows available are the screen's own selection windows, so the gate inherits the winner's curse.
  - It has already been shown not to predict a fresh look. R15 had calib300 slow ML-Thr z = −3.14 on burned windows, then tied on reserve_fresh (z 0.33). (Verifier-found.)
- **Rule (c)** is algebraically the same as (a)'s point estimate on matched windows. Nothing tests the candidate's own ML-Thr margin, which is where R15 failed.
- **Fix.** Write one DECISIONS entry before the verdict:
  - (a) to (d) alone decide screen pass and selection.
  - Retire the 12:00Z projected-z rule and the 0.0011 floor for the screen, or keep them explicitly, and state how the 14:20Z noise-floor kill is handled.
  - Replace the unscaled 09:00Z z ≥ 3 with a browser-only criterion: the candidate's strict-slow ML-Thr difference, shrunk or taken at its lower 80% bound, projected to the registered confirmation N, must give z_proj ≥ 3 at that N.
  - Name the window set and statistic, say whether the held-out-instance re-check applies, and make rho descriptive only.
  - Have the verdict print each candidate's ML-Thr z and z_proj, and R15's.
- **Deadline:** before the screen verdict.

**M5. C4's registered sim kill rule was never run, but C4 can win the screen** (ADV-3, PR-1 confirmed major)
- **Evidence.**
  - LEDGER_C4 line 1 (11:58Z) registers kill parts (i) to (iii): starving-window stall gain, SEL VMAF loss of 0.1 or more, and the other 9 primaries Holm-rejected with the secondary ok.
  - W3's LEDGER 492 registers cells c15/c16 under both the final and plain sim.
  - SEL_REPORT16 stops at c12. No c15/c16 artefact exists, and CHECKS:199 lists them as "still to do".
  - C1 was held to the same kind of rule, and C1b was killed by it.
  - The browser screen plays no RMPC or Fugu arms, so nothing replaces part (iii). Fugu Yin is the tightest primary (min z 4.87).
  - C4 lowers decisions on 19.7% of starving-window decisions.
  - Verifier-found: no parity check exists between the fcabr C4 variant and W3's c4_port.patch (CHECKS:266 notes the P20 is read at the nearest grid point), whereas C1 got 8/8 parity.
- **Fix.** Run c15 and the c16 ablation on SEL (members 0+2, final and none) using the fcabr variant or a port with demonstrated parity. Apply parts (ii) and (iii) exactly as C1_kill was applied, and log part (i) as moot because the sim is untrusted for stalls. Until that is done, C4 is not selectable. Alternatively, register a waiver that explains the asymmetry with C1.
- **Deadline:** before the screen verdict.

**M6. Arm order is fixed and arm is confounded with time and host** (K3, OPS-1 confirmed major; SD-4 partially confirmed and downgraded to minor; also flagged by the pre-registration and advancement verifiers)
- **Evidence.**
  - screen_run.sh:20-31 plays R15 with Thr and BOLA over the whole slice first, then c1a, c1b, c2a and c4 as separate passes, each with only the ML arm, on 4 lanes.
  - play14's seeded shuffle works only within one call.
  - Candidate passes run 4 ML deciders at once; the R15 pass runs about 1 in 3.
  - C4 plays about 40 to 50 minutes after R15.
  - Thr exists only in the R15 pass, so rule (c) also crosses passes.
  - DECISIONS ("same run, paired"), SCREEN_PLAN ("7 arms per window") and R16-V CHECKS:320 all describe something the code does not do.
  - R15's stage looks interleaved all arms in one call, so this is a regression.
- **Disagreement on severity.** The SD-4 verifier points out that STALL_DIAG attributes 0% of the ML's excess stall to decision latency, and that decider p99 was 25 ms idle vs 30 ms under 4-lane load. The CPU-load part is therefore probably small and, if anything, works against candidates. The time-order and host part, made worse by the reassignments, has unknown direction. This report rates it **major** because it sits in the primary contrast.
- **Fix.** Before the verdict:
  - Disclose the design and register a diagnostic using non-outcome fields: cpu_busy, per-decision latency (`ms`) and start-time offset, per label and per original vs reassigned host.
  - Report candidate minus R15 by play position.
  - Optionally add an A/A arm (an R15 replay in the last pass) on some slices.

  For confirmation, play all ML configs and comparators in one invocation with a seeded per-window order. This needs a decider that selects the config per session.
- **Deadline:** disclosure before the verdict. The design fix is required before confirmation.

**M7. Sealed-set files are on every worker, and the workers' copies of stage data are undisclosed** (OPS-4 confirmed major; H2 partially confirmed minor; ADV-6 confirmed minor; rated major here because it is unknown whether the copies were sealed outcome logs)
- **Evidence.**
  - sparse_paths.txt:1 is `/realdash14/`, so every worker gets stagedata/{holdout500, stageB500, reserve_fresh}.npz and results/stage/reserve_fresh/rows.jsonl.
  - .gitignore:200 ignores runs/stage/.
  - The coordinator reports that two workers copied leftover R15 stage files. Nothing in DECISIONS records this, although the 12:25Z and 15:50Z events were logged.
- **Verifier corrections.**
  - The npz files are trace inputs, not outcomes.
  - holdout500 and stageB500 are already dead for R16.
  - The H2 verifier says RowSync commits stage rows to each worker's local stage branch, so they persist in local refs and objects; it says "untracked files left in the working tree" is the wrong mechanism. OPS-4 says ignored files survive checkout. Where the residue sits exactly is unresolved.
- **Verifier-found.** If any worker's non-forced checkout failed silently, its screen branch could have been created on top of a stage-branch commit.
- **Fix.**
  - Add a DECISIONS hygiene entry naming the workers, the exact files (traces or blind logs), the copy and deletion times, and whether anything was opened.
  - Before reading rows, check with `git merge-base --is-ancestor` (which reads no content) that every screen-, screenR- and screen2- tip descends from e575f4ec or claude/r14-w1 and has no stage-branch ancestor.
  - Before confirmation, move the sealed inputs off the kit branch or exclude them in the sparse checkout. Use fresh containers or clean runs/stage, assert the files are absent, and declare holdout500/stageB500 permanently non-confirmatory.
- **Deadline:** disclosure and ancestry check before the verdict. Structural fix before confirmation.

**M8. The confirmation is not sized** (ADV-1 confirmed major; SD-3 partially confirmed major)
- **Evidence.**
  - DECISIONS 12:00Z defers sizing to "owner decision later". No N, effect size or look structure is registered anywhere.
  - Expected slow-window per-window SD is about 0.021. At R15's pooled gap of −0.0028, the expected z at 147 slow windows is 1.62, giving P(z ≥ 2.5) of about 19%. At holdout500's 41 slow windows, the chance is about 5%.
  - 80% power needs about 628, 308, 197 or 137 slow windows for gaps of 0.0028, 0.004, 0.005 or 0.006. 90% power at −0.003 needs about 700 slow windows.
  - CONF_SOURCES16 expects 120 to 370 slow windows per 3,000-window draw, so an unenriched draw repeats R15's problem.
- **Verifier caveats.** "Largely a power failure" is an interpretation, not a fact. The pooled −0.003 leans on calib300 (118 windows reused, and the set the diagnosis was built on). The fresh-data point estimate is about 0. The SDs used are for ML minus Thr; the SD for candidate minus R15 was never estimated.
- **Fix.** Register one slow-stratified browser look on a never-read month (Option A). Size it from browser variance and a shrunk or lower-bound effect, not the winner's point estimate. Target at least 80 to 90% power at the unchanged z ≥ 2.5 bar. Do not chain small looks that must each pass, or report their joint power if kept. Pair it with sim CONF on the same month, with Holm over 10.
- **Deadline:** before freeze. The advancement auditor recommends registering it before the screen verdict so the screen result cannot shape it.

### Minor

| # | Issue (sources) | Evidence | Fix | Deadline |
|---|---|---|---|---|
| m1 | Variant identity not enforced (ADV-4, OPS-3, SD-11, K9; also the identity half of K2) | SCREEN_PLAN:7 says the report "refuses a run whose logs lack it", but screen_report:60 only counts tuples and the verdict ignores meta. Only the base is checked at run time. No expected variant hashes are registered. No kit commit is recorded per row. Mitigation: the run-time pre-flight exits on an unresolvable name; the counts are printed. Verifier-found: screenR branches start from the worker's own screen-J tip, not the kit commit. | Register the expected (label → config, tree_sha256) table from d8a4cde7 (base b92fedba). Refuse any other value, frozen_verified ≠ True, or first_rung_mismatch. | Before verdict |
| m2 | Rules (b), (c), (d) wording; (c) redundant (PR-4, SD-5, OPS-8) | The code uses point estimates. (c) reduces to the sign of (a) and is computed on different complete-case sets. A missing secondary counts as a fail of (d), which was never registered. | Log in DECISIONS that point estimates are used and how a missing secondary is handled. Compute (c) on the triple-complete set (cand∩R15∩Thr). Disclose the redundancy. | Before verdict |
| m3 | screen_verdict.py footguns (K7) | `--descriptive X` replaces c1b instead of adding to it. A missing halfB group fails (d) for every candidate without an error. n < 3 causes a KeyError. windows_expected (610/200) is never checked. | DESC = {c1b} ∪ override. Assert halfB n ≈ 99 and windows_expected. | Before verdict |
| m4 | No per-source group for the 218 rp13/rp9 windows; pooled result dominated by 2022-03 (K6, SD-6) | The 14:50Z amendment requires each source reported separately, but no 218 group exists. 392 of 416 strict-slow windows are dev4. Near-slow windows scale the pooled mean by about 0.68. | Add the rp_218 group. Report results per source with a heterogeneity check. Size the confirmation from the strict-slow estimate. | Before verdict |
| m5 | Report and verdict not pinned to versions or inputs (OPS-5; verifier-found: row_sha256 not checked, stale-ref fallback) | screen.json records no report commit, branch tips, list or vmaf hashes, or the hash of the `--earlier-r15` /tmp file (whose run's tree hash was never recorded). | Register the exact commit and command lines (primary: `--workers 45 --prefix screen --extra-prefixes screenR`; secondary: N=30, screen2). Record HEAD, tip SHAs and input hashes. Verify row_sha256. | Before verdict |
| m6 | Screen run was not blind (K8) | screen_run.sh does not set RD14_BLIND=1; per-window summaries are printed to worker logs. "Nobody read a row" holds only by procedure. | Disclose, including who handled the reassignments. Use RD14_BLIND=1 for confirmation. | Disclose before verdict; fix before confirmation |
| m7 | The 12:25Z entry says the wrong data were exposed (H3) | It says "holdout500/stageB500 rows". The archive actually held trace inputs and already-read reserve_fresh rows; the sealed rows were never on the W1 branch. | Add a correction line. | Disclose |
| m8 | RowSync force-push can erase earlier arms' files (K5, downgraded to minor; latent) | tick() does `checkout -B` from HEAD, adds only the current files, then `push -f`. A resume from a fresh tree would drop earlier labels' files. No evidence it happened. | Before the verdict, list file names per branch with `ls-tree` and compare row counts to slice sizes (no content read). Future kits add all of a slice's files on every tick. | Before verdict (count check) |
| m9 | runs/screen/ not in .gitignore (OPS-6) | Only runs/stage/ and runs/sanity* are ignored, so stop-hook commit prompts could spread rows to other branches. | Add it to .gitignore. List, by name only, any non-screen branch that carries runs/screen paths. | Before verdict (listing); fix before confirmation |
| m10 | Chrome and torch build identity not logged (OPS-7) | fetch_chrome.sh skips its sha check when a binary exists. torch is pinned at 2.14.1 but R16-V tested on 2.15.0. player.html has a stale "5.2.1" comment. | Log userAgent, the chrome binary sha, torch version and CUDA build per session, and assert a single value of each. | Before confirmation |
| m11 | Candidate levers are small; a null screen is likely and no next step is registered (ADV-8; verifier-found: no power or minimum detectable effect computed for the screen) | Sim change in stall: c09 +0.00008, c11 +0.00004 (final). Noise floor about 0.0011. 84% of the excess sits in 10 windows from a single replay. | Pre-register what follows a null result, e.g. a chance constraint on P(buffer < 0.11 s) or a buffer-target term. Use the R15-vs-R15 replay to report how much of the 10-window excess reproduces. | Before verdict (register the follow-up) |
| m12 | Disclose all browser confirmatory attempts across releases (ADV-9, partially confirmed) | RP9 FAIL, RP10 PASS, RP13 FAIL, sw15 FAIL, R15 FAIL. The R15 control in the screen is not a re-look. | State the total count in the paper. The owner decides now whether R15 may be re-tested on never-read data. | Disclose; owner decision before verdict |
| m13 | Rule (b) applies a whole-population VMAF tolerance to slow windows only (SD-7) | C1a's VMAF cost is −0.059 pooled but −0.14 on slow windows, so this is a false-kill risk for C1a, not a false-pass risk. | Keep the rule. Disclose the mismatch and do not retune it. | Disclose |
| m14 | Rule (d) is in-sample for C4 and weak overall (SD-8; PR-8 and H8 rated info) | C4's starving set came from all 200 slow windows. (d) is a sign test on 99 windows. | Label (d) as a consistency check. Also report C4 on half B excluding its starving set. | Disclose |
| m15 | Browser rho has no defined role (SD-10) | Called "binding" in LEDGER 494 and "descriptive" at 14:40Z. Computed as a ratio of means with no CI. | Register it as descriptive only, with a bootstrap CI on strict-slow windows. | Before verdict (folds into M4) |
| m16 | DECISIONS header times are nominal, not commit times (verifier-found) | The 09:00Z entry (cea6e96c) that introduces the z ≥ 3 gate was committed at 10:29:29Z. The 14:50Z amendment (14:45:29Z) predates its list commit (55f74a10, 14:46:56Z). | State that ordering claims rest on commit times, and publish the order-of-events table (PR-10). | Disclose |
| m17 | Secondary set uses already-read CONF windows, concentrated in half B (verifier-found) | screen200 ∩ conf = 27 windows / 30 recordings (the 28/31/36 disclosed are calib300-wide figures). Half B has 17 CONF windows and 22 on CONF recordings, vs 10/13 in half A. This conflicts with 09:00Z ("CONF not used for development"). | Disclose the exact secondary and half-B overlap. | Disclose |
| m18 | At model level, R16 is not more advanced than R15 (verifier-found) | Tree b92fedba is unchanged. Forecaster scaling and capacity-dependent byte price (R15_RESULT item 2) were not started. | State this in the paper. | Disclose |

### Info (record-keeping, confirmed)
- **PR-5:** DECISIONS 12:00Z still describes the rho_pess ranking rule after the LEDGER amendments at 12:02Z. Append a correction.
- **PR-6:** C1_kill was judged on members 0+2 at the point estimate (−0.107, CI [−0.133, −0.082]). The verdict is the same under both profiles. Note this in the report.
- **PR-7:** Member-0 half-B plain-sim numbers were public before the fit. The SEL runner polled only until the profile existed.
- **PR-9:** The stale "67" in the 04:03Z, 05:50Z and 14:30Z entries has no forward pointer to the correction.
- **H4:** 23 primary windows lie on SEL recordings (12 of the 24 rp strict-slow; 16 are SEL windows themselves), and 8 lie on D300 recordings. Disclose and add a sensitivity check that excludes them.
- **H6:** R16-V's grep printed only a hash of the already-unsealed reserve_fresh look; harmless.
- **H7:** The status of 2023-09 is undocumented. Excluding it is conservative; add one line to CONF_SOURCES16.
- **ADV-11:** R16-V's averaging bug was quoted in DECISIONS as "verified independently". For the verdict, R16-V must recompute from raw logs with its own code and match W1 within a stated tolerance.

---

## 4. Refuted, overstated or unverifiable claims

- **H9** (an auditor's size listing on a partial clone): unverifiable self-report. No content was shown; disclosure is appropriate.
- **K1 "critical / silent / always ~2/3 of 610":** overstated. Counts are printed, and the actual effect depends on which refs the clone already holds.
- **ADV-4 "variant code and overlays not hashed":** wrong for the logged identity. tree_sha256 covers base + overlay + family module; only named.py and pipeline edits are outside it.
- **SD-4 load mechanism:** contradicted by STALL_DIAG (0% of the excess is due to decision latency). Only the order, time and host confound remains.
- **H2 "untracked stage rows in working trees":** wrong mechanism. The rows are committed on local stage branches. "Same 45 machines" cannot be verified.
- **K5:** no evidence it occurred; latent only.
- **OPS-3 "silent"; "branch parent = kit commit":** meta is printed, and screenR branches start from the worker's own screen-J tip.
- **ADV-9 "R15 control is a re-look":** not a defect. The control runs on burned windows, and no re-test is proposed.
- **ADV-1 / SD-3 "R15 failed largely from power; a bigger look might have passed R15":** interpretation and speculation. The fresh point estimate is about 0.
- **PR-2 "09:00Z contradicts the screen rule":** it is a pre-freeze gate rather than a conflicting screen rule. It is unspecified, not contradictory.
- **PR-7 "SEL runs started before the B look":** unverifiable; the SEL branches are not available locally.
- **ADV-6 "R15 had no such incidents"; PR-3 checkout and copy events:** known only from the coordinator's timeline, not checkable in the repo.
- **H4, PR-5 to PR-8:** facts correct but downgraded to info, as listed above.

---

## 5. Issues found by the verifiers that the auditors missed

1. **Major.** R16's own 09:00Z freeze bar was already met by R15 on burned windows (calib300 z −3.14), and R15 then tied on fresh data. The bar does not predict a fresh look. → M4
2. **Major.** Session scoring failures are dropped: `bad` is unused, torn logs are skipped, and screen_run.sh swallows play14 failures. → M2
3. **Major (pre-registration verifier); also found by the kit, ops and stats auditors.** Fixed run order and co-load confound. → M6
4. Selection and the freeze gate would use the same windows, so the winner's curse enters the freeze gate directly. → M4
5. The registered noise floor (12:00Z ×2 0.0011; 14:20Z/14:30Z R15 replay spread) is not used in the verdict. → M4
6. The power basis for candidate minus R15 is unestimated; all sizing uses the ML-Thr SD. → M8
7. No power or minimum detectable effect for the screen; no registered next step after a null. → m11
8. The R16 controller is unchanged at model level. → m18
9. Rule (d) is weak for C2a and C4. → m14
10. DECISIONS headers are nominal and the 09:00Z entry was back-dated by 89 minutes. → m16
11. The dedupe does not check completeness and compares clocks across hosts. → M3
12. No parity check between the C4 fcabr variant and W3's port. → M5
13. The secondary set's CONF overlap is concentrated in half B. → m17
14. Sealed rows persist in worker refs; the ancestry check is missing. → M7
15. screenR branches do not start from the kit commit; first_rung_mismatch is not surfaced. → m1
16. row_sha256 is not verified, stale refs are used as a fallback, and no tip SHA is recorded. → m5

---

## 6. What R16 does better than R15, and what is still weak

**Better:**
- It acts on the browser stall evidence that R14 and R15 put off, with a per-cause stall breakdown and a characterisation of the starving windows. In-situ rq refit was correctly dropped because coverage is near nominal.
- It honestly accepts the FAIL of its own browser-faithful sim (rho 1.12 → 1.18) and removes that sim from stall ranking.
- It applies kill rules blind and against its own preference (C1b), and adds corrections as new log lines rather than edits ("67" → 28, the z bug).
- It screens directly in the target environment with a registered paired, recording-clustered design (B = 4000, seed 16) on windows sharing 0 recordings with every protected list, frozen before launch.
- Its independent checker caught real errors: the gate scale, the C4 P20 RTT artefact, "67", and the 14 windows on CONF recordings.
- The ML code is byte-identical between the registered kit and the launch (fcabr 1a7302d9, variants 28f150ac).

**Still structurally weak:**
- **No single gate chain.** Four advancement rules are live, while R15 had one.
- **Arms are not interleaved.** R15's stage looks interleaved all arms; R16 regressed.
- **Provenance is not enforced.** R14's gate14 refused rows without the hash; the R16 report only counts hashes.
- **Analysis and operations decisions were made after launch without logging.**
- **Hygiene depends on behaviour, not structure.** Sealed-set files are still on the kit branch.
- **The goal-deciding browser confirmation is still unsized.** This was R15's main structural flaw, and the candidates are too small for a modest browser gain to substitute for a powered look.

---

## 7. Actions, ordered by deadline

**A. Before any screen row is read (one DECISIONS entry plus code fixes, with R16-V sign-off)**
1. Fix the report's fetch: per branch, check return codes, record branches found and missing and the tip SHAs. (M1)
2. Register and implement the missingness rule (harness vs arm-caused failures, imputation or fail-if-worse-than-R15). Count scoring failures. (M2)
3. Log the reassignment map, dedupe rule and commit time, the refused `checkout -f`, the 30-slice secondary run and the R16-V grep. Register the same-source rule plus two sensitivity analyses. Make sure stuck sessions cannot push. (M3)
4. Log the two workers' stagedata copies. Run the ancestry check on all screen, screenR and screen2 tips. (M7)
5. Write the single freeze and advancement rule: (a) to (d) for the screen; retire or keep 12:00Z, the 0.0011 floor and the noise floor; define a scaled browser z_proj criterion; make rho descriptive. (M4, m15)
6. Run C4 kill parts (ii) and (iii) on SEL with a parity-checked variant, or register a reasoned waiver. Until then, C4 is not selectable. (M5)
7. Register the expected identity hashes and enforce them in the report. (m1)
8. Fix the verdict script: point-estimate wording, (c) on the triple-complete set, the DESC union, input assertions, the rp_218 group, and pinned commit and command lines with recorded input hashes. (m2 to m5)
9. Register the arm-order diagnostic (cpu_busy, `ms`, start offsets, results by play position) and disclose the confound. (M6)
10. Check file presence and row counts per branch with `ls-tree`; list, by name only, any non-screen branch carrying runs/screen paths. (m8, m9)
11. Pre-register what follows a null screen. Owner decides whether R15 may be re-tested on never-read data. (m11, m12)
12. Recommended: register the confirmation design now (M8), so the screen result cannot shape it.

**B. When the screen verdict is computed**
13. R16-V recomputes independently from raw logs and matches W1 within a stated tolerance. (ADV-11)
14. Report all three candidates, results per source, the sensitivity analyses, missingness per arm, and in-sample labels for (d).

**C. Before freeze and confirmation**
15. Register a powered, slow-stratified single browser look on a never-read month, sized from browser variance and a shrunk effect. Prefer one look. (M8)
16. Build a confirmation kit that interleaves all arms per window with a seeded order, runs blind, logs Chrome and torch identity, and hashes variants, overlays and pipeline in a new manifest. (M6, m6, m10)
17. Move sealed inputs off the kit branch, use fresh or cleaned containers, assert the sealed files are absent, and declare holdout500/stageB500 non-confirmatory. (M7)

**D. Disclosure only (R16 report and paper)**
18. The 12:25Z correction, stale "67" pointers, the 12:00Z rho correction, C1_kill's members and CI, the half-B caveats, the SEL and D300 overlap, the secondary/half-B CONF overlap, the 2023-09 status, the nominal header times and order-of-events table, rule (b)'s population mismatch, the total number of browser confirmatory looks across releases, and that R16 makes no model-level change. (m7, m12 to m14, m16 to m18, Info)