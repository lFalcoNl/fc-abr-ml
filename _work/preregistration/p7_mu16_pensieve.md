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
