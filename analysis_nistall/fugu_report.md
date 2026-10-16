> **EXPLORATORY, NOT EVIDENCE.** PREREG3-era Puffer dev numbers: about 20 candidates were scored on these same 1500 dev windows (selection-biased), under physics v3 with the defects of AUDIT_2026-10-16.md (RTT counted twice, oracle first decision, near-future RTT, unequal size information). Superseded by PREREG4.

# TTP-MPC (simulator-faithful approximation of Fugu) on Puffer dev, 1500 windows

Horizon tuning (pooled linear QoE): {"H5": 10.4207, "H3": 10.8118, "H8": 10.8903}; chosen H = 8 (paper default 5). TTP trained on Puffer TRAIN only (analysis_nistall/fugu/ttp_s0_meta.json).

Baselines by pooled linear QoE (higher better): ttp_mpc 10.890, mpc 10.669, robustmpc 10.181, bola 10.128, dashjs_throughput 10.103, dashjs_dynamic 9.834, pensieve_ctrl13 9.729, pensieve_v12 9.617, hlsjs 9.608, bba0 9.009, festive 0.297. **Best baseline by QoE: ttp_mpc.**

## ML (P6, 5-seed mean, PRE-PARITY: planned with real segment sizes) vs TTP-MPC and tuned MPC

Marks: ML vs that controller, 95% recording-clustered bootstrap CI in the good direction: W better, T tie, L worse; startup NI margin max(10%, 0.25 s).

| group | metric (direction) | ML P6 | TTP-MPC | vs TTP-MPC | tuned MPC | vs MPC |
|---|---|---|---|---|---|---|
| Quality | linear QoE (higher better) | 11.017 | 10.890 | W | 10.669 | W |
| Quality | log QoE (higher better) | 3.553 | 3.523 | W | 3.544 | T |
| Quality | HD QoE (higher better) | 16.218 | 16.159 | W | 16.336 | L |
| Quality | P.1203 MOS (higher better) | 4.018 | 4.016 | T | 3.951 | W |
| Quality | top-quality share (higher better) | 0.746 | 0.755 | L | 0.758 | L |
| Stalls | rebuffer s (lower better) | 1.407 | 1.537 | W | 2.607 | W |
| Stalls | rebuffer ratio (lower better) | 0.0043 | 0.0049 | W | 0.0100 | W |
| Stalls | stall count (lower better) | 0.342 | 0.393 | W | 1.017 | W |
| Stalls | longest stall s (lower better) | 0.490 | 0.527 | T | 0.945 | W |
| Stalls | sessions stalled (lower better) | 17.2% | 15.7% | T | 26.1% | W |
| Other | mean bitrate Mb/s (higher better) | 12.276 | 12.434 | L | 12.404 | L |
| Other | switch count (lower better) | 5.510 | 4.031 | L | 4.437 | L |
| Other | switch size Mb/s (lower better) | 6.153 | 7.300 | W | 5.393 | L |
| Startup | startup s (lower better) | 0.870 | 1.834 | W | 1.515 | W |

## TTP-MPC vs every other baseline (TTP-MPC minus baseline; marks for TTP-MPC)

| baseline | linear QoE | rebuffer s | stall count | longest stall s | sessions stalled |
|---|---|---|---|---|---|
| dashjs_throughput | +0.788 W | -0.012 T | +0.001 T | -0.050 T | -0.037 L |
| bola | +0.763 W | -0.429 L | -0.167 L | -0.310 L | -0.087 L |
| dashjs_dynamic | +1.056 W | -0.267 L | -0.103 L | -0.218 L | -0.082 L |
| bba0 | +1.882 W | +2.480 W | +0.526 W | +0.862 W | +0.011 T |
| hlsjs | +1.283 W | +0.853 W | +0.339 W | -0.041 T | -0.050 L |
| festive | +10.594 W | -0.529 L | -0.218 L | -0.409 L | -0.134 L |
| robustmpc | +0.710 W | -0.314 L | -0.119 L | -0.200 L | -0.043 L |
| mpc | +0.222 W | +1.070 W | +0.623 W | +0.419 W | +0.103 W |
| pensieve_v12 | +1.273 W | +0.455 W | +0.241 W | -0.023 T | -0.037 L |
| pensieve_ctrl13 | +1.162 W | +0.685 W | +0.380 W | +0.047 T | -0.027 L |

## Parity P16 (one seed, means only: MPC value + logged difference) vs TTP-MPC

| metric | P16 parity (seed 0) | TTP-MPC | P16 minus TTP-MPC (good direction) |
|---|---|---|---|
| qoe_lin | 10.983 | 10.890 | +0.0923 |
| rebuffer_s | 1.418 | 1.537 | +0.1187 |
| stall_count | 0.382 | 0.393 | +0.0117 |
| longest_stall_s | 0.483 | 0.527 | +0.0433 |
| stalled | 18.9% | 15.7% | -0.0313 |
