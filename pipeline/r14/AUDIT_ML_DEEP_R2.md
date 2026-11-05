# Round-2 audit: srch_abm + rq bins1 + never-abandon + j2

**Scope.** This report draws on the area findings (A to I), each checked by two skeptics. Where a skeptic corrected a number, the corrected number is used. Claims that skeptics refuted outright are dropped. Items marked "(unverified)" were reported by one area and not checked by a skeptic. I ran no new simulations.

**Reference noise.** VMAF vs Fugu: SE 0.059, so z = 4 needs about +0.67 pooled. Rebuffer vs BOLA: SE about 0.0004–0.00047, so z = 4 needs about −0.0016 to −0.0019 raw. Under symmetric calibration it needs only about −0.0009 of raw ML rebuffer.

## 1. Remaining root causes, ranked

### VMAF vs Fugu: −0.434 pooled (slow −0.80, normal −0.065)

| # | Cause | Evidence | Reachable effect |
|---|---|---|---|
| V1 | **Fugu pays for VMAF with stall time in outage and startup segments.** VMAF has no stall term. | Segments where the pick shows rung 0 cost −0.512 slow. In those windows Fugu stalls 55 s against the pick's 5.8 s (rebuffer ratio 0.173). Startup segments k1–4 cost −0.29 slow, and Fugu stalls 1.9–2.3 s in the first 10 s against the pick's 0.24 s. | Mostly out of reach while staying level with BOLA on rebuffer. Even the clairvoyant oracle trails Fugu on those segments (−0.15 to −0.30 slow, depending on lam). |
| V2 | **The forecast carries too little information, so P05 sets the decision.** | Where P05 and P50 disagree, the pick follows P05 in 81% of decisions, and still in 66% when P20 and P50 together outweigh it. True-path value lost: 4.20 J per decision, 67% of it from picks that are too low and 49.5% at buffer ≥ 8 s. The same search with the true trace gains +2.09 slow / +1.07 pooled. Normal windows are already at the clairvoyant level. | A causal forecaster would need about 60–75% of the clairvoyant value to clear both binding cells. No verified lever gets there. |
| V3 | **Startup ramp k1–4** | −0.158 pooled. Clairvoyant safe-up bound +0.137 pooled. A blanket +1 rung gives +0.53 slow VMAF for +0.98 s of stall. Two claims are wrong: the RTT is already removed from goodputs (rcabr6.py:53-59), and the forecaster already sees history length. | +0.01 to +0.04, and only if early-decision coverage turns out to be conservative. |
| — | **Risk structure is not a cause.** | Every E3 and E5 variant lands on the pick's lam trade-off curve (±0.15). | ≈0 |

The combined realistic upside of V1–V3 levers is about +0.10 to +0.25 pooled. That is not enough to tie Fugu.

### Rebuffer vs BOLA: raw +0.00003 (z 0.07); sym +0.0009 (z 1.90)

The cell is a tie between two offsetting effects. The ML stalls more while waiting for rung ≥ 1 segments: 0.70 vs 0.35 s per slow window. BOLA stalls more on rung 0: 0.78 vs 0.46.

| # | Cause | Evidence | Ceiling / realistic |
|---|---|---|---|
| R1 | **Entering outages with less buffer and a rung 2–3 segment in flight.** Never-abandon cannot rescue it. | The 81 outage windows contribute +0.71e-3. All other windows contribute −0.74e-3. Outside startup: stall per outage 1.68 vs 1.18 s; rung 2–3 in flight 13% vs 4%; buffer 5.0 vs 7.7 s. Startup outages are equal for both. | Ceiling +0.0007 (z about 1.7 raw). Realistic +0.0002 to +0.0004. |
| R2 | **Up-switches that start a fastSwitch replacement chain at 3–9 s of buffer.** | +130.8 s/seed [87, 184] in this category, against 0.3 s for BOLA. The riskiest subset (margin < 0.5) is 181 episodes/seed, 89.6 s of stall and 0.089 gross VMAF. Example qs90 seed 0: 38.3 s vs 1.0 s. The finding's j2 mechanism was wrong: the first step already searches all 8 rungs, and j2 only widens the continuations. Replacement downloads are never observed by the forecaster (sim15.py:232). | Removal-only upper bound: z +1.3 to +2.3. This overlaps R1, because the same windows dominate. |
| R3 | **Tail stalls from never-abandon** | Rows with ≥ 10 s of stall rise from 62 to 75. Two windows (qs90, qPf8) add +0.00019 pooled. Only about 40–60% of that tail comes from new-segment downloads; the rest comes from replacement chains or from the policies diverging. The learned rule saved a net −52 s/seed at −0.71 VMAF. Planner-owned abandonment (planN) could not see the outage: its splice reverts to the decision-time forecast after second k (abandon15.py:98-106). It fired only 33 times. | z +0.3 to +1.2; VMAF −0.03 to −0.1, which includes the cost of the 10-s ABANDON_LOAD lock. |
| R4 | **The sym lead comes from calibration and is not measured.** | The ML ratio of 1.142 belongs to sw15, a different policy (13.2 vs 5.2 sim redownloads per session). BOLA's ratio is 1.32 [1.12, 1.82]. Across that range, z runs from about −3 to +5. | A measurement, not a fix. |

The categories are associative and overlap, so the R1–R3 effects cannot be added.

## 2. What changed since round 1

- **Package matches the pick.** The fcabr package reproduces the pick bit-for-bit (225/225 sessions, ΔVMAF 6e-14). Browser parity is 0 mismatches over 3250 decisions.
- **E3/E5 already screened on SEL** (sel_v3g/h, against the pick):
  - shared continuations: −0.059 [−0.097, −0.019];
  - tvc14: −0.003;
  - tvs0.7 (spread-aware terminal value): +0.021 [−0.007, +0.052];
  - cpr (change-point level reset): −0.096;
  - q3sym/q5sym: +0.131 / +0.291 vs Fugu, but rebuffer −0.0042 / −0.0051 vs BOLA.
  - Tree 3-2 and CVaR were never run on SEL. On the subsample they sit on or below the lam curve.
- **The F1 kill does not hold as evidence.** About 90% of its loss came from the learned-abandon cascade, and F1 entered at a looser calibration level than the rq base (P05/P20/P50 coverage 0.053/0.206/0.503 against 0.034/0.148/0.439). F1 has never been run inside the pick.
- **Latency measured.** On 25 subB slow windows: p50 14–15 ms, p99 28–30 ms, max 33–38 ms. On outage-heavy rows: p99 33 ms. That is within budget and lower than the base.

## 3. Validity status

- **Scoring holds.** Four areas rebuilt V4 exactly (max error 4e-14). The lead margin does not decide anything: VMAF vs Fugu stays at −0.43 to −0.52 for leads of 0–1 s. The train6 in-sample share shows no measurable inflation, but power is low.
- **BOLA rebuffer cell: unresolved (major).** The sign of the sym lead is undetermined (R4). It cannot be claimed until the pick's own browser ratio is measured.
- **Estimator (unverified, area G).** W3's table averages the 5 seeds. The registered analysis14 estimator uses one seed per window, which gives BOLA rebuffer z 0.71 raw / 2.35 sym and 11/12 under sym. Settle this by the pre-registered rule, not by whichever result is better.
- **n_segments = 50 (minor, corrected).** In sim, Fugu and RobustMPC also see K = 50 (sim14.py:78; Puffer caps its lookahead at the ready frontier), so the sim cells are symmetric. The browser is not: Fugu is bound to 76 segments (decider14.py:154) while the ML uses 50. Bind every planning arm the same way in both sim and browser. The end-of-session category is only −0.025 pooled.
- **Latency (minor).** The browser bridge is a synchronous XHR (arms.js:34-36), so it adds latency to decider arms but not to native BOLA. Record the pick's latency for the record; expected effect ≈0.
- **Other open items (unverified, area G):**
  - ML seed 3 is a stall outlier (slow rebuffer 0.0114 vs about 0.0090 for the other seeds).
  - VMAF has never been calibrated against the browser, and the ML's own VMAF bias is the largest unknown in the Fugu cell.
  - The normal stratum is left uncalibrated (ratio 1).
- **Process.**
  - The /tmp disk filled repeatedly, so areas E and F worked read-only, and several skeptics could not recompute.
  - The local origin/main tracking ref was moved from 8f048f6e back to 4f2bee6c.
  - A `git fsck` (pid 548) may still be running.
  - The local remote (ghostCODERWEB) lacks r14-w3 and r14-w6; the source of truth is lFalcoNl/fc-abr-ml.
  - No protected data was opened.

## 4. Experiment plan, ranked

**Common design for every cell.** SEL 1200 × 5 seeds, paired against the pick, recording-clustered bootstrap. Report:
- all 12 z values, raw and sym, under both the seed-mean and the registered estimator;
- the stall split by context × rung;
- per-seed results.

Every lever must be bit-identical when switched off (test_equiv15). Cost is about 1.5–2.5 core-hours per cell. Every lever is judged against the pick's lam frontier (lam 40/80/160 cells) at matched VMAF. For reference, lam 80 gives +1.0 raw z for −0.166 VMAF.

1. **srch_rw-b: first-step feasibility check on replacement chains (R2).**
   - Implementation: exclude an up-switch r > last when the buffer is ≥ 3 s and the chain plus the new segment, at min(last 5 new-segment goodputs, P05) plus QC dead time, would overrun the buffer.
   - Cells: rw × j2 crossed, 2×2.
   - Expected: rebuffer −0.0003 to −0.0009; VMAF −0.03 to −0.06.
   - Kill if VMAF falls by more than 0.05, the up_rep_b3-9 stall falls by less than 30%, or the cell does not beat lam 80 at matched VMAF.
   - Skip variant (a), the 4th scenario: it duplicates the killed fade scenario.
2. **ab_rule=imm: physics-only rescue abandonment (R1, R3).**
   - Implementation: at the 1-s checks of a new segment above rung 0, abandon only if the predicted stall at the in-flight rate exceeds the predicted stall of refetching a lower rung that fits. Use the same rule in the world, the abm model and the browser (stepwise form). Then run it again crossed with rw.
   - Add a never-only cell without j2 to separate the j2 effect.
   - Expected: net stall −20 to −50 s/seed; z +0.3 to +1.2; VMAF −0.03 to −0.1.
   - Kill if VMAF falls by more than 0.05 or net stall by less than 15 s/seed. Judge on total stall, not by category.
3. **D1 information ladder (diagnostic; decides whether to run steps 4 and 5).**
   - Implementation: blend the truth into the scenarios in log space at w = 0.25/0.5/0.75, each at lam 40/80/160.
   - Read off the error reduction needed for +0.67 VMAF together with −0.0009 rebuffer (sym) / −0.0019 (raw).
   - If w = 0.5 misses those targets, report the Fugu VMAF test as not achieved by a causal controller in this family.
4. **F1 inside the pick with an on-policy level map (C1, C2), gated by regret replay (C4, D2).**
   - Gate first: the per-decision value-loss metric must rank the existing variants (sym5, F1, tree) the same way SEL does.
   - Then require value loss at least 15% below 4.20 J per decision before any SEL run.
   - Expected: VMAF −0.2 to +0.15; F1's aggressiveness may turn into stalls.
   - If the gate passes: DAgger collection from the pick (C5, about 3.5–7 core-hours), covariate-only loss weights. Weights that depend on realised capacity make pinball improper and are not allowed.
5. **Learned terminal value (H4).** Port strat16 s16_vf so it respects jump and fetch_rule; it currently drops both silently. Retrain on the pick's rollouts (train6, cross-fitted). Gate on within-decision ranking (Kendall tau), not global R². Expected 0 to +0.1, possibly up to +0.3. Kill if the frontier gains less than +0.1 VMAF.
6. **Hazard scenario (R1).** Use level features (AUC 0.86); the decline slope alone has AUC 0.46–0.59. First check offline that it adds information beyond rq's P05. Keep it only if it beats the lam frontier.
7. **Startup calibration by observation count (V3).** Only if held-out early-decision coverage turns out conservative. Expected +0.01 to +0.04.

**Validity tasks, run alongside:**
- (a) Run the fcabr pick in the browser on the 472 burned windows to get r_ml and r_bola jointly, and propagate them into the sym z.
- (b) Make the n_segments binding symmetric between sim and browser.
- (c) Lock in the registered estimator.
- (d) Record the pick's latency.

**Dropped:** sym5 and P10..P90, shared continuations, tree/CVaR, tvc/tvs/cpr, j ≥ 3, and the A3 "RTT-free level" fix.

## 5. Stop condition

- **VMAF ≥ +0.2 vs Fugu:** no verified fix. Steps 4 and 5 have unverified central estimates of about +0.1 (P(≥ +0.15) ≈ 30–35%). Unless step 3 shows that partial information is enough, the VMAF side meets the stop condition.
- **Significant rebuffer change vs BOLA:** not met yet. Steps 1 and 2 are cheap, general, and expected to give a paired rebuffer change of −0.0003 to −0.0009. That should be significant when paired against the pick.

Recommendation: run one bounded round (steps 1–3 plus the validity tasks; steps 4–5 only if their gates pass). Stop if no cell beats the lam frontier.

## 6. Probabilities

- **P(12/12 at z ≥ 4): about 1–2%.** The Fugu VMAF test alone has about a 3–5% chance.
- **Narrower claim (11/12, all except VMAF vs Fugu; Fugu's lead documented as bought with about 10× the stall time and shown clairvoyantly to be beatable):**
  - BOLA rebuffer z ≥ 4 under sym: about 20%. This depends on the browser ratio coming out at 1.14 or below.
  - Under raw: about 5%.
- **Holding the current 10/12 with an honest write-up:** above 80%.

## 7. Message for the ML session

Round-2 audit summary. Your pick reproduces exactly (fcabr 225/225, browser parity 0 mismatches). VMAF vs Fugu −0.434: Fugu earns most of its lead by stalling in outage and startup segments (55 s vs 5.8 s per outage window). Normal windows are already at the clairvoyant level. The rest is forecast information: P05 decides 81% of the disputed decisions, and the clairvoyant search gains +1.07 pooled. E3 and E5 add nothing; your sel_v3g/h results agree, and all such variants sit on the lam curve. The F1 kill is confounded by the abandon cascade and a calibration mismatch, so it says little about F1 itself.

The rebuffer-vs-BOLA tie: you stall more on rung ≥ 1 segments (0.70 vs 0.35 s/slow window), and BOLA stalls more on rung 0.

Please run, on SEL 1200×5, paired against the pick, with stall split by context × rung, all 12 z (raw and sym) under both estimators, and the lam 40/80/160 frontier as control:
1. **srch_rw-b:** first-step chain feasibility. Exclude r > last if buffer ≥ 3 s and chain plus new segment overruns at min(last 5 new-segment goodputs, P05) plus QC. Cross with j2. Kill: VMAF −0.05, or below the lam-80 frontier.
2. **ab_rule=imm:** physics-only rescue abandonment on new segments with a stepwise browser form. Add a never-only cell without j2. Kill: VMAF −0.05, or net stall reduction < 15 s/seed.
3. **Information ladder:** truth blended into the scenarios, w = 0.25/0.5/0.75. If w = 0.5 cannot reach +0.67 VMAF together with −0.0009 rebuffer, report the Fugu VMAF test as not achieved by a causal controller.
4. **Gated:** F1 inside the pick with an on-policy level map (regret-replay gate first), then a ported s16_vf. The current s16_vf drops j2 and fetch_rule.

Validity:
- Run the fcabr pick in the browser on the 472 burned windows to measure your rebuffer ratio. The sym BOLA lead uses sw15's ratio and its sign is undetermined.
- Bind all planning arms to the same n_segments in sim and browser. In sim Fugu also sees 50; in the browser it sees 76.
- Fix the estimator to analysis14's registered rule before any claim.

Stop after this round if no cell beats the lam frontier. P(12/12) ≈ 1–2%.