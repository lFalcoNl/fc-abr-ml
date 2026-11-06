# R15: what worked and what failed (one page)

Development data only (D300 = 200 slow + 100 normal SEL windows; SEL 1200; train6/train15x for training). Every cell was pre-registered in a LEDGER and judged by its kill rule. All results are simulator (sim15) results.

## Worked (in the R15 candidate N3c-B3, frozen 3bf9ee73; CONF single look PASS: gate_holds, 10/10 Holm, min z 7.93)
| step | mechanism | evidence (paired, + = better) |
|---|---|---|
| N3 action | the search prices (rung, fastSwitch on/off), so an up-switch may skip dash.js's replacement chain | D300 vs pick: VMAF +0.77, Yin +156, redownload −0.67 MB. Alone it dies on switch part (−0.16) |
| N3c switch cost κ | κ·|ΔSSIM_dB| on the first step; κ by the break-even formula (n3c_kappa.py) | D300 R15-0: Yin +191, VMAF +0.41, switch part +0.030 vs pick. On SEL it fails the gate only on total bytes |
| N3c-B re-download price | J −= price × replacement kbit along every rollout path | D300 R15-0 vs pick: Yin +196, VMAF +0.46, switch +0.024, redownload ≈ pick; bytes still +2.5 MB |
| N8 consistent κ (X2) | κ charged on every rollout step: the first-step-only κ made "switch later" free (root cause found in the X2 DIAG) | D300 R15-0 vs pick: Yin +157, rebuffer +0.0014, switch +0.049, VMAF +0.43, bytes +1.5 MB. Survived; SEL fails only on bytes vs BOLA |
| N3c-B3 total-kbit price | J −= p*·total kbit, p* = 0.000126 calibrated on the calA half to BOLA's bytes | verB vs pick: all 4 binding metrics better. SEL holds the gate (min z 4.35); all 4 held-out instances hold; CONF PASS |
| R15-0 forecaster | f100 clean pool + train15x, rq map out of fold | Neutral: eval_E pooled pinball equal (slow 4% worse); D300 pick Yin +19 |

## Failed (killed by the pre-registered rule; numbers vs the stated base)
| candidate | what | why it died |
|---|---|---|
| X2 imitation (DAgger, 3 variants) | student policy imitating the clairvoyant search | offline regret: alone +2.04 J [+1.70, +2.39]; top-3 −0.002 n.s.; prior +0.073 n.s. The student copies future-dependent up-switches |
| X2 outage hazard (mix / guard) | causal classifier of capacity < rung-1 within 2–8 s | gate 1 passed weakly (+2.3% log-loss, no slow AUC gain); mix S −0.08; guard S +0.06 with CI including 0 (on the frontier) |
| X2 rq on-policy / early maps (fixes 2, 3) | recalibration on the pick's own states | calibration error halved (0.032 → 0.016), but D300 S −0.15 / −0.29 |
| X2 hysteresis (fix 4), smoothness cells | switch penalty mu / SSIM switch cost in the rollout | mu10 S −0.09, mu30 −1.94. On the gate: hys5/10 keep 10/10 but Fugu still wins smoothness, bitrate, vmaf_p5 and ssim_db_mean; sc1/sc3 break the Yin primaries |
| X2 N5 on-policy forecaster loop | regret-weighted on-policy fine-tune | held-out regret −0.030 [−0.162, +0.094]: not improved; stopped after round 1 |
| X2 N7a / N7b / N7a′ | consistent κ at 5.59 / κ waived for k ≤ 4 / κ 4.88 and 9.76 without a byte price | switch-part regression (−0.010, −0.040, −0.016) or Yin regression (κ9.76: −70) |
| N1 / N1′ | non-comonotone scenario paths (AR(1) copula / empirical PIT trajectories) | N1 calibration pre-filter failed; N1′ died on rebuffer (−0.0045) and switch part (−0.047) |
| N1′ + N3c | combination | rebuffer regression (−0.0033) |
| N2 / N2′ | learned terminal value | N2 ranking pre-filter failed; N2′ Yin −359, switch part −0.172 |
| N3c κ2 = 10.3 / 11.18 | double κ | VMAF regression (first-step-only κ) |
| N3c-B2 | total-kbit price by formula (v1 0.000339, v2 0.000508) | Yin −445 / −858: price overshoots the byte target |
| R14 cells (rw, rw-soft, imm, l80/l160, …) | R14 round-2 levers | no cell held the R14 gate (ssim_db_abs_change vs Fugu, the smoothness definition used then) |

## Lessons
- **Decision consistency mattered more than forecasting.** The gains came from pricing what the player actually does: fastSwitch replacements, switches inside the rollout, bytes. Every forecaster change (more data, on-policy loops, recalibration, hazard models) was neutral or worse at the decision level.
- **The remaining VMAF headroom is information.** With the true future, the same rules add only about +0.4 VMAF over N3c (X2 DIAG D2), concentrated in 2–20 Mb/s variable and outage windows. Windows at 20 Mb/s or more are saturated.
- **Byte budgets need calibration, not formulas.** Formula prices overshot (N3c-B2). The split-half calibrated price (N3c-B3) met BOLA's bytes without regressions.
- **Residual losses vs Fugu on CONF are secondary only:** delivered bitrate −155 kb/s, VMAF p5 −1.54, SSIM dB mean −0.10. Mean VMAF vs Fugu is a tie (+0.0003, excluded cell).
