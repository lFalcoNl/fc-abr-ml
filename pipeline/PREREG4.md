# Pre-registration 4

Written 2026-10-16. The project owner (FalcoN) approved the plan in session on 2026-10-16:
- close PREREG3;
- open PREREG4;
- fix the simulator and fairness defects found by the audit (`analysis_nistall/AUDIT_2026-10-16.md`);
- rebuild the controller;
- run the sealed test only if the ML clears the dev gate below.

This file is committed before any code it names is written and before any score under it exists. `PREREG4.lock` hashes this file and the code it names. The lock is committed after the Phase 0 code is written and before any baseline or ML is scored under the new physics. A change after the lock is an amendment: logged with its reason before the result it could affect.

## 0. What is closed, what is known

- **PREREG3 is closed without a test look.** `TEST_LOOKS.jsonl` has no PREREG3 entry, and the PREREG3 test days (2022-06-01 to 07) were never downloaded.
- **PREREG3 dev results are exploratory and selection-biased.** About 20 candidates were scored on the same 1,500 dev windows. They were also scored under the physics defects in section 3. None of them is evidence for this claim.
- **What is known before this file:**
  - On PREREG3 dev, under the old physics, the simulator-faithful Fugu approximation (TTP-MPC) had the highest pooled linear QoE of all baselines (10.890 vs tuned MPC 10.669).
  - The pre-parity ML P6 tied it on longest stall and stalled-session share.
  - That is why Fugu is named as the expected comparator below. The comparator is still chosen by the rule in section 6, not by name.

## 1. Data: Stanford Puffer public release

| split | days (11:00 to 11:00 UTC) | windows (sha256 hash order of `session_id#window`) | use |
|---|---|---|---|
| train | 2022-01-01 to 2022-01-14 | all | every learned component of every controller (ML forecasters, Fugu's TTP, Pensieve); controller-setting optimisation |
| dev-select | 2022-03-01 to 2022-03-07 | positions 0 to 1499 (the PREREG3 dev set) | all development, baseline tuning, candidate selection |
| dev-confirm | 2022-03-01 to 2022-03-07 | positions 1500 to 2999, never scored by anything before its use in section 7 | the dev gate only |
| test | 2022-06-01 to 2022-06-07 | positions 0 to 2999 | the single sealed run (section 8) |

The test days are downloaded only by the sealed runner, after the dev gate passes. The real10 / Norway / Lumos recordings are not used by any component under PREREG4: every controller learns from the same Puffer TRAIN data.

## 2. Trace rule (PREREG3 section 1.1, with the round-trip correction of section 3.1)

Per chunk:
- send time from `video_sent`;
- ack time from `video_acked`, joined on (`session_id`, `index`, `video_ts`);
- `size` in bytes;
- `rtt` in microseconds.

**Transfer time** = max(ack − send − rtt, 0.5 × (ack − send)). This removes the request round trip, which the simulator charges separately. The floor guards against a smoothed RTT larger than the transfer.

**Per-second capacity series:**
- Each second covered by a transfer takes 8 × size / transfer time (the mean if several overlap).
- An idle second takes the `delivery_rate` of the most recent chunk sent before it. `delivery_rate` is TCP's own rate estimate and contains no round trip, so both estimators measure the same quantity.
- RTT per second comes from the covering chunk, else the most recent one.
- A second with no RTT at all (before the first ack) takes the session's first observed RTT. The number of such seconds is counted and reported. The PREREG3 constant 45 ms is gone.

Sessions split at gaps over 10 s. Non-overlapping 240 s windows; remainders are dropped. All as PREREG3.

## 3. Simulator physics ("physics v4"; every controller, identically)

1. **One round trip per request.** A download starts with one RTT (the trace's RTT at the request time), then delivers bits at the per-second capacity of section 2.
2. **No oracle first decision.** The first segment of every session is fetched at the lowest rung by the simulator; no policy is consulted. Every later decision has at least one measured download. `State.throughput_kbps` is never the trace's capacity.
3. **Causal RTT.** `State.rtt_ms` is the RTT of the last completed download, the one charged in point 1 for it.
4. **Explicit edges.**
   - Each window plays floor((240 − 40) / 4.004) segments.
   - If a session runs past the end of its trace, the trace continues from its start (as Pensieve's environment). Each session records the seconds played on wrapped trace (`wrapped_s`).
   - A download still running after 600 s is ended and counted (`capped_downloads`).
   - Both are reported per controller. Any capped download in the confirmatory run is reported as a defect.
5. **Segment sizes.**
   - The simulator delivers the real per-segment sizes of the committed encode manifest.
   - Every size-aware controller is given the same real sizes for the next 8 segments at every rung (`State.sizes_ahead_kbit`): MPC, RobustMPC, TTP-MPC (Fugu) and the ML. A DASH manifest or segment index carries these sizes, and the reference MPC and Fugu implementations use actual chunk sizes.
   - Pensieve receives the real next-chunk sizes as its size input (the published input).
   - Rate-based controllers (dash.js throughput and Dynamic, BOLA, BBA-0, hls.js, FESTIVE) work on nominal bitrates as their reference implementations do.
6. **Abandonment (player feature, rule A1, identical for every controller).** From Phase 3 on, the player may abandon a download in progress. The rule is dash.js's AbandonRequestsRule semantics at dash.js defaults:
   - It is evaluated at every whole second after the first second of a download at a rung above the lowest.
   - Let est = bits delivered / elapsed transfer time, and projected = size / est.
   - If projected > 1.8 × segment duration and the remaining projected time exceeds the current buffer, the download is abandoned. The time already spent is lost.
   - The segment is refetched at the highest rung whose real size downloads within the buffer at 0.9 × est (the lowest rung if none).
   - At most one abandonment per segment.

   The confirmatory physics (dev gate and test) includes A1. Phases 0 to 2 score without it. Results with and without A1 are both reported.

## 4. Metrics

The 14 metrics of PREREG3 section 2, computed by `metrics3.metrics14`, are unchanged. A missing P.1203 implementation, or a NaN in any metric, stops the run with an error.

## 5. Roster

**Baselines, each tuned on dev-select over its grid by pooled linear QoE (PREREG3 rule):**
- dash.js throughput, BOLA, dash.js Dynamic, BBA-0, hls.js, FESTIVE, RobustMPC, MPC: the PREREG3 grids.
- **TTP-MPC**, the simulator-faithful Fugu approximation (`analysis_nistall/AMENDMENT_FUGU.md`): horizon {5, 3, 8}. Its TTP is retrained on Puffer TRAIN under physics v4, with real sizes as inputs.
- **Pensieve-Puffer**: the published Pensieve network and A2C recipe (`abr.training.pensieve_rl`), retrained on Puffer TRAIN windows under physics v4.
  - 3 training seeds.
  - The released seed is chosen by mean linear QoE on a held-out slice of TRAIN windows (positions 9000 to 9499), never on dev.
- Pensieve v12 and ctrl13 (the old checkpoints) stay in the roster for continuity. They are not candidates for the comparator unless they win the QoE rule.

**ML:** one frozen candidate, 5 training seeds. The per-window value of each metric is the mean over the 5 seeds' sessions (as PREREG3). The seed-level spread is reported.

## 6. Comparator and claim

**Comparator.**
- B* is the baseline with the highest pooled linear QoE on dev-select after tuning, under the confirmatory physics.
- The near-best set N is B* plus every baseline whose dev-select pooled QoE is within 2% of B*'s.
- Both are frozen before the dev gate and used unchanged on the test.

**Claim, against every baseline B in N:**
1. Linear QoE non-inferior. H1: mean(ML − B) > −0.02 × |mean B|.
2. Superior on each of the 5 stall metrics: rebuffer time (excl. startup), rebuffer ratio, stall count, longest stall, stalled-session share.
3. Startup delay non-inferior, margin max(10% of B's mean, 0.25 s).

**Tests.**
- Each test is one-sided, using the recording-clustered (Puffer `session_id`) paired bootstrap of the window differences.
- 10,000 resamples; p = (1 + #{bootstrap means ≤ boundary}) / 10,001.
- The claim is an intersection over all tests and all B in N, so it holds only if every test passes at alpha 0.05. No multiplicity adjustment is applied: this is an intersection-union test, which controls the error rate at alpha.
- All other metrics are reported and are not part of the claim.

## 7. Dev gate (must pass before any test download)

**Candidate selection** (on dev-select, by this rule only):
- Among candidates trained and tuned on TRAIN, take those that pass section 6 on dev-select.
- Choose the one with the largest QoE difference vs B*.
- Ties go to fewer controller settings.

**The gate:**
- The selected candidate is frozen: checkpoints hashed, file committed and pushed.
- It is then scored ONCE on dev-confirm (1,500 windows no one has scored).
- The gate passes if section 6 holds there at alpha 0.05.
- At most 3 candidates may be sent to dev-confirm over the life of PREREG4. Each look is logged in `TEST_LOOKS.jsonl` with kind "dev-confirm" before it runs.

If no candidate passes the gate by 2026-11-30: stop, report the dev results, and keep the test unread.

## 8. Sealed test (only after a dev-gate pass)

1. Log the look in `TEST_LOOKS.jsonl` (candidate hash, PREREG4.lock hash).
2. Download the test days.
3. Score every roster controller on test positions 0 to 2999.
4. Evaluate section 6 once, with bootstrap seed 4000, plus a confirm run with seed 4001.

One test run. Every result is reported whatever it shows, including scenario breakdowns (`common.assign_scenarios`, secondary).

## 9. Prohibitions

As in PREREG section 10 and PREREG3 section 5:
- no reading test data outside the sealed runner;
- no tuning or selection on dev-confirm or test;
- no dropping windows or seeds;
- no claim from a secondary result;
- every number from committed code and files.

A pass is a claim about Puffer fixed-broadband web video, in simulation.

## Amendment P3-1 (2026-10-16, during Phase 3, before FESTIVE's abandonment-tune result was read)

**The bug.** FESTIVE's delayed-update efficiency term divided by the highest rung the estimate supports, not by the reference rung as in Jiang et al. (CoNEXT 2012). From the bottom of any ladder a one-rung step up then never paid for its stability cost. FESTIVE stayed at the lowest rung on every link faster than about 2 Mb/s:
- dev-select QoE 0.39;
- the same failure on the paper's own 0.35 to 3 Mb/s ladder.

**The fix.** `realworld.FestivePolicy` uses the paper's min(p × estimate, b_ref). A regression test pins it.

**What changes.**
- FESTIVE is re-tuned on dev-select under the confirmatory physics: its partial abandonment-tune rows, made with the buggy code, are discarded.
- No other controller's code changed. The five baselines already tuned under A1 were tuned with byte-identical code paths, so their rows are kept.

The bug weakened a baseline; fixing it can only make the roster stronger. FESTIVE was never near the comparator.

## Amendment P4-1 (2026-10-16, owner's request, before any dev-confirm or test scoring)

**Primary roster: three baselines.** The owner asked for at most 3 primary competitors, chosen as the strongest and most representative and explicitly including the hardest for the ML:
1. **TTP-MPC**, the simulator-faithful Fugu approximation: best by QoE, and Puffer's deployed state of the art.
2. **Pensieve-Puffer:** the canonical learned-RL rival, retrained in-domain.
3. **BOLA:** the classical buffer-based stall specialist, which beats the ML on every stall metric on dev-select.

**Comparator rule, applied within the primary roster:**
- B\* is the primary baseline with the highest pooled dev-select QoE under the confirmatory physics, plus the 2% near-best set.
- **Anti-softening safeguard:** any of the 9 other baselines whose confirmatory dev-select QoE is above that bar, or within 2% of it, is added back to the primary comparator set and scored in the looks. Dropping a baseline can therefore never remove a QoE-competitive comparator from the gate.

**The other 9 baselines** (MPC, RobustMPC, dash.js throughput, dash.js Dynamic, hls.js, BBA-0, FESTIVE, Pensieve v12, Pensieve ctrl13):
- They are scored on dev-select under the confirmatory physics (the p0ab run) and reported as a clearly labelled secondary / appendix table.
- They are not scored in the dev-confirm or test looks unless added back.

**Section 6 is unchanged otherwise.** The claim is against the near-best set only. "Fewer stalls than BOLA" is not part of the claim, and is reported as a secondary result whatever it shows.
