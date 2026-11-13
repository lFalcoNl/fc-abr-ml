# Independent review: Pensieve arm (R20)

Reviewed 2026-11-13 UTC. I edited nothing except this file. I opened no forbidden path (I grepped the arm code and docs for the forbidden path names and found none).

**Verdict: OK WITH FIXES.** The port, the reproduction check, the resume after the restart, both arms, the latency figures and every number in the tables are correct and recompute. All the fixes are reporting or disclosure fixes. None of them changes a number or a decision.

## What I checked independently (all passed)

1. **Port faithfulness.** I compared `code/pensieve_torch.py` and `code/train_r19.py` line by line with released `sim/a3c.py`, `sim/multi_agent.py` and `sim/env.py` at commit 1120bb17. They match the release on:
   - state (6x8 rolled; same normalisations), sampled action rule (RAND_RANGE 1000), linear reward;
   - network (128-unit branches; conv1d sees only tap 1; split_5 reads row 4, last column, as released);
   - A3C: 16 agents with gradients computed at the same parameters and applied one after another; TRAIN_SEQ_LEN 100; first transition dropped; bootstrap or terminal R = 0 exactly as compute_gradients; GAMMA 0.99; learning rates 1e-4 / 1e-3; TF1 RMSProp (ms initialised to 1, eps inside sqrt); summed actor loss plus entropy term; mean-square critic loss; per-agent RNG seeded with the agent id and shared by env and sampling.
   - Sim15 ordering is the same in the training env: decision on the pre-wait buffer, then idle wait, fastSwitch span, 0.36 s dead time; SAFE_FACTOR is 1.5. Changes from the release are listed in PENSIEVE_PORT.md §3.
2. **Reproduction is real.** I re-ran `repro_released.py` with an absolute EXT_DIR. It gives 142/142 traces with identical bitrate sequences and mean QoE per chunk 0.9249613 vs 0.9249613, with RNG-sampled actions. The test env differs from the release only by xrange→range and whitespace.
3. **Training data.** Training used train6 only: the 916 train6 rows of `cand15/lists/sel_windows.npz`, which are Puffer 2022-01-01..14 according to SPLIT.md. Validation logging used rp13 (180) and rp9 (104). No R19 window and no never-read month was used.
4. **Restart and resume.** The resume is bit-exact. All 170+3 (r19_a3c) and 300+5 (r19_a3c_fs) log rows written after the resume are identical to the `*_lost_by_restart1.tsv` rows from the killed run, excluding wall time. Logs are continuous from 10 to 100000 with no gaps or duplicates, and both runs printed TRAIN_DONE 100000.
5. **Weights.** `pensieve_r19_actor.npz` (sha256 8c4672d4…) equals the actor of r19_a3c_fs ep 100000, and the `_norepl_` npz equals r19_a3c ep 100000. The browser branch copy (claude/r20-pensieve 3282d48c) is byte-identical to the simulator tree copy.
6. **Simulator arm.**
   - The arm is off by default: it runs only through `run_variant.sh pensieve|pensieve_norepl` and is not part of `comps`.
   - I re-ran the decision dump on 30 sessions from ids_identA200. All 30 decision sequences are identical to `runs/pensieve_A` rows, so the rows were made with the current weights.
   - The R19n tree is still 4c6f982e and R15 is still b92fedba (I recomputed both).
   - main-wt, paper-wt and fc-abr are clean, with no new commits by this arm.
7. **Browser arm.**
   - `svc:pensieve` gets no abandonment: arms.js abandons only for `ml*` policies.
   - Warm-up runs before the `{}` acknowledgement, and meta reaches `extra.meta.candidate`.
   - The k=0 parity call is bookkeeping only (segment_index 0 never calls the policy), so the replay is equivalent to the browser sequence.
8. **Latency.** My dump re-run gives mean 0.067 ms and max 0.79 ms in the simulator, so the reported 0.070 / 0.152 / 8.3 ms figures are plausible and the latency is acceptable.
9. **Numbers.**
   - I recomputed every cell of the 4 x 6 x 7 table (plus start-up) from the rows and the committed R19 rows in `/home/user/desc_work/sim`. Ids, names and strata match. All cells match.
   - My own recording-clustered bootstrap reproduces the paired Yin QoE CIs to within ±1: slow A −173.8 [−214.2, −132.8], slow B −145.7 [−189.7, −104.9], normal A +29.1 [19.8, 38.1], normal B +25.0 [16.5, 34.1].
   - The curve table recomputes.
   - The bimodal rung use is confirmed on the same 100 slow sessions: first copy 31 % rung 0, 14 % rung 4, 39 % rung 5, 16 % rung 7; final copy 27 / 17 / 38 / 18 %; rungs 1, 3 and 6 are about 0.

## Defects (fixes needed)

- **D1. The arm's training instability is understated.** The report says validation "collapsed at 25k, 35k, 60k and 65k". That is only the 5k grid, and 65k actually shows 9.7 s, not over 12 s. In `train/r19_a3c_fs/log_test.tsv`, 36 of the 200 validation points (every 500 epochs) have more than 10 s mean rebuffering. They run from 500 to 75,500 epochs. After 76k the maximum is 8.2 s. Fix: state this in the report and in PENSIEVE_PORT.md §4.
- **D2. The training set is described wrongly.** It is not "the forecaster's training pool". It is the train6 part of the R15 SEL tuning list: 533 slow + 383 normal windows (58 % slow; slow first, then matched normal), picked out of the 28,000-window train6 pool. Fix: disclose the slow enrichment and why only 916 of the 28,000 windows were used. The direction is, if anything, favourable to Pensieve in the slow stratum.
- **D3. Disclosures are missing from the builder summary.**
  - The fastSwitch training-env change was decided after looking at run 1 (ep 15000) on 200 slow windows of R19 half A, which is the half the reported table uses. DESIGN_NOTE.md records this; the report should say so.
  - Two retrainings were made. The owner rule of 2026-11-04 18:50Z says "retrained ONCE". The choice between them was fixed before any full result, but it should be stated.
  - The entropy schedule (start at 1, the low end of the README's 1–5 range; linear; reaches 0.1 only at the final iteration) is our choice, not a released default.
- **D4. The stall comparison is partial.**
  - "4–6x R19n's stalls (more than the dash.js rules and RobustMPC, fewer than Fugu)" holds for stall count only.
  - On stall time, Pensieve is about equal to RobustMPC: slow A 4.91 vs 4.83 s, slow B 4.78 vs 4.65 s (R19n 0.92 / 0.75).
  - On the share of sessions with a stall, Pensieve is the lowest of all comparators: 0.530 vs 0.556–0.895.
  - Fix: add stall_s to the table and say this.
- **D5. Stale documentation.**
  - The `train_r19.py` module docstring still says the fastSwitch replacement is "not modelled in training".
  - The docstring says the decision was made "~00:10 UTC"; DESIGN_NOTE.md says 23:58 UTC.
  - `repro_released.py` fails with a relative EXT_DIR, because it calls chdir before loading the checkpoint.

## Notes (no fix to this arm required)

- **Browser smoke still needed.** No real-browser run of `svc:pensieve` has been made. The parity check is an adapter replay only. A browser smoke is needed before the pilot.
- **Protocol question for the coordinator.** DECISIONS 2026-11-03 16:40Z/20:15Z says a re-implementation is a descriptive arm only. Prereg V3 puts Pensieve in the primary slow family, following the owner's 01:08 entry. This arm is a re-implementation retrained with our own environment and choices, so the prereg should state explicitly that the owner's entry overrides the earlier rule.
- **Row 5 now carries information.** Because A_DIM = S_LEN = 8, the released split_5 quirk now feeds the top-rung next-chunk size. In the released 6-rung setting that input was a constant 0. This is a side effect of keeping the quirk, not a defect.
