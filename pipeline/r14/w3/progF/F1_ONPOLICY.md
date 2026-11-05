# F1 on-policy forecaster training: design note (development; no data read for it yet)

## Why
The first F1 models (TCN/GRU) cut held-out slow pinball by 44% offline, yet inside srch they lost 0.52-0.62 VMAF (LEDGER 06bee84d).
Their training data came from forecast8-style rollouts:
- behaviour policies ttp_mpc / mpc / bola / robustmpc / random (plus the old ML);
- physics v4: no fastSwitch replacement, no ABANDON_LOAD lock;
- one token per new segment.

The deployed decider differs:
- it is srch_abm + never-abandon + j2 inside sim15;
- replacement bursts land between its decisions;
- its own choices shape the history it sees, through buffer, idle gaps and rung-dependent goodput.

So the inputs at serving time come from a distribution the nets never saw (train/serve skew). The loss also weighted every tau and horizon equally, while the decision uses P05-P50 at 2-12 s.

## Data (train6 only)
- **Pool:** train6 positions in progF/f1/pool.json (16,021 positions, 6,092 recordings, no SEL/CONF/reserve recording; LEDGER dbb8eaea).
- **Rollouts:** sessions of the deployed decider itself in sim15 (SCREEN_OPTS_V2, fixed BOLA irrelevant), all 5 seeds, through cand15's run_screen machinery but on the pool list.
  - Implementation: a pool list json like sel.json, plus R15_SELNPZ-style npz built from train6. Never via SEL windows.
- **Per consulted decision**, logged by a read-only tap like recal15/collect.py:
  - the token / scalars exactly as fcf1_15.F1Serve builds them, i.e. the serving code path, so training equals serving by construction;
  - features6 and lvl;
  - the true clock t0 (decision + idle);
  - targets: mean capacity over [t0, t0 + g] for the 12 horizons, with the wrap mask, as progF/f1/dataset.py.
- **DAgger:**
  - round 0 = the current pick (rq bins1 forecaster);
  - round 1 = the pick with the round-0 F1 model;
  - aggregate both, then re-collect once more if round 1 still moves the input distribution (measure: KS on idle, buffer, goodput/lvl tokens).
- **Cost:** about 16k windows × 5 seeds × 1.1 s ≈ 25 core-h per round on 4 runners × 4 cores ≈ 1.6 h. Or 1 seed and every 2nd position: ≈ 0.2 h.

## Training (progF/f1/train.py, new options)
- **Loss: decision-focused pinball.**
  - weights tau ≤ 0.5 × 2;
  - horizons ≤ 12 s × 2;
  - realised capacity < 6 Mb/s × 2 (data-driven weight, not a stratum label);
  - optional weight by decision sensitivity: |J(best) − J(2nd)| from the logged srch J table, small gaps weigh more.
- **Inputs:**
  - an RTT-aware goodput floor: transfer = dl − rtt, floored at 0.5 dl only when rtt < 0.2 s (audit R4);
  - clean history after abandons (drop the abandoned partial token);
  - a decayed session context.
- **Folds:** group 5-fold by recording, conformal on the calibration fold. For fold 0, compare with rc8_g8c + rq bins1 on the same held-out decisions.

## Gates (LEDGER first)
1. **Offline, held-out on-policy decisions:**
   - slow pinball ≥ 10% better than rc8_g8c + rq bins1;
   - P05/P20 coverage within ±0.02;
   - dip-onset miss rate lower.
2. **SEL 1200 × 1 seed inside the pick (lever fc_f1):** pooled VMAF ≥ +0.15 with the E1 rebuffer kill rule; then 1200 × 5.
3. **Latency:** p99 ≤ 50 ms per decision. The TCN predict is about 1 ms per call.

## Risks / disclosure
- The wall clock, cumulative stall and abandon count are inputs that a browser decider must supply (W1 / W6 interface). They are disclosed.
- On-policy data couples the forecaster to the decider: retrain after any later decider change.
