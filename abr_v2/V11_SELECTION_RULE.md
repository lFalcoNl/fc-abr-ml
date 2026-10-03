# v11 rule, fixed before any v11 training or result exists

## Data
`ABR_REAL_SPLIT=expanded_norway`. Real training windows: the original 90 plus 213 from 58 new
Norway HSDPA recordings, 303 in all (83 recordings). Real validation windows: the original 16
plus 35 from 11 new Norway recordings, 51 in all (16 recordings). The Irish 5G set is excluded
from training and validation: in FEASIBILITY_V11.md, mixing it in lowered per-second fade
predictability on the original recordings (AUC 0.786 to 0.456). It stays documented in
`datasets/real_traces/DATASETS.md` as out-of-distribution. The 43-window held-out suite is
unchanged (evidence/data_v11/eval_manifest.json, pinned by tests/unit/test_real_split_v11.py),
with zero recording or content overlap with training and validation.

## v11 (controller)
v8's recipe on the new data: DAgger from v8's weights (`DAGGER_INIT=artifacts/v8`), the
startup-pricing teacher at horizon 10, model-made cold start, 4 rounds of 10 epochs.
`scripts_train_v7.py` is used as v8 used it. Three seeds (`DAGGER_SEED` 7, 42, 123). Within each
seed, round 0 (v8 itself) stays a candidate. The decision knobs (max_up, delta, resid_window)
are re-swept on validation, as for v8.

## Baselines (same data)
Pensieve and Comyco are retrained from scratch on the same split: `scripts_retrain_baselines.py`,
`BASELINE_CONTROLLER_SPLIT=1 ABR_REAL_SPLIT=expanded_norway`, three seeds each, unchanged
budgets (Pensieve 20,000 updates, Comyco 20 rounds), and each keeps its best seed by its own
validation QoE. EWMA, BOLA, RobustMPC and the model-free FC-ABR ablation have nothing to train.

## Selection, before held-out
1. Every v11 seed's saved checkpoint, v8 and v10 are scored by ONE evaluator,
   `scripts_val_score_v11.py`. It runs the deployed path with each checkpoint's own knobs,
   faithful QoE at mu = 16, over all synthetic validation episodes and the 51 real validation
   windows. Measured before training: v8 2.120, v10 2.202 (artifacts/v11_val_priors.json,
   copied to evidence/v11/).
2. v11 = the seed with the highest score. It is ADOPTED as the reported model only if it beats
   max(v8, v10) = 2.202 by more than 0.01. Otherwise the reported model stays v8/v10 as committed.
3. The selection is committed to git before any held-out scoring. Then the selected v11 is scored
   ONCE on held-out (both substrates, the six baselines with the NEW Pensieve and Comyco,
   corrected metric with the legacy one alongside), whether adopted or not. A held-out number
   never changes which model is reported: that is fixed by step 2.
4. The question: does v11 achieve a significant win (BH-FDR adjusted p < 0.05 across the six
   comparisons) over the best baseline on REAL held-out traces under the corrected metric?
   Anything less is a tie or a loss, stated plainly with margins, p-values and the rebuffering
   gap to Pensieve. The v8 (f1b3ea1) and v10 (89d010b) verdicts stay intact.
5. Papers are updated only if the answer to 4 is yes and v11 is adopted, followed by the integrity
   audit. A v12 is started only if the v11 results show identifiable headroom, with its own rule
   committed first.
