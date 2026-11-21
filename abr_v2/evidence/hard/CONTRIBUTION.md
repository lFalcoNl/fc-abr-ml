# Risk-controlled ABR: contribution statement

Evidence: `evidence/hard/confirm_v2.{json,md}` and `evidence/hard/guarantee_confirm.json`. These are the
held-out seeds 400..439, scored once after the rule amendment and lock were committed (897e94d). The
development record is in `evidence/hard/DEVELOPMENT.md` and `dev_v2.md`.

## The method in one paragraph

riskctl_ml has three parts:

* **A learned forecaster.** It predicts 15 quantiles of the cumulative capacity the link will deliver
  over the next 1 to 32 seconds. Its inputs are causal goodput history and the RTT queue precursor.
* **A chance-constrained MPC.** Among the rung plans that do not stall on the capacity curve at risk
  level z, it plays the plan with the best QoE expected over all quantiles.
* **A risk level set by conformal risk control in two stages.** Offline, on training sessions, it picks
  the start level z0. Online, after every segment, it moves z by eta (alpha - stall), the adaptive
  conformal inference update applied to the stall loss.

## Claims

1. **Distribution-free stall budget for a learned ABR controller.** For any channel sequence, and with
   no exchangeability assumption, the share of played segments that stall over a client's stream obeys
   (1/T) sum stall_t <= alpha + (z0 - Z_MIN) / (eta T) + (stalls the most cautious plan could not avoid) / T.
   This replaces the split-conformal certificate of FC-ABR. That certificate assumes exchangeable
   residuals, which fades violate.
2. **The budget holds when the learned model is wrong.** On the held-out stream (9200 played segments),
   the forecaster was made deliberately over-optimistic by scaling its capacity by 1.5 and by 2.
   * Online control kept the realised stall share inside the bound in all 9 cases:

     | alpha | realised stall share | bound |
     |---|---|---|
     | 0.005 | 0.78% to 0.85% | 1.07% |
     | 0.01 | 1.08% to 1.34% | 1.57% |
     | 0.015 | 1.12% to 1.84% | 2.07% |

   * With the level frozen, the same controller stalled on 6.2% of segments at scale 1.5 (QoE -0.66)
     and 16.9% at scale 2 (QoE -5.37).
   * With online control, QoE stayed between 0.32 and 0.61.
3. **Significantly better QoE than every classical baseline in every hard scenario.** On 200 held-out
   sessions over five fading types (4G commute, Starlink, Wi-Fi roaming, congested LTE, cellular
   tunnel), riskctl_ml scored mean QoE 0.586.

   | baseline | mean QoE | gain | sessions won | p_adj |
   |---|---|---|---|---|
   | RobustMPC | -0.414 | +1.000 | 181/200 | 2.7e-26 |
   | BOLA | -0.851 | +1.437 | 164/200 | 3.5e-27 |
   | EWMA | -4.665 | +5.251 | 199/200 | 2.5e-68 |
   | FC-ABR certificate only | -4.744 | +5.330 | 199/200 | 5.6e-68 |

   All 24 pre-declared tests (4 baselines x pooled and 5 types) are significant after BH correction,
   with Wilcoxon agreeing. Against RobustMPC (Wilcoxon, BH over metrics), riskctl_ml is better on:
   * QoE at mu 4.3 and mu 50, log QoE, HD QoE;
   * ITU-T P.1203 O46;
   * bitrate (+0.31 Mb/s) and bandwidth utilization;
   * rebuffering (1.0 s vs 1.8 s) and rebuffer ratio;
   * sessions with a stall (39.5% vs 54%);
   * startup delay (0.59 s vs 1.80 s);
   * smoothness penalty.

   It is a tie on stall events (p = 0.058). It is worse on switch count (+1.65 per session) and on the
   share of HD segments (8.9% vs 11.8%).
4. **The learning is what makes it work.** With the same planner and risk control but the forecaster
   replaced by empirical goodput quantiles (a classical forecast), QoE drops to -0.758. The learned
   forecaster adds +1.344 (paired t-test p = 2.9e-25, 176/200 sessions).

## Limitations (to be stated in any paper)

* **Synthetic traces only.** Every scenario comes from the project's trace generator, and the
  forecaster was trained on the same generator's training seeds. Real cellular and LEO traces are the
  first follow-up.
* **The bound is per client stream, not per session.** In a single 4-minute session the online update
  barely moves, and the result is identical to the fixed level (0.586 both). The guarantee matters
  across a client's sessions and under model error, as in claim 2. The bound's last term (stalls even
  the most cautious plan cannot avoid) is not controlled.
* **Not compared as a win against learned ABR.** By design only this controller is learned. As an
  untested reference, Pensieve with RTT inputs scored 0.502:
  * pooled gain +0.084, t-test p = 0.058, Wilcoxon p = 1.7e-08;
  * riskctl_ml is better in 4G commute and congested LTE;
  * it trails in Wi-Fi roaming (-0.245, p = 0.08).

  This is not a significant win over a learned baseline, and it was not pre-declared.
* **Headroom remains.** The clairvoyant ceiling is 2.65. This controller recovers about 33% of the gap
  from RobustMPC to that ceiling.
* **Hyperparameters were chosen on the development seeds.** These are alpha 0.015, eta 0.5, horizon 5
  and the chance-constrained mode. The quantile-mode ablation is close (0.560). The chance constraint's
  gain over it is not significant by t-test (p = 0.48), though Wilcoxon gives p = 1.4e-05.

## Positioning (related work checked)

* **Learned predictors inside MPC exist.** Examples are Fugu (stochastic MPC over a learned
  transmission-time distribution, NSDI 2020), Bayesian-NN MPC (doi:10.1145/3458306.3458872) and Kairos
  (arXiv 2503.14271). None of them carries a coverage or stall guarantee.
* **Risk-aware RL ABR exists.** SafeSABR (arXiv 2605.23560) uses RL and a capacity lower bound, with no
  formal guarantee.
* **Conformal methods.** Adaptive conformal inference (Gibbs and Candes, NeurIPS 2021) and conformal
  risk control (Angelopoulos et al., arXiv 2208.02814) supply the statistical machinery used here.
* **Novelty claim.** I found no ABR controller that steers its own risk level with the realised stall
  loss to obtain a distribution-free stall-frequency bound. A formal literature review should confirm
  this before submission.

## Suggested publishable statement

"We present a risk-controlled adaptive-bitrate controller that couples a learned multi-horizon capacity
forecaster with a chance-constrained model predictive controller whose risk level is steered by online
conformal risk control on the realised stall loss. Unlike prior conformal and uncertainty-aware ABR, it
guarantees, without distributional assumptions, that the long-run stall frequency stays within a
user-set budget plus an explicit O(1/T) term, and the guarantee survives a deliberately miscalibrated
forecaster (stall share 0.8 to 1.8% against 6 to 17% without control). On 200 held-out sessions across
five fading network types it improves mean linear QoE over RobustMPC by +1.00 (p_adj = 2.7e-26) and is
significantly better than every classical baseline in every type, with fewer stalled sessions, less rebuffering, shorter startup and
higher P.1203 MOS. Evaluation is on synthetic traces; validation on real cellular and LEO traces is
ongoing."
