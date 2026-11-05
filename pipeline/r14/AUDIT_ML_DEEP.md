# R14 ML ABR deep audit: why the ML loses to Fugu on VMAF and to BOLA on rebuffer under fair rules

**Scope.** I used SEL sel_v2 rows, oracle15/fixed subB rows, burned browser rows (precheck, pilot, segtable) and code on origin/main, origin/claude/r14-w3 (head 4c0f0574) and origin/claude/r14-w1. I opened no protected data. Two skeptics checked every finding. Their corrections are used here and the parts they refuted are dropped.

**New reference point.** The best cell is now **srch_abm** (commit 58c1bc8b), where the search's rollout model uses the ML's own abandonment rule:
- 11/12 tests pass under calibration; min z is -14.05.
- Pooled VMAF vs Fugu is -1.33 [-1.52, -1.15].
- Slow-window VMAF is +0.48 [+0.26, +0.70] over the anchor; rebuffer is unchanged.

## 1. Executive summary: root causes, ranked

| # | Root cause | Evidence | Recoverable (pooled) | Confidence |
|---|---|---|---|---|
| R1 | **Abandonment cascade.** The learned trigger always refetches rung 0 (abandon11.py:89-91; arms.js:125 `ans.rung \|\| 0`). dash.js ABANDON_LOAD then refuses up-switches for 10 s of wall-clock time (sim15.py:177,224; sim_b.py:95,127). Rung-0 segments arrive 0.1-0.2 s apart, so each abandon locks in about 7-10 rung-0 segments (VMAF ~37), often after capacity has already recovered. | 114 of 600 slow windows contain an abandon. They hold -1.56 of the -2.99 slow VMAF gap (under abm: -1.42 of -2.51) and **all** of the raw slow rebuffer deficit vs BOLA (+0.00285 of +0.00229). Causal checks: where only one of two arms with the same planner abandons, that arm loses 4-6 slow VMAF with no consistent stall benefit. Removing the lock in sim15 gives sw15 +2.27 [1.59, 3.05] slow VMAF (an upper bound). Part of this is selection: comparators also see more dips in these windows. | VMAF +0.1..+0.35 on top of abm; rebuffer -0.002..+0.001 | High on mechanism, medium on size |
| R2 | **Over-insured planning that does not recover after dips.** The search uses three comonotone rq paths, P05/P20/P50, weighted 0.5/0.3/0.2 (srch15.py:46,48; the true bin masses would be .125/.225/.65). Nothing above the median is planned for, and lam 40 and tv2 sit on top. | In slow windows the ML sits at the 12-s buffer cap about 20% of wall time (oracle 1.8%) and shows 22-27% fewer bytes. It spends 13% of screen time at rungs 6-7 (Fugu 32%, oracle 36%). Rung 0 on screen explains -2.23 of the -2.99 slow gap. The excess comes from *staying low* after a dip, not from dropping early: stay-low decisions are 6.3 per session vs Fugu 3.2 and oracle 3.8 (at buffer >= 8 s: 3.77 vs oracle 0.37), while early drops are 0.79 vs Fugu 0.89. An up-switch at full buffer starts a 5-segment burst that the P05 path prices as a 3.4-s stall. Contrary evidence: P10_P30_P50 lost 1-1.7 slow VMAF, and rq (more pessimism) helped. | 0..+0.5, sign uncertain | Medium |
| R3 | **Replacement chains that cannot be interrupted.** svc arms are consulted once per new segment (sim15.py:140), their replacements cannot be abandoned (sim15.py:225), and the segment after a burst reuses the pre-burst rung. | ML has 17 stalls of 5 s or more vs BOLA's 6. Dropping the 10 worst slow windows moves pooled raw rebuffer vs BOLA from -0.00115 to -0.00022. 64% of ML long-stall seconds overlap a replacement in flight, mostly at about 0.75 Mb/s (BOLA: 27%). In the browser, the post-burst segment keeps the burst rung 96% of the time (BOLA/Thr: 40-43%). | rebuffer -0.0005..-0.0015; VMAF ±0.15 | Medium-high |
| R4 | **The forecaster is weak where decisions are made.** The nets are trained on the old media (sw15_variant.json:52,59). The pinball loss is uniform over taus and horizons (capacity6.py:45-49). The RTT floor `max(dl-rtt, 0.5dl)` (rcabr6.py:43,57) reads about 0.56x the true capacity on rung-0 samples at RTT >= 200 ms. | The learned forecaster beats a fixed-spread harmonic mean by only +0.18 pooled [+0.03, +0.33]. Program F0 shows forecast quality does matter: 25% less log error gives +1.37 [+0.90, +1.90] slow VMAF, and the value lies in dip timing at 1-6 s. Recovery after an outage takes 5.9 s vs Fugu's 3.0 s (13.7 vs 3.0 s at RTT >= 200 ms). The retrained V1 net (17% lower pinball) has never run inside srch. | +0.1..+0.5 | Medium-low |
| R5 | **Structural, not winnable.** Fugu buys VMAF with stalls: 14.25 s per slow session, and on-screen VMAF ignores stall time. | The clairvoyant oracle B (beam 4) beats Fugu by only +0.81 [+0.27, +1.22] slow. The unwinnable part is about 0.1 pooled (CI 0-0.25), driven by one or two outlier windows. | 0 | Medium |

The gap is decision structure (R1-R3) on top of a forecaster that adds little conditional information (R4). Re-weighting the objective cannot close it. Moving lam over 40/80/160 changed pooled VMAF vs Fugu only to -1.42/-1.41/-1.44, and even the clairvoyant oracle gains just +1.54 slow VMAF going from lam 40 to lam 5.

## 2. Decision-diff decomposition

For the anchor, pooled VMAF vs Fugu is -1.582 [-1.78, -1.40], of which the slow windows supply -1.49. This is the non-overlapping split from Layer 8 (on-screen VMAF rebuilt to within 1e-4):

| Situation | Pooled VMAF | Cause |
|---|---|---|
| A. Rung-0 streak after an ML abandon | -0.67 [-0.82, -0.55] | R1; 82% of these segments have >= 1.5 Mb/s in the next 8 s |
| B. Rung 0 in genuine outages (Fugu stalls instead) | -0.26 | R5/R2 |
| C. Other rung 0 | -0.12 | R2 |
| D. Startup, segments 1-12 | -0.21 | R2/R4 (half of the normal-window gap) |
| E. End of session | -0.07 | Benchmark-specific; do not exploit |
| F. Holding rungs 4-5 while Fugu is at 6-7 | -0.13 | R2 (burst pricing) |
| G+H. Near a Fugu stall / residual | -0.13 | |

- Component A is also the largest loss against RobustMPC (-0.48). abm fixes part of it, which is why the RobustMPC VMAF z rose from 1.62 to 4.55.
- 99% of the ML's rung-0 segments are first decisions that are never replaced. Fugu's rung-0 copies arrive at 0.55 s of buffer, next to its stalls; the ML's arrive at 4.2 s.
- The rebuffer deficit is a tail of about 10 windows, 9 of them with an abandon. The pattern is an up-switch at 10-16 s of buffer, a replacement burst, then a capacity drop.

Ruled out as causes:
- State reconstruction: srch on the true trace matches oracle B in 250 of 250 decisions.
- Latency: browser p99 is 72 ms.
- Search width: beam 4 on real forecasts gives -0.08 slow VMAF.
- Feature freshness.

Fugu's simulated delivery_rate is the exact trace capacity (fugu13.py:134-135); that matters for browser transfer, not for these causes.

## 3. Validity verdict

The VMAF loss to Fugu is **genuine**:
- Fugu's simulated VMAF matches the browser once the start rung is matched (-0.24 [-0.72, +0.35]).
- Seeds agree: slow gap -2.71 to -3.30.
- In-sample minus out-of-sample is -0.25 [-1.41, +1.14]; the test has low power, but in-sample data would favour the ML anyway.

Several reported wins are not yet valid:

1. **The simulated BOLA is wrong under replacement (critical).** On 127 burned slow windows, BOLA VMAF is 84.49 in the browser vs 76.68 in the simulator (+7.8 [+6.65, +9.02]); the ThroughputRule control is -0.11. The bias is -0.92 in sim14, +4.75 in sim15 and +7.8 with qc 0.36 s, so the replacement physics creates it. score_screen.py:124-147 scales only BOLA's stalls (x1.804). The ML's VMAF lead over BOLA falls from +6.5 to roughly +1.5..+2.4 pooled, possibly near 0, and the rebuffer-vs-BOLA target is mis-set.
2. **Calibration is one-sided (major).** ML rows are never scaled (score_screen.py:11). Applying the ML's own browser/sim ratio (1.142 slow) cuts the BOLA rebuffer z from +1.9 to about +1.0. Within BOLA's ratio CI [0.95, 2.99] the sign is undetermined. The raw z is -2.84.
3. **The rq flag copies the slow-window (W4b) thresholds (major, rule breach).** See candidate15.py:474-481, set at 601-602. The flag fires on 90.5% of slow decisions and 4.5% of normal ones, so it is effectively an online stratum label. srch_abm inherits it. There is no runtime 'all' mode yet; the single 'all' map is about as well calibrated on held-out data, so removing the flag is probably cheap, but that is unmeasured.
4. **The scoring rule may over-credit replacements.** The time-weighted rule credits copies that arrive mid-segment, yet the media has one IDR per 2-s segment (build_media.sh:26). Strict scoring would move VMAF vs Fugu +0.14 in the ML's favour. This must be settled with a frame-level browser probe, for all arms, before the freeze.
5. **There is no browser decider for srch** (decider14.py:55-94 builds sw15 only), so no srch gain has been shown in the browser.

**Is the ML genuinely learning?** Only weakly. The learned forecaster adds +0.18 pooled VMAF over a fixed-spread heuristic, and the learned trigger adds +0.14 over rule A1. The rest comes from the search and the hand-built simulator model. GAP_B4's "forecast error -4.87" label mixes dip timing, the abandonment mismatch (now fixed by abm) and the terminal value.

## 4. Algorithmic limitations

- Abandonment and the refetch rung are chosen by a classifier that cannot see the 10-s lock or the VMAF cost. The planner models the lock but is never asked whether to abandon.
- The scenarios are three deterministic marginal-quantile paths: no upside, no structure for recovery after a dip, and ad-hoc weights. Each scenario's continuation is planned knowing that scenario's future, which is why a wider beam helps the oracle but not the ML.
- Once started, a replacement chain cannot be revised, and the goodput measured during the burst is thrown away.
- The terminal value is linear in buffer and ignores forecast spread (srch15.py:119-127).
- Forecaster training data:
  - it was collected on the old media, under behaviour policies that never play srch;
  - only 13.1% of training seconds are below 6 Mb/s, against 41.9% in SEL;
  - the median-of-8 level updates slowly at full buffer.

## 5. Ranked experiment plan

Rules for every cell:
- Base: srch_abm.
- SEL 1200 windows with **all 5 ML seeds per window**; current rows use one seed per window (pos%5).
- Recording-clustered paired bootstrap (analysis14).
- Report all 12 z's, raw and symmetrically calibrated, and the frontier at matched rebuffer.
- Lever off must be bit-identical (test_equiv15). Write the LEDGER line first.

| # | Experiment | Implementation | Expected effect (pooled) | Cost | Kill criterion |
|---|---|---|---|---|---|
| E1 | Planner-owned abandonment | At each progress check, compare J(continue) with J(abandon, refetch at r') for every r' below the current rung, using sim_b's 10-s lock. Pass r' through Learned11.refetch (decider.py:47, arms.js:125). Diagnostic cells: no abandonment (fetch_none), and refetch floor max(1, r-2). | VMAF +0.1..+0.35; rebuffer ±0.001 | Medium | Gain < +0.1 with CI including 0, or raw BOLA rebuffer worse by > 0.0005 |
| E2 | Burst-aware commitment | Price the whole uninterruptible chain, plus the next segment at the cached rung, under P05 and a fade scenario fitted on train6. Allow jumps of several rungs. Then add sim15 Opts.svc_redecide and a downward-only re-decision in arms.js (ML only, disclosed). | rebuffer -0.0005..-0.0015 | Medium | Stalls of 5 s or more not below 12/600 (baseline 17) |
| E3 | Scenario and risk structure, on top of E1+E2 | strat16 s16_alpha {1, .75, .5}, tree 3-2; a symmetric P10..P90 set; continuations shared across scenarios (not planned with each scenario's future known); lam {40..320}. The sign is stated as uncertain in advance. | 0..+0.4 | Medium-high | No frontier shift of at least +0.3 slow VMAF |
| E4 | Forecaster | Add an fc_net lever for V1/V2 in srch, with rq refit on windows outside V1's training positions. Offline gate: slow-only pinball and sharpness by capacity bin, against heteroscedastic baselines. Then train in Program F1 with a decision-focused loss (tau <= 0.5, horizons <= 12 s, < 6 Mb/s, decision-sensitivity weights), an RTT-aware floor, clean history after abandons and decayed session context, cross-fitted by recording. | +0.1..+0.5 | High | < 5% slow pinball gain, or SEL gain < +0.15 |
| E5 | Recovery and terminal value | Reset the level at change points. Use a spread-aware terminal value with zero slope at the buffer target plus one segment (or s16_vf). Controls: tv1 and tv1.5. | 0..+0.15 | Low | Stay-low decisions at buffer >= 8 s unchanged |
| V1-V5 | Validity track (in parallel; required before any claim) | V1: fix and revalidate the BOLA port on the 466 burned windows (rung agreement >= 90%, VMAF inside the browser CI). V2: symmetric calibration using srch's own browser ratio, with ratio uncertainty bootstrapped. V3: rq 'all' or data-driven bins, with x0.7/x1.3 threshold sensitivity. V4: frame-level probe of the on-screen rule. V5: CandidateSession15 browser decider plus parity gates. | — | V1 and V5 high | — |

Order: V3 now; E1 and E2 together; V1 before any lam operating point is frozen; then E3; the E4 offline gate in parallel; E5 last.

## 6. Honest assessment

z >= 4 vs Fugu needs the ML to lead Fugu by at least +0.41 pooled VMAF. That is +1.75 from srch_abm, or about +3.5 in slow windows.
- The clairvoyant oracle beats Fugu by only +0.81 slow. Matching it with causal information would need about 35-40% more shown bytes, allocated as well as the oracle allocates them.
- E1-E5 realistically add +0.4 to +1.2 pooled, which leaves a gap of -0.1 to -0.9.

**P(z >= 4 on all 12 tests) < 5%. P(any significant VMAF win over Fugu) ≈ 5-10%.**

**The narrower claim** (all 3 metrics vs ThroughputRule, BOLA and RobustMPC, plus QoE vs all 4) is plausible, about 40-60%, but **not supported today**. srch_abm's 11/12 rests on the invalid BOLA port, one-sided calibration, the W4b-copied flag and the missing browser decider. After V1-V5, it is genuinely supported only if all of these hold:
1. The nine ThroughputRule/BOLA/RobustMPC cells and Yin vs Fugu reach z >= 4 under symmetric calibration on SEL multi-seed, and again once on CONF.
2. The browser run with the srch decider passes the same cells, with the parity gates met.
3. The learned components beat the fixed-spread heuristic by a material margin (title rule).
4. The narrowed family is registered in DECISIONS before CONF, and the VMAF loss to Fugu is reported with its CI.

If E1-E3 shift the frontier by less than +1 slow VMAF at matched rebuffer, report the negative result on Fugu VMAF plainly.

## 7. Implementation message for W3

W3: the deep audit is done. Base all new cells on srch_abm. Every lever must be bit-identical when off (test_equiv15). Write the LEDGER line first. Run SEL 1200 with all 5 ML seeds per window and the clustered bootstrap. Report all 12 z's, raw and with symmetric calibration, and the frontier at matched rebuffer.

1. **Now.** Add RQForecaster mode 'all' and a data-driven-bin mode to replace the W4b flag (candidate15.py:474-481, 601-602). Run x0.7/x1.3 threshold sensitivity. Log, per decision: J for each first rung and scenario, buffer, in_ab and the scenario rates.
2. **E1, planner-owned abandonment.** At each progress check, compare J(continue) with J(abandon, refetch at r') for every r' below the current rung, using sim_b's 10-s lock. Forward r' via Learned11.refetch. Add diagnostic cells fetch_none and refetch floor max(1, r-2). Kill it if the pooled VMAF gain is below +0.1 or raw BOLA rebuffer worsens by more than 0.0005.
3. **E2, burst-aware commitment.** Price the whole uninterruptible replacement chain, plus the next segment at the cached rung, under P05 and a fade scenario fitted on train6. Allow jumps of several rungs. Then add sim15 Opts.svc_redecide and a downward-only re-decision in arms.js (ML only, disclosed). Report stalls of 5 s or more (baseline 17/600).
4. **V1, BOLA port.** Fix the BolaRule port under replacement and qc 0.36 s (the browser reads +7.8 slow VMAF above the simulator). Validate VMAF, rungs and kb/s per arm, the ML included, on the 466 burned windows. Then calibrate symmetrically using srch's own browser ratio. Do not freeze any lam before this is done.
5. **E3, on top of E1+E2.** s16_alpha {1, .75, .5}, tree 3-2, a symmetric P10..P90 set, continuations shared across scenarios, lam {40..320}.
6. **E4, forecaster.** fc_net V1/V2 in srch, with rq refit on windows outside V1's training positions. Apply the offline slow-bin pinball gate. Then a decision-focused F1 loss, an RTT-aware floor and clean history after abandons.
7. **V4 and V5.** Run the frame-level probe of the on-screen rule. Build CandidateSession15 with parity gates before any browser claim.

No slow-window thresholds and no per-regime tuning. Full superiority remains unlikely; report effect sizes whatever their sign.