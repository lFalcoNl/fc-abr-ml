# R20 pre-registration (DRAFT v0): two-stratum confirmatory test of a new candidate, R19n and five released comparators

Status: **DRAFT v0. Not frozen, not reviewed, not registered.** Written 2026-11-12 from DECISIONS 2026-11-12 02:55, 10:00 and 13:20 and the R19 audit FINAL (2026-11-11 23:10). Nothing in this file has standing until the freeze commit, the DECISIONS "R20 FREEZE" entry and the external registration on OSF (section 13).

No R20 data exists. No window of the never-read months has been listed, drawn, downloaded or played. This draft IS informed by: all R19 outcomes (browser and simulator, unsealed), the R19 audit, the R19 descriptive statistics (`/home/user/desc_work/DESCRIPTIVE_R19.md`), and the R20 development runs on the 6,000 R19 windows (`pipeline/r20/dev/R20_DEV_RESULT.md`).

Items marked **OWNER DECISION** are open. They are collected in section 17. Placeholders written `<...>` are filled at the freeze.

Template: R19 pre-registration v4 (`lf/r19-kit:pipeline/r19/R19_PREREG.md`). Where this file says "as R19", the R19 text applies with R19 to R20, R19n to the R20 candidate, seed 19 to 20, `draw19` to `draw20`, unless a change is stated here.

---

## 0. What this round is and why

**Owner decisions (DECISIONS 2026-11-12 02:55, verbatim):**
- "Потрібно запустити новий раунд із всіма виправленнями щоб більше не було зауважень та дисклеймерів в тексті."
- "Природня суміш практично не показує реакціі алгоритмів тому краще показувти і на хрорщих і на поганих"
- "Успіхом є розумніші та кращі рішення алгоритму які приводять до покращень основних показників. Якщо вдастся вигравати на великі відсотки тоді це великий успіх"
- "Зроби сильніший алгоритм"
- "В тестуванні всі comparators + r19n + new r20"

**What they mean here:**
1. Every fix the R19 audit asked for is built into the design (section 12 maps each one).
2. Results are reported for slow networks and for normal networks separately. Each stratum has its own pre-named family of primary hypotheses and the same number of windows. The natural mix is one descriptive line only.
3. Success means superiority on the main metrics in each stratum, not only non-inferiority. "Big success" has size thresholds fixed before the draw (section 6). "Smarter decisions" is measured by registered decision-quality measures from the logs (section 7).
4. Arms: all comparators, frozen R19n and the new R20 candidate (section 1).

**What R20 is not.** It is not a re-test of R19's bar. R19's PASS stands as recorded. R20 has a new bar, new data and a new candidate.

**Sealed data stays sealed.** As R19 section 0. No R20 code reads any sealed or protected path. The kit-level name check of R19 (`r19_sealed_check.py`) is carried over as `r20_sealed_check.py` with the same name list.

---

## 1. Arms

Seven slots are planned. Six are fixed. One is optional.

| slot | arm | build and settings | role |
|---|---|---|---|
| `r20` | R20 candidate (provisional: R20b = `r20b_5`) | frozen package, section 1.1 | tested arm |
| `r19n` | R19n | frozen, tree_sha256 `4c6f982e...` (unchanged since the R19 freeze) | tested arm and reference |
| `thr` | dash.js ThroughputRule | dash.js 4.7.4, released defaults, unmodified | comparator |
| `bola` | dash.js BOLA | dash.js 4.7.4, released defaults, unmodified | comparator |
| `rmpc` | Puffer RobustMPC (SSIM objective) | released Puffer code, as the R19 kit hashes | comparator |
| `fugu` | Puffer Fugu (released TTP model bbr-20220115-1) | released Puffer code and model, as the R19 kit hashes | comparator |
| `dyn` | dash.js Dynamic (`abrDynamic`, the dash.js default strategy) | dash.js 4.7.4, released defaults | **OWNER DECISION: include or not** |

- All comparators run untuned, at their released defaults. Nothing is tuned for this harness. This is stated in every write-up, with the fact that R20 and R19n were developed on this harness and these metrics (audit F3).
- `dyn` is proposed because the audit (M4 item 8, N4) lists it as missing. Cost: one more arm, about +17 % browser sessions, and a larger Holm family (section 4.4). If it is not included, the write-up says so in one sentence and gives the reason (it switches between ThroughputRule and BOLA, which are tested directly).
- R15 is not an arm (owner list of 02:55). It is mentioned only in the design history (section 15).

### 1.1 The R20 candidate

- **Provisional choice:** R20b = overlay `r20b_5` (`variants/configs/r20c/r20b_5.json`, sha256 `88a0298f...`; family module `variants/r20.py`, sha256 `a1a453ae...` in the development tree). On top of R19n: for decisions k >= 3 during playback, scenario weights over P05/P20/P50/P80 move from `w_lo = [0.65, 0.25, 0.10, 0]` at 4 s of buffer or less to `w_hi = [0.10, 0.20, 0.30, 0.40]` at 10 s or more, linear in between. Forecaster, objective, start ramp (k=2 trigger) and never-abandon are R19n's.
- **Freeze is pending the browser pilot** (plan section 5, needs the owner's go). The pilot runs on already-used windows. Its pass rule is the plan's section 5.3 rule, unchanged. It is registered here as written there:
  - slow: VMAF difference > 0 and Yin QoE gain at least half of the simulator's half-B gain; stalls per session interval upper bound <= +0.10; share of sessions with a stall <= +2.0 points (point estimate); share over 5 s of stall not higher by more than 1.0 point; start-up difference <= +0.03 s;
  - normal: no do-no-harm margin of plan section 4.2 broken at the point estimate.
- **If the pilot fails:** R20b is not frozen. There is no second-ranked passer (dev result section 5). By plan section 4.5, R19n is then the only ML arm. The R20 round still runs, as a replication of R19n with all fixes, with the `r20` slot removed and the families shrunk accordingly. Nothing else in this file changes.
- **Frozen at the freeze commit** by byte-copy of the package into the kit with sha256 checks, as R19 section 1. Any later change is a different arm and voids the round.
- **Known costs from development (disclosed now):** on the R19 windows, slow stratum, R20b against R19n: share of sessions with a stall +0.82 points on half B (-0.26 on half A), VMAF p5 -0.33, switches +0.54, bytes +8 %. In the odd ids not seen in scoping, its share of sessions over 5 s of stall was +0.59 points [+0.15, +1.20]. These are the reasons for the non-inferiority cells against R19n in section 4.2.

### 1.2 Player settings (not identical across arms; disclosed)

As R19: the two ML slots set dash.js `fastSwitchEnabled` per decision and add a 1-second custom abandon rule. The comparators run dash.js defaults. A fastSwitch-off replicate is registered (section 12, item F2).

---

## 2. Data: one new draw from never-read months

**Pool.** The months of the 2025-2026 Puffer pool (2025-01 to 2026-10, without 2025-12) that no earlier step has read:
- minus the 10 draw months of R19 (`DRAW19.json` `draw_months`),
- minus any R19 reserve month that was substituted in (`DRAW19.json` `substitutions`),
- minus 2025-08 (R19 dry-run month, in `EXCLUDED_MONTHS.json`).
The draw script computes this set from the sha-pinned `DRAW19.json` and `EXCLUDED_MONTHS.json`. It asserts that the set is month-disjoint from every month used for training, development, earlier tests and R19. Expected size: about 10 months (`<n_pool_months>` filled at the freeze from the pinned files; the months themselves are not printed before the freeze).

**Recording exclusion.** Recordings of the R19 draw (`draw19.json`, sha-pinned) are excluded. This also excludes every R20 development and pilot window, which are R19 windows.

**Algorithm.** `draw20.py`, a parameterised copy of `draw19.py` (section 7.3 of R19). Seed **20**. Steps as R19 section 4 with these values:
- `order = random.Random(20).sample(sorted(POOL20), N_MONTHS + 2)`; the first `N_MONTHS` are draw months, the last 2 are reserves. Written to `DRAW20.json` before any download.
- Per draw month, from its first week, in puffer6 hash order: the first `PER_SLOW` eligible slow windows and the first `PER_NORMAL` eligible normal windows. Shortfall passes as R19.
- `PER_SLOW = PER_NORMAL = N_STRATUM / N_MONTHS`. Default `N_STRATUM = 4,000` and `N_MONTHS = 8` (500 + 500 per month). Both follow the sample-size decision (section 9).
- Listing pinned (`LISTING20.json`) before the freeze; `--go` refuses unless the live listing equals it, a `r20/FROZEN` marker exists and the external registration id is recorded in it.
- Restart rule, reserve rule and one-draw-only rule: as R19.

**Strata.** Slow and normal by the same rule as R19 (`draw14.is_slow`, sha256 `426a8a1d...`). Equal size per stratum.

**Natural mix.** The slow share of the first 20,000 windows of each drawn first week (`natural_slow_share`) is recorded. It is used for exactly one descriptive line (section 8.4).

**Title and ladder.** Default: the current single title and ladder of R19 (top rung mean 5,902 kbps). See section 10 for the higher-ladder option.

---

## 3. Browser run and simulator run

**Browser (binding).** Blind, interleaved, all arms on every window, as R19 section 5. Arm order per window = permutation of the sorted slot names seeded by sha256("20:" + list_id). Same page, decision service, dash.js 4.7.4, Chrome for Testing 141.0.7390.37, media, mahimahi build, as R19, plus the harness fixes of section 12 (H1, H2).

Size at the default N: 8,000 windows x 6 arms = 48,000 sessions (56,000 with `dyn`). At R19's measured rate (about 40 s of worker time per session with 4 lanes), that is about 5.9 h of play per worker on 90 workers (6.9 h with `dyn`), plus setup and re-plays.

**Simulator (supporting).** The R19 simulator procedure on the same windows, all arms, same analysis code. Default role: reported in full, not binding (the audit found that simulator and browser magnitudes differ for start-up, switches and VMAF p5). **OWNER DECISION: simulator binding or supporting.** The simulator also runs, descriptive only: the 20 s request-timeout option (plan section 6) as a sensitivity, and four cheap ablations of the candidate (no start ramp; k=1 trigger instead of k=2; equal scenario weights; fastSwitch action off).

**Failure classes, imputation, re-plays, identity checks:** as R19 section 5, with one change. A failed session is imputed per contrast: the first-named arm of a contrast gets the worst value seen on that window, the second-named arm gets the best. So imputation always works against the arm being claimed better (for R20 vs R19n, against R20; for R19n vs a comparator, against R19n).

---

## 4. Hypotheses: two primary families

### 4.1 Families

- **Family S (slow networks)** and **Family N (normal networks)**. Each family is tested on its own stratum only. Each is controlled at familywise one-sided alpha 0.05 by Holm. Claims are made per stratum.
- The two strata are never pooled for a decision. A pooled 50/50 line and a natural-mix line are descriptive only (section 8.4).

### 4.2 Contrasts and cells (the same in both families)

Main metrics (superiority, "sup"): share of sessions with a stall; mean VMAF; P.1203 (mode 0, O.46); stalls per session; Yin QoE (bitrate form, R19 weights).
Guard metrics (non-inferiority, "NI"): start-up time; switches per session; VMAF p5.

| contrast | sup cells | NI cells | count |
|---|---|---|---|
| R20 vs each comparator (thr, bola, rmpc, fugu) | 5 main metrics | start-up (margin 0.25 s), switches (margin 1.0 per session), VMAF p5 (margin 1.0) | 4 x 8 = 32 |
| R20 vs R19n | 5 main metrics | start-up (0.25 s), switches (1.0), VMAF p5 (1.0), plus share of sessions with a stall (margin 3.0 points) and stalls per session (margin 0.05) | 5 + 5 = 10 |
| R19n vs each comparator (replication) | 5 main metrics | start-up (0.25 s), switches (1.0), VMAF p5 (1.0) | 4 x 8 = 32 |
| **per family** | | | **74** (90 with `dyn`) |

- Start-up and VMAF p5 margins are R19's registered margins. The switches margin (1.0) is new. The two stall margins for R20 vs R19n are new. Why they exist: R20b's development cost on stall share and stalls is near zero or slightly adverse, so superiority over R19n on those two metrics is not expected and only a "not worse" claim can be powered. **OWNER DECISION: the switches margin and the two R20-vs-R19n stall margins.** Power for margins of 2 and 3 points is in section 9.3.
- One-sided directions: higher is better for VMAF, P.1203, Yin QoE, VMAF p5; lower is better for the other four.

### 4.3 Cells expected not to be rejected (stated now, on evidence)

These cells stay in the family and are tested. They are listed so that their failure is not a surprise and is not explained away later.
- Both strata: R20 vs R19n superiority on share of sessions with a stall and on stalls per session (development difference about zero).
- Normal: R20 vs R19n superiority on all five main metrics (development gain +0.25 % Yin QoE; the ladder ceiling is about +1.1 %).
- Normal: mean VMAF superiority vs Fugu, for both R20 and R19n (R19 browser: R19n -0.029 [CI below 0]; simulator -0.02 to -0.04).
- Slow: R20 vs R19n superiority on P.1203 is under-powered if the gain shrinks by half (section 9).
**OWNER DECISION:** keep these cells in the family (default, costs Holm power) or move them to descriptive tables before the freeze.

### 4.4 Test and estimator

- Paired per-window difference, mean per stratum. Recording-clustered paired bootstrap: recordings are resampled within the stratum. **B = 20,000, bootstrap seed 20090**, fixed now (B is doubled from R19 because the smallest Holm threshold is about 0.0007 and R19's audit found Monte Carlo noise near its bar, RB2).
- One-sided bootstrap p for sup: (1 + #{bootstrap mean advantage <= 0}) / (B + 1). For NI: (1 + #{bootstrap mean advantage + margin <= 0}) / (B + 1).
- Holm step-down over the 74 cells of each family at 0.05.
- For every cell the report prints the advantage, its 95 % interval, the Holm-adjusted p, and how many times the advantage exceeds its error (advantage divided by the bootstrap standard error). That last number has no pass/fail role.
- NI inputs must be complete (as R19 M4). A missing value refuses the verdict.

### 4.5 Success levels (registered wording)

Per stratum s:
- **Success over comparators (s):** every sup cell of R20 vs each comparator is Holm-rejected, except cells listed in 4.3, AND every NI cell of R20 vs each comparator is Holm-met.
- **Success over R19n (slow only):** R20 vs R19n sup Holm-rejected on Yin QoE and mean VMAF, AND all five R20 vs R19n NI cells Holm-met. No success over R19n is claimed in the normal stratum unless its sup cells are rejected (not expected, 4.3).
- **Replication (s):** the same rule as "success over comparators" for R19n. Reported as a replication of R19 on new data, with the fixed harness.
- **Big success (s):** the success level holds AND the point estimates reach the size thresholds of section 6 against every comparator AND no tail cell of section 5 shows a Holm-significant loss.
- **Smarter decisions (s):** the decision-quality family of section 7 is rejected in R20's favour on regret and on under-use, against every comparator. **OWNER DECISION:** whether "smarter decisions" is required for "success" or reported next to it (default: next to it).
- **Failure wording:** "R20 does not reach <level> in <stratum> (<list of failed cells>)". Every cell of both families is shown in tables, wins and losses alike.
- **Never claimed:** superiority from a cell that was not Holm-rejected; superiority from an NI cell; any pooled or natural-mix superiority.

---

## 5. Tail metrics (registered, with direction)

The R19 audit found unreported tail losses (M2). R20 registers them as a tested secondary family per stratum (Family T-S, Family T-N), Holm within each family, one-sided "not worse than" with margins:

| tail metric | direction | margin |
|---|---|---|
| start-up time, p90 | lower is better | 0.10 s |
| start-up time, p99 (worst 1 % of sessions) | lower is better | 0.50 s |
| stall duration per session, p90 | lower is better | 0.50 s |
| stall duration per session, p99 (worst 1 % of sessions) | lower is better | 1.0 s |
| share of sessions over 5 s of stall | lower is better | 1.0 point |
| longest single stall (mean per session) | lower is better | 0.50 s |

- Contrasts: R20 vs each comparator, R20 vs R19n, R19n vs each comparator: 9 x 6 = 54 cells per stratum.
- Quantiles are taken as the inverse of the empirical distribution (the convention the R19 descriptive check matched). The bootstrap resamples recordings as in 4.4.
- A Holm-significant loss in this family blocks "big success" (4.5). Every tail cell is reported, wins and losses.
- Margins are a proposal and part of the OWNER DECISION on margins (section 17, item 5).

---

## 6. "Big success": size thresholds

**OWNER DECISION.** The values below are placeholders. They are proposed from the R19 browser numbers and the R20 development numbers, after allowing for shrinkage. The owner confirms or changes them before the freeze. They are never changed after the draw.

**How they were derived.** R19 browser, per stratum (complete sessions): slow stall share R19n 27.0 % vs ThroughputRule 56.2 % and BOLA 56.2 %; slow Yin QoE R19n 2,272 vs 1,728 (Thr) and 1,612 (BOLA); normal stall share 0.37 % vs 2.4 % to 3.4 %; normal Yin QoE 5,650 vs 5,636 (Thr). R20b adds about +8 % slow Yin QoE over R19n in the simulator; I assume half of that survives (the pilot rule uses the same "half" allowance). Each threshold is set at roughly 60 % of the R19 browser effect against the hardest comparator, so that the dev effect can shrink and still clear it.

| stratum | metric | proposed threshold vs every comparator | R19 browser, R19n vs hardest comparator |
|---|---|---|---|
| slow | share of sessions with a stall | at least 30 % lower (relative) | -52 % (Thr, BOLA) |
| slow | stalls per session | at least 10 % fewer | -17 % (BOLA) |
| slow | Yin QoE | at least +20 % | +31 % (Thr) |
| slow | mean VMAF | at least +0.8 points | +1.34 (Fugu) |
| slow | P.1203 | at least +0.30 | +0.56 (Thr) |
| normal | share of sessions with a stall | at least 50 % lower (relative) | -85 % (Thr) |
| normal | stalls per session | at least 50 % fewer | -88 % (Thr) |
| normal | Yin QoE, VMAF, P.1203 | no size threshold on this ladder (ceiling about +1.1 %) | +0.26 % (Thr) |

Against R19n (slow): Yin QoE at least +4 %, mean VMAF at least +0.10 (development: +7.8 % and +0.22 on half B).

- The threshold applies to the point estimate, with the cell Holm-rejected. A stricter reading (the lower end of the 95 % interval beyond the threshold) is reported next to it.
- In the normal stratum, "big" can only be reached on stalls with the current ladder. A large normal-network gain on quality needs a higher ladder (section 10).

---

## 7. Decision-quality measures (registered; computed from the logs)

"Smarter decisions" is measured by quantities that use the known trace capacity. The emulated link replays a known per-second capacity trace, so the capacity the player faced is known exactly.

**Definitions** (per session; mean per stratum; same estimator as 4.4):
1. **Under-use time.** Seconds during which the buffer is at the player's target (downloads paused), the rung being played is below the top rung, and the mean trace capacity of the next 10 s is at least the top-rung bitrate. Lower is better.
2. **Rung given capacity.** For each segment request, the sustainable rung r* = the highest rung whose bitrate is at most the mean trace capacity of the next 10 s. Report the share of requests at r*, below r* and above r*, and the full table of share of requests at each rung by capacity bin (< 1, 1-3, 3-6.6, 6.6-20, > 20 Mbit/s). Registered direction: higher share at r* is better; the share above r* is reported with the stall cost it carries.
3. **Regret against a 10-s clairvoyant planner.** At each logged request, from the arm's logged state (buffer, previous rung, segment index), the planner evaluates every rung with exact knowledge of the next 10 s of trace capacity and the best continuation, under the same per-segment Yin QoE weights and the simulator's player model. Regret = value of the planner's best rung minus value of the arm's rung. Mean per request, per session. Lower is better. Also reported: share of requests equal to the planner's choice.
4. **Wasted bytes:** abandoned or replaced bytes per session (descriptive).
5. **First-rung choice given capacity** of the first 10 s (descriptive).

**Tested family (Family DQ-S, DQ-N):** measures 1, 2 (share at r*) and 3; contrasts R20 vs each comparator and R20 vs R19n; one-sided superiority; Holm within the family per stratum: 3 x 5 = 15 cells (18 with `dyn`). Not part of the primary families.

**Code.** The planner and the measures are written, tested on synthetic traces and on already-used R19 logs, and sha-pinned before the freeze. The planner runs offline after the run; it never sees outcomes of other arms.

**Logging needed (kit change).** For every arm, per segment request: request time, rung, buffer level at request, bytes, finish time, replacement flag. ML arms also log per decision: the k=2 ramp trigger state, the scenario-weight position `a` and which levers were active.

**Ramp trigger rate.** Logged directly (not replayed, unlike R19): share of sessions in which the k=2 trigger fired, per stratum and per ML arm, browser and simulator, with Wilson intervals. R19 replay values for reference: browser 45.7 % (slow 6.9 %, normal 84.4 %), simulator 48.8 %. Also logged: share of decisions with `a > 0` for R20. No bar; descriptive.

---

## 8. Reporting (registered; whatever the result)

1. Both primary families in full: every cell with advantage, 95 % interval, Holm p and the advantage-to-error ratio.
2. Tail families and decision-quality families in full.
3. Per-month tables, per capacity-bin tables, by stratum.
4. **Natural mix: one descriptive line** per contrast on the main metrics, re-weighted by `natural_slow_share`. No test.
5. Achieved power at the pre-named planning effects of section 9 (no observed-effect power).
6. Ramp trigger rate and lever activity (section 7).
7. Failures and imputations per arm and cause; re-played windows (count and reason); sensitivities: complete case, symmetric worst-arm imputation, without re-plays, five other bootstrap seeds (20091 to 20095).
8. fastSwitch: per-arm replacement counts and stall time overlapping a replacement; the fastSwitch-off replicate (section 12, F2).
9. k=1 latency and first-frame gap per arm (to show the harness fix worked).
10. Decision latency of each service-backed arm (p50, p90, p99, max), from the R20 run itself.
11. Simulator results side by side, never pooled with the browser.

---

## 9. Sample size: power calculation

### 9.1 Inputs (computed for this draft from committed data only)

- **Browser SD:** recording-clustered standard errors of R19n minus each comparator, per stratum, from the R19 per-session scores (`desc_work/work/scores.jsonl.gz`, 6,000 windows, complete pairs). The per-window SD is SE x sqrt(n).
- **Simulator SD and effect of R20 vs R19n:** the same estimator on the R20b development rows (`r20b_5`, halves A + B, 3,000 windows per stratum) against the committed R19n rows.
- Scripts and outputs: `/home/user/r20_work/prereg/power/` (`power_inputs.py` writes `power_inputs.json`; `power_calc.py power_inputs.json 0.5 2` prints the full table, saved as `power_05_2.txt`). They only read committed rows; nothing was simulated or played. To be copied into the kit as `pipeline/r20/power_r20.py` at the freeze.

### 9.2 Planning assumptions

- **Shrinkage.** The R20b development gain over R19n is halved (0.5 x simulator effect). Reasons: R20b is the best of seven settings on half A; half B was partly seen in scoping; browser gains were smaller than simulator gains in R19 for several metrics.
- **Browser noise for R20 vs R19n.** The simulator SD is doubled (x 2). Reasons: in the browser two runs of the same decisions still differ (timing, TCP); the ML arm's browser/simulator stall ratio was 1.49 in R16 and about 2 in the 2.5-7 Mbit/s bins. The pilot measures this SD directly, and N is re-computed from it (9.5).
- **R20 vs a comparator:** effect = R19 browser effect of R19n over that comparator + 0.5 x simulator effect of R20b over R19n; SD = R19 browser SD of R19n vs that comparator.
- **Start-up vs RobustMPC and Fugu:** the planning difference is the simulator's (0.000 s), because the harness artefact is removed (H1).
- **Critical value.** Bonferroni over the 74 cells, one-sided: alpha 0.05/74, critical value 3.20 (3.26 with `dyn`). This is a lower bound on Holm's power. A second column uses alpha 0.05/9, critical value 2.54, which is roughly where Holm tests the last hard cells when about 8 cells are expected to fail (4.3).
- Formula: power = Phi(effect / (SD / sqrt(n)) - critical value); n for power p = ((critical value + Phi^-1(p)) x SD / effect)^2. For NI cells, effect = planning difference + margin.

### 9.3 Results: the cells that decide N

All other cells have power above 0.99 at n = 3,000 per stratum. The full 148-row table is printed by the script and goes into the kit.

| stratum | cell | planning effect | per-window SD | power at 3,000 / 4,000 / 5,000 per stratum (crit. 3.20) | same at crit. 2.54 | n per stratum for 80 % (crit. 3.20) |
|---|---|---|---|---|---|---|
| slow | R19n vs BOLA, stalls per session (sup) | +0.201 | 3.03 | 0.67 / 0.84 / 0.93 | 0.86 / 0.95 / 0.98 | 3,721 |
| slow | R20 vs BOLA, stalls per session (sup) | +0.217 | 3.03 | 0.76 / 0.91 / 0.97 | | 3,202 |
| slow | R20 vs R19n, mean VMAF (sup) | +0.109 | 1.26 | 0.94 / 0.99 / 1.00 | 0.99 / 1.00 / 1.00 | 2,200 |
| slow | R20 vs R19n, Yin QoE (sup) | +99.6 | 751 | 1.00 / 1.00 / 1.00 | | 931 |
| slow | R20 vs R19n, P.1203 (sup) | +0.0095 | 0.22 | 0.20 / 0.31 / 0.43 | 0.43 / 0.57 / 0.69 | 8,902 |
| slow | R20 vs R19n, stalls per session (NI, 0.05) | +0.066 | 1.31 | 0.32 / 0.48 / 0.63 | 0.58 / 0.74 / 0.84 | 6,535 |
| slow | R20 vs R19n, stall share (NI, 2 points) | +0.019 | 0.40 | 0.25 / 0.39 / 0.53 | 0.50 / 0.65 / 0.77 | |
| slow | R20 vs R19n, stall share (NI, 3 points) | +0.029 | 0.40 | 0.75 / 0.90 / 0.97 | 0.91 / 0.98 / 0.99 | |
| normal | R19n vs ThroughputRule, Yin QoE (sup) | +14.7 | 279 | 0.37 / 0.55 / 0.70 | 0.63 / 0.78 / 0.88 | 5,922 |
| normal | R20 vs ThroughputRule, Yin QoE (sup) | +22.2 | 279 | 0.88 / 0.97 / 0.99 | | 2,590 |
| normal | R19n vs ThroughputRule, mean VMAF (sup) | +0.087 | 1.03 | 0.92 / 0.98 / 1.00 | | 2,333 |
| normal | R20 vs R19n, any main metric (sup) | +0.6 % of Yin QoE or less | | below 0.25 at every N | | not reachable |

Sensitivity to the assumptions (slow, R20 vs R19n):
- With no shrinkage and noise x 1.5: power at 4,000 is 1.00 for VMAF, Yin QoE and P.1203, and 0.98 for stalls NI at 0.05.
- With shrinkage 0.5 and noise x 3: VMAF 0.67, Yin QoE 0.99, P.1203 0.08 at 4,000.

**Plainly:**
- The slow-network claims against the comparators are safe at any N of 3,000 or more, except stalls per session against BOLA, which needs about 4,000 per stratum for 80 % even at the strict critical value.
- R20 beating R19n in slow networks on Yin QoE and VMAF is well powered if half of the development gain survives. P.1203 against R19n is not, unless most of the gain survives.
- "Not worse than R19n on stalls" is the hardest cell. With a 2-point stall-share margin it is a coin toss at 4,000; with 3 points it has about 90 % power. This is why the margin is an owner decision.
- In normal networks, R19n's R19 advantage over ThroughputRule on Yin QoE (+14.7, about +0.26 %) is too small to replicate with high power below about 6,000 per stratum. R20 adds a little and reaches about 0.97 at 4,000.
- R20 cannot beat R19n in normal networks on this ladder at any affordable N.

### 9.4 Proposal

**N = 4,000 windows per stratum (8,000 windows; 48,000 browser sessions with six arms).** **OWNER DECISION: final N.**

| N per stratum | windows | browser sessions (6 arms / 7 arms) | slow stalls vs BOLA (R19n) | normal Yin QoE vs Thr (R19n) |
|---|---|---|---|---|
| 3,000 | 6,000 | 36,000 / 42,000 | 0.67 | 0.37 |
| 4,000 | 8,000 | 48,000 / 56,000 | 0.84 | 0.55 |
| 5,000 | 10,000 | 60,000 / 70,000 | 0.93 | 0.70 |
| 6,000 | 12,000 | 72,000 / 84,000 | 0.97 | 0.81 |

(Power at the strict critical value 3.20.)

### 9.5 When N is fixed

N is fixed **after the pilot and before the external registration**. The pilot gives the browser SD of R20 vs R19n on 260 windows. N is then recomputed by the formula of 9.2 with that SD (and the R19 SDs for the other cells), using the same targets: at least 80 % power at the strict critical value for every R20 cell not listed in 4.3, within the owner's budget. The recomputed N is written into this file before registration. After registration N does not change.

---

## 10. Title and ladder

**Default: the current ladder and the single R19 title.** Everything in this draft assumes it.

**OWNER DECISION: a higher ladder or 4K titles.** What it would need (plan section 8):
- A real 4K master (Tears of Steel 4K, 6.7 GB) and a host with at least 30 GB free disk (this machine has about 4.6 GB). About 3 to 10 h per title for encode, VMAF (4K model, against the 2160p master) and SSIM.
- A top rung of 16-25 Mbit/s; 8-12 Mbit/s is not enough to make normal windows capacity-limited.
- A ladder-aware simulator and comparator builds (about six hash-pinned or asserted places), P.1203 above 1080p, a rebuilt SSIM switch table.
- Owner choices on the Yin stall weight, the VMAF model, title assignment per window and the fixed start rung.
- New candidate development on the new ladder (byte price, end-buffer cap, re-expressed k=2 thresholds, large-segment protection), a new pilot, and then this file again.
- My reading: this is a new round (R21), not an add-on to R20. Adding it to R20 would delay the draw by weeks and void the R20b development, which was done on the current ladder.

---

## 11. Kill rules, stop rules, single look

**Before the draw (kill):**
- Pilot fails: R20b is not frozen; R19n is the only ML arm (1.1).
- Harness check fails (H1 below): no draw until fixed and re-checked on already-used windows.
- Identity check fails for any ML slot: no draw.
- External registration not done: `draw20.py --go` refuses.

**During the run (stop rules, outcome-blind):**
- N is fixed. There is no interim analysis, no partial look and no reduced-N analysis.
- Progress is read from row counts and `row_sha256` only.
- Never-played sessions are re-played whole (as R19). Run time may be extended. N is not changed.
- If, after re-plays, HARNESS_PERSIST affects more than 2 % of windows, or fewer than N x arms pairs are accounted for, the browser result is void (no claim), as R19.
- If any single arm fails (class ARM) in more than 5 % of its sessions in a stratum, the result is still computed, and the report shows that arm's failure rate next to every contrast that uses it.

**Single look.** One binding unseal per run (browser; simulator), as R19 section 10, with the once-only marker, the DECISIONS unblock line on origin, and no second unseal. The verdict script prints all families at once.

**After the look:** no re-analysis under other rules. A disagreement with the independent recompute beyond tolerance means no verdict until resolved and disclosed. Tolerances: per-window metrics within 1e-6 relative; the same-draw bootstrap with seed 20090 identical to 1e-9; booleans identical. For other bootstrap draws, only "within Monte Carlo error" is claimed (audit RB2).

---

## 12. Every R19 audit fix, and where it is handled

| audit item | fix in R20 | section |
|---|---|---|
| F1 / EV1: start-up "gain" vs RobustMPC and Fugu was a harness artefact (their first synchronous decision starts the adapter process, 160-200 ms) | **H1:** the Puffer adapter process is created at connect time, before the session clock starts. **H2:** every service-backed arm (R20, R19n, RobustMPC, Fugu) makes one warm-up decision call at session creation, before `play_request`; its answer is discarded. Registered check on the pilot and the burned-window smoke: the median of first frame minus segment-0 loaded differs by at most 20 ms between any two arms, and the k=1 decision latency median is under 50 ms for every service-backed arm. | 3, 11 |
| M2: tail losses not reported | Tail families with direction and margins, tested and reported | 5 |
| M3: natural mix | One descriptive line; strata reported separately | 2, 8.4 |
| M4: missing disclosures (re-plays, imputation, port caveats, excluded cells, byte and bitrate losses, abrDynamic) | Re-play count and reason in the report; per-contrast imputation rule; port paragraph for Fugu and RobustMPC; no excluded cells (every cell tested, 4.3 lists the expected failures); bytes and delivered bitrate in every table; `dyn` arm or a stated reason | 1, 3, 4, 8 |
| M5: over-claims | Fixed claim wording; "never claimed" list | 4.5 |
| C1: k=2 trigger rate and achieved power not reported | Trigger state logged directly; achieved power at pre-named effects in the report | 7, 8 |
| N2: cold-first-download evidence thin | Trigger rate logged in both runs, by stratum; first-rung measure 5 | 7 |
| F2: fastSwitch asymmetry; registered off-replicate dropped | **fastSwitch-off replicate:** a seeded random subset of 1,000 windows per stratum is played again with `fastSwitchEnabled = false` for every arm and with the ML slots not allowed to turn it on. Same analysis, descriptive, with pre-named direction "the R20 advantages keep their sign". Cost: 6 x 2,000 = 12,000 sessions. Cheaper option: the four simulator ablations only. **OWNER DECISION: replicate size or the cheaper option.** | 3, 8.8 |
| F3: objective and tuning asymmetry | Arm names state the objective and model; one sentence on tuning | 1 |
| F4 (fairness): Fugu port caveats | Port paragraph in every write-up | 8 |
| F5 / EV8: latency quoted from an old round | Latency from the R20 run | 8.10 |
| OPS-1: "blind completeness check" computed metrics | The completeness tool writes counts only; any per-session score file is written only by the verdict script after the unblock | 11 |
| RB2: cross-draw tolerance below Monte Carlo noise | B = 20,000; recompute tolerance only for the same draw | 4.4, 11 |
| Worker hardware not recorded | Every row's `env` block adds CPU model, core count, RAM, OS and kernel, Python version, worker container image digest; the verdict refuses rows without them | 3 |
| F4 (format): data and code not available | **Archive:** at the freeze, a tagged public release of the kit (no sealed paths; the sealed-name check runs on the release tree) with a Zenodo DOI. After the verdict, a second release with raw logs, per-session scores, verdict files and the analysis code, also with a DOI. Puffer data is referenced by object name and pinned listing, not re-hosted, unless its licence allows. **OWNER DECISION: release visibility and licence.** | 13 |
| F1 (format): AI assistance not disclosed | AI-assistance statement in this prereg (section 14) and in every write-up | 14 |
| Scopus condition 1: external registration | **OSF registration before the draw** (section 13) | 13 |
| L1: forecaster training months on the written record only | The training day list (or a per-chunk day summary) is committed to the kit and pinned | 13 |
| C2: re-arm chain of markers | Any aborted or test unseal marker is listed with its sha in the report | 11 |
| EV2, EV5, EV9, EV10: scope | Limits paragraph: single title (unless section 10 changes it), constant delay, drop-tail queue, no loss or cross-traffic, local HTTP/1.1, one population, metric validity | 8 |

---

## 13. Registration, freeze and archive (order of commits)

1. Owner go for the pilot. Pilot on already-used windows (plan section 5). Result in DECISIONS.
2. N fixed from the pilot SD (9.5). Owner decisions of section 17 recorded in DECISIONS.
3. Independent review of this file and all code. Fixes applied. Re-review.
4. **FREEZE commit** of this file, the R20 package, the kit, `draw20.py`, `power_r20.py`, the decision-quality code, the verdict code and the manifest. DECISIONS "R20 FREEZE" entry with all shas.
5. Public release of the frozen kit with a Zenodo DOI.
6. **External registration on OSF** of this file (PDF and the markdown), the freeze commit sha, the manifest sha and the DOI. The OSF registration id and timestamp go into `r20/FROZEN`.
7. Draw (one only). Data-only commit. Launch line in DECISIONS.
8. Browser and simulator runs. Completeness by counts. Unblock line. Single unseal. Independent recompute.
9. Results release with raw logs and a DOI.

---

## 14. AI-assistance statement

This pre-registration draft, the R20 development code and runs, and the analysis code were written with an AI coding assistant (Anthropic Claude, used through Claude Code), under the owner's direction. The owner sets the decisions, checks the numbers and is responsible for the content. An independent review (another session and a human check) is required before the freeze. The same statement, with the tool version and the roles (drafting, code, number tracing, figures), goes into every write-up.

---

## 15. Disclosure: design history (reported in every write-up)

1. R15: look 1 FAILED; R18 FAILED on the start-up gate. R19n (derived from R15 after those failures) PASSED R19's bar (browser and simulator, 6,000 windows each; audit: the PASS stands).
2. R19's bar changed after R18 (margins set after R18; disclosed in R19). R20's bar is new again: two strata, superiority on five main metrics, NI on three guards. It was written after R19's unsealed results and the audit were known. The R19 per-stratum effects shaped the power calculation and the size thresholds.
3. R20 development (DECISIONS 2026-11-12 10:00 and 13:20): on the 6,000 R19 windows; half A (even ids) for tuning, half B (odd ids) as a check. Scoping had already seen subsamples of half B (3 forecast-use and 7 planner settings). Seven settings tried on half A; R20a failed, R20c failed (VMAF p5 -0.61), R20b passed the registered development criterion as the only passer. R20d (bitrate bonus) was not run. Four interpretive readings by the executing agent are listed in the dev result, section 7.
4. The odd ids not seen in scoping looked worse on stall tails for R20b than the full half B.
5. The development criterion and all thresholds were registered before the first full development run and were not changed after.
6. The R19 trigger rate was replayed, not logged; R20 logs it.

---

## 16. Deviations policy

- Before registration: changes are normal edits, logged in DECISIONS.
- After registration and before the draw: a change is an amendment, dated, registered on OSF and in DECISIONS before the data it affects.
- After the draw: no change to hypotheses, margins, thresholds, families, estimator, B, seed or N. A rule-free code defect may be fixed only with the independent checker's written agreement, as R19. Every deviation is reported next to the result it affects, with the registered result also shown.
- Any analysis not in this file is labelled exploratory and makes no claim.

---

## 17. OWNER DECISION items

1. **dash.js Dynamic arm** (`dyn`): include (about +17 % sessions, family 74 to 90 cells) or not (one-sentence reason in the write-up). Section 1.
2. **Final sample size** per stratum. Proposal: 4,000 (8,000 windows, 48,000 sessions with six arms). Re-computed from the pilot SD before registration. Sections 2, 9.
3. **"Big success" size thresholds** (table in section 6, and +4 % Yin QoE / +0.10 VMAF against R19n in slow networks).
4. **Higher ladder or 4K titles.** Default: current ladder; my recommendation is to leave it for R21. Section 10.
5. **New margins:** switches 1.0 per session; R20 vs R19n stall share (2 or 3 points; power about 0.39 vs 0.90 at 4,000) and stalls per session (0.05); tail margins (section 5).
6. **fastSwitch-off replicate:** 1,000 windows per stratum, all arms (12,000 sessions), or the cheaper simulator ablations only. Section 12.
7. **Simulator role:** supporting (default) or co-binding. Section 3.
8. **Cells expected to fail** (section 4.3): keep in the families (default) or move to descriptive tables before the freeze.
9. **"Smarter decisions"** (section 7): required for "success" or reported next to it (default: next to it).
10. **Family alpha:** 0.05 per stratum family (default, separate claims per stratum) or 0.025 per family (0.05 across both strata).
11. **Archive and registration:** OSF account and visibility (public or embargoed until the results), release licence, whether Puffer objects may be re-hosted. Section 13.
12. **Go for the browser pilot**, then for freeze, registration and draw (DECISIONS 02:55, steps 4 to 6).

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

Source files: `desc_work/work/scores.jsonl.gz`, `desc_work/work/windows.json` (R19 browser, committed data); `desc_work/sim/*.jsonl` (R19 simulator rows); `r20_work/cand20/runs/r20b_5_{A,B}/r20b_5.jsonl` (R20b development rows). Plan sha256 `98c824ca...`; dev result sha256 `d44caaa9...`.
