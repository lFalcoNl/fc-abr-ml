# PREREG4 Phase 0 report (physics v4, fair sizes, retrained learned baselines): dev-select, 1500 windows

All numbers come from committed code under `PREREG4.lock`. The ML has not been scored yet.

## Comparator (PREREG4 section 6, frozen now)

**B\* = TTP-MPC (simulator-faithful Fugu approximation), horizon 5.** The near-best set is TTP-MPC alone. The next baseline, MPC h5 at 11.370, is 2.2% below it, just outside the 2% margin.

| baseline (dev-select-tuned) | linear QoE | rebuffer s | rebuffer ratio | stall count | longest stall s | sessions stalled | bitrate Mb/s | switches | startup s |
|---|---|---|---|---|---|---|---|---|---|
| **TTP-MPC h5 (Fugu approx.)** | **11.627** | 1.335 | 0.0048 | 0.466 | 0.520 | 18.2% | 13.10 | 4.17 | 1.67 |
| MPC h5 | 11.370 | 1.905 | 0.0075 | 0.737 | 0.697 | 20.8% | 12.81 | 4.28 | 1.19 |
| dash.js throughput (safety 1.0, window 3) | 11.182 | 1.034 | 0.0034 | 0.283 | 0.289 | 8.3% | 12.48 | 4.53 | 1.52 |
| Pensieve-Puffer (retrained, seed 42) | 11.101 | 2.960 | 0.0123 | 1.534 | 0.893 | 22.7% | 12.64 | 3.56 | 0.58 |
| RobustMPC h3 | 11.093 | 0.926 | 0.0029 | 0.243 | 0.247 | 8.9% | 12.26 | 4.00 | 1.40 |
| BOLA (target 6 s) | 10.924 | 0.876 | 0.0026 | 0.207 | 0.205 | 6.3% | 11.78 | 4.03 | 0.47 |
| dash.js Dynamic | 10.899 | 0.955 | 0.0030 | 0.245 | 0.232 | 6.3% | 12.09 | 4.08 | 1.42 |
| hls.js | 10.583 | 2.114 | 0.0078 | 0.701 | 0.466 | 9.8% | 12.02 | 2.24 | 1.42 |
| Pensieve ctrl13 (old checkpoint) | 10.522 | 1.674 | 0.0063 | 0.622 | 0.470 | 11.5% | 11.59 | 3.76 | 0.51 |
| Pensieve v12 (old checkpoint) | 10.439 | 1.574 | 0.0057 | 0.519 | 0.410 | 9.5% | 11.46 | 3.89 | 0.52 |
| BBA-0 | 10.108 | 2.889 | 0.0094 | 0.700 | 0.967 | 13.0% | 11.91 | 8.00 | 0.47 |
| FESTIVE | 0.392 | 0.753 | 0.0020 | 0.157 | 0.089 | 1.6% | 0.83 | 1.86 | 0.47 |

Explicit edges:
- 0 capped downloads for every controller.
- Played seconds on wrapped trace: 0.58 s per session on average (1.42 s for BBA-0). Small, reported.

## What the Phase 0 fixes did

- **Physics.** Removing the double-counted round trip raised every baseline by 0.7 to 1.1 QoE. The order is largely unchanged; dash.js throughput and Dynamic gained the most.
- **Comparator.** It moved from tuned MPC (old physics, where the ML also had a real-size information advantage) to TTP-MPC. TTP-MPC has 0.26 more QoE than MPC and 30% less rebuffering.
- **Pensieve retrained on Puffer** is a real competitor: 4th by QoE, up from 9th to 10th for the old checkpoints. It stalls the most of the strong baselines.

**Direction: AWAY from an ML win.** The comparator is now stronger, the ML has lost its information advantage, and the claim is against the best-QoE baseline.

**What the claim needs on dev-select, against TTP-MPC:**
- QoE ≥ about 11.40 (non-inferior within 0.233);
- significantly less rebuffering than 1.335 s and fewer stalled sessions than 18.2%;
- shorter longest stall, lower rebuffer ratio and lower stall count, all significantly;
- startup within 0.25 s of 1.67 s.

The baseline operating curve shows this region is not empty in principle: dash.js throughput (11.18 QoE, 8.3% stalled) and RobustMPC (11.09, 8.9%) sit between. Whether a learned controller reaches it is Phase 2's question.
