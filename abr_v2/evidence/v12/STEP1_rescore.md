
### artifacts/v11_val_headroom.json
| substrate | ewma | bola | robustmpc | fcabr_safe | fcabr_full | pensieve | comyco | per-session best | ceiling |
|---|---|---|---|---|---|---|---|---|---|
| synthetic | 1.661 | 3.841 | 3.625 | 1.867 | 4.058 | 3.838 | -2.397 | 4.542 | 6.125 |
| real | -0.589 | 0.321 | 0.060 | -0.959 | 1.004 | 1.064 | 0.927 | 1.423 | 1.770 |
| all | 0.400 | 1.869 | 1.627 | 0.283 | 2.346 | 2.283 | -0.534 | 2.794 | 3.684 |
| real rebuffer s | 3.67 | 3.33 | 4.03 | 5.12 | 0.24 | 0.56 | 0.13 | | |
| real bitrate | 2.07 | 1.96 | 2.02 | 2.13 | 1.73 | 1.86 | 1.58 | | |

### artifacts/v12_val_headroom_fixed.json
| substrate | ewma | bola | robustmpc | fcabr_safe | fcabr_full | pensieve | comyco | per-session best | ceiling |
|---|---|---|---|---|---|---|---|---|---|
| synthetic | -0.124 | 1.034 | 2.083 | 0.158 | 2.742 | 2.349 | 0.225 | 3.217 | 5.859 |
| real | -1.841 | -1.109 | -0.823 | -1.733 | -0.403 | -0.530 | -0.532 | -0.022 | 0.733 |
| all | -1.087 | -0.167 | 0.455 | -0.902 | 0.979 | 0.736 | -0.199 | 1.401 | 2.986 |
| real rebuffer s | 5.50 | 4.73 | 4.58 | 4.72 | 3.43 | 4.41 | 4.08 | | |
| real bitrate | 1.95 | 1.40 | 1.72 | 1.87 | 1.54 | 1.72 | 1.54 | | |

## Step 1 notes (validation only, fixed physics 32d6758)

* First table: old physics (no wait at a full buffer). Second: fixed physics. Learned controllers
  (fcabr_full = v11 seed 7, pensieve = v11 seed 7 run 1, comyco = v11) are still the checkpoints
  trained in the OLD physics; they are retrained in step 2.
* Every controller loses QoE once it must live through the outages it used to race past.
* BOLA lost far more than the others because its Lyapunov target was the full 15 s capacity,
  never reached at a decision under real-time playback (0% top rung on a flat 20 Mb/s link).
  Its buffer target was re-selected on validation (val_bola_target.json): 11 s is best
  (all 0.655, real -0.513; 86% top rung on the flat link). The roster now uses it (cli.BOLA_TARGET_S).
  The second table above still shows the old BOLA target.
