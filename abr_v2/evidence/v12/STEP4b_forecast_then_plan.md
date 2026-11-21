# Step 4b: forecast-then-plan (validation only, fixed physics) - below the existing controller

Forecaster (src/abr/training/forecast.py, scripts_train_forecast_v12.py): quantiles of the
horizon's effective throughput, trained in 528 s on train traces; validation coverage close to
nominal (tau 0.05 -> 0.06, 0.5 -> 0.48, 0.95 -> 0.94); collapse hazard AUC 0.75.
Planner: ScenarioMPCPolicy, 28 configurations (scripts_val_fcmpc.py, val_fcmpc.json).

| controller (validation) | all | real |
|---|---|---|
| best forecast-then-plan (hazard 0.35, gain 1, risk 0.5) | 0.861 | -0.605 |
| fcabr v11 seed 7 (trained in the OLD physics) | 0.979 | -0.403 |
| Pensieve v11 run 1 (OLD physics) | 0.736 | -0.530 |
| BOLA, target 11 s | 0.655 | -0.513 |

Not advanced to the test pool. The existing certificate controller is the strongest candidate;
it is retrained in the fixed physics next.
