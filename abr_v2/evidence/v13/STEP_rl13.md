# v13 RL agent vs its fair control (development seeds 300..309, all ten types)

Both warm-started from Pensieve v12 (update 0 = 2.855 for both, which verifies the zero-initialised
extra inputs), A2C, 20,000 updates, identical data mix and schedule (scripts_train_rl_v13.py).

| run | seed 1 best | seed 2 best |
|---|---|---|
| rl13 (+ forecaster outlook and link-speed inputs) | 2.976 | 3.065 |
| ctrl13 (plain Pensieve, same continued training) | 2.953 | 3.030 |

The extra inputs add +0.02 to +0.04: within seed noise. The improvement over v12 comes from the
continued training, which the control receives too. Not a v13 candidate; ctrl13 becomes a
(stronger) Pensieve baseline for any later comparison. The shadow-player follow-the-leader switch
(dev_hedge.json) lost to the best baseline in all ten types; the per-type ceiling (dev_ceiling.json)
shows fiber at the ceiling (+0.12 room) and 0.8 to 4.8 QoE of room elsewhere.
