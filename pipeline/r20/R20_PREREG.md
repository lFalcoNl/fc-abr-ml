# R20 pre-registration (version 3): R20 against every earlier version and every comparator, slow networks primary

Status: **FINAL TEXT for the freeze, version 3.2** (V3.2, 2026-11-13: candidate fixed as R20b, Pensieve disclosures and planning values, sizes recomputed; V3.1: section 2 draw pool and shortfall rule; V3 of the same day; V2 and V1 of 2026-11-12 are superseded; every change is listed in section 17). Written from `pipeline/r20/R20_PREREG_DRAFT.md`, the binding decisions in DECISIONS.md (entries of 2026-11-12 02:55, 10:00, 13:20, 13:45, 14:00, 13:36, 13:47, 14:20 and 2026-11-13 01:08 "R20 resumed" and 05:59 "candidate stays R20b", UTC+2), the R19 audit FINAL (2026-11-11 23:10) and `pipeline/r20/ops/KIT_BUILDER.md` v2. It becomes binding when its commit sha is written to `pipeline/r20/REGISTERED` and the DECISIONS "R20 FREEZE" entry is on origin (section 13). After that it does not change (section 16).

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

**Owner decisions (DECISIONS 2026-11-13 01:08 "R20 resumed", verbatim):** "Work on r20 autonomously and also add pensieve. R20 hsould win every previyus also and other competirts"; "No ask work autonomously".

**What they mean here:**
1. Every fix the R19 audit asked for is either built into the design or disclosed (section 12).
2. **Slow networks carry the primary superiority claim:** R20 against every other arm (the earlier versions R19n and R15, and the released comparators ThroughputRule, BOLA, RobustMPC, Fugu and Pensieve). **Normal networks carry a do-no-harm claim:** R20 not worse than any other arm. Reason: on the current ladder superiority in normal networks is out of reach at any affordable size (V2 power table; DECISIONS 2026-11-12 14:20 and 2026-11-13 01:08). This is decided from R19 results and the power table, not from R20 data.
3. "Win" is a hypothesis, not a promise. The thresholds are fixed here and the result is reported whichever way it falls.
4. The natural mix is one descriptive line. "Big success" has a size threshold fixed now (section 6). "Smarter decisions" is measured by registered secondary decision-quality measures (section 7).

**What R20 is not.** It is not a re-test of R19's bar. R19's PASS stands as recorded.

**Sealed data stays sealed.** No R20 code reads a path containing `reserve_fresh`, `holdout500`, `holdout14b`, `stageB500`, `stageB14`, `windows4_test`, `stagedata`, `results/stage` or `runs/stage`. The R19 name check is carried over as `realdash14/r20_sealed_check.py`; the verdict refuses to run if it, or `realdash14/sealed_guard.py`, is missing or fails.

---

## 1. Arms

Eight arms, all fixed.

| slot (row name) | arm | build and settings | role |
|---|---|---|---|
| `r20` | R20 = R20b (overlay `r20b_5`; row name `r20b` also accepted) | frozen package, section 1.1 | tested arm |
| `ml` | R19n | frozen, tree_sha256 `4c6f982e...` (unchanged since the R19 freeze) | earlier version |
| `r15` | R15 | frozen package, tree `b92fedba...`, exactly as in R18 | earlier version |
| `dashjs_throughput` | dash.js ThroughputRule | dash.js 4.7.4, released defaults | comparator |
| `dashjs_bola` | dash.js BOLA | dash.js 4.7.4, released defaults | comparator |
| `robustmpc` | Puffer RobustMPC (SSIM objective) | released Puffer code, as the R19 kit hashes | comparator |
| `fugu` | Puffer Fugu (released TTP model bbr-20220115-1) | released Puffer code and model, as the R19 kit hashes | comparator |
| `pensieve` | Pensieve | PyTorch port of the released code, **retrained on our ladder** on development-period windows (train6, 2022-01) | comparator |

- The dash.js and Puffer comparators run untuned, at their released defaults, exactly as in R19. Every write-up states this, and that R20, R19n and R15 were developed on this harness and these metrics (audit F3).
- **Pensieve is a primary-family comparator, by the owner's entry "R20 resumed" (DECISIONS 2026-11-13 01:08).** That entry overrides the earlier rule (DECISIONS 2026-11-03, the "comparators run default, generic code" rule of 16:35Z and the plan of 20:10Z) that a re-implemented comparator is descriptive only; DECISIONS 2026-11-13 05:59 records this. Every write-up says so.
- **Pensieve port (disclosed in every write-up; `pipeline/r20/pensieve/PENSIEVE_PORT.md` and `REVIEW.md` on origin/main):**
  - The released Pensieve code (TensorFlow 1, `hongzimao/pensieve` at commit `1120bb17`) cannot run here, so it was **re-implemented in PyTorch** with the same parameter names, shapes, initialisers, optimiser and losses. Check: the released checkpoint loaded into the port gives **identical bitrate sequences on all 142 released test traces** (mean QoE equal to the reported value). Only the forward pass and decision rule are verified; the training numerics cannot be compared with TensorFlow 1.
  - The released model was trained for a 6-rung, 4-s ladder and cannot act on ours. It was **retrained on our ladder** (8 rungs, 2 s segments, 50 segments, rebuffer penalty = top bitrate in Mbps by the paper's rule) on **train6: 916 windows (533 slow, 383 normal) of 2022-01-01 to 2022-01-14**, the development period the FC-ABR models were trained on, for 100,000 iterations; rule fixed before training: the last checkpoint is used (no picking on validation). **These months are outside the R20 pool** (section 2).
  - **dash.js fastSwitch replacement is modelled in the training environment**, because the R19 player re-requests buffered segments after an up-switch for every service-backed arm. This was decided after a diagnostic on 200 slow half-A R19 windows (already-used data); disclosed.
  - **Entropy schedule** from the released README (1.0 falling to 0.1 over 100,000 iterations), not the constant 0.5 in the released code; disclosed.
  - **Two training runs exist** (with and without the fastSwitch model). The arm is the fastSwitch run (actor sha256 `8c4672d4...`); the other is a descriptive sensitivity arm (`pensieve_norepl`, simulator only). The earlier owner rule "retrain once" is overridden by the "R20 resumed" entry; disclosed.
  - Validation was logged on 284 already-used rp13 and rp9 windows, logging only, never used to choose a model.
  - The model files, training logs and the browser adapter (branch `claude/r20-pensieve`, 0 disagreements with the simulator arm on 9,800 replayed decisions) are sha-pinned in the freeze manifest. A port paragraph goes into every write-up, as for Fugu and RobustMPC.
- dash.js Dynamic and R20d are not arms (DECISIONS 2026-11-12 14:00).
- The R19n slot keeps its R19 row name `ml`; the verdict also accepts `r19n`.

### 1.1 The R20 candidate

- **The candidate is fixed: R20 = R20b, overlay `r20b_5`** (DECISIONS 2026-11-13 05:59: development round 2 found no setting that passed every registered line on half B, so by the rule written before that run the candidate stays R20b). The overlay is named, with its sha256, in the DECISIONS "R20 FREEZE" entry and in the report provenance (`candidate_overlay`); the verdict refuses a report whose overlay is not `r20b_5`.
- **R20b** (`variants/configs/r20c/r20b_5.json`, sha256 `88a0298f...`). On top of R19n: for decisions k >= 3, the scenario weights over P05/P20/P50/P80 move from `[0.65, 0.25, 0.10, 0]` at 4 s of buffer or less to `[0.10, 0.20, 0.30, 0.40]` at 10 s or more. The planning values of section 9 are R20b's development values.
- Development round 2 (12 settings on half A; DECISIONS 2026-11-13 05:59) is disclosed in every write-up: its only eligible setting failed one registered line on half B (slow switches +1.03 against a limit of +1.0) and was not chosen. Half B is now spent for those levers.
- The candidate must pass the development criterion of DECISIONS 2026-11-12 10:00 (extended to the new arms) and the browser smoke and pilot on already-used windows before the freeze (DECISIONS 2026-11-13 01:08).
- **Frozen at the freeze commit** by byte-copy into the kit with sha256 checks. Any later change is a different arm and voids the round.
- **Known costs of R20b from development:** on the R19 windows, slow stratum, against R19n: share of sessions with a stall +0.82 points on half B (-0.26 on half A), VMAF p5 -0.33, switches +0.54, bytes +8 %; share of sessions over 5 s of stall +0.59 points [+0.15, +1.20] in the odd ids not seen in scoping.

### 1.2 Player settings (not identical across arms; disclosed)

As R19: the ML slots (R20, R19n, R15) set dash.js `fastSwitchEnabled` per decision and add a 1-second custom abandon rule. The comparators run dash.js defaults (Pensieve chooses rungs only). A browser fastSwitch-off replicate is not run (section 12, F2); the simulator ablation with the fastSwitch action off is run instead, descriptive only.

---

## 2. Data: one new draw from never-read months

**Pool.** The months of the 2025-2026 Puffer pool (2025-01 to 2026-10, without 2025-12) that no earlier step has read: minus the R19 draw months (`DRAW19.json` `draw_months`), minus any R19 reserve month substituted in, minus 2025-08 (R19 dry-run month, `EXCLUDED_MONTHS.json`), minus 2025-03 and 2026-10 (`pipeline/r20/draw/EXCLUDED_MONTHS_R20.json`: R19 preparation range-read 1 KB header prefixes of one object in each; coordinator ruling 2026-11-13: counted as used, the conservative reading), minus any month used for Pensieve training. **The pool is exactly 8 months** (2025-01, 2025-11, 2026-01, 2026-03, 2026-04, 2026-05, 2026-07, 2026-08 by the kit's pinned files; only month names, no content). The draw tool computes this set from sha-pinned files and asserts it is month-disjoint from every month used for training, development, earlier tests and R19. Pensieve is therefore trained on months outside this pool only.

**Recording exclusion.** Recordings of the R18 draw (`draw18.json`) and of the R19 draw (`draw19.json`), both sha-pinned, are excluded; this also excludes every development and smoke window.

**Algorithm.** `pipeline/r20/draw/draw20.py` with `DRAW20_PARAMS.json` (byte-identical to its version in the registered commit), **seed 20**, **8 draw months and 0 reserve months**, `KEEP_M` = 60,000:
1. Month order = `random.Random(20).sample(sorted(POOL20), 8)`, written to `DRAW20.json` before any download. With an 8-month pool every pool month is a draw month; the seed fixes only their order (quota remainders, shortfall order, browser fill order).
2. Per draw month: first week (days 01 to 07), puffer6 hash order, the first 60,000 kept windows, classified on the fly by the R19 stratum rule. (R19 kept 20,000; R19 months held 3.1 to 4.9 % slow windows, so 20,000 would give about 600 to 970 slow windows against a slow quota of 1,000 per month. `FEASIBILITY20.json`, from file listings only, expects every pool month to supply its quotas within 60,000 at the lowest R19 slow share.)
3. Per month, the first quota(8,000) eligible slow and the first quota(4,000) eligible normal windows in hash order; quota(n) = n // 8, plus 1 for the first n % 8 months in draw order (1,000 slow and 500 normal per month).
4. **Shortfall rule, with no reserve month:** pass 1, more slow windows from the kept prefixes of the other months, in the seeded month order; pass 2, windows from days 08 to the end of the draw months (marked as extension sets). There is no reserve substitution. If a month cannot be read, or slow windows are still missing after both passes, the draw stops: `DRAW20.json` stays as the record, no `draw20.json` (window list) is written, no window is played. The size is then lowered (or the rule changed) by a dated amendment in DECISIONS, decided from window counts only (no outcome exists), and `draw20.py` is restarted under the R19 restart rule (same seed, same order, restarts logged). Every shortfall step is logged in `DRAW20.json` and reported.
5. Browser tier: per month, the first quota(3,250) slow and quota(2,000) normal selected windows in (extension flag, hash position) order; a month that cannot supply its browser quota is filled from the next unflagged windows of that stratum in (month position, extension, hash) order (logged).
6. One draw only, as R19.
- **Simulator set: 8,000 slow + 4,000 normal windows. Browser set: 3,250 slow + 2,000 normal windows, a subset of the simulator set** (per month, the first windows of each stratum in hash order, equal quota per month). The kit's `DRAW20_PARAMS.json` must carry these values (V3.1 had 10,000 slow and 1,000 normal).
- The feasibility check runs on file listings before the freeze. A shortfall at draw time is handled only by the rule in step 4.
- The counts and the seed are fixed by this file; month quotas and file formats by the frozen draw tool.
- The draw tool refuses to run unless `pipeline/r20/REGISTERED` exists and holds the sha of the commit that contains this file.

**Strata.** Slow and normal by the R19 rule (`draw14.is_slow`, sha256 `426a8a1d...`). The strata have different sizes (section 9); each stratum is analysed on its own.

**Natural mix.** The slow share of the first 20,000 windows of each drawn first week (`natural_slow_share`) is recorded and used for exactly one descriptive line (section 8.4).

**Title and ladder.** The current single title and ladder of R19 (top rung mean 5,902 kbps).

---

## 3. Browser run and simulator run

**Browser.** Blind, interleaved, all eight arms on every browser window (5,250 windows, **42,000 sessions**), as R19 section 5. Arm order per window is a permutation seeded by the registered kit seed. Same page, decision service, dash.js 4.7.4, Chrome for Testing 141.0.7390.37, media and mahimahi build as R19, plus the harness fix H1/H2 (section 12).

**Simulator.** The R19 simulator procedure on all 12,000 simulator windows, all eight arms, rows written blind in shards. Also descriptive only: the 20 s request-timeout option as a sensitivity, and four ablations of the candidate (no start ramp; k=1 trigger instead of k=2; equal scenario weights; fastSwitch action off).

**Both runs are binding, each at its own z bar, as in R19** (browser 2.81, simulator 4.0; section 4.5). A level is claimed only when reached in both runs; a level reached in one run only is reported as "reached in the browser only" or "reached in the simulator only".

**Failure classes, re-plays, identity checks:** as R19 section 5. **Imputation of a failed session is per contrast:** an ARM failure of the first-named arm of a contrast gets, per metric, the worst value seen on that window over the arms that played it; an ARM failure of the second-named arm gets the best. A HARNESS_PERSIST session drops that window from the contrasts that use the arm. A window with no scored arm refuses the verdict.

---

## 4. Hypotheses

### 4.1 Families

- **F-slow (primary, superiority):** R20 against each of the 7 other arms, slow stratum. **F-normal (primary, do no harm):** R20 not worse than each of the 7 other arms, normal stratum.
- Each family is controlled at **two-sided alpha 0.05, Holm within the family**. The strata are never pooled for a decision.
- **Secondary families:** S1 (slow, R20 vs R19n and R15 on the stall metrics, section 4.4), R (replication: R19n vs the five released comparators, per stratum), T (tails, section 5), DQ (decision quality, section 7). Holm within each. They never change a primary result.

Main metrics: share of sessions with a stall; mean VMAF; P.1203 (mode 0, O.46); stalls per session; Yin QoE (bitrate form, R19 weights). Guard metrics (always NI): start-up time (0.25 s); switches per session (1.0); VMAF p5 (1.0).

### 4.2 F-slow: 51 cells

| R20 vs | superiority cells | NI cells | count |
|---|---|---|---|
| ThroughputRule, RobustMPC, Fugu (each) | all 5 main metrics | 3 guards | 3 x 8 = 24 |
| Pensieve | all 5 main metrics | start-up, VMAF p5 | 7 |
| BOLA | 4 main metrics | stalls per session (0.05) + 3 guards | 8 |
| R19n, R15 (each) | mean VMAF, Yin QoE | P.1203 (0.05) + 3 guards | 2 x 6 = 12 |
| **total** | **34** | **17** | **51** |

How the cell types were set (a rule applied mechanically to the planning effects, before any R20 data):
- **Stalls per session vs BOLA is NI (margin 0.05),** as in R19 and V2: R19 never claimed it as superiority.
- **A main-metric cell is superiority only if its planning power at 3,000 slow windows (Holm bound, browser) is at least 0.5;** otherwise it is an NI cell with the main-metric margin of section 4.3. This turns P.1203 vs R19n and vs R15 into NI cells (planning effect +0.0095 per window against an SD of about 0.44 in the browser).
- **R20 vs R19n and vs R15 on share with a stall and stalls per session are moved to secondary S1.** Their planning effect is about zero (development: -0.13 points and +0.016 stalls per session), so superiority is impossible, and an NI claim at the registered margins (2 points, 0.05) has power of only about 0.5 in the browser at 3,250 windows, because two browser plays of near-identical arms still differ by about 1.5 stalls per window (SD). Keeping them in F-slow would push the probability of winning the family to near 0 at any affordable size (section 9.4). They are tested and reported in S1, and **"R20 wins in slow networks" does not include a stall claim against R19n or R15**; every write-up says so.
- **Switches per session vs Pensieve is moved to secondary S1 as an expected loss (V3.2).** The same rule, applied to the guard cells: a guard NI cell whose planning power at 3,000 slow windows is below 0.5 cannot be met. In the simulator Pensieve makes about 2.9 switches per slow session against R19n's 6.7 (R20b adds about 0.5), so R20 is expected to switch about 4 times per session more than Pensieve, far beyond the 1.0 margin (power 0.00 at any size). Keeping it in F-slow would make the family impossible to win. **The loss is stated now, it is tested and reported in S1, and the headline wording names it** (section 4.6).

### 4.3 F-normal: 56 cells, all NI (do no harm)

R20 vs each of the 7 other arms, NI on all 8 metrics. Margins:

| metric | margin | basis in the R19 browser variances (normal stratum) |
|---|---|---|
| share of sessions with a stall | 2 points | V2 margin vs R19n; per-window SD of R19n vs a comparator 0.15 to 0.18, so 2 points is 0.11 to 0.13 SD; planned power >= 0.99 against every arm at 2,000 windows |
| stalls per session | 0.05 | R19 registered margin; SD 0.23 to 1.04 (0.05 to 0.22 SD); planned power 1.00 against every arm at 2,000 windows |
| mean VMAF | 0.5 point | half of R19's VMAF NI margin (1/12 of a just-noticeable difference); SD 0.27 to 1.66; zero-difference power 1.00 at 500 |
| P.1203 | 0.05 | about 1 % of the 1-5 scale; SD 0.15 to 0.21 (0.24 to 0.33 SD); zero-difference power 0.98 at 500 |
| Yin QoE | 50 | about 0.9 % of the normal-network mean (5,650); SD 182 to 332 (0.15 to 0.27 SD); the weakest planned cell is vs Pensieve (Pensieve is about 27 above R19n in normal networks): power 0.94 at 2,000 |
| start-up, switches, VMAF p5 | 0.25 s, 1.0, 1.0 | R19 margins (switches: V1) |

The margins are small against the gains R20 is expected to show over the comparators and are set so that a true difference of zero is shown "not worse" with high power at 2,000 windows. They are the same main-metric margins used for the NI cells of F-slow and S1.

### 4.4 Secondary families

- **S1 (slow, 5 cells):** R20 vs R19n and vs R15, NI on share with a stall (2 points) and stalls per session (0.05): browser power at 3,250 windows 0.46 to 0.53, simulator 1.00; R20 vs Pensieve, NI on switches per session (1.0): an expected loss (power 0.00).
- **R (replication, 40 cells per stratum):** R19n vs each of the five released comparators, 5 main + 3 guards, with the V2 cell types (stalls vs BOLA NI 0.05 in both strata; mean VMAF vs Fugu and vs Pensieve NI 1.0 in normal networks). Reported as a replication of R19 on new data, with the fixed harness.
- **T (tails, 42 cells per stratum):** section 5. **DQ:** section 7.

### 4.5 Test and estimator

- Paired per-window advantage; the mean per stratum. **Recording-clustered paired bootstrap:** recordings are resampled with replacement within the stratum (multinomial weights, numpy `default_rng`, chunks of 500: the arithmetic of analysis14's `Boot`). **B = 20,000, bootstrap seed 20090.** The same resamples are used for every cell of a stratum.
- Two-sided p for a superiority cell: p = min(1, 2 x min(P_low, P_high)), P_low = (1 + #{bootstrap mean <= 0}) / (B + 1), P_high = (1 + #{bootstrap mean >= 0}) / (B + 1).
- p for an NI cell: p = min(1, 2 x (1 + #{bootstrap mean + margin <= 0}) / (B + 1)) (the one-sided test at 0.025, matching a two-sided 95 % interval whose lower end is above minus the margin).
- Holm step-down over the cells of the family at 0.05.
- **A superiority cell is WON** when Holm-rejected, the advantage is positive and the advantage-to-error ratio is at least the run's z bar (**2.81 browser, 4.0 simulator**, as R19). A Holm-rejected superiority cell with a negative advantage is a **significant loss**.
- **An NI cell is MET** when Holm-rejected. The z bar applies to superiority cells only (as R19).
- Every cell is printed with advantage, 95 % interval, advantage-to-error ratio, p and Holm p.
- NI inputs must be complete: a missing value on a window that should have one refuses the verdict (as R19 M4).

### 4.6 Levels (registered wording)

Per run:
- **SLOW WIN:** every F-slow cell won or met (51 cells).
- **DO NO HARM:** every F-normal cell met (56 cells).
- **R20 WINS (headline):** SLOW WIN and DO NO HARM, **in both runs**. Wording: "In slow networks R20 was better than R19n, R15, ThroughputRule, BOLA, RobustMPC, Fugu and Pensieve on every registered main metric (not worse on stalls per session against BOLA and on P.1203 against R19n and R15; stalls against R19n and R15 are reported separately; R20 switched more often than Pensieve, as stated before the test), and in normal networks it was not worse than any of them."
- **BIG SUCCESS:** SLOW WIN and R20's slow-network Yin QoE gain over the best of the five released comparators is at least 20 % of that comparator's mean (section 6).
- Failure wording: "R20 does not reach <level> (<list of failed cells>)". Every cell of every family is shown, wins and losses alike.
- **Never claimed:** superiority from a cell that was not won; superiority from an NI cell; any pooled or natural-mix superiority; a level from one run as if it were both; a stall advantage over R19n or R15 from S1.
- The replication family R is reported with the R19 wording, never as part of an R20 level.

### 4.7 Cells expected to be the hardest (stated now, on evidence)

- Browser slow: mean VMAF vs R19n (power 0.87) and vs R15 (0.98); stalls per session NI vs BOLA (0.96).
- Simulator slow: VMAF p5 NI vs Fugu (0.89 at 8,000).
- Browser normal: Yin QoE NI vs Pensieve (0.94 at 2,000).
- Pensieve's planning values come from the simulator only (section 9.2); its browser behaviour is unknown, so every Pensieve cell carries more uncertainty than the table shows.
- S1: the stall NI cells vs R19n and R15 in the browser (about 0.5); switches vs Pensieve (expected loss).

---

## 5. Tail metrics (secondary family T, registered with direction)

| tail metric | direction | margin |
|---|---|---|
| start-up time, p90 | lower is better | 0.10 s |
| start-up time, p99 (worst 1 % of sessions) | lower is better | 0.50 s |
| stall time per session, p90 | lower is better | 0.50 s |
| stall time per session, p99 (worst 1 % of sessions) | lower is better | 1.0 s |
| share of sessions over 5 s of stall | lower is better | 1.0 point |
| longest single stall (mean per session) | lower is better | 0.50 s |

- Contrasts: R20 vs each of the 7 other arms: 7 x 6 = 42 NI cells per stratum, Holm within the family.
- A quantile is the inverse of the empirical distribution over the windows of the contrast; its bootstrap uses B 20,000 and seed 20090 over the recordings of the contrast's windows (the section 4.5 resamples whenever no window is dropped), taking the difference of the two quantiles in each resample. The mean-type cells use the section 4.5 resamples directly.
- Every tail cell is reported. Tail cells do not change a primary level; a tail cell not shown "not worse" is printed next to the primary result it qualifies.

---

## 6. "Big success": size threshold

- **Definition (registered):** SLOW WIN, and R20's Yin QoE gain over the best of the five released comparators (highest mean Yin QoE in the slow stratum of that run) is at least **20 %** of that comparator's mean (point estimate). The lower end of its 95 % interval is reported next to it (descriptive).
- Reason for 20 %: R19n's R19 browser Yin QoE gain over the hardest comparator in slow networks was +31 %, and R20b adds about +8 % over R19n in the simulator; 20 % leaves room for shrinkage. The earlier versions are not in this threshold: R20's expected gain over R19n is a few per cent, and that claim is carried by F-slow.
- **With Pensieve in the field, big success is unlikely (stated now).** In the simulator Pensieve has the highest slow-network Yin QoE of the five released comparators (about 2,325, against about 1,910 for ThroughputRule), and R20b's planned gain over it is about 11 %, below the 20 % threshold. The threshold is not changed.
- No size threshold in normal networks (ceiling about +1.1 % on this ladder).

---

## 7. Decision-quality measures (secondary family DQ)

"Smarter decisions" uses the known trace capacity (the emulated link replays a known per-second capacity trace).

Per session; mean per stratum; same estimator as 4.5:
1. **Under-use time.** Seconds during which downloads are paused at the buffer target, the rung played is below the top rung, and the mean trace capacity of the next 10 s is at least the top-rung bitrate. Lower is better.
2. **Share of requests at the sustainable rung** r* (highest rung whose bitrate is at most the mean trace capacity of the next 10 s). Higher is better. Shares below and above r* and the table by capacity bin (< 1, 1-3, 3-6.6, 6.6-20, > 20 Mbit/s) are descriptive.
3. **Regret against a 10-s clairvoyant planner** (same per-segment Yin QoE weights, the simulator's player model). Lower is better. Share of requests equal to the planner's choice is descriptive.
4. Wasted bytes and first-rung choice given capacity: descriptive.

- **Tested family DQ-s:** measures 1, 2 and 3; R20 vs each of the 7 other arms; superiority, two-sided 0.05, Holm within the family: 21 cells per stratum.
- The DQ code is not part of `r20_verdict.py`. It must be written, tested on synthetic traces and on already-used R19 logs, and sha-pinned in the freeze manifest. **If it is not pinned at the freeze, DQ is reported as exploratory** with no claim, and this is disclosed.
- **Ramp trigger rate** per stratum and ML arm, both runs, with Wilson intervals; share of R20 decisions with a non-zero weight shift. Descriptive.

---

## 8. Reporting (registered; whatever the result)

1. F-slow and F-normal in full, per run: every cell with advantage, 95 % interval, advantage-to-error ratio, p and Holm p.
2. Secondary families S1, R, T and DQ in full.
3. Per-month tables by stratum.
4. **Natural mix: one descriptive line** per contrast (R20 vs each other arm) on the main metrics: natural_slow_share x slow advantage + (1 - natural_slow_share) x normal advantage. No test.
5. Achieved power at the pre-named planning effects of section 9 (`power_v3.json`), with the run's own bootstrap SE. No observed-effect power.
6. Ramp trigger rate and lever activity (section 7).
7. Failures and imputations per arm and cause; re-played windows (count and reason); sensitivities: complete case, symmetric worst imputation, five other bootstrap seeds (20091 to 20095). Sensitivities never change a result.
8. k=1 latency and first-frame gap per arm (to show the harness fix worked); decision latency of each service-backed arm (p50, p90, p99, max) from the R20 run itself.
9. Simulator results side by side with the browser, never pooled.
10. Bytes and delivered bitrate per arm and stratum.
11. Pensieve: training traces (months, count), training log sha and the port paragraph.

---

## 9. Sample size and power

### 9.1 Sizes (binding)

| run | slow windows | normal windows | arms | sessions |
|---|---|---|---|---|
| browser | **3,250** | **2,000** | 8 | **(3,250 + 2,000) x 8 = 42,000** |
| simulator | **8,000** | **4,000** | 8 | 96,000 (simulated) |

- **Browser slow 3,250 (unchanged in V3.2):** the smallest size (in steps of 250) at which the probability of winning the whole F-slow family under the planning effects is at least 0.8 at the Holm bound (0.813). **None of 1,500, 2,000 and 3,000 reaches 0.8** (0.09, 0.31, 0.75).
- **Browser normal 2,000 (V3: 1,000):** the smallest size in {500, 1,000, 1,500, 1,750, 2,000, 2,500} with every F-normal NI cell at power >= 0.9 (smallest cell 0.942 at 2,000, Yin QoE vs Pensieve; 0.555 at 1,000, 0.896 at 1,750). This changed because Pensieve's planning values now come from its own simulator results.
- **Simulator slow 8,000 (V3: 10,000):** the smallest size (in steps of 2,000) with a family-win probability >= 0.8 at the Holm bound (0.889; 6,000 gives 0.731). It is held down by VMAF p5 NI vs Fugu. **Simulator normal 4,000** (family-win probability 1.00).
- These sizes are fixed before any R20 data.

### 9.2 Inputs and assumptions

- Inputs: `pipeline/r20/power/power_inputs.json` (recording-clustered standard errors from committed R19 browser rows, R19 simulator rows and the R20b development rows) and the R19n-minus-R15 simulator differences per stratum from `CONF19_SIM.json` (claude/r19-results d95e2a76; embedded with their source in the script). Script: `pipeline/r20/power/power_v3.py`, output `power_v3.json` and `power_v3.txt`. Nothing was simulated or played for this.
- **Shrinkage:** R20b's development gain over R19n is halved (0.5 x simulator effect).
- **R20 vs a dash.js or Puffer comparator, browser:** R19 browser advantage of R19n over it + 0.5 x R20b's simulator gain over R19n; SD = R19 browser SD. Start-up vs RobustMPC, Fugu and Pensieve: the simulator difference (harness artefact removed). **Simulator:** the same with simulator values.
- **R20 vs Pensieve (V3.2):** planning effect = R19n's simulator advantage over Pensieve (`PENSIEVE_PORT.md` section 6, R19 halves A and B weighted by window counts) + 0.5 x R20b's gain over R19n, used for both runs (Pensieve was not in the R19 browser run). Slow: R19n ahead by 160 Yin QoE (Pensieve about 6 % lower), 7.7 VMAF, 8.5 VMAF p5, 0.31 in share with a stall and 3.2 stalls per session (Pensieve 4 to 6 times R19n's stalls), but Pensieve makes 3.85 fewer switches. Normal: Pensieve ahead by 27 Yin QoE (+25 to +29), 0.07 VMAF and 0.38 VMAF p5; R19n ahead by 1.7 points in share with a stall and 0.033 stalls. P.1203 was not reported for Pensieve: it is planned as the VMAF difference times the P.1203-to-VMAF ratio of the R19n-minus-R15 simulator differences. **SD:** no Pensieve per-window rows are committed, so the SD is that of the R19 comparator whose simulator difference from R19n on that metric is closest to Pensieve's (browser SD for the browser, simulator SD for the simulator); for Yin QoE the SD measured from Pensieve's own confidence intervals (823 slow, 181 normal) is used in the simulator, and in the browser never below the proxy comparator's SD. Stated in every write-up.
- **R20 vs R19n:** 0.5 x simulator effect; browser SD = 2 x simulator SD, floored at 0.5 x the smallest R19 browser SD of R19n vs a comparator for that metric (two browser plays of near-identical arms are never noise-free). Simulator SD as measured.
- **R20 vs R15:** as vs R19n, plus the R19n-minus-R15 simulator advantage (the start-ramp effect: slow +11.4 Yin QoE, +0.022 VMAF, +0.0017 P.1203, -0.001 stalls, +0.067 fewer switches; normal +46.9 Yin QoE, +0.099 VMAF). Same SD as vs R19n. This is "R15 = R19n minus the ramp effect".
- **Critical values:** superiority cells: the larger of the Bonferroni two-sided value over the family (z 3.30 for 51 cells, 3.32 for 56) and the run's z bar; NI cells: the Bonferroni value. Bonferroni is a lower bound on Holm's power (the "Holm bound"). The upper bound uses the z bar (superiority) or 1.96 (NI).
- Formula: power = Phi(effect / (SD / sqrt(n)) - critical value); NI cells: effect = planning difference + margin.

### 9.3 Power per cell at the registered sizes

**Browser, slow networks, 3,250 windows (F-slow, 51 cells).** Entry: power of the cell; `NI` marks a main-metric not-worse cell, `S1` a cell in the secondary family.

| metric | vs R19n | vs R15 | vs Thr | vs BOLA | vs RobustMPC | vs Fugu | vs Pensieve |
|---|---|---|---|---|---|---|---|
| share with a stall | S1 | S1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| mean VMAF | 0.87 | 0.98 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| P.1203 | 1.00 NI | 1.00 NI | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| stalls per session | S1 | S1 | 1.00 | 0.96 NI | 1.00 | 1.00 | 1.00 |
| Yin QoE | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| start-up (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| switches (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | S1 |
| VMAF p5 (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

**Browser, normal networks, 2,000 windows (F-normal, all cells NI, 56 cells).** Entry: power of the cell; `NI` marks a main-metric not-worse cell, `S1` a cell in the secondary family.

| metric | vs R19n | vs R15 | vs Thr | vs BOLA | vs RobustMPC | vs Fugu | vs Pensieve |
|---|---|---|---|---|---|---|---|
| share with a stall | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| mean VMAF | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| P.1203 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| stalls per session | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Yin QoE | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.94 |
| start-up (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| switches (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| VMAF p5 (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

**Simulator, slow networks, 8,000 windows.** Entry: power of the cell; `NI` marks a main-metric not-worse cell, `S1` a cell in the secondary family.

| metric | vs R19n | vs R15 | vs Thr | vs BOLA | vs RobustMPC | vs Fugu | vs Pensieve |
|---|---|---|---|---|---|---|---|
| share with a stall | S1 | S1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| mean VMAF | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| P.1203 | 1.00 NI | 1.00 NI | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| stalls per session | S1 | S1 | 1.00 | 1.00 NI | 1.00 | 1.00 | 1.00 |
| Yin QoE | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| start-up (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| switches (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | S1 |
| VMAF p5 (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.89 | 1.00 |

**Simulator, normal networks, 4,000 windows.** Entry: power of the cell; `NI` marks a main-metric not-worse cell, `S1` a cell in the secondary family.

| metric | vs R19n | vs R15 | vs Thr | vs BOLA | vs RobustMPC | vs Fugu | vs Pensieve |
|---|---|---|---|---|---|---|---|
| share with a stall | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| mean VMAF | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| P.1203 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| stalls per session | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Yin QoE | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| start-up (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| switches (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| VMAF p5 (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

### 9.4 Probability that the whole primary family is won, and the sizes

Product of the cell powers under the planning effects. Cells are assumed independent; they are positively correlated, so the true value is somewhat higher. First number: Bonferroni critical values (the Holm bound, used for every decision); in brackets: Holm's last-step values (an upper bound).

| run | stratum | windows per stratum | cells | P(whole family won) | smallest NI-cell power |
|---|---|---|---|---|---|
| browser | slow | 1,500 | 51 | 0.094 [0.410] | 0.545 |
| browser | slow | 2,000 | 51 | 0.314 [0.661] | 0.739 |
| browser | slow | 3,000 | 51 | 0.746 [0.912] | 0.936 |
| browser | slow | 3,250 | 51 | 0.813 [0.939] | 0.957 |
| browser | slow | 3,500 | 51 | 0.864 [0.958] | 0.972 |
| browser | slow | 4,000 | 51 | 0.930 [0.980] | 0.988 |
| browser | normal | 500 | 56 | 0.107 [0.666] | 0.191 |
| browser | normal | 1,000 | 56 | 0.547 [0.933] | 0.555 |
| browser | normal | 1,500 | 56 | 0.820 [0.989] | 0.820 |
| browser | normal | 1,750 | 56 | 0.896 [0.996] | 0.896 |
| browser | normal | 2,000 | 56 | 0.942 [0.998] | 0.942 |
| browser | normal | 2,500 | 56 | 0.984 [1.000] | 0.984 |
| simulator | slow | 4,000 | 51 | 0.460 [0.892] | 0.460 |
| simulator | slow | 6,000 | 51 | 0.731 [0.975] | 0.731 |
| simulator | slow | 8,000 | 51 | 0.889 [0.995] | 0.889 |
| simulator | slow | 10,000 | 51 | 0.960 [0.999] | 0.960 |
| simulator | normal | 4,000 | 56 | 1.000 [1.000] | 1.000 |

### 9.5 What this means, plainly

- **Browser, slow networks, 3,250 windows:** R20 beats the five released comparators on the main metrics with near certainty under the planning effects, Pensieve included (Pensieve's slow-network stalls are 4 to 6 times R19n's). The cells that decide the family are mean VMAF vs R19n (0.87) and vs R15 (0.98) and stalls NI vs BOLA (0.96). The family is won with probability about 0.81 (Holm bound) to 0.94.
- **Browser, normal networks, 2,000 windows:** every do-no-harm cell has power of at least 0.94 (the weakest is Yin QoE vs Pensieve, which is slightly better than R19n in normal networks); the whole family about 0.94.
- **Simulator:** slow 8,000 windows, about 0.89 (VMAF p5 NI vs Fugu decides it); normal 4,000 windows, 1.00.
- **What is not claimed:** a stall advantage over R19n or R15 in slow networks (S1 power about 0.5 in the browser); fewer switches than Pensieve (an expected loss, S1).
- **Big success** is unlikely because of Pensieve (section 6).
- **The biggest uncertainty is not statistical:** Pensieve's planning values come from the simulator only, and its browser behaviour is unknown.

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
| M4: missing disclosures (re-plays, imputation, port caveats, excluded cells, byte and bitrate losses, abrDynamic) | Re-play count and reason; per-contrast imputation; port paragraph for Fugu, RobustMPC and Pensieve; no excluded cells (4.7 lists the hardest cells; S1 cells are tested and reported); bytes and delivered bitrate in every table; Dynamic not an arm, reason stated | 1, 3, 4, 8 |
| M5: over-claims | Fixed claim wording; "never claimed" list | 4.6 |
| C1: trigger rate and achieved power not reported | Trigger state logged; achieved power at pre-named effects | 7, 8 |
| N2: cold-first-download evidence thin | Trigger rate logged in both runs, by stratum | 7 |
| F2: fastSwitch asymmetry; off-replicate dropped | **Not run in the browser.** Reason: it would add about a third more browser sessions for a descriptive-only result. The simulator ablation with the fastSwitch action off is run instead. Disclosed as a limit. | 1.2, 3 |
| F3: objective and tuning asymmetry | Arm names state objective and model; one sentence on tuning | 1 |
| F4 (fairness): Fugu port caveats | Port paragraph in every write-up | 8 |
| F5 / EV8: latency quoted from an old round | Latency from the R20 run | 8.8 |
| OPS-1: completeness check computed metrics | Completeness tool writes counts only; scores are computed only by the verdict after the unblock | 11 |
| RB2: cross-draw tolerance below Monte Carlo noise | B = 20,000; recompute tolerance only for the same draw | 4.5, 11 |
| Worker hardware not recorded | The report provenance must carry a worker hardware record (`env_hardware`: CPU, cores, RAM, OS and kernel, Python, image digest); the browser verdict refuses without it | 3 |
| F4 (format): data and code not available | The frozen kit is on the public repository at the registered commit. A tagged release with raw logs, per-session scores, verdict files and analysis code is made after the verdict. A DOI and a Puffer re-hosting decision need the owner; if not made, this is disclosed. | 13 |
| F1 (format): AI assistance not disclosed | Statement in section 14 and in every write-up | 14 |
| More comparators (Scopus condition) | Pensieve added; R15 added as an earlier version | 1 |
| Scopus condition 1: external registration | The prereg commit is tagged and pushed, and its sha written to `pipeline/r20/REGISTERED`, before the draw. An OSF entry needs the owner's account; if none is made before the draw, this is disclosed (DECISIONS 14:00). | 13 |
| L1: forecaster training months on the written record only | The training day list is committed to the kit and pinned | 13 |
| C2: re-arm chain of markers | Any aborted or test unseal marker is listed with its sha in the report | 11 |
| EV2, EV5, EV9, EV10: scope | Limits paragraph: single title, constant delay, drop-tail queue, no loss or cross-traffic, local HTTP/1.1, one population, metric validity | 8 |

---

## 13. Registration, freeze and draw (order of commits)

1. This file, `realdash14/r20_verdict.py` and `pipeline/r20/power/` committed (branch `claude/r20-prereg`). Independent review.
2. Development round 2 done (candidate stays R20b) and Pensieve trained (DECISIONS 2026-11-13 05:59); browser smoke and pilot of R20b on already-used windows; Pensieve model and adapter pinned.
3. **FREEZE commit** of this file, the R20 package, the Pensieve model, the kit (`claude/r20-kit`: draw tool, run script, harness fix, completeness tool, sealed check), the verdict code, the DQ code if ready (section 7) and the freeze manifest. DECISIONS "R20 FREEZE" entry with all shas.
4. Tag pushed; `pipeline/r20/REGISTERED` written with the freeze commit sha. OSF registration if the owner's account is available (otherwise disclosed).
5. Draw (one only). Data-only commit. Launch line in DECISIONS.
6. Browser and simulator runs. Completeness by counts. Unblock line. Single verdict per run. Independent recompute.
7. Results release.

---

## 14. AI-assistance statement

This pre-registration, the R20 development code and runs, the power calculation and the verdict code were written with an AI coding assistant (Anthropic Claude, used through Claude Code), under the owner's direction. The owner sets the decisions and is responsible for the content. An independent review is required before the freeze. The same statement, with the roles (drafting, code, number tracing, figures), goes into every write-up.

---

## 15. Disclosure: design history (reported in every write-up)

1. R15: look 1 FAILED; R18 FAILED on the start-up gate. R19n (derived from R15 after those failures) PASSED R19's bar (browser and simulator, 6,000 windows each; audit: the PASS stands).
2. R19's bar changed after R18 (disclosed in R19). R20's bar is new again: superiority in slow networks against every other arm, do no harm in normal networks. It was written after R19's unsealed results and the audit were known; the R19 per-stratum effects shaped the power calculation and the size threshold.
3. R20 development (DECISIONS 10:00 and 13:20): on the 6,000 R19 windows; half A (even ids) for tuning, half B (odd ids) as a check. Scoping had already seen subsamples of half B. Seven settings tried on half A; R20a failed, R20c failed (VMAF p5 -0.61), R20b passed as the only passer. R20d was not run.
4. The odd ids not seen in scoping looked worse on stall tails for R20b than the full half B.
5. The development criterion was registered before the first full development run and not changed after.
6. Versions 1 and 2 of this file (2026-11-12) had both strata as superiority families at 1,000 browser windows per stratum; their power table showed the families could not be won (DECISIONS 2026-11-12 14:20). R20 was paused, then resumed with V3 (2026-11-13 01:08): slow networks primary, normal networks do no harm, R15 and Pensieve added, sizes from a power rule (section 9.1). No R20 data existed at any point.
7. The cell types of F-slow (section 4.2) were set by a rule applied to the planning effects; R20's stall cells against R19n and R15 were moved to a secondary family because they cannot be powered, and switches against Pensieve because it is an expected loss. This narrows the claim and is stated in every write-up.
8. Pensieve was added as a re-implemented, retrained comparator (section 1). Its planning values first used Fugu's (V3) and then its own simulator results (V3.2); the normal-network browser size rose from 1,000 to 2,000 and the simulator slow size fell from 10,000 to 8,000 as a result. Development round 2 did not replace R20b.
9. Three DECISIONS entries of 2026-11-12 carried wrong clock times; corrected in the 13:36 entry.
10. The R19 trigger rate was replayed, not logged; R20 logs it.

---

## 16. Deviations policy

- Before the freeze: changes are normal edits, logged in DECISIONS.
- After the freeze and before the draw: a change is a dated amendment in DECISIONS (and on OSF if registered there) before the data it affects.
- After the draw: no change to hypotheses, margins, thresholds, families, estimator, B, seed or sizes. A rule-free code defect may be fixed only with the independent checker's written agreement, as R19. Every deviation is reported next to the result it affects, with the registered result also shown.
- Any analysis not in this file is labelled exploratory and makes no claim.

---

## 17. Resolution of the draft's OWNER DECISION items, and changes between versions

| # | draft item | resolution | reason (one line) |
|---|---|---|---|
| 1 | dash.js Dynamic arm | not an arm | binding decision, DECISIONS 14:00 |
| - | arms | V3: 8 arms (R20, R19n, R15, ThroughputRule, BOLA, RobustMPC, Fugu, Pensieve) | owner, DECISIONS 2026-11-13 01:08 |
| 2 | final sample size | V3.2: browser 3,250 slow + 2,000 normal; simulator 8,000 slow + 4,000 normal (V3: 1,000 normal browser, 10,000 slow simulator) | power rule of section 9.1 (V1/V2: 1,000 / 4,000 per stratum, superseded) |
| 3 | big-success thresholds | V3: SLOW WIN and Yin QoE gain >= 20 % vs the best of the five released comparators | leaves room for the R19 +31 % to shrink |
| 4 | higher ladder or 4K | current ladder | binding decision, DECISIONS 14:00 |
| 5 | new margins | switches 1.0; main-metric NI margins of section 4.3 (stall share 2 points, stalls 0.05, VMAF 0.5, P.1203 0.05, Yin QoE 50); tail margins as section 5 | from R19 variances; the stricter stall-share margin |
| 6 | fastSwitch-off replicate | simulator ablation only | browser replicate would double the run before the deadline; descriptive only |
| 7 | simulator role | binding at its own z bar (4.0); a level is claimed only if reached in both runs | conservative reading, as R19 |
| 8 | cells expected to fail | kept in the families | moving cells after the power table would weaken the claim |
| 9 | "smarter decisions" | secondary, reported next to the levels | coordinator instruction |
| 10 | family alpha | 0.05 two-sided per stratum family, Holm within | coordinator instruction; separate claims per stratum |
| 11 | archive and registration | tagged commit and `REGISTERED` before the draw; OSF and DOI if the owner's account is available, else disclosed | binding decision, DECISIONS 14:00 |
| 12 | go for pilot, freeze, draw | V3: second development round, smoke and pilot on already-used windows before the freeze | DECISIONS 2026-11-13 01:08 (V1/V2 had dropped the pilot) |
| - | draft's pilot rule (section 1.1) | V3: restored as a pre-freeze step for the named candidate | DECISIONS 2026-11-13 01:08 |
| - | draft's one-sided tests and 74-cell family | V1/V2: two-sided, 64 primary cells per stratum, R20b vs R19n secondary; V3: two-sided, F-slow 52 and F-normal 56 cells | coordinator instruction; R20b vs R19n under-powered at the fixed size |
| - | **V2:** stalls per session vs BOLA (both strata) and mean VMAF vs Fugu (normal) | registered as NI (margins 0.05 and 1.0 VMAF), never claimed as superiority | decided before any R20 data, from R19 results and the power table; same treatment as R19 gave stalls vs BOLA |
| - | **V3:** families | F-slow superiority (R20 vs 7 arms, 52 cells); F-normal do no harm (56 NI cells); R19n vs comparators secondary replication | owner and coordinator, DECISIONS 2026-11-13 01:08; normal-stratum superiority out of reach (V2 power table) |
| - | **V3:** main-metric NI margins | share with a stall 2 points, stalls 0.05, VMAF 0.5, P.1203 0.05, Yin QoE 50 | from R19 variances (section 4.3) |
| - | **V3:** cell-type rule in F-slow | superiority only where planning power at 3,000 slow windows >= 0.5; P.1203 vs R19n/R15 NI; stalls vs R19n/R15 to secondary S1 | decided before any R20 data; the alternative (keep them) gives a family-win probability near 0 at any affordable size |
| - | **V3:** Pensieve planning values | Fugu's | Pensieve's effect on this harness is unknown |
| - | **V3.2:** candidate | fixed: R20 = R20b (`r20b_5`); the verdict refuses another overlay | DECISIONS 2026-11-13 05:59 |
| - | **V3.2:** Pensieve status and disclosures | primary-family comparator (overrides the 2026-11-03 rule that a re-implemented comparator is descriptive only); PyTorch port, retrained on train6, fastSwitch modelled, two runs, README entropy schedule | owner entry "R20 resumed"; DECISIONS 2026-11-13 05:59; `PENSIEVE_PORT.md`, `REVIEW.md` |
| - | **V3.2:** Pensieve planning values | its simulator results; SD from the closest R19 comparator (Yin QoE: its own CI) | replaces Fugu's values; sizes recomputed by the same rule |
| - | **V3.2:** switches vs Pensieve | moved to S1 as an expected loss, named in the headline wording | planning power 0.00; the guard-cell form of the V3 rule |
| - | **V3.2:** sizes | browser normal 2,000 (was 1,000); simulator slow 8,000 (was 10,000); browser slow 3,250 unchanged | same rule as V3 with the new Pensieve values |
| - | **V3.1:** draw pool and reserves | 8 months, 0 reserve months (2025-03 and 2026-10 counted as used), KEEP_M 60,000; shortfall rule without reserves (section 2, step 4) | coordinator ruling 2026-11-13; kit `EXCLUDED_MONTHS_R20.json`, `DRAW20_PARAMS.json` |
| - | **V3:** candidate | a parameter, named with sha256 in the freeze entry; section 9 recomputed if not R20b (superseded by V3.2) | second development round, DECISIONS 2026-11-13 01:08 |

---

## Appendix A. Planning inputs (R19 browser, complete sessions, per stratum; R15 and Pensieve were not in the R19 browser run)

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

`python realdash14/r20_verdict.py --selftest --r19-report DIR` runs (1) synthetic checks with all 8 arms: Holm, derived metrics, imputation direction per contrast, HARNESS_PERSIST drop, determinism, family sizes (F-slow 51, F-normal 56, S1 5, replication 40, tails 42), the V3.2 cell types, a strong-effect case that reaches SLOW WIN, DO NO HARM and BIG SUCCESS, a null case that wins no cell, the `r20b` row name, and refusals (unclassified session, wrong N, candidate overlay other than `r20b_5`, incomplete NI input); (2) the R19 browser rows (arms `ml` and the four R19 comparators only), where the R20 engine in the R19 configuration (pooled, one-sided, B 10,000, seed 19050) must reproduce `r19_verdict.json`: the 10 pooled primaries (advantage, SD, advantage-to-error ratio, interval, p, Holm p), the 12 pooled NI cells, and the per-stratum cells (`strata_primary`, `ni_by_stratum_descriptive`). The R19 report is rebuilt from the R19 worker branches with the R19 kit's `r19_report.py`; its provenance equals the committed one (`verdict_input` OK, same branch tips, same draw-file shas, same failure classes); `scores.jsonl.gz` sha256 `5cfd8081...`, `windows.json` sha256 `bb273fc8...`.

Self-test run on 2026-11-13 for V3.2 (log: `pipeline/r20/verdict_selftest.txt`): **SELFTEST PASS** (25 checks). All 10 pooled R19 primaries, min z 8.244061, the 12 pooled NI cells and the per-stratum cells match `r19_verdict.json` to 1e-9. No R20 data was used.
