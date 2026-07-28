# FC-ABR v2 Phase-3 Held-Out Results

Full-budget run (`abr pipeline`, 60 epochs, 240 s traces, hidden 256, anticipation weight 4.0, val-selected
veto threshold). Evaluation is 10 scenarios x 8 held-out eval seeds = 80 paired sessions per controller,
every controller on byte-identical episodes through the one simulator. Metric: committed linear QoE at
mu = 16 (primary, R_max) and mu = 4.3 (sensitivity). Stats: paired Wilcoxon + full-family BH-FDR +
bootstrap CI + rank-biserial effect size.

Reproduce: `make pipeline ART=artifacts/phase3_full EPOCHS=60 DURATION=240`.

## Integrity

- Seed pools strictly disjoint, verified from the saved datasets: train {7,42,123,999}, val {5,19,31,53},
  eval {8,29,47,61,13,37,71,91}. `train ∩ eval = val ∩ eval = ∅`. No eval seed enters data, training, or
  selection.
- The primary metric (mu = 16) and the eval seeds were fixed before the run; mu = 4.3 is reported as a
  pre-declared sensitivity, not chosen after the fact.
- The served ONNX graph passed the numerical parity gate (per-head max diff ~2e-6).
- No oracle at runtime, no per-trace tuning. The veto threshold and anticipation weight were set on
  train/val only.

## Result (n = 80 sessions each)

| controller | QoE@16 | QoE@4.3 | Mbps | rebuffer s | stall sessions | rebuffer % |
|------------|-------:|--------:|-----:|-----------:|---------------:|-----------:|
| **fcabr_full** | **3.928** | 4.206 | 4.76 | **112.4** | **29** | **0.58%** |
| robustmpc | 3.547 | 4.644 | 5.32 | 442.6 | 47 | 2.18% |
| fcabr_safe | 3.109 | 4.555 | 5.76 | 583.3 | 60 | 2.88% |
| ewma | 1.096 | 4.255 | 5.73 | 1274.4 | 49 | 5.45% |
| bola | -14.243 | -2.553 | 7.18 | 4716.1 | 67 | 17.64% |

Paired, `fcabr_full` vs each baseline, BH-FDR corrected:

| baseline | mu=16 mean Δ | 95% CI | p_adj | effect | wins | sig |
|----------|-----------:|--------|------:|------:|-----:|:---:|
| ewma | +2.832 | [+1.42, +4.50] | 0.0008 | +0.46 | 44/80 | YES |
| bola | +18.171 | [+14.96, +21.39] | 0.0000 | +0.97 | 75/80 | YES |
| robustmpc | +0.381 | [-0.04, +0.83] | 0.4456 | +0.10 | 35/80 | no |
| fcabr_safe | +0.818 | [+0.40, +1.26] | 0.0103 | +0.34 | 42/80 | YES |

(At mu = 4.3 the ordering flips toward bitrate: `fcabr_full` still beats BOLA hugely but loses to RobustMPC
-0.437 and to the certificate-only fcabr_safe -0.349, both significant. The FC-ABR advantage is
stall-driven, hence metric-dependent.)

## Honest verdict

1. **On the primary metric (mu = 16, R_max), the rebuilt controller is the best in the roster** by mean
   QoE, and it does so while incurring the **lowest rebuffering by a wide margin** (0.58% vs 2.2-5.5% for
   the classics; 112 s vs 443-1274 s). It is a genuine Pareto move at high mu: it trades ~1 Mb/s of average
   bitrate for a roughly 4-5x reduction in stalls, which the R_max weight rewards.

2. **The learned layer earns its place.** `fcabr_full` beats the certificate-only `fcabr_safe` significantly
   at mu = 16 (+0.818, effect +0.34, p_adj 0.010) and cuts its rebuffering from 583 s to 112 s. This
   directly refutes the v1 audit's central finding that the model was a "hood ornament" and the hand-gates
   carried 98.5% of the result. In v2 the model measurably improves on the safety layer alone. That is the
   rebuild's headline success.

3. **Versus RobustMPC specifically it is a rank-tie, not a significant win** (p_adj 0.45, 35/80 paired
   wins). `fcabr_full` has the higher mean (driven by tail stall-avoidance on the fade scenarios) but
   RobustMPC wins the majority of the calm sessions on bitrate. Reported as a tie, not a win.

4. **It is metric-dependent, and that is disclosed.** Under a light rebuffer weight (mu = 4.3) the
   higher-bitrate RobustMPC and the certificate-only policy edge ahead. The FC-ABR win is a stall-freedom
   win, consistent with the whole research arc (the controller is stability-optimal; net QoE tracks how much
   the objective penalizes stalls).

## Honest caveats / open items

- **Actor imitation is imperfect (val rank-acc 0.742, below the 0.85 gate).** Selection fell back to the
  final epoch; the QoE win comes substantially from the calibrated stall-risk veto plus the certificate,
  not from a high-fidelity actor. The result stands on the end-task QoE, which is what is reported, but the
  actor has headroom.
- **No trained Pensieve in the roster yet.** "Competitive vs Pensieve" is not claimed here; the roster is
  built to accept that baseline and it is the top follow-on item (DESIGN_REVIEW Section 6).
- **Synthetic scenario substrate.** These are the committed deterministic scenarios, not recorded traces;
  the v1 browser sim-to-real finding is neither reproduced nor contradicted here.
- **Training-seed sensitivity not swept.** The eval is robust across 8 held-out seeds x 10 scenarios (80
  paired sessions with CIs), but the model was trained from one seed; a training-seed sweep would further
  harden the claim.

## Better than v1?

The absolute numbers are on a new, cleaner substrate and are not directly comparable to v1's browser /
isolated numbers. The meaningful improvement is architectural and scientific: v2 is a lean, typed, tested,
parity-gated system in which the learned model **demonstrably adds value over the certificate** (the exact
thing the v1 audit showed it did not). On that honest axis, v2 is better. Where v1's specific evidence is
stronger (a trained-Pensieve comparison, a browser substrate), those remain the disclosed follow-ons.
