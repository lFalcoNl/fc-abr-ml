# Pre-registration: P7 stall-averse Pensieve control (mu=R_max=16), declared BEFORE run
Date 2026-07-23. OPUS_MAX_PLAN item P7 (control experiment, insurance).
## Declared
- Retrain the FAITHFUL Pensieve A2C with reward stall-penalty MU_REBUF=16 (env, sim.py default stays 4.3).
- Train seeds {7,42,123}, gate seed {999} (held-out from training). Out: actor_mu16.pt (frozen actor.pt untouched).
- Recipe = faithful default (updates 3000, n-envs 16, gamma 0.99, lr 1e-4/1e-3, beta 0.20->0.01, reward-scale 10, norm-adv).
## Gate (pre-declared, EXISTING protocol)
- The mu=16 Pensieve must PASS gate_final.py vs the self-tuned classics AT mu=16 to enter ANY comparison table.
- If it fails the gate (A2C destabilized by heavy stall penalty): pre-framed reportable ("A2C could not be
  stabilized at mu=16 under the faithful architecture"); the variant enters NO table.
## Outcomes (both reportable, pre-committed)
- A: still stalls on cliffs -> sharpens certificate claim (learning cannot buy the guarantee even when paid to).
- B: stall-free but forfeits quality -> reproduces mutual-exclusion inside the SOTA policy class.
- HAZARD pre-commit: a stall-free mu=16 Pensieve would narrow FC-ABR's selling point and MUST be published.
## Kill: max 2 training attempts (LR schedule variations within faithful recipe); no reward-shaping engineering.

## ADDENDUM 2026-07-23 (parity correction, declared BEFORE the fair re-run)
The first run (above) was executed with a recipe that did NOT match the mu=4.3
baseline actor.pt. The baseline's true recipe, read from pensieve_model_card.json,
is: updates 5000, lr-actor 3e-4, lr-critic 1e-3, beta-start 0.5, beta-end 0.02,
reward-scale 10, norm-adv, grad-clip 10, n-envs 16, and BEST-OF-3 over torch
seeds {0,1,2}. The first mu=16 run used updates 3000, lr-actor 1e-4, beta
0.20->0.01 and a single seed. That under-trains the control and would UNFAIRLY
punish the classic (it collapsed to a 2.3 Mbps conservative policy, QoE 1.62),
violating the integrity rule "do not change the benchmark to unfairly punish
classics". Those artifacts are quarantined as INVALID_underparity_*.

FAIR re-run declared here, BEFORE running:
- Identical recipe to actor.pt EXCEPT MU_REBUF=16: updates 5000, n-envs 16,
  gamma 0.99, lr-actor 3e-4, lr-critic 1e-3, beta 0.5->0.02, reward-scale 10,
  norm-adv, clip 10, train-seeds 7,42,123, gate-seed 999.
- BEST-OF-3 over torch seeds {0,1,2}, selected by gate agent_reward_per_chunk,
  exactly as the baseline was selected. This gives Pensieve its strongest fair
  shot (steel-man), never its weakest.
- Read-out: p7_control_mu16.py recomputes committed linear QoE at mu in
  {4.3..20} on held-out seed-999 unseen offsets for fcabr_H1/H5, the mu=4.3
  Pensieve, the mu=16 Pensieve, BOLA, RobustMPC. Headline at mu=16.
- Outcomes A/B/HAZARD unchanged and still pre-committed: if the FAIRLY-trained
  mu=16 Pensieve matches or beats FC-ABR at mu=16, that MUST be published and
  narrows FC-ABR's claim. The comparison uses the mu=4.3 Pensieve (a strong,
  gate-passing, published-arch baseline) as the PRIMARY comparator; the mu=16
  retrain is supporting evidence on whether retraining at the target weight helps.
- Kill: this fair best-of-3 is the single declared attempt; no further recipe search.
