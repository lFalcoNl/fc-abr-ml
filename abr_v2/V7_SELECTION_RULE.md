# v7 selection rule, fixed before any v7 result was seen

Written 2 October 2026, after the base datasets were built and before either run reported
a trained round. Recorded so the choice between runs cannot be made after looking at
which one happens to win where.

1. **Within a run**, the round is the one with the highest aggregate validation QoE at
   mu = 16 over the full validation suite (40 synthetic episodes plus 16 real windows from
   the training recordings). Round 0, v6 unchanged, is always a candidate. This is the
   same criterion v6 used.
2. **Between runs** (teacher horizon 10 against 15), the same aggregate validation QoE of
   each run's selected round. Ties within 0.01 go to the SHORTER horizon, the cheaper and
   more imitable teacher.
3. **The chosen model is scored on held-out data exactly once**, by
   `scripts_chain_v7.sh`. Whatever that produces is the v7 result. If it is worse than v6
   on held-out data, that is reported, and v6 remains the deployment candidate; v7 is not
   re-selected, re-tuned or re-run against held-out numbers.
4. The real-validation comparison with Pensieve is reported alongside but is NOT the
   selection criterion, because choosing on the one suite where the gap is would be
   choosing on the target.

Decision knobs (max_up, delta, resid_window, veto) are re-selected on validation for the
chosen model, as for v6.

## Amendment, 3 October 2026, before any v7 result under the corrected metric

Recorded after the first attempt crashed (round 2, a driver bug, fixed in fbcd8c1) and after
the QoE was found to leave startup delay unpriced, and BEFORE either relaunched run has
reported a trained round. Nothing below was chosen after seeing a v7 number.

1. **The metric is the faithful linear QoE**: the published form, with the startup wait
   priced at mu as in the Pensieve authors' released environment (`faithful_qoe`, verified
   by `verify_qoe.py`). Selection in rules 1 and 2 uses it. The committed startup-blind QoE is
   reported alongside for continuity and labelled as such, never used to select.
2. **The learned baselines are retrained for the same objective** before any comparison, with
   their original protocols and budgets unchanged (Pensieve A2C, 20,000 updates; Comyco
   DAgger, 20 rounds; best of seeds 7, 42 and 123 each). They also get the controller's exact
   data split, 90 real training windows, and its validation suite, synthetic plus the 16 real
   windows, so neither side selects on data the other cannot see. Scoring a baseline trained
   on the blind reward under the faithful metric would handicap it, which the
   baseline-fairness rule forbids.
3. **The question asked of the held-out result is fixed now**: does v7 beat the best baseline
   on the real held-out traces with BH-FDR-adjusted p < 0.05 under the faithful metric?
   If not, it is reported as a tie or a loss, whatever its mean. The teacher's validation
   scores (4.705 and 4.763 at H = 10 and 15, startup-blind) are a property of the teacher
   and are never reported as the controller's.
4. Unchanged: H = 10 against H = 15 chosen on aggregate validation QoE, ties within 0.01 to
   the shorter horizon; held-out scored exactly once; no re-selection against it.
