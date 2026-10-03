# Step 2: learned baselines retrained in the fixed physics (expanded_norway split)

Pensieve (A2C, canonical anneal + 20,000 floor-entropy updates, 3 seeds, scripts_retrain_baselines.py):
best validation 0.945 (seed 7), 0.938 (seed 42), 1.063 (seed 123). Merge gate
(scripts_merge_baseline_seeds.py) selected seed 123, which plateaued (best in the last 15% of the
run 1.063 vs 1.017 before: +0.046 < 0.05). Released as artifacts/v12_baselines/pensieve.pt.
Seed 7 had not plateaued (+0.053) but was far below the selected seed.

The old-physics Pensieve (v11 baselines, seed 123) scores 1.024 on the same validation in the fixed
physics. BOTH Pensieve versions are kept as baselines; the stronger one on the test pool counts.

Comyco (imitation, seed 7): best validation -2.337 in its FIRST round, never improved over 20
rounds (degrades, not under-trained). Weakest learned baseline, as in every earlier version.
