# R20 pre-registration (final): a two-stratum confirmatory test of R20b, R19n and four released comparators

Status: **FINAL TEXT for the freeze, version 2** (V2: pre-data revision of section 4.2, see section 17). Written 2026-11-12 from `pipeline/r20/R20_PREREG_DRAFT.md`, the binding decisions in DECISIONS.md (entries of 2026-11-12 02:55, 10:00, 13:20, 13:45, 14:00, 13:36 and 13:47 UTC+2) and the R19 audit FINAL (2026-11-11 23:10). It becomes binding when its commit sha is written to `pipeline/r20/REGISTERED` and the DECISIONS "R20 FREEZE" entry is on origin (section 13). After that it does not change (section 16).

No R20 data exists. No window of the never-read months has been listed, drawn, downloaded or played. This file IS informed by all R19 outcomes (browser and simulator, unsealed), the R19 audit, the R19 descriptive statistics and the R20 development runs on the 6,000 R19 windows (`pipeline/r20/dev/R20_DEV_RESULT.md`).

Words used in this file:
- **advantage**: the per-window difference between two arms, signed so that a positive value means the first-named arm is better.
- **advantage-to-error ratio** (written z): how many times the advantage exceeds its error, i.e. the mean advantage divided by its bootstrap standard error.
- **p90 / p99**: the value that 90 % / 99 % of sessions stay below; p99 describes the worst 1 % of sessions.
- **NI (not worse)**: the claim that an arm is at most a fixed margin worse than another.

The verdict code is `realdash14/r20_verdict.py`. It implements this file exactly. Where the two disagree, this file is the rule and the code is a defect (section 16).

---

## 0. What this round is and why

**Owner decisions (DECISIONS 2026-11-12 02:55, verbatim):**
- "Потрібно запустити новий раунд із всіма виправленнями щоб більше не було зауважень та дисклеймерів в тексті."
- "Природня суміш практично не показує реакціі алгоритмів тому краще показувти і на хрорщих і на поганих"
- "Успіхом є розумніші та кращі рішення алгоритму які приводять до покращень основних показників. Якщо вдастся вигравати на великі відсотки тоді це великий успіх"
- "Зроби сильніший алгоритм"
- "В тестуванні всі comparators + r19n + new r20"

Later owner instructions: "Work until r20 done for full tests" (14:00 entry); "finish all by tonight", "Працюй автономно від зараз" (13:47 entry). By the 14:00 entry the open design choices are delegated to the coordinator and are fixed in this file.

**What they mean here:**
1. Every fix the R19 audit asked for is either built into the design or, where it cannot be done tonight, disclosed (section 12).
2. Slow networks and normal networks are reported separately. Each stratum has its own family of primary hypotheses and the same number of windows. The natural mix is one descriptive line.
3. Success means superiority on the main metrics in each stratum, not only non-inferiority. "Big success" has a size threshold fixed now (section 6). "Smarter decisions" is measured by registered secondary decision-quality measures (section 7).
4. Arms: the four released comparators, frozen R19n and the new candidate R20b (section 1).

**What R20 is not.** It is not a re-test of R19's bar. R19's PASS stands as recorded. R20 has a new bar, new data and a new candidate.

**Sealed data stays sealed.** No R20 code reads a path containing `reserve_fresh`, `holdout500`, `holdout14b`, `stageB500`, `stageB14`, `windows4_test`, `stagedata`, `results/stage` or `runs/stage`. The R19 name check is carried over as `realdash14/r20_sealed_check.py`; the verdict refuses to run if it, or `realdash14/sealed_guard.py`, is missing or fails.

---

## 1. Arms

Six arms. All are fixed. There is no optional slot.

| slot (row name) | arm | build and settings | role |
|---|---|---|---|
| `r20b` | R20b (overlay `r20b_5`) | frozen package, section 1.1 | tested arm |
| `ml` | R19n | frozen, tree_sha256 `4c6f982e...` (unchanged since the R19 freeze) | tested arm (replication) and reference for R20b |
| `dashjs_throughput` | dash.js ThroughputRule | dash.js 4.7.4, released defaults, unmodified | comparator |
| `dashjs_bola` | dash.js BOLA | dash.js 4.7.4, released defaults, unmodified | comparator |
| `robustmpc` | Puffer RobustMPC (SSIM objective) | released Puffer code, as the R19 kit hashes | comparator |
| `fugu` | Puffer Fugu (released TTP model bbr-20220115-1) | released Puffer code and model, as the R19 kit hashes | comparator |

- All comparators run untuned, at their released defaults, exactly as in R19. Every write-up states this, and that R20b and R19n were developed on this harness and these metrics (audit F3).
- **dash.js Dynamic is not an arm** (DECISIONS 14:00, binding). Reason, stated in every write-up: it switches between ThroughputRule and BOLA, which are both tested directly.
- **R20d is not an arm** (DECISIONS 14:00, binding): its trade margins were never signed.
- R15 is not an arm. It appears only in the design history (section 15).
- The R19n slot keeps its R19 row name `ml`; the verdict also accepts `r19n` for it.

### 1.1 The R20 candidate

- **R20b = overlay `r20b_5`** (`variants/configs/r20c/r20b_5.json`, sha256 `88a0298f...`; family module `variants/r20.py`, sha256 `a1a453ae...` in the development tree). On top of R19n: for decisions k >= 3 during playback, the scenario weights over P05/P20/P50/P80 move from `w_lo = [0.65, 0.25, 0.10, 0]` at 4 s of buffer or less to `w_hi = [0.10, 0.20, 0.30, 0.40]` at 10 s or more, linear in between. Forecaster, objective, start ramp (k=2 trigger) and never-abandon are R19n's.
- **It enters on simulator evidence only.** The 260-window browser pilot was dropped (DECISIONS 13:47, binding). The 40-window smoke on already-used windows is kept as a harness check only and has no pass/fail role for R20b. This is disclosed in every write-up. If R20b is worse in the browser, the confirmatory result shows it.
- R20b was the only passer of the registered development criterion (DECISIONS 13:20). There is no fallback candidate.
- **Frozen at the freeze commit** by byte-copy into the kit with sha256 checks, as R19 section 1. Any later change is a different arm and voids the round.
- **Known costs from development (disclosed now):** on the R19 windows, slow stratum, R20b against R19n: share of sessions with a stall +0.82 points on half B (-0.26 on half A), VMAF p5 -0.33, switches +0.54, bytes +8 %. In the odd ids not seen in scoping, its share of sessions over 5 s of stall was +0.59 points [+0.15, +1.20]. These are the reasons for the NI cells of R20b against R19n (section 4.3).

### 1.2 Player settings (not identical across arms; disclosed)

As R19: the two ML slots set dash.js `fastSwitchEnabled` per decision and add a 1-second custom abandon rule. The comparators run dash.js defaults. A browser fastSwitch-off replicate is not run (section 12, F2); the simulator ablation with the fastSwitch action off is run instead, descriptive only.

---

## 2. Data: one new draw from never-read months

**Pool.** The months of the 2025-2026 Puffer pool (2025-01 to 2026-10, without 2025-12) that no earlier step has read: minus the R19 draw months (`DRAW19.json` `draw_months`), minus any R19 reserve month substituted in (`DRAW19.json` `substitutions`), minus 2025-08 (R19 dry-run month, `EXCLUDED_MONTHS.json`). The draw tool computes this set from the sha-pinned files and asserts it is month-disjoint from every month used for training, development, earlier tests and R19. Only month names are listed before the draw.

**Recording exclusion.** Recordings of the R19 draw (`draw19.json`, sha-pinned) are excluded. This also excludes every R20 development and smoke window, which are R19 windows.

**Algorithm.** `pipeline/r20/draw/` (a parameterised copy of the R19 draw), **seed 20**:
- draw months and 2 reserve months by `random.Random(20)` from the sorted pool, written to `DRAW20.json` before any download;
- per draw month, from its first week, in puffer6 hash order: an equal quota of eligible slow windows and of eligible normal windows; shortfall, restart, reserve and one-draw-only rules as R19;
- **simulator set: 4,000 slow + 4,000 normal windows. Browser set: 1,000 slow + 1,000 normal windows, a subset of the simulator set** (per month, the first windows of each stratum in hash order, equal quota per month).
- The counts (1,000 and 4,000 per stratum) and the seed are fixed by this file. The month quotas and file formats are fixed by the frozen draw tool, which is frozen together with this file.
- The draw tool refuses to run unless `pipeline/r20/REGISTERED` exists and holds the sha of the commit that contains this file.

**Strata.** Slow and normal by the R19 rule (`draw14.is_slow`, sha256 `426a8a1d...`). Equal size per stratum.

**Natural mix.** The slow share of the first 20,000 windows of each drawn first week (`natural_slow_share`) is recorded. It is used for exactly one descriptive line (section 8.4).

**Title and ladder.** The current single title and ladder of R19 (top rung mean 5,902 kbps). No higher ladder or 4K material in R20 (DECISIONS 14:00; that is a separate round).

---

## 3. Browser run and simulator run

**Browser.** Blind, interleaved, all six arms on every browser window (2,000 windows, 12,000 sessions, about 120 workers), as R19 section 5. Arm order per window is a permutation seeded by the registered kit seed. Same page, decision service, dash.js 4.7.4, Chrome for Testing 141.0.7390.37, media and mahimahi build as R19, plus the harness fix H1/H2 (section 12).

**Simulator.** The R19 simulator procedure on all 8,000 simulator windows, all six arms, rows written blind in 8 shards. Also descriptive only: the 20 s request-timeout option as a sensitivity, and four ablations of R20b (no start ramp; k=1 trigger instead of k=2; equal scenario weights; fastSwitch action off).

**Both runs are binding, each at its own threshold, as in R19** (browser z bar 2.81, simulator z bar 4.0; section 4.4). A success level is claimed for an arm only when it is reached in both runs. A level reached in one run only is reported as "reached in the browser only" or "reached in the simulator only". Reason: this is the conservative reading of "binding at its own threshold", and the R19 audit found that browser and simulator magnitudes differ for start-up, switches and VMAF p5.

**Failure classes, re-plays, identity checks:** as R19 section 5. **Imputation of a failed session is per contrast:** an ARM failure of the first-named arm of a contrast gets, per metric, the worst value seen on that window over the arms that played it; an ARM failure of the second-named arm gets the best. So imputation always works against the arm being claimed better. A HARNESS_PERSIST session drops that window from the contrasts that use the arm (complete case). A window with no scored arm refuses the verdict.

---

## 4. Hypotheses

### 4.1 Families

- **Family F-slow and family F-normal (primary).** Each is tested on its own stratum only, at familywise **two-sided alpha 0.05, Holm within the family**. Claims are made per stratum. The two strata are never pooled for a decision.
- **Secondary families, per stratum:** S1 (R20b vs R19n, section 4.3), T (tails, section 5), DQ (decision quality, section 7). Holm within each. They never change a primary result.

### 4.2 Primary cells (the same in both strata): 64 per family

Main metrics (superiority, "sup"): share of sessions with a stall; mean VMAF; P.1203 (mode 0, O.46); stalls per session; Yin QoE (bitrate form, R19 weights).
Guard metrics (NI): start-up time (margin 0.25 s); switches per session (margin 1.0); VMAF p5 (margin 1.0).

| contrast | sup cells | NI cells | count |
|---|---|---|---|
| R20b vs each comparator (ThroughputRule, BOLA, RobustMPC, Fugu) | 19 (slow) / 18 (normal) | 13 (slow) / 14 (normal) | 32 |
| R19n vs each comparator (replication) | 19 (slow) / 18 (normal) | 13 (slow) / 14 (normal) | 32 |
| **per family** | | | **64** |

**Main-metric cells registered as not worse (V2).** Two main-metric cells are registered as NI instead of superiority, for both R20b and R19n:
- **stalls per session vs BOLA, both strata, margin 0.05 per session** (the R19 margin). R19 did the same for this cell and never claimed it as superiority.
- **mean VMAF vs Fugu, normal stratum, margin 1.0 VMAF point.** R19n's R19 browser advantage was -0.029 with its interval below 0, and the simulator showed -0.02 to -0.04.
This was decided **before any R20 data existed**, from the R19 results and the power table of section 9 (planning effect too small to support superiority: power 0.14 / 0.10 for stalls vs BOLA in the slow browser stratum; a negative planning effect for VMAF vs Fugu in normal networks). It is listed under the deviations from the draft (section 17). These two cells are never claimed as superiority. The family size stays 64 per stratum.

- Start-up and VMAF p5 margins are R19's registered margins. The switches margin (1.0 per session) is new; reason: R19n's browser switch advantage over every comparator is at least 0.57 per session in normal networks and about 10 in slow networks, so 1.0 guards against a real loss without testing for one that does not matter.
- Directions: higher is better for mean VMAF, P.1203, Yin QoE and VMAF p5; lower is better for the other four.
- Every cell stays in the family, including cells expected to fail (section 4.6). No cell is dropped; the two cells above change type, not membership.

### 4.3 Secondary family S1: R20b vs R19n (10 cells per stratum)

- 5 sup cells on the main metrics; 5 NI cells: start-up (0.25 s), switches (1.0), VMAF p5 (1.0), share of sessions with a stall (**2 points**), stalls per session (**0.05**).
- The stall-share margin is 2 points, not 3. Reason: the stricter margin is the conservative choice for a "not worse" claim; its power is low and is stated (section 9).
- This family is secondary because at the fixed sizes it is under-powered for most cells (section 9; DECISIONS 13:47).

### 4.4 Test and estimator

- Paired per-window advantage; the mean per stratum. **Recording-clustered paired bootstrap:** recordings are resampled with replacement within the stratum (multinomial weights, numpy `default_rng`, chunks of 500: the arithmetic of analysis14's `Boot`). **B = 20,000, bootstrap seed 20090.** The same resamples are used for every cell of a stratum.
- Two-sided p for a sup cell: p = min(1, 2 x min(P_low, P_high)) with P_low = (1 + #{bootstrap mean <= 0}) / (B + 1) and P_high = (1 + #{bootstrap mean >= 0}) / (B + 1).
- p for an NI cell: p = min(1, 2 x (1 + #{bootstrap mean + margin <= 0}) / (B + 1)). This is the one-sided test at 0.025, which matches a two-sided 95 % interval whose lower end is above minus the margin.
- Holm step-down over the cells of the family at 0.05.
- **A sup cell is WON** when it is Holm-rejected, the advantage is positive and the advantage-to-error ratio is at least the run's z bar: **2.81 in the browser, 4.0 in the simulator** (as R19). A Holm-rejected sup cell with a negative advantage is a **significant loss** and is reported as such.
- **An NI cell is MET** when it is Holm-rejected. The z bar applies to sup cells only (as R19).
- For every cell the report prints the advantage, its 95 % interval, the advantage-to-error ratio, p and the Holm-adjusted p.
- NI inputs must be complete: a missing value on a window that should have one refuses the verdict (as R19 M4).
- Why the z bars stay: the power table (section 9) shows that the simulator bar of 4.0 costs power on no cell that Holm alone would pass at 4,000 windows per stratum, and the browser bar of 2.81 is below the Holm critical value of most steps. So power does not argue for changing them.

### 4.5 Success levels (registered wording)

Per stratum s and per ML arm X (R20b; the same rule applied to R19n is the replication):
- **Superiority over comparators (s, X):** all sup cells of X won (19 in slow, 18 in normal networks) AND all NI cells of X met (13 in slow, 14 in normal networks). There are no exceptions. Failure wording: "X does not reach superiority over comparators in <s> networks (<list of failed cells>)".
- **Big success (X):** slow stratum only: all 19 sup cells of X won AND the stalls-vs-BOLA NI cell met AND X's Yin QoE gain over the best comparator is at least 20 % of that comparator's mean (section 6).
- **R20b over R19n (s), secondary:** in S1-s, Yin QoE and mean VMAF won AND all 5 NI cells met.
- **Smarter decisions (s), secondary:** reported next to the levels above, never required for them (section 7).
- **Run rule:** a level is claimed only when reached in both the browser and the simulator (section 3).
- **Never claimed:** superiority from a cell that was not won; superiority from an NI cell; any pooled or natural-mix superiority; a level from one run as if it were both.

### 4.6 Cells expected not to be won (stated now, on evidence)

These cells stay in the families and are tested. They are listed so that their failure is not a surprise and is not explained away later.
- Slow, browser: stalls per session vs BOLA, now NI at 0.05 (power 0.28 for R20b, 0.23 for R19n at 1,000 windows per stratum), and start-up NI vs ThroughputRule and BOLA (about 0.6). So **superiority over comparators and big success in slow networks in the browser are unlikely at this size** (section 9.4).
- Normal, browser: Yin QoE vs ThroughputRule (power 0.20 for R20b, 0.04 for R19n) and mean VMAF vs ThroughputRule (0.30 / 0.24), plus several cells at 0.65 to 0.85. So **superiority over comparators in normal networks in the browser is not expected at this size.**
- Simulator, slow: VMAF p5 NI vs Fugu (0.43 for R20b).
- S1: R20b vs R19n superiority on share with a stall and stalls per session in both strata (development difference about zero), and every S1 sup cell in normal networks.

---

## 5. Tail metrics (secondary family T, registered with direction)

The R19 audit found unreported tail losses (M2). R20 registers them as a tested secondary family per stratum, Holm within the family, NI with margins:

| tail metric | direction | margin |
|---|---|---|
| start-up time, p90 | lower is better | 0.10 s |
| start-up time, p99 (worst 1 % of sessions) | lower is better | 0.50 s |
| stall time per session, p90 | lower is better | 0.50 s |
| stall time per session, p99 (worst 1 % of sessions) | lower is better | 1.0 s |
| share of sessions over 5 s of stall | lower is better | 1.0 point |
| longest single stall (mean per session) | lower is better | 0.50 s |

- Contrasts: R20b vs each comparator, R20b vs R19n, R19n vs each comparator: 9 x 6 = 54 cells per stratum.
- A quantile is the inverse of the empirical distribution over the windows of the contrast; its bootstrap uses B 20,000 and seed 20090 over the recordings of the contrast's windows (the section 4.4 resamples whenever no window is dropped), taking the difference of the two quantiles in each resample. The three mean-type cells use the section 4.4 resamples directly.
- Every tail cell is reported, wins and losses. Tail cells do not change a primary level; a tail cell not shown "not worse" is printed next to the primary result it qualifies.

---

## 6. "Big success": size threshold

- **Definition (registered):** in slow networks, X wins all 19 sup cells against the four comparators AND meets the stalls-vs-BOLA NI cell AND X's Yin QoE gain over the best comparator is at least **20 %**. The best comparator is the one with the highest mean Yin QoE in the slow stratum of that run; the gain is X's mean advantage over it divided by its mean (point estimate).
- The lower end of the 95 % interval of that gain is reported next to it (descriptive).
- Reason for 20 %: R19n's R19 browser Yin QoE gain over the hardest comparator in slow networks was +31 %, and R20b adds about +8 % over R19n in the simulator; 20 % leaves room for that to shrink and still be a large gain.
- No size threshold in normal networks: on this ladder the ceiling is about +1.1 %.
- At 1,000 windows per stratum the browser probability of big success is low, mainly because of the stalls-vs-BOLA NI cell and the start-up NI cells (sections 4.6 and 9.4). This is stated now.

---

## 7. Decision-quality measures (secondary family DQ)

"Smarter decisions" is measured by quantities that use the known trace capacity (the emulated link replays a known per-second capacity trace).

Per session; mean per stratum; same estimator as 4.4:
1. **Under-use time.** Seconds during which downloads are paused at the player's buffer target, the rung played is below the top rung, and the mean trace capacity of the next 10 s is at least the top-rung bitrate. Lower is better.
2. **Share of requests at the sustainable rung** r* (the highest rung whose bitrate is at most the mean trace capacity of the next 10 s). Higher is better. Shares below and above r*, and the table by capacity bin (< 1, 1-3, 3-6.6, 6.6-20, > 20 Mbit/s), are descriptive.
3. **Regret against a 10-s clairvoyant planner** (same per-segment Yin QoE weights and the simulator's player model). Lower is better. Share of requests equal to the planner's choice is descriptive.
4. Wasted bytes and first-rung choice given capacity: descriptive.

- **Tested family DQ-s:** measures 1, 2 and 3; contrasts R20b vs each comparator and R20b vs R19n; superiority, two-sided 0.05, Holm within the family: 15 cells per stratum.
- The DQ code is not part of `r20_verdict.py`. It must be written, tested on synthetic traces and on already-used R19 logs, and sha-pinned in the freeze manifest. **If it is not pinned at the freeze, the DQ family is reported as exploratory** with no claim, and this is disclosed. Reason: a measure written after the data is seen cannot be confirmatory.
- **Ramp trigger rate** (share of sessions in which the k=2 trigger fired), per stratum and ML arm, both runs, with Wilson intervals; and the share of R20b decisions with a non-zero weight shift. Descriptive.

---

## 8. Reporting (registered; whatever the result)

1. Both primary families in full, per run: every cell with advantage, 95 % interval, advantage-to-error ratio, p and Holm p.
2. Secondary families S1, T and DQ in full.
3. Per-month tables by stratum.
4. **Natural mix: one descriptive line** per contrast on the main metrics: natural_slow_share x slow advantage + (1 - natural_slow_share) x normal advantage. No test.
5. Achieved power at the pre-named planning effects of section 9 (`power_final.json`), with the run's own bootstrap SE. No observed-effect power.
6. Ramp trigger rate and lever activity (section 7).
7. Failures and imputations per arm and cause; re-played windows (count and reason); sensitivities: complete case, symmetric worst imputation, five other bootstrap seeds (20091 to 20095). Sensitivities never change a result.
8. k=1 latency and first-frame gap per arm (to show the harness fix worked); decision latency of each service-backed arm (p50, p90, p99, max) from the R20 run itself.
9. Simulator results side by side with the browser, never pooled.
10. Bytes and delivered bitrate per arm and stratum.

---

## 9. Sample size and power

### 9.1 Sizes (binding)

**Browser: 1,000 windows per stratum (2,000 windows, 12,000 sessions). Simulator: 4,000 windows per stratum (8,000 windows).** Fixed by DECISIONS 13:47 from worker capacity and the deadline, before any R20 data, not from a power target. The power below is what these sizes buy.

### 9.2 Inputs and assumptions

- Inputs: `pipeline/r20/power/power_inputs.json` (recording-clustered standard errors from committed R19 browser rows, R19 simulator rows and the R20b development rows; written by `power_inputs.py`). Table: `pipeline/r20/power/power_final.py` writes `power_final.json` and `power_final.txt`. Nothing was simulated or played for this.
- **Shrinkage:** R20b's development gain over R19n is halved (0.5 x simulator effect). Reasons: R20b is the best of seven settings on half A; half B was partly seen in scoping; browser gains were smaller than simulator gains in R19 for several metrics.
- **Browser noise for R20b vs R19n:** simulator SD doubled (x 2). Reason: two browser plays of the same decisions still differ (timing, TCP); the browser-to-simulator stall ratio was 1.5 to 2 in earlier rounds.
- **X vs a comparator, browser:** effect = R19 browser advantage of R19n over that comparator (+ 0.5 x simulator effect of R20b over R19n for X = R20b); SD = R19 browser SD. Start-up vs RobustMPC and Fugu: the simulator difference (0.000 s), because the harness artefact is removed (H1/H2).
- **X vs a comparator, simulator:** effect = simulator advantage of R19n (+ 0.5 x R20b's simulator gain over R19n for X = R20b); SD = simulator SD of X vs that comparator.
- **Critical value:** sup cells: the larger of the Bonferroni two-sided value over 64 cells (z 3.36) and the run's z bar (browser 2.81, simulator 4.0); NI cells: 3.36. Bonferroni is a lower bound on Holm's power. S1 cells: 1.96 (an upper bound, since Holm over 10 and the z bar lower it).
- Formula: power = Phi(effect / (SD / sqrt(n)) - critical value). NI cells: effect = planning difference + margin.

### 9.3 Power table: primary families

Each entry is the power for R20b / the power for R19n. "(NI)" marks a main-metric cell registered as not worse (section 4.2).

**Browser, 1,000 windows per stratum, slow networks.**

| metric | vs ThroughputRule | vs BOLA | vs RobustMPC | vs Fugu |
|---|---|---|---|---|
| share with a stall | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| mean VMAF | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| P.1203 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| stalls per session | 0.98 / 0.97 | 0.28 / 0.23 (NI) | 1.00 / 1.00 | 1.00 / 1.00 |
| Yin QoE | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| start-up (NI 0.25 s) | 0.59 / 0.59 | 0.61 / 0.61 | 1.00 / 1.00 | 1.00 / 1.00 |
| switches (NI 1.0) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| VMAF p5 (NI 1.0) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |

**Browser, 1,000 windows per stratum, normal networks.**

| metric | vs ThroughputRule | vs BOLA | vs RobustMPC | vs Fugu |
|---|---|---|---|---|
| share with a stall | 0.82 / 0.82 | 0.85 / 0.85 | 0.81 / 0.81 | 0.97 / 0.97 |
| mean VMAF | 0.30 / 0.24 | 0.75 / 0.71 | 1.00 / 1.00 | 1.00 / 1.00 (NI) |
| P.1203 | 0.90 / 0.89 | 0.97 / 0.96 | 1.00 / 1.00 | 0.98 / 0.97 |
| stalls per session | 0.65 / 0.65 | 1.00 / 1.00 (NI) | 0.73 / 0.73 | 0.74 / 0.74 |
| Yin QoE | 0.20 / 0.04 | 0.66 / 0.39 | 1.00 / 1.00 | 1.00 / 1.00 |
| start-up (NI 0.25 s) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| switches (NI 1.0) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| VMAF p5 (NI 1.0) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |

**Simulator, 4,000 windows per stratum, slow networks.**

| metric | vs ThroughputRule | vs BOLA | vs RobustMPC | vs Fugu |
|---|---|---|---|---|
| share with a stall | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| mean VMAF | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| P.1203 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| stalls per session | 1.00 / 1.00 | 1.00 / 1.00 (NI) | 1.00 / 1.00 | 1.00 / 1.00 |
| Yin QoE | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| start-up (NI 0.25 s) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| switches (NI 1.0) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| VMAF p5 (NI 1.0) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 0.43 / 0.78 |

**Simulator, 4,000 windows per stratum, normal networks.**

| metric | vs ThroughputRule | vs BOLA | vs RobustMPC | vs Fugu |
|---|---|---|---|---|
| share with a stall | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| mean VMAF | 0.93 / 0.90 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 (NI) |
| P.1203 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| stalls per session | 1.00 / 1.00 | 1.00 / 1.00 (NI) | 1.00 / 1.00 | 1.00 / 1.00 |
| Yin QoE | 0.99 / 0.95 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| start-up (NI 0.25 s) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| switches (NI 1.0) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| VMAF p5 (NI 1.0) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |

### 9.4 Probability that the whole primary family is won

Under the planning effects, as the product of the 64 cell powers. Cells are assumed independent; they are positively correlated, so the true probability is somewhat higher. The first number uses the Bonferroni critical values (a lower bound for Holm); the number in brackets uses Holm's last-step values (the z bar for superiority cells, 1.96 for NI cells; an upper bound).

| run | windows per stratum | slow: all 64 cells | slow: R20b's 32 / R19n's 32 | normal: all 64 cells | normal: R20b's 32 / R19n's 32 |
|---|---|---|---|---|---|
| browser | 1,000 | 0.008 [0.478] | 0.10 / 0.08 | 0.000 [0.001] | 0.00 / 0.00 |
| browser | 1,500 | 0.124 [0.806] | 0.38 / 0.32 | 0.002 [0.042] | 0.13 / 0.02 |
| browser | 2,000 | 0.388 [0.933] | 0.66 / 0.59 | 0.031 [0.165] | 0.39 / 0.08 |
| simulator | 4,000 | 0.340 [0.878] | 0.43 / 0.78 | 0.787 [0.787] | 0.92 / 0.85 |

**Smallest browser N per stratum in {1,000, 1,500, 2,000} with probability >= 0.8 of winning the whole family:** none, in either stratum, at the lower bound. At the upper bound, slow networks reach 0.81 at 1,500 and 0.93 at 2,000; normal networks stay below 0.2 at every listed N. The cells that hold it down are listed in 9.6.

### 9.5 Power table: secondary family S1 (R20b vs R19n)

Power per cell at two-sided 0.05 (z 1.96; an upper bound).

| metric | browser slow | browser normal | simulator slow | simulator normal |
|---|---|---|---|---|
| share with a stall (sup) | 0.02 | 0.00 | 0.01 | 0.00 |
| mean VMAF (sup) | 0.78 | 0.18 | 1.00 | 0.99 |
| P.1203 (sup) | 0.27 | 0.13 | 1.00 | 0.91 |
| stalls per session (sup) | 0.06 | 0.00 | 0.33 | 0.00 |
| Yin QoE (sup) | 0.99 | 0.20 | 1.00 | 0.99 |
| start-up (NI 0.25 s) | 1.00 | 1.00 | 1.00 | 1.00 |
| switches (NI 1.0) | 1.00 | 1.00 | 1.00 | 1.00 |
| VMAF p5 (NI 1.0) | 1.00 | 1.00 | 1.00 | 1.00 |
| share with a stall (NI 2 points) | 0.31 | 1.00 | 1.00 | 1.00 |
| stalls per session (NI 0.05) | 0.35 | 1.00 | 1.00 | 1.00 |

### 9.6 What this means, plainly

- **Simulator, 4,000 per stratum:** every primary cell has power of at least 0.90 except VMAF p5 NI vs Fugu in slow networks (0.43 for R20b, 0.78 for R19n). The whole family is won with probability 0.34 to 0.88 in slow networks (that one cell dominates) and about 0.79 in normal networks.
- **Browser, 1,000 per stratum, slow networks:** the wins on share with a stall, mean VMAF, P.1203 and Yin QoE are near certain. The stalls-vs-BOLA NI cell (0.28 / 0.23; its per-window SD is about 3 stalls) and the start-up NI cells vs ThroughputRule and BOLA (about 0.6) make the whole family unlikely: 0.008 to 0.48.
- **Browser, normal networks:** R19n's advantages over ThroughputRule and BOLA on Yin QoE and mean VMAF are small (about +0.26 % Yin QoE), so the whole family is near 0 at 1,000 and below 0.2 even at 2,000 per stratum.
- **No browser N in {1,000, 1,500, 2,000} gives 0.8 for the whole family at the lower bound** in either stratum (section 9.4). At the upper bound, slow networks reach 0.8 at 1,500.
- **R20b vs R19n:** in slow networks Yin QoE is well powered in both runs and mean VMAF in the simulator; in the browser, VMAF is 0.78 and the two stall NI cells about 0.3. In normal networks R20b cannot be shown better than R19n in the browser at this size.
- These limits come from the fixed sizes. They are stated before the draw so that a failed cell is read as "not shown at this size", not as evidence of no effect, and so that no size is changed after the data.

---

## 10. Title and ladder

The current ladder and the single R19 title (DECISIONS 14:00). A higher ladder or 4K titles needs new material, a new simulator ladder, new candidate development and a new prereg; that is a later round, not R20.

---

## 11. Kill rules, stop rules, single look

**Before the draw (kill):**
- Harness check fails (H1/H2 below, on already-used windows): no draw until fixed and re-checked.
- Identity check fails for any ML slot: no draw.
- `pipeline/r20/REGISTERED` missing or not matching: the draw tool refuses.

**During the run (outcome-blind):**
- Sizes are fixed. No interim analysis, no partial look, no reduced-N analysis.
- Progress is read from row counts and `row_sha256` only. The completeness tool writes counts only (audit OPS-1).
- Never-played sessions are re-played whole (as R19). Run time may be extended. N is not changed.
- If, after re-plays, HARNESS_PERSIST affects more than 2 % of the run's windows, that run's result is void (no claim), as R19.
- If any arm fails (class ARM) in more than 5 % of its sessions in a stratum, the result is still computed and that arm's failure rate is shown next to every contrast that uses it.

**Single look.** One binding verdict per run (browser; simulator): `r20_verdict.py --mode unseal` writes a once-only marker before computing and refuses if a marker or an earlier verdict exists. The DECISIONS unblock line must be on origin before it runs. The verdict prints all families at once.

**After the look:** no re-analysis under other rules. An independent recompute is required; tolerances: per-window metrics within 1e-6 relative; the same bootstrap draw (seed 20090) identical to 1e-9; booleans identical. For other bootstrap seeds, only "within Monte Carlo error" is claimed (audit RB2).

---

## 12. Every R19 audit fix, and where it is handled

| audit item | fix in R20 | section |
|---|---|---|
| F1 / EV1: start-up "gain" vs RobustMPC and Fugu was a harness artefact (first synchronous decision starts the adapter process, 160-200 ms) | **H1/H2:** for every arm, the adapter or decider is started and makes one discarded warm-up decision before the player clock starts. Check on already-used windows: decisions identical offline; median first frame minus segment-0 loaded differs by at most 20 ms between any two arms; k=1 decision latency median under 50 ms for every service-backed arm. | 3, 11 |
| M2: tail losses not reported | Tail family T, tested and reported | 5 |
| M3: natural mix | One descriptive line; strata reported separately | 2, 8.4 |
| M4: missing disclosures (re-plays, imputation, port caveats, excluded cells, byte and bitrate losses, abrDynamic) | Re-play count and reason; per-contrast imputation; port paragraph for Fugu and RobustMPC; no excluded cells (4.6 lists expected failures); bytes and delivered bitrate in every table; Dynamic not an arm, reason stated | 1, 3, 4, 8 |
| M5: over-claims | Fixed claim wording; "never claimed" list | 4.5 |
| C1: trigger rate and achieved power not reported | Trigger state logged; achieved power at pre-named effects | 7, 8 |
| N2: cold-first-download evidence thin | Trigger rate logged in both runs, by stratum | 7 |
| F2: fastSwitch asymmetry; off-replicate dropped | **Not run in the browser.** Reason: 12,000 more sessions would double the browser run before the deadline, and the replicate is descriptive only. The simulator ablation with the fastSwitch action off is run instead. Disclosed as a limit. | 1.2, 3 |
| F3: objective and tuning asymmetry | Arm names state objective and model; one sentence on tuning | 1 |
| F4 (fairness): Fugu port caveats | Port paragraph in every write-up | 8 |
| F5 / EV8: latency quoted from an old round | Latency from the R20 run | 8.8 |
| OPS-1: completeness check computed metrics | Completeness tool writes counts only; scores are computed only by the verdict after the unblock | 11 |
| RB2: cross-draw tolerance below Monte Carlo noise | B = 20,000; recompute tolerance only for the same draw | 4.4, 11 |
| Worker hardware not recorded | The report provenance must carry a worker hardware record (`env_hardware`: CPU, cores, RAM, OS and kernel, Python, image digest); the browser verdict refuses without it | 3 |
| F4 (format): data and code not available | The frozen kit is on the public repository at the registered commit. A tagged release with raw logs, per-session scores, verdict files and analysis code is made after the verdict. A DOI and a Puffer re-hosting decision need the owner; if not made, this is disclosed. | 13 |
| F1 (format): AI assistance not disclosed | Statement in section 14 and in every write-up | 14 |
| Scopus condition 1: external registration | The prereg commit is tagged and pushed, and its sha written to `pipeline/r20/REGISTERED`, before the draw. An OSF entry needs the owner's account; if none is made before the draw, this is disclosed (DECISIONS 14:00). | 13 |
| L1: forecaster training months on the written record only | The training day list is committed to the kit and pinned | 13 |
| C2: re-arm chain of markers | Any aborted or test unseal marker is listed with its sha in the report | 11 |
| EV2, EV5, EV9, EV10: scope | Limits paragraph: single title, constant delay, drop-tail queue, no loss or cross-traffic, local HTTP/1.1, one population, metric validity | 8 |

---

## 13. Registration, freeze and draw (order of commits)

1. This file, `realdash14/r20_verdict.py` and `pipeline/r20/power/` committed (branch `claude/r20-prereg`). Independent review.
2. **FREEZE commit** of this file, the R20 package, the kit (`claude/r20-kit`: draw tool, run script, harness fix, completeness tool, sealed check), the verdict code, the DQ code if ready (section 7) and the freeze manifest. DECISIONS "R20 FREEZE" entry with all shas.
3. Tag pushed; `pipeline/r20/REGISTERED` written with the freeze commit sha. OSF registration if the owner's account is available (otherwise disclosed).
4. Draw (one only). Data-only commit. Launch line in DECISIONS.
5. Browser and simulator runs. Completeness by counts. Unblock line. Single verdict per run. Independent recompute.
6. Results release.

---

## 14. AI-assistance statement

This pre-registration, the R20 development code and runs, the power calculation and the verdict code were written with an AI coding assistant (Anthropic Claude, used through Claude Code), under the owner's direction. The owner sets the decisions and is responsible for the content. An independent review is required before the freeze. The same statement, with the roles (drafting, code, number tracing, figures), goes into every write-up.

---

## 15. Disclosure: design history (reported in every write-up)

1. R15: look 1 FAILED; R18 FAILED on the start-up gate. R19n (derived from R15 after those failures) PASSED R19's bar (browser and simulator, 6,000 windows each; audit: the PASS stands).
2. R19's bar changed after R18 (disclosed in R19). R20's bar is new again: two strata, superiority on five main metrics, NI on three guards. It was written after R19's unsealed results and the audit were known; the R19 per-stratum effects shaped the power calculation and the size threshold.
3. R20 development (DECISIONS 10:00 and 13:20): on the 6,000 R19 windows; half A (even ids) for tuning, half B (odd ids) as a check. Scoping had already seen subsamples of half B. Seven settings tried on half A; R20a failed, R20c failed (VMAF p5 -0.61), R20b passed as the only passer. R20d was not run.
4. The odd ids not seen in scoping looked worse on stall tails for R20b than the full half B.
5. The development criterion was registered before the first full development run and not changed after.
6. The browser pilot was dropped for the deadline (DECISIONS 13:47); R20b enters on simulator evidence.
7. Sizes were set from capacity and the deadline, not from a power target (DECISIONS 13:47). Section 9 shows which cells they do not power.
8. Three DECISIONS entries of 2026-11-12 carried wrong clock times; corrected in the 13:36 entry.
9. The R19 trigger rate was replayed, not logged; R20 logs it.

---

## 16. Deviations policy

- Before the freeze: changes are normal edits, logged in DECISIONS.
- After the freeze and before the draw: a change is a dated amendment in DECISIONS (and on OSF if registered there) before the data it affects.
- After the draw: no change to hypotheses, margins, thresholds, families, estimator, B, seed or sizes. A rule-free code defect may be fixed only with the independent checker's written agreement, as R19. Every deviation is reported next to the result it affects, with the registered result also shown.
- Any analysis not in this file is labelled exploratory and makes no claim.

---

## 17. Resolution of the draft's OWNER DECISION items

| # | draft item | resolution | reason (one line) |
|---|---|---|---|
| 1 | dash.js Dynamic arm | not an arm | binding decision, DECISIONS 14:00 |
| 2 | final sample size | browser 1,000 per stratum, simulator 4,000 per stratum | binding decision, DECISIONS 13:47 |
| 3 | big-success thresholds | slow: all 19 sup cells won, stalls-vs-BOLA NI met, and Yin QoE gain >= 20 % vs the best comparator | coordinator instruction; leaves room for the R19 +31 % to shrink |
| 4 | higher ladder or 4K | current ladder | binding decision, DECISIONS 14:00 |
| 5 | new margins | switches 1.0; R20b vs R19n stall share 2 points and stalls 0.05; tail margins as section 5 | conservative: the stricter stall-share margin |
| 6 | fastSwitch-off replicate | simulator ablation only | browser replicate would double the run before the deadline; descriptive only |
| 7 | simulator role | binding at its own z bar (4.0); a level is claimed only if reached in both runs | conservative reading, as R19 |
| 8 | cells expected to fail | kept in the families | moving cells after the power table would weaken the claim |
| 9 | "smarter decisions" | secondary, reported next to the levels | coordinator instruction |
| 10 | family alpha | 0.05 two-sided per stratum family, Holm within | coordinator instruction; separate claims per stratum |
| 11 | archive and registration | tagged commit and `REGISTERED` before the draw; OSF and DOI if the owner's account is available, else disclosed | binding decision, DECISIONS 14:00 |
| 12 | go for pilot, freeze, draw | pilot dropped; go for freeze and draw given | DECISIONS 13:47 and 14:00 |
| - | draft's pilot rule (section 1.1) | removed | pilot dropped, DECISIONS 13:47 |
| - | draft's one-sided tests and 74-cell family | two-sided, 64 primary cells per stratum; R20b vs R19n moved to secondary S1 | coordinator instruction; R20b vs R19n under-powered at the fixed size |
| - | **V2:** stalls per session vs BOLA (both strata) and mean VMAF vs Fugu (normal) | registered as NI (margins 0.05 and 1.0 VMAF), never claimed as superiority | decided before any R20 data, from R19 results and the power table; same treatment as R19 gave stalls vs BOLA |

---

## Appendix A. Planning inputs (R19 browser, complete sessions, per stratum)

| stratum | arm | n | share with a stall | stalls / session | mean VMAF | P.1203 | Yin QoE | start-up (s) | switches | VMAF p5 |
|---|---|---|---|---|---|---|---|---|---|---|
| slow | R19n | 2,997 | 0.270 | 1.017 | 88.62 | 3.600 | 2,272 | 1.902 | 6.92 | 73.91 |
| slow | ThroughputRule | 3,000 | 0.562 | 1.558 | 83.04 | 3.043 | 1,728 | 1.800 | 16.64 | 63.18 |
| slow | BOLA | 3,000 | 0.562 | 1.218 | 80.75 | 2.956 | 1,612 | 1.803 | 17.60 | 53.09 |
| slow | RobustMPC | 2,998 | 0.859 | 3.443 | 83.72 | 2.742 | 1,401 | 2.044 | 20.01 | 62.58 |
| slow | Fugu | 2,970 | 0.898 | 6.717 | 87.68 | 2.641 | 1,584 | 1.984 | 21.96 | 72.10 |
| normal | R19n | 3,000 | 0.0037 | 0.004 | 97.19 | 4.482 | 5,650 | 0.630 | 1.37 | 94.53 |
| normal | ThroughputRule | 3,000 | 0.0240 | 0.039 | 97.11 | 4.460 | 5,636 | 0.599 | 1.94 | 94.08 |
| normal | BOLA | 3,000 | 0.0250 | 0.034 | 96.99 | 4.452 | 5,618 | 0.599 | 2.06 | 93.45 |
| normal | RobustMPC | 3,000 | 0.0263 | 0.069 | 96.87 | 4.411 | 5,364 | 0.771 | 6.52 | 92.61 |
| normal | Fugu | 3,000 | 0.0337 | 0.135 | 97.22 | 4.450 | 5,506 | 0.820 | 5.55 | 94.99 |

Start-up against RobustMPC and Fugu in this table contains the harness artefact (about 0.14 to 0.19 s).

## Appendix B. Verdict code self-test

`python realdash14/r20_verdict.py --selftest --r19-report DIR` runs (1) synthetic checks: Holm, derived metrics, imputation direction per contrast, HARNESS_PERSIST drop, determinism, family sizes 64 / 10 / 54, the V2 cell types (converted cells NI, the rest unchanged), a strong-effect case that reaches every level, a null case that wins no cell, and refusals (unclassified session, wrong N, incomplete NI input); (2) the R19 browser rows (arms `ml` and the four comparators only), where the R20 engine in the R19 configuration (pooled, one-sided, B 10,000, seed 19050) must reproduce `r19_verdict.json`: the 10 pooled primaries (advantage, SD, advantage-to-error ratio, interval, p, Holm p), the 12 pooled NI cells, and the per-stratum cells (`strata_primary`, `ni_by_stratum_descriptive`). The R19 report is rebuilt from the R19 worker branches with the R19 kit's `r19_report.py`.

Self-test run on 2026-11-12 (log: `pipeline/r20/verdict_selftest.txt`): **SELFTEST PASS**. The R19 report was rebuilt with `claude/r19-kit:realdash14/r19_report.py` from the R19 worker branches; its provenance equals the committed one (`verdict_input` OK, same branch tips, same draw-file shas, same failure classes); `scores.jsonl.gz` sha256 `5cfd8081...`, `windows.json` sha256 `bb273fc8...`. All 10 pooled primaries, min z 8.244061, the 12 pooled NI cells and the per-stratum cells match `r19_verdict.json` to 1e-9. No R20 data was used.
