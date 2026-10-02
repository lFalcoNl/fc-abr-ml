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
