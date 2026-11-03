# Tiebreak rp13risk-4 (mean-SSIM NI vs BBA, 0.2 dB margin)

Verdict: holds = true (the numbers and the risk are real), severity = low (not medium).

## Re-derived facts
- look.json p13_runs/sealed_test13: bba ssim_db mean unit diff -0.14545, ci [-0.15568,-0.13555], margin 0.2, pass. sealed_confirm13: -0.10688, ci [-0.11622,-0.09833]. Headroom to the margin 0.054 dB (test13) and 0.093 dB (confirm13), as claimed.
- Pass rule: pipeline/claim13.py one(): `"pass": bool(p < alpha and diff.mean() > -margin)`; common.py:243 `p_ni = (1 + int(np.sum(means <= -ni_margin))) / (BOOT + 1)`.
- s13_dry/rows.jsonl (allowed, 40 RP9 windows): ml_s0 minus bba ssim_db = -0.1120 (per-window SE 0.0301); ML bitrate +0.50 Mb/s over BBA, so BBA's SSIM lead comes from its SSIM tie-break, not from bitrate.
- rp13risk_gap_v5.out: ML bitrate real 14.0728 vs v5 14.2665 (-0.194 Mb/s). rp13risk_pilots.out r11c_pilot (293 windows, the R11 pilot, a different set of windows than pilot2): bitrate 12.3390 vs 12.7846 (-0.4456). Both reproduce. Neither is an ML-minus-BBA quantity: the same files show every old comparator also loses bitrate in the browser (MPC real/v5 0.94, RobustMPC 0.90), and the ML-minus-comparator bitrate margin widens in the browser (MPC +0.90 vs +0.26). So "the browser lowers the ML's bitrate" is not evidence for a larger ML-BBA SSIM gap.
- The only browser ML-BBA SSIM measurement is LEDGER.jsonl:389 (R13-pilot2): "mean SSIM ML-BBA -0.13 dB (NI p 0.001)", 81 windows. Its raw rows are not in the repo (realplayer13/runs absent), so p cannot be recomputed (not verified). Back-calculation: p 0.001 at margin 0.2 gives SE about 0.0227. Against the sim -0.112 to -0.1175 the shift is about -0.01 to -0.02.

## P(pass) recomputed (rp13risk_risk.py formula Phi((mu+0.2-1.645*SE6000)/sqrt(SE^2+tau^2+se_shift^2)), SE6000 0.0047, tau 0.0273)
| variant | P |
| as in rp13risk_risk.out (centre test13 -0.1455, shift -0.012, se_shift 0.030) | 0.803 |
| se_shift 0.0376 (sim 0.030 and browser 0.0227 in quadrature) | 0.772 |
| centre = mean of the two weeks (-0.1262) + shift -0.012, se_shift 0.030 | 0.907 |
| same, se_shift 0.0376 | 0.877 |
| shift -0.05 (the finding's scenario), se_shift 0.030 | 0.468 |
The 0.80 in the finding is reproduced but uses the worse of the two weeks as the centre (conservative) and an SE for the shift that is a little too small (not conservative); the two roughly offset. A fair central estimate is 0.77-0.91. The 0.47 case is a hypothetical shift of about 4x the observed one (about 1.3 shift-SD), not a measurement.

## Ruling
- Refute is right that the evidence does not show a deteriorating gap: the one browser datum (-0.13) is within 0.02 dB of the sim, and the "ML loses bitrate in the browser" argument does not transfer to the ML-BBA SSIM gap.
- Reproduce is right that the numbers hold and that a 10-23 percent chance of failing one registered test is a real risk; it is already in the audit's risk table (second-weakest single test after BBA P.1203 at 0.639).
- Severity low: it is a disclosed forecast, not a defect in code or design; the fix (lift SSIM with planner weights) conflicts with the frozen candidate (LEDGER R13-freeze) and the measurement fix needs the pilot rows, which are absent here. Residual action: report P about 0.8-0.9 with the shift uncertainty, not 0.47.
