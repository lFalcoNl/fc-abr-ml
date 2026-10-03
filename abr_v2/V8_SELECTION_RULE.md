# v8 rule, fixed before v8 exists and before any v7 held-out number

v8 = v7's recipe (faithful-QoE teacher, DAgger from v6, 4 rounds x 10 epochs) with ONE added
change, `cold_start_model`: the model also takes the first decision and training samples are
taken there. Motivation, measured on validation: both of v6's startup segments are fetched
near rung 4 (about 3.5 s each) where BOLA starts at rung 0 (0.6 s, then 0.4 s). The first is
the policy's fallback, which no teacher could correct because no sample was ever taken there;
the second is the model's own choice, learned from the startup-blind teacher.

1. **Horizon**: v8 uses whichever of H = 10 and H = 15 v7's runs select by the amended v7 rule
   (aggregate faithful validation QoE, ties within 0.01 to H = 10). It is read from the two
   train_meta.json files the moment both v7 runs finish, before any held-out scoring.
2. **v7 against v8**: the deployment candidate is whichever has the higher aggregate faithful
   validation QoE, ties within 0.01 to v7, the one with fewer changes.
3. **Held-out**: v7 is scored as already committed to, and v8 is scored once, after it is
   chosen or not. EVERY held-out scoring of v7 and v8 is reported, including any that loses, so
   the candidate cannot be picked by its held-out number.
4. **The question is unchanged**: a statistically significant win over the best retrained
   baseline on real held-out traces (BH-FDR p < 0.05), or it is a tie or a loss.
