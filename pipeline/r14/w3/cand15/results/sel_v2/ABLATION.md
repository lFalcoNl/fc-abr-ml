# ABLATION: srch anchor on SEL (1200 windows), v2 rules (start rung 2, on-screen time-weighted scoring, main metrics 53b0c107)

Anchor `srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2`. Rows: `runs/sel_v2/*_ab*.jsonl` (4 new cells, 1200 windows each, rescored with `rescore_main.py`); anchor and sw15 rows reused from sel_v2. Scored with `score_screen.py --list sel --rows sel_v2_abl --calibrated both --b 2000` (outputs `results/sel_v2_abl/`); title-rule bootstrap `title_rule_boot.py` (analysis14 Boot, B=10000, seed 14050, clustered by recording, 1200 recordings), `results/sel_v2_abl/title_rule_boot.json`. LEDGER 50ef336b / 488475f3. No nottp / nostall cells (srch has neither).

Cells: ab_hm = harmonic mean of the last 5 throughputs replaces the quantile net (point forecast; rq is dropped because there is nothing to recalibrate); ab_hm spread = HM with fixed 0.6/1.0/1.2 spread (sensitivity, not in ab_all); ab_a1 = player rule A1 instead of the learned abandonment; ab_all = ab_hm + ab_a1.

## Per cell: pooled advantages and min z

Advantage = anchor/cell better than comparator (VMAF points vs Fugu; rebuffer-ratio reduction vs dash.js BOLA, raw / browser-calibrated BOLA). min z over the 12 superiority tests (z = advantage / se from the 2000-resample CI). Passed = of 12 (Holm).

| cell | VMAF vs Fugu | rebuffer vs BOLA raw | rebuffer vs BOLA cal | min z raw | min z cal | passed raw/cal |
|---|---|---|---|---|---|---|
| anchor | -1.582 | -0.00115 | +0.00137 | -15.27 | -15.27 | 9/9 |
| ab_hm (point HM; rq dropped) | -3.129 | -0.00684 | -0.00432 | -20.79 | -20.79 | 7/7 |
| ab_hm spread (sensitivity) | -1.765 | -0.00046 | +0.00206 | -16.52 | -16.52 | 9/10 |
| ab_a1 | -1.722 | -0.00189 | +0.00064 | -15.91 | -15.91 | 9/9 |
| ab_all = ab_hm + ab_a1 | -1.844 | -0.00859 | -0.00607 | -15.80 | -15.80 | 8/8 |
| sw15 | -3.448 | -0.01435 | -0.01183 | -20.21 | -20.21 | 6/7 |

## The 12 z's, raw

| test | anchor | ab_hm | ab_hm spread | ab_a1 | ab_all = ab_hm + ab_a1 | sw15 |
|---|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 7.31 | 9.83 | 8.57 | 5.94 | 13.97 | 2.18 |
| dashjs_throughput:rebuffer_ratio | 5.02 | -7.20 | 6.40 | 2.95 | -9.10 | -13.66 |
| dashjs_throughput:vmaf_mean | 8.99 | -2.34 | 7.66 | 8.17 | 6.93 | -4.17 |
| dashjs_bola:yin_qoe_bitrate | 25.91 | 25.14 | 26.74 | 25.23 | 25.57 | 21.88 |
| dashjs_bola:rebuffer_ratio | -2.84 | -12.00 | -1.46 | -4.16 | -13.62 | -16.60 |
| dashjs_bola:vmaf_mean | 27.83 | 21.79 | 27.06 | 28.48 | 27.56 | 20.89 |
| robustmpc:yin_qoe_bitrate | 21.00 | 23.67 | 20.88 | 19.44 | 27.15 | 13.51 |
| robustmpc:rebuffer_ratio | 20.44 | 16.40 | 21.62 | 20.07 | 14.50 | 9.06 |
| robustmpc:vmaf_mean | 1.62 | -10.85 | -0.71 | -0.23 | -1.74 | -11.96 |
| fugu:yin_qoe_bitrate | 2.77 | 3.42 | 3.01 | 2.49 | 4.19 | 1.89 |
| fugu:rebuffer_ratio | 22.31 | 21.11 | 22.25 | 21.58 | 20.09 | 17.67 |
| fugu:vmaf_mean | -15.27 | -20.79 | -16.52 | -15.91 | -15.80 | -20.21 |

## The 12 z's, calibrated comparators

| test | anchor | ab_hm | ab_hm spread | ab_a1 | ab_all = ab_hm + ab_a1 | sw15 |
|---|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 7.52 | 9.98 | 8.78 | 6.22 | 14.27 | 2.45 |
| dashjs_throughput:rebuffer_ratio | 6.09 | -5.91 | 7.16 | 4.03 | -8.06 | -12.71 |
| dashjs_throughput:vmaf_mean | 8.99 | -2.34 | 7.66 | 8.17 | 6.93 | -4.17 |
| dashjs_bola:yin_qoe_bitrate | 26.46 | 25.90 | 27.47 | 25.77 | 26.42 | 22.55 |
| dashjs_bola:rebuffer_ratio | 1.91 | -5.99 | 3.27 | 0.87 | -7.44 | -12.04 |
| dashjs_bola:vmaf_mean | 27.83 | 21.79 | 27.06 | 28.48 | 27.56 | 20.89 |
| robustmpc:yin_qoe_bitrate | 20.26 | 22.40 | 20.20 | 18.24 | 26.73 | 11.94 |
| robustmpc:rebuffer_ratio | 19.87 | 14.75 | 21.17 | 19.17 | 12.11 | 5.88 |
| robustmpc:vmaf_mean | 1.62 | -10.85 | -0.71 | -0.23 | -1.74 | -11.96 |
| fugu:yin_qoe_bitrate | 2.72 | 3.39 | 2.96 | 2.43 | 4.18 | 1.81 |
| fugu:rebuffer_ratio | 22.34 | 21.05 | 22.30 | 21.56 | 19.91 | 17.47 |
| fugu:vmaf_mean | -15.27 | -20.79 | -16.52 | -15.91 | -15.80 | -20.21 |

## TITLE-RULE test (LEDGER 488475f3, applied literally)

Rule: 'ML'/'learned' may be used only if replacing ALL learned components (ab_all) reduces the anchor's advantage significantly (recording-clustered paired bootstrap, one-sided alpha 0.05) on at least one of (a) VMAF vs Fugu, (b) rebuffer vs BOLA, or (c) the minimum one-sided z across the 12 primaries. A single component is named only if its own removal is significant in the same sense.

Difference = anchor minus cell, per-window paired, positive = anchor better. p = (1 + #{boot diff <= 0}) / 10001. The paired difference of the advantages does not depend on the comparator, so (a) and (b) are identical for raw and calibrated BOLA. (c): T = min_k adv_k/se_k with se_k fixed per cell and test (sd of the cell's own bootstrap), recomputed on every resample (raw comparators; the calibrated variant is in the json).

| cell | (a) VMAF vs Fugu diff [95% CI] | p | (b) rebuffer vs BOLA diff [95% CI] | p | (c) min-z diff [95% CI] raw | p | sig (a)/(b)/(c) |
|---|---|---|---|---|---|---|---|
| ab_hm (point HM; rq dropped) | +1.547 [+1.269, +1.829] | 0.0001 | +0.00570 [+0.00459, +0.00686] | 0.0001 | +3.97 [+1.94, +5.97] | 0.0002 | Y/Y/Y |
| ab_hm spread (sensitivity) | +0.183 [+0.037, +0.330] | 0.0089 | -0.00069 [-0.00161, +0.00013] | 0.9498 | +0.54 [-0.87, +1.92] | 0.2264 | Y/n/n |
| ab_a1 | +0.140 [+0.014, +0.272] | 0.0141 | +0.00074 [+0.00026, +0.00124] | 0.0020 | +0.22 [-0.98, +1.47] | 0.3680 | Y/Y/n |
| ab_all = ab_hm + ab_a1 | +0.262 [+0.067, +0.455] | 0.0052 | +0.00744 [+0.00617, +0.00872] | 0.0001 | -0.18 [-1.93, +1.54] | 0.5845 | Y/Y/n |

Share of windows where the anchor beats the cell (the remainder are exact ties): ab_hm: VMAF 0.32 anchor / 0.34 cell, rebuffer 0.35 / 0.05; ab_hm spread: VMAF 0.33 anchor / 0.31 cell, rebuffer 0.06 / 0.10; ab_a1: VMAF 0.12 anchor / 0.08 cell, rebuffer 0.06 / 0.03; ab_all = ab_hm + ab_a1: VMAF 0.24 anchor / 0.41 cell, rebuffer 0.37 / 0.04.

### VERDICT

- ab_all: (a) VMAF vs Fugu p=0.0052 significant, (b) rebuffer vs BOLA p=0.0001 significant; (c) min z p=0.58 not significant. The rule needs at least one: it is met.

- **'ML' / 'learned' is ALLOWED in the title** under the committed rule.
- Single components that may be named (individual removal significant at one-sided 0.05 on (a), (b) or (c)): **the quantile capacity forecaster** (ab_hm: (a) and (b), p=0.0001) and **the learned abandonment rule** (ab_a1: (a) p=0.0141, (b) p=0.0020). The spread-HM sensitivity (not part of the rule) is significant on (a) only.
- Not applicable: TTP net and stall classifier (srch has neither), so they cannot be credited.

## Caveats

- Size matters. The anchor is far from the bar in every cell (min z about -15 raw), and the VMAF effect of removing all components is small: 0.26 points (anchor -1.582 vs Fugu; ab_all -1.844), ab_a1 alone 0.14. Significance here means 'distinguishable from zero', not 'material'; the rebuffer-vs-BOLA effect (ab_all 0.0074) is larger relative to BOLA's slow rebuffer.

- ab_hm also removes rq on this anchor (the quantile recalibration has nothing to recalibrate under a point forecast), so 'forecaster' credit covers the quantile net plus its recalibration jointly; it is a stand-in of the whole learned forecasting stack, not of the net alone. The point-HM ablation also removes the forecast spread (deterministic P05/P20/P50), which is a design change beyond 'less accurate forecaster': the spread-HM cell (fixed 0.6/1.0/1.2) keeps most of the anchor's behaviour (VMAF vs Fugu diff only +0.18) and is NOT significant on rebuffer; so the forecaster credit rests largely on having calibrated quantile spread, which a hand-set spread nearly replicates.
- ab_all is the point-HM + A1 pair (srch has no TTP / stall net). ab_all's VMAF difference (+0.26) is smaller than ab_hm's (+1.55): ab_all is less harmful than ab_hm alone on VMAF (A1 and HM interact); min z for ab_all (-15.80) is above ab_hm (-20.79).
- The rule's alpha 0.05 is applied unadjusted on three criteria as committed; at Bonferroni 0.0167 ab_all still passes (a) p=0.0052 and (b) p<0.001; ab_a1 (a) p=0.014 passes narrowly, (b) p=0.002 passes.
- (c) uses a derived statistic (see above) since the rule does not define the bootstrap of min z; (a) and (b) are decisive.
- Bootstrap B=10000 for the rule; the z tables use B=2000 as in sel_v2. SEL only; no CONF data used. Seeds: ML seed = window position % 5 as in the screen; one session per window and cell, so seed variance is inside the bootstrap only through the windows.
