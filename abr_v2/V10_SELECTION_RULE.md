# v10 rule, fixed before any v10 result exists

## Mechanism (measured before designing it)
On the bandwidth-only real recordings, a deep fade that starts from a healthy level carries no
causal warning beyond the throughput level: across the 30 training and validation recordings,
grouped cross-validation gives AUC 0.58 to 0.63 for collapses from >= 2 Mb/s using every causal
feature, BELOW the level alone (about 0.72) (scripts_fade_predictability.py). Adding precursor
features cannot transfer anticipation that is not in the data. The remaining legitimate lever
is to optimise the CAUSAL objective directly: a policy that hedges, banking buffer in risky
regimes, which imitation of a clairvoyant teacher cannot produce and which RL can.

## v10
v8's network with ONLY its decision head fine-tuned by advantage actor-critic
(src/abr/training/rl_finetune.py). The LSTM, trunk, stall head and predictor head are frozen,
so the certificate's learned bound is bit-for-bit v8's; a test enforces it. The reward is the
corrected per-segment QoE, startup priced, whose session mean equals the faithful QoE (tested
to 1e-9). Training traces only: 160 synthetic and 90 real windows, the same mixture every
learned model saw. Three seeds (7, 42, 123); 1,500 updates of 8 episodes each; validation every
50 updates.

## Selection, before held-out
1. Each seed keeps its best checkpoint by aggregate faithful validation QoE (all 56 validation
   episodes); v8's decision knobs are KEPT FIXED, with no re-sweep, to limit selection
   inflation.
2. v10 = the best seed. It is adopted ONLY if its validation QoE beats v8's, measured by the same
   evaluator (4.068), by more than 0.01. Otherwise nothing is scored and v8 stands.
3. The choice is committed to git before any held-out scoring; held-out is scored once, on both
   substrates, against the six retrained baselines, corrected metric with the legacy one
   alongside.
4. The question: a significant win over the best baseline on real held-out traces (BH-FDR
   p < 0.05), or it is a tie or a loss, stated plainly. v8's committed verdict (f1b3ea1) stays
   intact as the fallback whatever happens.
5. The stall-risk head's reliability curve is reported on held-out either way. It does not
   condition the policy, since the veto stays at v8's 0.95.
