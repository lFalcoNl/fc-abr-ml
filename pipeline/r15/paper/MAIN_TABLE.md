# R15 main results (sim15; ML = N3c-B3 @ R15-0, frozen 3bf9ee73)

Registered family: 10 one-sided superiority tests (Holm), recording-clustered paired bootstrap of analysis14, ML instance = window i mod 5, pooled 0.5 slow + 0.5 normal.
Excluded cells (owner, DECISIONS 2026-11-05 14:10Z) are descriptive and outside Holm. Gate = all 10 Holm-rejected AND no comparator significantly better on any gated secondary cell.

### CONF (the single confirmatory look, 600 windows)

600 windows / 600 recordings; B = 10000; analysis14 19fbb1887094aec9 (6f48192f). Primary 10/10 Holm-rejected; min z 7.93; secondary_ok True; **gate_holds True**.

| comparator | metric | ML | comparator | ML advantage | 95% CI | z | Holm reject |
|---|---|---|---|---|---|---|---|
| dash.js ThroughputRule | Yin QoE | 4125 | 3819 | +305.6 | [+256.4, +355.2] | 12.19 | True |
| dash.js ThroughputRule | rebuffer ratio | 0.001967 | 0.005496 | +0.003529 | [+0.002677, +0.004435] | 7.93 | True |
| dash.js ThroughputRule | VMAF | 94.06 | 91.57 | +2.491 | [+2.153, +2.842] | 14.02 | True |
| dash.js BOLA | Yin QoE | 4125 | 3749 | +375.3 | [+317.9, +433.6] | 12.80 | True |
| dash.js BOLA | VMAF | 94.06 | 90.13 | +3.932 | [+3.485, +4.39] | 16.83 | True |
| RobustMPC | Yin QoE | 4125 | 3570 | +554.4 | [+508, +602] | 22.79 | True |
| RobustMPC | rebuffer ratio | 0.001967 | 0.0204 | +0.01843 | [+0.01598, +0.02104] | 14.24 | True |
| RobustMPC | VMAF | 94.06 | 92.17 | +1.889 | [+1.636, +2.158] | 14.26 | True |
| Fugu | Yin QoE | 4125 | 3795 | +329.9 | [+278.9, +383] | 12.47 | True |
| Fugu | rebuffer ratio | 0.001967 | 0.03507 | +0.0331 | [+0.02923, +0.03727] | 16.04 | True |
| dash.js BOLA | rebuffer ratio (excluded, descriptive) | 0.001967 | 0.00421 | +0.002243 | [+0.001512, +0.003043] | 5.74 | – |
| Fugu | VMAF (excluded, descriptive) | 94.06 | 94.06 | +0.0003304 | [-0.1837, +0.1649] | 0.00 | – |

Selected secondary cells (ML advantage, + = ML better; lower-better metrics oriented; 95% CI):

| metric | dash.js ThroughputRule | dash.js BOLA | RobustMPC | Fugu |
|---|---|---|---|---|
| switch part |dSSIM| dB (ML 0.158) | +0.154 [+0.138, +0.171] | +0.258 [+0.232, +0.285] | +0.178 [+0.164, +0.191] | +0.157 [+0.144, +0.171] |
| switches (ML 4.332) | +1.61 [+1.27, +1.95] | +3.1 [+2.62, +3.56] | +8.12 [+7.63, +8.62] | +8.39 [+7.84, +8.94] |
| VMAF p5 (ML 86.04) | +6.2 [+5.13, +7.34] | +15 [+13.5, +16.6] | +4.95 [+4.05, +5.87] | -1.54 [-2.13, -1.03] |
| SSIM dB mean (ML 19.08) | +0.343 [+0.292, +0.396] | +0.499 [+0.434, +0.565] | +0.299 [+0.261, +0.339] | -0.097 [-0.138, -0.0595] |
| startup s (ML 0.5877) | -0.00989 [-0.0494, +0.0335] | -0.00989 [-0.0494, +0.0335] | +0 [+0, +0] | +0 [+0, +0] |
| total bytes (MB) (ML 54.01) | +1.79 [+1.31, +2.27] | +0.731 [+0.226, +1.22] | +2.79 [+2.31, +3.29] | +5.23 [+4.59, +5.9] |
| redownload bytes (MB) (ML 0.3574) | +3.11 [+2.76, +3.47] | +3.17 [+2.81, +3.52] | +4.12 [+3.74, +4.49] | +2.09 [+1.83, +2.34] |

### SEL (selection set, Stage 2-D, 1200 windows)

1200 windows / 1200 recordings; B = 10000; analysis14 19fbb1887094aec9 (origin/main). Primary 10/10 Holm-rejected; min z 4.35; secondary_ok True; **gate_holds True**.

| comparator | metric | ML | comparator | ML advantage | 95% CI | z | Holm reject |
|---|---|---|---|---|---|---|---|
| dash.js ThroughputRule | Yin QoE | 4048 | 3687 | +360.9 | [+322.3, +400.9] | 17.87 | True |
| dash.js ThroughputRule | rebuffer ratio | 0.003538 | 0.006363 | +0.002825 | [+0.002075, +0.003563] | 7.41 | True |
| dash.js ThroughputRule | VMAF | 93.45 | 90.46 | +2.995 | [+2.687, +3.32] | 18.59 | True |
| dash.js BOLA | Yin QoE | 4048 | 3609 | +439.1 | [+394.1, +484.7] | 19.01 | True |
| dash.js BOLA | VMAF | 93.45 | 88.78 | +4.674 | [+4.3, +5.063] | 23.86 | True |
| RobustMPC | Yin QoE | 4048 | 3469 | +578.5 | [+544.9, +612.4] | 34.13 | True |
| RobustMPC | rebuffer ratio | 0.003538 | 0.02104 | +0.0175 | [+0.0158, +0.01922] | 20.25 | True |
| RobustMPC | VMAF | 93.45 | 91.39 | +2.065 | [+1.865, +2.267] | 20.19 | True |
| Fugu | Yin QoE | 4048 | 3467 | +581.2 | [+376.8, +887] | 4.35 | True |
| Fugu | rebuffer ratio | 0.003538 | 0.03937 | +0.03583 | [+0.03261, +0.03921] | 21.27 | True |
| dash.js BOLA | rebuffer ratio (excluded, descriptive) | 0.003538 | 0.004861 | +0.001323 | [+0.0005492, +0.002044] | 3.48 | – |
| Fugu | VMAF (excluded, descriptive) | 93.45 | 93.42 | +0.03834 | [-0.09609, +0.159] | 0.59 | – |

Selected secondary cells (ML advantage, + = ML better; lower-better metrics oriented; 95% CI):

| metric | dash.js ThroughputRule | dash.js BOLA | RobustMPC | Fugu |
|---|---|---|---|---|
| switch part |dSSIM| dB (ML 0.16) | +0.155 [+0.143, +0.168] | +0.282 [+0.261, +0.303] | +0.175 [+0.165, +0.184] | +0.169 [+0.157, +0.181] |
| switches (ML 4.416) | +1.64 [+1.37, +1.91] | +3.26 [+2.89, +3.63] | +8.04 [+7.7, +8.38] | +8.72 [+8.31, +9.12] |
| VMAF p5 (ML 85.29) | +6.54 [+5.74, +7.37] | +16.5 [+15.4, +17.7] | +5.02 [+4.36, +5.68] | -1.43 [-1.77, -1.1] |
| SSIM dB mean (ML 18.98) | +0.418 [+0.374, +0.464] | +0.597 [+0.543, +0.652] | +0.331 [+0.303, +0.36] | -0.0696 [-0.0922, -0.0475] |
| startup s (ML 0.5852) | -0.0388 [-0.0729, -0.0103] | -0.0388 [-0.0729, -0.0103] | +0 [+0, +0] | +0 [+0, +0] |
| total bytes (MB) (ML 53.15) | +0.837 [+0.431, +1.24] | -0.131 [-0.54, +0.256] | +2.33 [+1.98, +2.67] | +4.72 [+4.31, +5.13] |
| redownload bytes (MB) (ML 0.3443) | +2.9 [+2.66, +3.15] | +3.05 [+2.8, +3.31] | +4.08 [+3.82, +4.34] | +2.07 [+1.9, +2.25] |

