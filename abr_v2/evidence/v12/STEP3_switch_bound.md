# Step 3: perfect-switch upper bound (validation only, fixed physics)

scripts_val_switch_bound.py; experts = bola (11 s target), robustmpc, ewma, pensieve_v11
(seed 123, OLD-physics training), fcabr_v11 (seed 7, OLD-physics training); terminal buffer 0.5.

| | best single expert | switch h5 | h10 | h15 | h30 | per-session best expert |
|---|---|---|---|---|---|---|
| synthetic | 2.831 (pensieve) | 4.157 | 4.106 | 3.996 | 3.863 | 3.497 |
| real | -0.392 (pensieve) | 0.156 | 0.140 | 0.184 | 0.137 | 0.039 |
| all | 1.024 (pensieve) | 1.914 | 1.883 | 1.860 | 1.775 | 1.559 |

In the OLD physics the h5 switch was below the best expert on real validation (0.93 vs 1.06).
In the fixed physics it is far above (+0.55 real, +87% all): the gate (bound > best by > 10%)
passes, so the learned switch (arbiter) is developed next. Uses the future: a bound, not a result.
