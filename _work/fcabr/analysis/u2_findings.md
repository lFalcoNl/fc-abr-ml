# U2: learned constrained in-set selector for FC-ABR 2.0. Verdict: KILL (honest negative)

Pre-registration: `_work/preregistration/p11_constrained_selector.md` (declared before building).
Run config: `MU_REBUF=16`, delta=0.2, tau=1.0, H=5, max_up=3. Sim only, no Docker/browser.
Artifacts: `u2_gate.json`, `u2_target_gen_summary.json`, `u2_target_policy_diag.json`,
`u2_train_data.npz`, `models_u2/selector.*`.

## Verdict

**KILL.** The learned selector does NOT beat greedy-top on held-out seed 999 at equal
safety. Per the pre-registered KILL clause, greedy-top is already in-set optimal: U2 is
not adopted, the greedy rule stays, and the FC-ABR 2.0 gain is the soft certificate alone.

The result is not a near-miss and not an overfit: it is **structural**. A decisive
diagnostic (below) shows even the *clairvoyant* DP target, run directly as a policy with
full future knowledge, loses to greedy-top. No learned imitator of that target can win.

## What was built (exactly to spec)

- **Target generator** (`u2_target_gen.py`): for each training trace (seeds 7, 42, 123
  only) the validated exact-DP oracle (`../feasibility/exact_dp.py`, committed linear-QoE
  mu=16 optimum) is solved to give the per-tick clairvoyant-optimal rung r*[t]. A greedy
  soft-certificate rollout on the same trace records, at each decision, causal features and
  TARGET = r*[env.ptr] projected onto the certified-safe set (min(dp_opt, top_safe), then
  the nearest safe rung <= that). The inline greedy is asserted equal to the frozen
  `SoftPrecursorFCABRPolicy` on every one of the 7200 decisions (proven, not trusted).
- **Selector** (`u2_selector.py`): a 2-hidden-layer MLP (20 causal features -> 8 rung
  logits). At inference the logits are HARD-MASKED to the certified-safe set (non-safe rungs
  -> -inf) then argmax. Trained by masked cross-entropy to the target rung (`u2_train_selector.py`).
- **Policy** (`LearnedSelectorPolicy`): identical LCB, identical soft certificate, identical
  up-cap as `SoftPrecursorFCABRPolicy`; only greedy-top is replaced by the masked selector
  argmax. `soft_certificate.py` / `precursor_certificate.py` were not modified.

Feature parity: a single `build_selector_features()` is used by both the target-generation
rollout and the policy, so there is no train/serve skew. All features are causal.

Only ONE selector config (A, unweighted masked-CE) was trained. A 2nd config was deliberately
NOT run: the clairvoyant diagnostic (below) proves the target itself is sub-greedy, so a more
faithful imitator (the only thing a 2nd config buys) would lose by more, and tuning further to
force a win is pre-committed-forbidden.

## Held-out gate (seed 999, unseen offsets {17,41,73,101}, n=40, committed linear QoE)

| policy  | QoE@16 | QoE@4.3 | rebuffer s | Mb/s | mid-chunk rebuf |
|---------|-------:|--------:|-----------:|-----:|----------------:|
| greedy-top          | **3.928** | **4.171** | 0.624 | 4.99 | 0.00% |
| learned selector    | 3.870 | 4.114 | 0.624 | 4.91 | 0.00% |
| delta (learned - greedy) | **-0.057** | -0.057 | +0.000 | -0.08 | 0.00% |

PRIMARY gate (learned QoE@16 > greedy QoE@16 at rebuffer <= greedy's, target +0.1):
**FAILED** (delta QoE@16 = -0.057, i.e. learned is worse). Rebuffer is identical, so the
"equal safety" side holds, but there is no QoE gain to adopt.

## Safety invariant (preserved by construction)

- **Mask held: 0 violations.** Two independent checks agree: the live policy counter
  recorded 0 / 1200 actions outside the certified-safe set, and an independent replay of the
  per-decision certificate log recorded 0 / 1200 (0 empty-safe fallbacks). Every action the
  learned policy emitted was in the same certified-safe set the greedy baseline uses.
- **Certificate-violation behavior matches greedy exactly.** Held-out rebuffer is identical
  to three decimals (0.624 s for both), and mid-stream chunk-rebuffer rate is 0.00% for both;
  all 0.624 s is the shared startup stall on the first (cold-start, rung-0) chunk. The safety
  object (the soft certificate) is identical for both policies; the learned selector only ever
  chooses a rung inside that set, so it cannot violate the certificate any more than greedy can.

## Overfit check (train-vs-999 gap)

dQoE@16 (learned minus greedy), same metric, controlled offsets:

| split | seeds | offsets | dQoE@16 |
|-------|-------|---------|--------:|
| train in-sample | 7,42,123 | collect offsets (trained on) | -0.103 |
| train held-offset | 7,42,123 | unseen {17,41,73,101} | -0.082 |
| **held-out gate** | **999** | **unseen {17,41,73,101}** | **-0.057** |

The selector loses MOST on the exact distribution it was trained on and least on held-out
999. That is the opposite of overfitting: the gap does not collapse from train to 999, it
*narrows*, because on 999 the selector reverts closer to greedy (imperfect imitation of a
losing target happens to help). Imitating the target is a losing strategy everywhere.

## Decisive diagnostic: greedy-top is provably in-set optimal

Running the safe-set-projected clairvoyant DP target **directly as a policy** (future
knowledge, the best case any imitator could reach) on the TRAINING traces:

| offsets | greedy-top QoE@16 | clairvoyant target QoE@16 | delta | rebuffer (both) |
|---------|------------------:|--------------------------:|------:|----------------:|
| collect | 3.876 | 3.697 | **-0.179** | 0.621 s |
| unseen  | 3.937 | 3.775 | **-0.162** | 0.623 s |

Even with future knowledge the target loses to greedy-top by 0.16 to 0.18 QoE@16 at
identical rebuffer. So the ceiling for any learned in-set selector imitating this target is
below greedy-top. The KILL is structural, not an architecture or generalization shortfall.

### Why (mechanism)

Under the soft certificate with tau=1.0, membership in the certified-safe set already
guarantees the rebuffer budget (P(stall > tau) <= delta). Rebuffer is therefore identical
(about 0.62 s, all at startup) whether you pick the top safe rung or a lower one, because the
certificate has already made the top rung safe. Inside the safe set the top rung then strictly
dominates on quality at zero safety cost, so greedy-top is the in-set QoE optimum. The DP
target's "bank buffer / avoid the switch" moves are optimal only when picking the top could
still stall; here the certificate has already removed that risk, so banking is pure bitrate
loss (about 0.15 Mb/s, -0.16 QoE@16). This is exactly why the learned selector, and even the
clairvoyant target itself, lose.

## Non-overfittability tradeoff disclosure (the exact split)

The pre-registration's honesty clause: adopting U2 would trade the paper's "no learned
selector, non-overfittable" property for higher QoE. There is no higher QoE to be had, so we
KEEP the non-overfittable property. Concretely:

- Trained ONLY on seeds {7, 42, 123}; gated ONLY on {999}; the eight evaluation seeds
  {8, 29, 47, 61, 13, 37, 71, 91} were NEVER loaded or touched (verified: the loader leakage
  guard is active and no U2 script references any eval seed). The LCB was calibrated on {123}
  at delta=0.2 exactly as `eval_soft.py` / `p7_control_mu16.py` (q = -0.0864 Mb/s); it was not
  recalibrated on 999.
- The SAFETY certificate stays non-learned and non-overfittable. The only learned object we
  introduced (the in-set quality selector) shows no held-out win off {7,42,123} to 999, and
  provably cannot (the clairvoyant ceiling is sub-greedy). U2 is therefore not adopted.

**Outcome B of the pre-registration: no held-out gain; greedy-top is in-set optimal; ship the
soft certificate alone.** This is a clean, valuable negative: it shows the soft certificate is
not merely a safety wrapper but is in-set-QoE-optimal at its top, so the entire FC-ABR 2.0
gain is carried by the non-learned, non-overfittable certificate, and no constrained-RL in-set
refinement can add to it.

## Reproduce

```
cd _work/fcabr
MU_REBUF=16 TORCH_NUM_THREADS=6 ../../.venv-ml/bin/python3 analysis/u2_target_gen.py
MU_REBUF=16 TORCH_NUM_THREADS=6 ../../.venv-ml/bin/python3 analysis/u2_train_selector.py --config A
MU_REBUF=16 TORCH_NUM_THREADS=6 ../../.venv-ml/bin/python3 analysis/u2_target_policy_diag.py
MU_REBUF=16 TORCH_NUM_THREADS=6 ../../.venv-ml/bin/python3 analysis/u2_gate.py --config A
```
