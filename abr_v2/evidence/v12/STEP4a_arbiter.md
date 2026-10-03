# Step 4a: learned competitor switch (arbiter), validation only, fixed physics

Labels: fork the session, let each expert drive for H segments, value = faithful QoE + 0.5 x
leftover buffer; arbiter minimizes expected regret; DAgger rounds (scripts_train_arbiter.py).

| run | experts | best round: all / real | best expert: all / real |
|---|---|---|---|
| h5 | bola, robustmpc, ewma, pensieve_v11, fcabr_v11 | 1.054 / -0.358 (r1); real best -0.299 (r2) | pensieve_v11 1.024 / -0.392 |
| h15 | same | 1.100 / -0.285 (r2), then 1.061, 1.057, 0.995 | pensieve_v11 1.024 / -0.392 |
| h15 | + pensieve_v12 (retrained) | 1.078 / -0.323 (r0); real best -0.288 (r3) | pensieve_v12 1.063 / -0.350 |

Perfect-switch bound (step 3): 1.914 / 0.156. The learned switch captures only a small part of it;
against the retrained Pensieve it is +1.4% overall and +0.06 on real validation: not a meaningful
margin. Our DAgger recipe retrained in the fixed physics (seed 7): rounds 0.955, 0.980, 0.994, 0.977,
below the retrained Pensieve (1.063).
