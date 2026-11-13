# R20 pre-registration (version 4): R19n against an earlier version and five comparators, slow networks primary

Status: **FINAL TEXT for the freeze, version 4.1** (V4.1, 2026-11-13: disclosures only, no change to cells, sizes or thresholds; V4 of the same day: R19n is the only ML arm after R20b failed its last browser pilot; every change since V1 is listed in section 17). Written from `pipeline/r20/R20_PREREG_DRAFT.md`, the binding decisions in DECISIONS.md (entries of 2026-11-12 02:55, 10:00, 13:20, 13:45, 14:00, 13:36, 13:47, 14:20 and of 2026-11-13 01:08 "R20 resumed", 05:59 "candidate stays R20b", 09:11 "G1 fails", 10:24 "pilot 3 ready" and 11:37 "pilot 3 NOT passed", UTC+2), the R19 audit FINAL (2026-11-11 23:10) and `pipeline/r20/ops/KIT_BUILDER.md` v2. It becomes binding when its commit sha is written to `pipeline/r20/REGISTERED` and the DECISIONS "R20 FREEZE" entry is on origin (section 13). After that it does not change (section 16).

No R20 confirmatory data exists. No window of the never-read months has been listed (beyond month names and file sizes), drawn, downloaded or played. This file IS informed by all R19 outcomes (browser and simulator, unsealed), the R19 audit, the R19 descriptive statistics, the R20 development runs on the 6,000 R19 windows and the R20b browser pilots on already-used R19 windows (section 1.1).

Words used in this file:
- **advantage**: the per-window difference between two arms, signed so that a positive value means the first-named arm (R19n) is better.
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

**What happened to "new r20".** A stronger candidate (R20b) was developed and tested in the browser on already-used windows before any draw. It failed the last pilot's do-no-harm line in normal networks, so by the rule fixed before that pilot (DECISIONS 2026-11-13 09:11) and plan section 4.5, **R19n is the only ML arm of the confirmatory R20** (DECISIONS 2026-11-13 11:37). R20b's history is reported as background (section 1.1).

**What the round tests now:**
1. Every fix the R19 audit asked for is either built into the design or disclosed (section 12).
2. **Slow networks carry the primary superiority claim:** R19n against every other arm (the earlier version R15 and the released comparators ThroughputRule, BOLA, RobustMPC, Fugu and Pensieve). **Normal networks carry a do-no-harm claim:** R19n not worse than any other arm. Reason: on the current ladder superiority in normal networks is out of reach at any affordable size (V2 power table; DECISIONS 2026-11-12 14:20 and 2026-11-13 01:08).
3. This is a confirmatory replication of R19n on new data, with the harness fixed, against more comparators (Pensieve added) and against its own predecessor R15.
4. "Win" is a hypothesis, not a promise. The thresholds are fixed here and the result is reported whichever way it falls. The natural mix is one descriptive line. "Big success" has a size threshold fixed now (section 6). "Smarter decisions" is measured by registered secondary decision-quality measures (section 7).

**What R20 is not.** It is not a re-test of R19's bar. R19's PASS stands as recorded.

**Sealed data stays sealed.** No R20 code reads a path containing `reserve_fresh`, `holdout500`, `holdout14b`, `stageB500`, `stageB14`, `windows4_test`, `stagedata`, `results/stage` or `runs/stage`. The R19 name check is carried over as `realdash14/r20_sealed_check.py`; the verdict refuses to run if it, or `realdash14/sealed_guard.py`, is missing or fails.

---

## 1. Arms

Seven arms, all fixed.

| slot (row name) | arm | build and settings | role |
|---|---|---|---|
| `ml` | R19n | frozen, tree_sha256 `4c6f982e...` (unchanged since the R19 freeze); row name `r19n` also accepted | tested arm |
| `r15` | R15 | frozen package, tree `b92fedba...`, exactly as in R18 | earlier version |
| `dashjs_throughput` | dash.js ThroughputRule | dash.js 4.7.4, released defaults | comparator |
| `dashjs_bola` | dash.js BOLA | dash.js 4.7.4, released defaults | comparator |
| `robustmpc` | Puffer RobustMPC (SSIM objective) | released Puffer code, as the R19 kit hashes | comparator |
| `fugu` | Puffer Fugu (released TTP model bbr-20220115-1) | released Puffer code and model, as the R19 kit hashes | comparator |
| `pensieve` | Pensieve | PyTorch port of the released code, **retrained on our ladder** on development-period windows (train6, 2022-01) | comparator |

- The verdict refuses a report whose `ml` slot is not the R19n tree.
- The dash.js and Puffer comparators run untuned, at their released defaults, exactly as in R19. Every write-up states this, and that R19n and R15 were developed on this harness and these metrics (audit F3).
- **Decision-latency kernel (disclosed in every write-up).** In the browser decision service, `realdash14/fcabr_accel.py` replaces `fcabr.batch_search._transfer` at run time with a numba-compiled kernel (numba 0.61.2, nopython, `fastmath=False`, `error_model='numpy'`) that performs the same IEEE double operations in the same order, so its output is bit-identical. It is used for the two ML arms, R19n (`ml`) and R15 (`r15`), which share the batch search. The frozen fcabr files are unchanged and still verified (R19n tree `4c6f982e...`, R15 tree `b92fedba...`); only the module attribute is replaced in the running process, `install()` refuses unless the kernel matches the original on a check batch, and every row records it (`arms[slot].warmup.fcabr_accel`: module sha256, numba version). Workers install it with `sh pipeline/realdash14/r20_accel_setup.sh`. Identity proofs (`pipeline/r20/selfcheck/LATENCY.md` on `claude/r20-kit`; all 0 differences): 800 random and adversarial batches, 155,056 elements bitwise equal; exact-input replay of the pilot 2 browser sessions with and without the kernel (R19n 31,732 decisions, R15 2,332); R19 browser histories (143,097 decisions per arm) with and without the kernel. Effect: offline decision time on logged states, R19n p50 / p99 17.1 / 39.9 ms -> 9.5 / 23.6 ms. Reason: the R19n decision service had a browser p99 near the 50 ms smoke limit; the change shortens decisions and changes none.
- **Pensieve is a primary-family comparator, by the owner's entry "R20 resumed" (DECISIONS 2026-11-13 01:08).** That entry overrides the earlier rule (DECISIONS 2026-11-03, the "comparators run default, generic code" rule of 16:35Z and the plan of 20:10Z) that a re-implemented comparator is descriptive only; DECISIONS 2026-11-13 05:59 records this. Every write-up says so.
- **Pensieve port (disclosed in every write-up; `pipeline/r20/pensieve/PENSIEVE_PORT.md` and `REVIEW.md` on origin/main):**
  - The released Pensieve code (TensorFlow 1, `hongzimao/pensieve` at commit `1120bb17`) cannot run here, so it was **re-implemented in PyTorch** with the same parameter names, shapes, initialisers, optimiser and losses. Check: the released checkpoint loaded into the port gives **identical bitrate sequences on all 142 released test traces**. Only the forward pass and decision rule are verified; the training numerics cannot be compared with TensorFlow 1.
  - The released model was trained for a 6-rung, 4-s ladder and cannot act on ours. It was **retrained on our ladder** (8 rungs, 2 s segments, 50 segments, rebuffer penalty = top bitrate in Mbps by the paper's rule) on **train6: 916 windows (533 slow, 383 normal) of 2022-01-01 to 2022-01-14**, the development period the FC-ABR models were trained on, for 100,000 iterations; the last checkpoint is used (rule fixed before training). **These months are outside the R20 pool** (section 2).
  - **dash.js fastSwitch replacement is modelled in the training environment**, decided after a diagnostic on 200 slow half-A R19 windows (already-used data).
  - **Entropy schedule** from the released README (1.0 falling to 0.1 over 100,000 iterations), not the constant 0.5 in the released code.
  - **Two training runs exist** (with and without the fastSwitch model). The arm is the fastSwitch run (actor sha256 `8c4672d4...`); the other is a descriptive sensitivity arm (`pensieve_norepl`, simulator only). The earlier owner rule "retrain once" is overridden by the "R20 resumed" entry.
  - **Pensieve browser diagnosis (background; `pipeline/r20/pilot2/PENSIEVE_BROWSER_DIAG.md` on origin/main).** In pilot 2 Pensieve sat at rung 0 on 36.5 % of browser decisions against about 13 % in the simulator, with VMAF about 7.7 points lower. Diagnosis: **no port defect** (DECISIONS 2026-11-13 08:09). On identical inputs the browser adapter and the simulator arm build the same state and pick the same rung (0 differences in 31,661 decisions: 16,961 browser and 14,700 simulator; largest state difference 0.0). The difference comes from the browser's real network timing: segment 0 downloads about 1.56 times slower on a fresh connection (true for every arm), Pensieve's policy then picks rung 0 at k = 1 when segment-0 throughput is under about 1.2 Mbit/s, and rung 0 is nearly absorbing for it. Its 3 timeouts were large requests on links that had dropped to 50-650 kbps, which also hit Fugu and the ML arm in the same windows. This is reported as Pensieve's behaviour in the real player and is not corrected.
  - Model files, training logs and the browser adapter (0 disagreements with the simulator arm on 9,800 replayed decisions) are sha-pinned in the freeze manifest. A port paragraph goes into every write-up, as for Fugu and RobustMPC.
- dash.js Dynamic and R20d are not arms (DECISIONS 2026-11-12 14:00).

### 1.1 Background: the R20b candidate (not an arm)

- **R20b** (overlay `r20b_5`): on top of R19n, for decisions k >= 3 the scenario weights over P05/P20/P50/P80 move from `[0.65, 0.25, 0.10, 0]` at 4 s of buffer or less to `[0.10, 0.20, 0.30, 0.40]` at 10 s or more. It was the only passer of the registered simulator development criterion (DECISIONS 2026-11-12 13:20).
- Development round 2 (12 settings) found no setting passing every line on half B; R20b stayed the candidate (DECISIONS 2026-11-13 05:59). A design fix G1 (a goodput cap on the lever) failed the simulator criterion (slow VMAF +0.088 against the required +0.15) and was not used (09:11).
- **Browser pilots on already-used even-id windows:** pilot 2 (kit 24baf898; 40 smoke + 260 pilot windows) failed on three lines: S1 (2 arm errors of 320 smoke sessions, Fugu and Pensieve timeouts on one window), S5 (R20b decision p99 53.0 ms against 50 ms; R19n itself 50.9 ms) and P7 (one stalled normal session for R20b, none for R19n, in 60 normal windows), while every slow-network line passed (Yin QoE +9.4 % [+114, +224 per session], stalls per session -0.24 [-0.43, -0.06]); `pipeline/r20/pilot2/PILOT2_RESULT.md`. The latency failure led to the kernel of section 1 (applied to every ML arm, no decision changed); pilot 3 (300 windows disjoint from pilot 2, 1,620 sessions, 0 harness and 0 arm errors) passed every smoke line and every slow-network line (R20b minus R19n: Yin QoE +10.2 % [+7.9, +12.7], VMAF +0.12, stalls per session -0.12 [-0.24, -0.003], share with a stall -1.0 point) but **failed P7 in normal networks**: R20b stalled in about 5 of 120 normal sessions and R19n in none (share +4.2 points, stalls +0.05), with P.1203 -0.012 and switches +0.11 outside the margins. The simulator does not show this weakness (the lever spends a full buffer on rungs near link capacity; browser capacity drops then cause stalls).
- **By the rule fixed before pilot 3, R20b is not an arm** (plan section 4.5; DECISIONS 2026-11-13 11:37). Every write-up reports it as a candidate that won clearly in slow networks in two browser pilots but failed the do-no-harm line in normal networks. No confirmatory claim is made about R20b.

### 1.2 Player settings (not identical across arms; disclosed)

As R19: the ML slots (R19n, R15) set dash.js `fastSwitchEnabled` per decision and add a 1-second custom abandon rule. The comparators run dash.js defaults (Pensieve chooses rungs only). A browser fastSwitch-off replicate is not run (section 12, F2); the simulator ablation with the fastSwitch action off is run instead, descriptive only.

---

## 2. Data: one new draw from never-read months

**Pool.** The months of the 2025-2026 Puffer pool (2025-01 to 2026-10, without 2025-12) that no earlier step has read: minus the R19 draw months (`DRAW19.json` `draw_months`), minus any R19 reserve month substituted in, minus 2025-08 (R19 dry-run month, `EXCLUDED_MONTHS.json`), minus 2025-03 and 2026-10 (`pipeline/r20/draw/EXCLUDED_MONTHS_R20.json`: R19 preparation range-read 1 KB header prefixes of one object in each; coordinator ruling 2026-11-13: counted as used, the conservative reading), minus any month used for Pensieve training. **The pool is exactly 8 months** (2025-01, 2025-11, 2026-01, 2026-03, 2026-04, 2026-05, 2026-07, 2026-08 by the kit's pinned files; only month names, no content). The draw tool computes this set from sha-pinned files and asserts it is month-disjoint from every month used for training, development, earlier tests and R19. Pensieve is therefore trained on months outside this pool only.

**Recording exclusion.** Recordings of the R18 draw (`draw18.json`) and of the R19 draw (`draw19.json`), both sha-pinned, are excluded; this also excludes every development, smoke and pilot window.

**Algorithm.** `pipeline/r20/draw/draw20.py` with `DRAW20_PARAMS.json` (byte-identical to its version in the registered commit), **seed 20**, **8 draw months and 0 reserve months**, `KEEP_M` = 60,000:
1. Month order = `random.Random(20).sample(sorted(POOL20), 8)`, written to `DRAW20.json` before any download. With an 8-month pool every pool month is a draw month; the seed fixes only their order (quota remainders, shortfall order, browser fill order).
2. Per draw month: first week (days 01 to 07), puffer6 hash order, the first 60,000 kept windows, classified on the fly by the R19 stratum rule (R19 months held 3.1 to 4.9 % slow windows; `FEASIBILITY20.json`, from file listings only, expects every pool month to supply its quotas within 60,000 at the lowest R19 slow share).
3. Per month, the first quota(4,000) eligible slow and the first quota(4,000) eligible normal windows in hash order; quota(n) = n // 8, plus 1 for the first n % 8 months in draw order (500 slow and 500 normal per month).
4. **Shortfall rule, with no reserve month:** pass 1, more slow windows from the kept prefixes of the other months, in the seeded month order; pass 2, windows from days 08 to the end of the draw months (marked as extension sets). There is no reserve substitution. If a month cannot be read, or slow windows are still missing after both passes, the draw stops: `DRAW20.json` stays as the record, no `draw20.json` (window list) is written, no window is played. The size is then lowered (or the rule changed) by a dated amendment in DECISIONS, decided from window counts only (no outcome exists), and `draw20.py` is restarted under the R19 restart rule (same seed, same order, restarts logged). Every shortfall step is logged in `DRAW20.json` and reported.
5. Browser tier: per month, the first quota(3,500) slow and quota(3,250) normal selected windows in (extension flag, hash position) order (438 and 407 per month at most); a month that cannot supply its browser quota is filled from the next unflagged windows of that stratum in (month position, extension, hash) order (logged).
6. One draw only, as R19.
- **Simulator set: 4,000 slow + 4,000 normal windows. Browser set: 3,500 slow + 3,250 normal windows, a subset of the simulator set.** The kit's `DRAW20_PARAMS.json` must carry these values (V3.2 had 8,000 + 4,000 and 3,250 + 2,000).
- The feasibility check runs on file listings before the freeze. A shortfall at draw time is handled only by the rule in step 4.
- The draw tool refuses to run unless `pipeline/r20/REGISTERED` exists and holds the sha of the commit that contains this file.

**Strata.** Slow and normal by the R19 rule (`draw14.is_slow`, sha256 `426a8a1d...`). Each stratum is analysed on its own.

**Natural mix.** The slow share of the first 20,000 kept windows of each drawn first week (`natural_slow_share`) is recorded and used for exactly one descriptive line (section 8.4).

**Title and ladder.** The current single title and ladder of R19 (top rung mean 5,902 kbps).

---

## 3. Browser run and simulator run

**Browser.** Blind, interleaved, all seven arms on every browser window (6,750 windows, **47,250 sessions**), as R19 section 5. Arm order per window is a permutation seeded by the registered kit seed. Same page, decision service, dash.js 4.7.4, Chrome for Testing 141.0.7390.37, media and mahimahi build as R19, plus the harness fix H1/H2 (section 12).

**Simulator.** The R19 simulator procedure on all 8,000 simulator windows, all seven arms, rows written blind in shards. Also descriptive only: the 20 s request-timeout option as a sensitivity, and the `pensieve_norepl` sensitivity arm.

**Both runs are binding, each at its own z bar, as in R19** (browser 2.81, simulator 4.0; section 4.5). A level is claimed only when reached in both runs; a level reached in one run only is reported as "reached in the browser only" or "reached in the simulator only".

**Failure classes, re-plays, identity checks:** as R19 section 5. **Identity of the `ml` slot with R19n (S2):** the R19 browser logs do not carry the exact decision inputs (the buffer was read after the call; the playing flag is reconstructed), so replaying the R19 browser histories gives 17 mismatches in 143,097 decisions, all from that log reconstruction. The R20 kit logs the inputs exactly as sent; exact-input replay of the kit's own rows gives 0 mismatches (pilot 2: 0 of 31,732 decisions; pilot 3: 0 of 31,738). S2 is therefore read on exact-input replay of the run's own rows (decided before pilot 3, DECISIONS 2026-11-13 10:24); the R19-log replay is reported alongside without a pass role. **Imputation of a failed session is per contrast:** an ARM failure of R19n gets, per metric, the worst value seen on that window over the arms that played it; an ARM failure of the other arm gets the best. A HARNESS_PERSIST session drops that window from the contrasts that use the arm. A window with no scored arm refuses the verdict.

---

## 4. Hypotheses

### 4.1 Families

- **F-slow (primary, superiority):** R19n against each of the 6 other arms, slow stratum. **F-normal (primary, do no harm):** R19n not worse than each of the 6 other arms, normal stratum.
- Each family is controlled at **two-sided alpha 0.05, Holm within the family**. The strata are never pooled for a decision.
- **Secondary families:** S1 (slow, cells that cannot be met at the planned size or are expected losses, section 4.4), T (tails, section 5), DQ (decision quality, section 7). Holm within each. They never change a primary result.

Main metrics: share of sessions with a stall; mean VMAF; P.1203 (mode 0, O.46); stalls per session; Yin QoE (bitrate form, R19 weights). Guard metrics (always NI): start-up time (0.25 s); switches per session (1.0); VMAF p5 (1.0).

### 4.2 F-slow: 46 cells

| R19n vs | superiority cells | NI cells | count |
|---|---|---|---|
| ThroughputRule, RobustMPC, Fugu (each) | all 5 main metrics | 3 guards | 3 x 8 = 24 |
| BOLA | 4 main metrics | stalls per session (0.05) + 3 guards | 8 |
| Pensieve | all 5 main metrics | start-up, VMAF p5 | 7 |
| R15 | none | share with a stall (0.02), mean VMAF (0.5), P.1203 (0.05), Yin QoE (50) + 3 guards | 7 |
| **total** | **24** | **22** | **46** |

How the cell types were set (rules applied mechanically to the planning values of section 9.2, before any R20 data; `power_v4.py`, `cell_types`):
- **Stalls per session vs BOLA is NI (margin 0.05),** as in R19: R19 never claimed it as superiority.
- **A main-metric cell is superiority only if its planning power at 3,000 slow windows (Holm bound, browser) is at least 0.5;** otherwise it is an NI cell with the main-metric margin of section 4.3. **All R19n-vs-R15 main cells become NI:** their planning effects are the R19 simulator differences (slow: +11.4 Yin QoE, +0.022 VMAF, +0.0017 P.1203, -0.001 stalls), far too small to support superiority. So R20 can show that R19n is **not worse** than R15 in slow networks, not that it is better.
- **An NI cell whose planning power at 3,000 slow windows is below 0.5 moves to secondary S1:** stalls per session vs R15 (planning effect about 0; the browser per-window SD between near-identical arms is about 1.5 stalls, so a 0.05 margin has power 0.35 at 3,000) and switches vs Pensieve (an expected loss: in the simulator Pensieve makes about 2.9 switches per slow session against R19n's 6.7, far beyond the 1.0 margin; power 0.00 at any size). Keeping them in F-slow would make the family impossible to win. **Both are stated now, tested and reported in S1, and the headline wording names them** (section 4.6).

### 4.3 F-normal: 48 cells, all NI (do no harm)

R19n vs each of the 6 other arms, NI on all 8 metrics. Margins:

| metric | margin | basis in the R19 browser variances (normal stratum) |
|---|---|---|
| share of sessions with a stall | 2 points | per-window SD of R19n vs a comparator 0.15 to 0.18, so 2 points is 0.11 to 0.13 SD; planned power 1.00 against every arm at 3,250 windows |
| stalls per session | 0.05 | R19 registered margin; SD 0.23 to 1.04 (0.05 to 0.22 SD); planned power 1.00 against every arm |
| mean VMAF | 0.5 point | half of R19's VMAF NI margin (1/12 of a just-noticeable difference); SD 0.27 to 1.66 |
| P.1203 | 0.05 | about 1 % of the 1-5 scale; SD 0.15 to 0.21 (0.24 to 0.33 SD) |
| Yin QoE | 50 | about 0.9 % of the normal-network mean (5,650); SD 182 to 332 (0.15 to 0.27 SD); the weakest planned cell is vs Pensieve (Pensieve is about 27 above R19n in normal networks): power 0.92 at 3,250 |
| start-up, switches, VMAF p5 | 0.25 s, 1.0, 1.0 | R19 margins (switches: V1) |

The margins are the same main-metric margins used for the NI cells of F-slow and S1.

### 4.4 Secondary families

- **S1 (slow, 2 cells):** R19n vs R15, NI on stalls per session (0.05): browser power about 0.4 at 3,500, simulator 1.00; R19n vs Pensieve, NI on switches per session (1.0): an expected loss (power 0.00).
- **T (tails, 36 cells per stratum):** section 5. **DQ:** section 7.
- There is no separate replication family: R19n vs the released comparators is now the primary family itself.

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
- **SLOW WIN:** every F-slow cell won or met (46 cells).
- **DO NO HARM:** every F-normal cell met (48 cells).
- **R19n WINS (headline):** SLOW WIN and DO NO HARM, **in both runs**. Wording: "In slow networks R19n was better than ThroughputRule, BOLA, RobustMPC, Fugu and Pensieve on every registered main metric (not worse on stalls per session against BOLA; Pensieve switched less often, as stated before the test) and not worse than its predecessor R15; in normal networks it was not worse than any of them."
- **BIG SUCCESS:** SLOW WIN and R19n's slow-network Yin QoE gain over the best of the five released comparators is at least 20 % of that comparator's mean (section 6).
- Failure wording: "R19n does not reach <level> (<list of failed cells>)". Every cell of every family is shown, wins and losses alike.
- **Never claimed:** superiority from a cell that was not won; superiority from an NI cell (in particular, no superiority over R15 is claimed); any pooled or natural-mix superiority; a level from one run as if it were both; anything about R20b from this test.

### 4.7 Cells expected to be the hardest (stated now, on evidence)

- Browser slow: share with a stall NI vs R15 (power 0.85 at 3,500; R19n and R15 differ only in the start ramp); stalls per session NI vs BOLA (0.95).
- Browser normal: Yin QoE NI vs Pensieve (0.92 at 3,250).
- Simulator slow: VMAF p5 NI vs Fugu (0.81 at 4,000).
- Pensieve's planning values come from the simulator only (section 9.2); its browser behaviour differs (section 1), so every Pensieve cell carries more uncertainty than the table shows.
- S1: stalls per session vs R15 in the browser (about 0.4); switches vs Pensieve (expected loss).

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

- Contrasts: R19n vs each of the 6 other arms: 6 x 6 = 36 NI cells per stratum, Holm within the family.
- A quantile is the inverse of the empirical distribution over the windows of the contrast; its bootstrap uses B 20,000 and seed 20090 over the recordings of the contrast's windows (the section 4.5 resamples whenever no window is dropped), taking the difference of the two quantiles in each resample. The mean-type cells use the section 4.5 resamples directly.
- Every tail cell is reported. Tail cells do not change a primary level; a tail cell not shown "not worse" is printed next to the primary result it qualifies.

---

## 6. "Big success": size threshold

- **Definition (registered):** SLOW WIN, and R19n's Yin QoE gain over the best of the five released comparators (highest mean Yin QoE in the slow stratum of that run) is at least **20 %** of that comparator's mean (point estimate). The lower end of its 95 % interval is reported next to it (descriptive).
- Reason for 20 %: R19n's R19 browser Yin QoE gain over the hardest comparator in slow networks was +31 % (ThroughputRule).
- **With Pensieve in the field, big success is unlikely (stated now).** In the simulator Pensieve has the highest slow-network Yin QoE of the five released comparators (about 2,325, against about 1,910 for ThroughputRule), and R19n's planned gain over it is about 7 %. The threshold is not changed. R15 is not in this threshold.
- No size threshold in normal networks (ceiling about +1.1 % on this ladder).

---

## 7. Decision-quality measures (secondary family DQ)

"Smarter decisions" uses the known trace capacity (the emulated link replays a known per-second capacity trace).

Per session; mean per stratum; same estimator as 4.5:
1. **Under-use time.** Seconds during which downloads are paused at the buffer target, the rung played is below the top rung, and the mean trace capacity of the next 10 s is at least the top-rung bitrate. Lower is better.
2. **Share of requests at the sustainable rung** r* (highest rung whose bitrate is at most the mean trace capacity of the next 10 s). Higher is better. Shares below and above r* and the table by capacity bin (< 1, 1-3, 3-6.6, 6.6-20, > 20 Mbit/s) are descriptive.
3. **Regret against a 10-s clairvoyant planner** (same per-segment Yin QoE weights, the simulator's player model). Lower is better. Share of requests equal to the planner's choice is descriptive.
4. Wasted bytes and first-rung choice given capacity: descriptive.

- **Tested family DQ-s:** measures 1, 2 and 3; R19n vs each of the 6 other arms; superiority, two-sided 0.05, Holm within the family: 18 cells per stratum.
- The DQ code is not part of `r20_verdict.py`. It must be written, tested on synthetic traces and on already-used R19 logs, and sha-pinned in the freeze manifest. **If it is not pinned at the freeze, DQ is reported as exploratory** with no claim, and this is disclosed.
- **Ramp trigger rate** per stratum for R19n (and R15, where the ramp does not exist, as a check), both runs, with Wilson intervals. Descriptive.

---

## 8. Reporting (registered; whatever the result)

1. F-slow and F-normal in full, per run: every cell with advantage, 95 % interval, advantage-to-error ratio, p and Holm p.
2. Secondary families S1, T and DQ in full.
3. Per-month tables by stratum.
4. **Natural mix: one descriptive line** per contrast (R19n vs each other arm) on the main metrics: natural_slow_share x slow advantage + (1 - natural_slow_share) x normal advantage. No test.
5. Achieved power at the pre-named planning effects of section 9 (`power_v4.json`), with the run's own bootstrap SE. No observed-effect power.
6. Ramp trigger rate (section 7).
7. Failures and imputations per arm and cause; re-played windows (count and reason); sensitivities: complete case, symmetric worst imputation, five other bootstrap seeds (20091 to 20095). Sensitivities never change a result.
8. k=1 latency and first-frame gap per arm (to show the harness fix worked); decision latency of each service-backed arm (p50, p90, p99, max) from the R20 run itself.
9. Simulator results side by side with the browser, never pooled.
10. Bytes and delivered bitrate per arm and stratum.
11. Pensieve: training traces, training log sha and the port paragraph. R20b: the background of section 1.1.

---

## 9. Sample size and power

### 9.1 Sizes (binding)

| run | slow windows | normal windows | arms | sessions |
|---|---|---|---|---|
| browser | **3,500** | **3,250** | 7 | **(3,500 + 3,250) x 7 = 47,250** |
| simulator | **4,000** | **4,000** | 7 | 56,000 (simulated) |

- **Browser slow 3,500:** the smallest size (in steps of 250 from 3,000; 500 below) at which the probability of winning the whole F-slow family under the planning effects is at least 0.8 at the Holm bound (0.803; 3,250 gives 0.747, 3,000 gives 0.680). It is held down by share with a stall NI vs R15.
- **Browser normal 3,250:** the smallest size with every F-normal NI cell at power >= 0.9 (smallest cell 0.923 at 3,250, Yin QoE vs Pensieve; 0.893 at 3,000, 0.660 at 2,000).
- **Simulator slow 4,000:** the smallest size (in steps of 2,000) with a family-win probability >= 0.8 at the Holm bound (0.808; held down by VMAF p5 NI vs Fugu). **Simulator normal 4,000:** 2,000 already gives every NI cell power >= 0.99, but the browser set must be a subset of the simulator set, so the simulator normal set is at least 3,250; 4,000 keeps the equal 500-per-month quota.
- These sizes are fixed before any R20 data.

### 9.2 Inputs and assumptions

- Inputs: `pipeline/r20/power/power_inputs.json` (recording-clustered standard errors from committed R19 browser rows and R19 simulator rows), the R19n-minus-R15 simulator differences and confidence intervals per stratum from `CONF19_SIM.json` (claude/r19-results d95e2a76) and Pensieve's simulator results (`PENSIEVE_PORT.md` section 6), both embedded with their sources in the script. Script: `pipeline/r20/power/power_v4.py`, output `power_v4.json` and `power_v4.txt`. Nothing was simulated or played for this.
- **No shrinkage:** R19n is the arm that was measured in R19 (browser and simulator).
- **R19n vs ThroughputRule, BOLA, RobustMPC, Fugu:** browser = R19 browser advantage and SD; start-up vs RobustMPC and Fugu: the simulator difference (harness artefact removed). Simulator = R19 simulator advantage and SD.
- **R19n vs R15:** the R19n-minus-R15 simulator difference (the start-ramp effect; slow +11.4 Yin QoE, +0.022 VMAF, +0.0017 P.1203, -0.001 stalls, 0.067 fewer switches, +0.08 VMAF p5; normal +46.9 Yin QoE, +0.099 VMAF); SD from its confidence interval; browser SD = 2 x simulator SD, floored at 0.5 x the smallest R19 browser SD of R19n vs a comparator for that metric (two browser plays of near-identical arms are never noise-free).
- **R19n vs Pensieve:** R19n's simulator advantage over Pensieve (R19 halves A and B weighted by window counts), used for both runs (Pensieve was not in the R19 browser run). Slow: R19n ahead by 160 Yin QoE (Pensieve about 6 % lower), 7.7 VMAF, 8.5 VMAF p5, 0.31 in share with a stall and 3.2 stalls per session (Pensieve 4 to 6 times R19n's stalls); Pensieve makes 3.85 fewer switches. Normal: Pensieve ahead by 27 Yin QoE, 0.07 VMAF and 0.38 VMAF p5; R19n ahead by 1.7 points in share with a stall and 0.033 stalls. P.1203 (not reported for Pensieve) = VMAF difference x the P.1203-to-VMAF ratio of the R19n-minus-R15 differences. **SD:** no Pensieve per-window rows are committed, so the SD is that of the R19 comparator whose simulator difference from R19n on that metric is closest to Pensieve's (browser SD for the browser, simulator SD for the simulator); for Yin QoE the SD measured from Pensieve's own confidence intervals (823 slow, 181 normal) in the simulator, and in the browser never below the proxy comparator's SD.
- **Critical values:** superiority cells: the larger of the Bonferroni two-sided value over the family (z 3.27 for 46 cells, 3.28 for 48) and the run's z bar; NI cells: the Bonferroni value. Bonferroni is a lower bound on Holm's power (the "Holm bound"). The upper bound uses the z bar (superiority) or 1.96 (NI).
- Formula: power = Phi(effect / (SD / sqrt(n)) - critical value); NI cells: effect = planning difference + margin.

### 9.3 Power per cell at the registered sizes

**Browser, slow networks, 3,500 windows (F-slow, 46 cells).** Entry: power of the cell; `NI` marks a main-metric not-worse cell, `S1` a cell in the secondary family.

| metric | vs R15 | vs Thr | vs BOLA | vs RobustMPC | vs Fugu | vs Pensieve |
|---|---|---|---|---|---|---|
| share with a stall | 0.85 NI | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| mean VMAF | 1.00 NI | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| P.1203 | 1.00 NI | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| stalls per session | S1 | 1.00 | 0.95 NI | 1.00 | 1.00 | 1.00 |
| Yin QoE | 1.00 NI | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| start-up (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| switches (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | S1 |
| VMAF p5 (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

**Browser, normal networks, 3,250 windows (F-normal, all cells NI, 48 cells).** Entry: power of the cell; `NI` marks a main-metric not-worse cell, `S1` a cell in the secondary family.

| metric | vs R15 | vs Thr | vs BOLA | vs RobustMPC | vs Fugu | vs Pensieve |
|---|---|---|---|---|---|---|
| share with a stall | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| mean VMAF | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| P.1203 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| stalls per session | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Yin QoE | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.92 |
| start-up (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| switches (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| VMAF p5 (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

**Simulator, slow networks, 4,000 windows.** Entry: power of the cell; `NI` marks a main-metric not-worse cell, `S1` a cell in the secondary family.

| metric | vs R15 | vs Thr | vs BOLA | vs RobustMPC | vs Fugu | vs Pensieve |
|---|---|---|---|---|---|---|
| share with a stall | 1.00 NI | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| mean VMAF | 1.00 NI | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| P.1203 | 1.00 NI | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| stalls per session | S1 | 1.00 | 1.00 NI | 1.00 | 1.00 | 1.00 |
| Yin QoE | 1.00 NI | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| start-up (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| switches (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | S1 |
| VMAF p5 (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 0.81 | 1.00 |

**Simulator, normal networks, 2,000 windows (the registered 4,000 is larger).** Entry: power of the cell; `NI` marks a main-metric not-worse cell, `S1` a cell in the secondary family.

| metric | vs R15 | vs Thr | vs BOLA | vs RobustMPC | vs Fugu | vs Pensieve |
|---|---|---|---|---|---|---|
| share with a stall | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| mean VMAF | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| P.1203 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| stalls per session | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Yin QoE | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 |
| start-up (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| switches (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| VMAF p5 (NI) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

### 9.4 Probability that the whole primary family is won, and the sizes

Product of the cell powers under the planning effects. Cells are assumed independent; they are positively correlated, so the true value is somewhat higher. First number: Bonferroni critical values (the Holm bound, used for every decision); in brackets: Holm's last-step values (an upper bound).

| run | stratum | windows per stratum | cells | P(whole family won) | smallest NI-cell power |
|---|---|---|---|---|---|
| browser | slow | 1,000 | 46 | 0.017 [0.421] | 0.165 |
| browser | slow | 1,500 | 46 | 0.118 [0.707] | 0.323 |
| browser | slow | 2,000 | 46 | 0.307 [0.862] | 0.490 |
| browser | slow | 2,500 | 46 | 0.510 [0.938] | 0.640 |
| browser | slow | 3,000 | 46 | 0.680 [0.973] | 0.759 |
| browser | slow | 3,250 | 46 | 0.747 [0.982] | 0.807 |
| browser | slow | 3,500 | 46 | 0.803 [0.988] | 0.846 |
| browser | slow | 4,000 | 46 | 0.884 [0.995] | 0.906 |
| browser | normal | 500 | 48 | 0.044 [0.440] | 0.076 |
| browser | normal | 1,000 | 48 | 0.248 [0.742] | 0.252 |
| browser | normal | 1,500 | 48 | 0.467 [0.892] | 0.467 |
| browser | normal | 2,000 | 48 | 0.660 [0.958] | 0.660 |
| browser | normal | 2,500 | 48 | 0.802 [0.985] | 0.802 |
| browser | normal | 3,000 | 48 | 0.893 [0.995] | 0.893 |
| browser | normal | 3,250 | 48 | 0.923 [0.997] | 0.923 |
| browser | normal | 3,500 | 48 | 0.946 [0.998] | 0.946 |
| browser | normal | 4,000 | 48 | 0.974 [0.999] | 0.974 |
| simulator | slow | 2,000 | 46 | 0.366 [0.833] | 0.366 |
| simulator | slow | 4,000 | 46 | 0.808 [0.985] | 0.808 |
| simulator | slow | 6,000 | 46 | 0.964 [0.999] | 0.964 |
| simulator | slow | 8,000 | 46 | 0.995 [1.000] | 0.995 |
| simulator | slow | 10,000 | 46 | 0.999 [1.000] | 0.999 |
| simulator | normal | 2,000 | 48 | 0.992 [1.000] | 0.992 |
| simulator | normal | 4,000 | 48 | 1.000 [1.000] | 1.000 |

### 9.5 What this means, plainly

- **Browser, slow networks, 3,500 windows:** R19n beats the five released comparators on the main metrics with near certainty under the planning effects, Pensieve included (Pensieve's slow-network stalls are 4 to 6 times R19n's). Against R15 only "not worse" can be shown, and the hardest cell is share with a stall (0.85). The family is won with probability about 0.80 (Holm bound) to 0.99.
- **Browser, normal networks, 3,250 windows:** every do-no-harm cell has power of at least 0.92 (the weakest is Yin QoE vs Pensieve, which is slightly better than R19n in normal networks).
- **Simulator:** slow 4,000 windows, about 0.81 (VMAF p5 NI vs Fugu decides it); normal 4,000 windows, 1.00.
- **What is not claimed:** superiority over R15; stalls per session against R15 in slow networks (S1); fewer switches than Pensieve (an expected loss, S1).
- **Big success** is unlikely because of Pensieve (section 6).
- **The biggest uncertainty is not statistical:** Pensieve's planning values come from the simulator, and its browser behaviour differs (section 1).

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
| F1 / EV1: start-up "gain" vs RobustMPC and Fugu was a harness artefact (first synchronous decision starts the adapter process, 160-200 ms) | **Arm-neutral warm-up for every arm** (`realdash14/decider14.py` with `RD14_WARMUP=1`, set by `r20_run.sh`): after the real session is built and before the handshake reply (so before Chromium is started and the session clock runs), a throwaway session of the same policy makes one dummy decision (segment 0 downloaded, k = 1), which loads every lazy import, model and code path. For the released arms the throwaway's already started `puffer_adapter` process is handed to the real session, which still sends its own "new" command at its first decision, so its decisions are those of a cold session; the real session object is never called during warm-up. `pipeline/r20/HARNESS_R20.json`: of the 27 R19 harness files only `realdash14/decider14.py` and `realdash14/session.py` changed, no unexpected change. Checks: offline, 7,200 decisions (R19n, R15, RobustMPC, Fugu and others) identical with and without the warm-up; browser before/after on 2 already-used R19 windows: the first RobustMPC and Fugu decision fell from 214-243 ms to 15-44 ms and their start-up is now within 0.01-0.03 s of the other arms (before: about 0.2 s slower). Registered check in the run: the median of first frame minus segment-0 loaded differs by at most 20 ms between any two arms. | 3, 11 |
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
2. R20b development and browser pilots done; R20b is not an arm (DECISIONS 2026-11-13 11:37). Pensieve trained; Pensieve model and adapter pinned.
3. **FREEZE commit** of this file, the R19n and R15 packages (unchanged trees), the Pensieve model, the kit (`claude/r20-kit`: draw tool, run script, harness fix, completeness tool, sealed check), the verdict code, the DQ code if ready (section 7) and the freeze manifest. DECISIONS "R20 FREEZE" entry with all shas.
4. Tag pushed; `pipeline/r20/REGISTERED` written with the freeze commit sha. OSF registration if the owner's account is available (otherwise disclosed).
5. Draw (one only). Data-only commit. Launch line in DECISIONS.
6. Browser and simulator runs. Completeness by counts. Unblock line. Single verdict per run. Independent recompute.
7. Results release.

---

## 14. AI-assistance statement

This pre-registration, the R20 development code and runs (including the R20b pilots), the power calculation and the verdict code were written with an AI coding assistant (Anthropic Claude, used through Claude Code), under the owner's direction. The owner sets the decisions and is responsible for the content. An independent review is required before the freeze. The same statement, with the roles (drafting, code, number tracing, figures), goes into every write-up.

---

## 15. Disclosure: design history (reported in every write-up)

1. R15: look 1 FAILED; R18 FAILED on the start-up gate. R19n (derived from R15 after those failures) PASSED R19's bar (browser and simulator, 6,000 windows each; audit: the PASS stands).
2. R19's bar changed after R18 (disclosed in R19). R20's bar is new again: superiority in slow networks against every other arm, do no harm in normal networks. It was written after R19's unsealed results and the audit were known; the R19 per-stratum effects shaped the power calculation and the size threshold.
3. R20 development (DECISIONS 10:00 and 13:20): on the 6,000 R19 windows; half A (even ids) for tuning, half B (odd ids) as a check. Scoping had already seen subsamples of half B. Seven settings tried on half A; R20a failed, R20c failed (VMAF p5 -0.61), R20b passed as the only passer. R20d was not run.
4. The odd ids not seen in scoping looked worse on stall tails for R20b than the full half B.
5. The development criterion was registered before the first full development run and not changed after.
6. Versions 1 and 2 of this file (2026-11-12) had both strata as superiority families at 1,000 browser windows per stratum; their power table showed the families could not be won (DECISIONS 2026-11-12 14:20). R20 was paused, then resumed with V3 (2026-11-13 01:08): slow networks primary, normal networks do no harm, R15 and Pensieve added, sizes from a power rule (section 9.1). No R20 data existed at any point.
7. The cell types of F-slow (section 4.2) were set by a rule applied to the planning effects; R20's stall cells against R19n and R15 were moved to a secondary family because they cannot be powered, and switches against Pensieve because it is an expected loss. This narrows the claim and is stated in every write-up.
8. Pensieve was added as a re-implemented, retrained comparator (section 1). Its planning values first used Fugu's (V3) and then its own simulator results (V3.2). Development round 2 did not replace R20b.
9. **V4:** R20b failed the normal-network do-no-harm line of its last browser pilot (pilot 3) after passing every slow-network line; by the rule fixed before that pilot, R19n is the only ML arm (DECISIONS 2026-11-13 11:37). The families and sizes were recomputed for 7 arms with R19n as the tested arm, by the same rules, before any R20 data. R20b is reported as background only (section 1.1).
10. Three DECISIONS entries of 2026-11-12 carried wrong clock times; corrected in the 13:36 entry.
11. The R19 trigger rate was replayed, not logged; R20 logs it.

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
| 2 | final sample size | V4: browser 3,500 slow + 3,250 normal (47,250 sessions, 7 arms); simulator 4,000 + 4,000 (V3.2: 3,250 + 2,000 and 8,000 + 4,000; V3: 3,250 + 1,000 and 10,000 + 4,000) | power rule of section 9.1 (V1/V2: 1,000 / 4,000 per stratum, superseded) |
| 3 | big-success thresholds | SLOW WIN and R19n's Yin QoE gain >= 20 % vs the best of the five released comparators (V4; unlikely with Pensieve, section 6) | leaves room for the R19 +31 % to shrink |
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
| - | **V4:** arms | 7: R19n (the only ML arm), R15, ThroughputRule, BOLA, RobustMPC, Fugu, Pensieve; R20b not an arm, reported as background | pilot 3 failed P7; rule fixed before pilot 3; DECISIONS 2026-11-13 11:37 |
| - | **V4:** families | F-slow: R19n vs 6 arms, 46 cells (24 superiority, 22 NI; all R19n-vs-R15 main cells NI); F-normal: 48 NI cells; S1: stalls vs R15, switches vs Pensieve; T 36 cells; DQ 18 cells; no separate replication family | the V3 rules applied to R19n's planning values |
| - | **V4.1:** disclosures | decision-latency kernel (`fcabr_accel.py`, numba, bit-identical, ML arms); S2 identity read on exact-input replay (R19-log replay 17 of 143,097 from log reconstruction; kit rows 0 of 31,732 and 0 of 31,738); arm-neutral warm-up for every arm (`HARNESS_R20.json`); R20b pilot history and Pensieve browser diagnosis as background | coordinator, before the freeze; no change to cells, sizes or thresholds |
| - | **V4:** sizes | browser 3,500 slow + 3,250 normal (47,250 sessions with 7 arms); simulator 4,000 + 4,000 | same targets as V3 (family >= 0.8 at the Holm bound; normal NI cells >= 0.9) |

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

`python realdash14/r20_verdict.py --selftest --r19-report DIR` runs (1) synthetic checks with all 7 arms: Holm, derived metrics, imputation direction per contrast, HARNESS_PERSIST drop, determinism, family sizes (F-slow 46, F-normal 48, S1 2, tails 36), the V4 cell types, a strong-effect case that reaches SLOW WIN, DO NO HARM and BIG SUCCESS, a null case that wins no cell, the `r19n` row name, and refusals (unclassified session, wrong N, an `ml` slot that is not the R19n tree, incomplete NI input); (2) the R19 browser rows (arms `ml` and the four R19 comparators only), where the R20 engine in the R19 configuration (pooled, one-sided, B 10,000, seed 19050) must reproduce `r19_verdict.json`: the 10 pooled primaries (advantage, SD, advantage-to-error ratio, interval, p, Holm p), the 12 pooled NI cells, and the per-stratum cells (`strata_primary`, `ni_by_stratum_descriptive`). The R19 report is rebuilt from the R19 worker branches with the R19 kit's `r19_report.py`; its provenance equals the committed one (`verdict_input` OK, same branch tips, same draw-file shas, same failure classes); `scores.jsonl.gz` sha256 `5cfd8081...`, `windows.json` sha256 `bb273fc8...`.

Self-test run on 2026-11-13 for V4 (log: `pipeline/r20/verdict_selftest.txt`): **SELFTEST PASS** (25 checks). All 10 pooled R19 primaries, min z 8.244061, the 12 pooled NI cells and the per-stratum cells match `r19_verdict.json` to 1e-9. No R20 data was used.
